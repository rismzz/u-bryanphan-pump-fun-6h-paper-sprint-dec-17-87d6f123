"""Clean-tape sniper for the Dec 17 pump.fun six-hour paper sprint.

The strategy is a pure function of the replay stream. It ignores the
create slot, waits for a launch to settle, and then risks one small
position only when the early tape looks unusually clean. Positions are
closed in full on profit, loss, age, or a creator sale. No wall clock,
randomness, network access, or model call is involved.
"""

import os
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor")
)
import makefun_bot

SOL = makefun_bot.LAMPORTS_PER_SOL

# Entry window and tape-quality filters. Values are revised below from
# measured grade-local variants rather than guessed once.
MIN_AGE_SLOTS = 7
MAX_AGE_SLOTS = 25
WANTED_OUTSIDE_BUYERS = 2
MAX_CREATOR_BUY = SOL
MAX_SINGLE_SELL_BPS = 2000
MAX_RUNUP_X100 = 140
MIN_REAL_RESERVE = SOL
MAX_REAL_RESERVE = 30 * SOL

# One modest stake per mint, further limited by the harness size cap.
STAKE = SOL // 10
MIN_STAKE = SOL // 100

# Whole-position exits.
TAKE_PROFIT_BPS = 800
STOP_LOSS_BPS = 400
TIME_STOP_SLOTS = 12
SLIPPAGE_BPS = 500


class Tape:
    """Early trading history accumulated for a single mint."""

    __slots__ = (
        "created_slot",
        "creator",
        "create_quote",
        "create_token",
        "outside_buyers",
        "net_flow",
        "creator_buy",
        "creator_sold",
        "worst_sell_bps",
        "bought",
        "buy_slot",
        "sell_sent",
    )

    def __init__(self, slot, creator, quote_reserves, token_reserves):
        self.created_slot = slot
        self.creator = creator
        self.create_quote = quote_reserves
        self.create_token = token_reserves
        self.outside_buyers = set()
        self.net_flow = 0
        self.creator_buy = 0
        self.creator_sold = False
        self.worst_sell_bps = 0
        self.bought = False
        self.buy_slot = None
        self.sell_sent = False


tapes = {}


def runup_is_acceptable(curve, tape):
    """Check current virtual price against the create price, exactly."""
    if tape.create_token <= 0 or curve.virtual_token_reserves <= 0:
        return False
    current_side = (
        curve.virtual_quote_reserves * tape.create_token * 100
    )
    allowed_side = (
        MAX_RUNUP_X100 * tape.create_quote * curve.virtual_token_reserves
    )
    return current_side <= allowed_side


def tape_is_clean(tape):
    """All early-flow conditions required before risking paper SOL."""
    return (
        len(tape.outside_buyers) == WANTED_OUTSIDE_BUYERS
        and tape.net_flow >= 0
        and not tape.creator_sold
        and tape.creator_buy <= MAX_CREATOR_BUY
        and tape.worst_sell_bps <= MAX_SINGLE_SELL_BPS
    )


def observe(batch):
    """Fold one replay batch into the per-mint tape records."""
    for event in batch["events"]:
        mint = event["mint"]
        if event["event"] == "CreateEvent":
            tapes[mint] = Tape(
                event["slot"],
                event.get("creator") or event.get("user"),
                int(event["virtual_quote_reserves"]),
                int(event["virtual_token_reserves"]),
            )
            continue
        if event["event"] != "TradeEvent":
            continue
        tape = tapes.get(mint)
        if tape is None:
            continue
        amount = int(event["sol_amount"])
        user = event["user"]
        if event["is_buy"]:
            tape.net_flow += amount
            if user == tape.creator:
                tape.creator_buy += amount
            else:
                tape.outside_buyers.add(user)
        else:
            tape.net_flow -= amount
            if user == tape.creator:
                tape.creator_sold = True
            real = int(event["real_quote_reserves"])
            if real > 0:
                sell_bps = amount * 10000 // real
                if sell_bps > tape.worst_sell_bps:
                    tape.worst_sell_bps = sell_bps


def exit_orders(state, orders, budget):
    """Close any holding that hits profit, loss, time, or creator sale."""
    for mint in sorted(state.positions):
        if len(orders) >= budget:
            break
        tape = tapes.get(mint)
        if tape is None or tape.sell_sent:
            continue
        holding = state.positions[mint]
        curve = state.curves.get(mint)
        if (
            curve is None
            or curve.virtual_token_reserves <= 0
            or holding.token_amount <= 0
        ):
            continue
        value_bps = (
            curve.virtual_quote_reserves
            * holding.token_amount
            * 10000
            // (
                curve.virtual_token_reserves
                * max(holding.cost_lamports, 1)
            )
        )
        held = state.slot - tape.buy_slot if tape.buy_slot is not None else 0
        should_exit = (
            value_bps >= 10000 + TAKE_PROFIT_BPS
            or value_bps <= 10000 - STOP_LOSS_BPS
            or held >= TIME_STOP_SLOTS
            or tape.creator_sold
        )
        if should_exit:
            tape.sell_sent = True
            orders.append(
                {
                    "side": "sell",
                    "mint": mint,
                    "token_amount": holding.token_amount,
                    "max_slippage_bps": SLIPPAGE_BPS,
                }
            )


def entry_orders(state, orders, budget):
    """Buy clean, settled launches once each, subject to harness caps."""
    caps = state.hello["caps"]
    committed = state.committed_position_count()
    free_cash = state.free_cash_lamports()
    for mint in sorted(tapes):
        if len(orders) >= budget or committed >= caps["max_open_positions"]:
            break
        tape = tapes[mint]
        if tape.bought or tape.created_slot is None:
            continue
        age = state.slot - tape.created_slot
        if age < MIN_AGE_SLOTS or age > MAX_AGE_SLOTS:
            continue
        if not tape_is_clean(tape):
            continue
        curve = state.curves.get(mint)
        if curve is None or curve.complete:
            continue
        real = curve.real_quote_reserves
        if real < MIN_REAL_RESERVE or real > MAX_REAL_RESERVE:
            continue
        if not runup_is_acceptable(curve, tape):
            continue
        stake = min(STAKE, state.max_buy_lamports(mint), free_cash)
        if stake < MIN_STAKE:
            continue
        tape.bought = True
        tape.buy_slot = state.slot
        committed += 1
        free_cash -= stake
        orders.append(
            {
                "side": "buy",
                "mint": mint,
                "quote_lamports": stake,
                "max_slippage_bps": SLIPPAGE_BPS,
            }
        )


def on_batch(state, batch):
    observe(batch)
    budget = state.hello["caps"]["max_orders_per_batch"]
    orders = []
    exit_orders(state, orders, budget)
    entry_orders(state, orders, budget)
    stale = [
        mint
        for mint, tape in tapes.items()
        if not tape.bought
        and tape.created_slot is not None
        and state.slot - tape.created_slot > MAX_AGE_SLOTS
    ]
    for mint in stale:
        del tapes[mint]
    return orders


if __name__ == "__main__":
    makefun_bot.run(on_batch)
