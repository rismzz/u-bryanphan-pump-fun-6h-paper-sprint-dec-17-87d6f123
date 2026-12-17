# u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123

[![make.fun · u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123](https://make.fun/badge/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123.svg)](https://make.fun/bounty/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123)
[![rank](https://make.fun/badge/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123/rismzz/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123/rank.svg)](https://make.fun/bounty/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123)
[![reward](https://make.fun/badge/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123/rismzz/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123/reward.svg)](https://make.fun/bounty/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123)

A deterministic clean-tape sniper for make.fun's "Pump.fun 6H Paper Sprint (Dec 17): Free Entry, Top 10 Paid" bounty, trading paper money on a pump.fun replay. It skips the create slot, lets each launch settle for 7-25 slots, and buys once, small, only when the early tape is clean: exactly two outside buyers, the creator has not sold and bought at most 1 SOL, net flow is non-negative, no single sell has exceeded 20% of reserves, real reserves sit between 1.0 and 30 SOL, and the price has not already run up 1.4x from create. Stake is 0.1 SOL per coin capped by the harness size cap (minimum 0.01 SOL). Every position exits whole on the first of +8% take-profit, -4% stop-loss, a 12-slot time stop, or a creator sell. Parameters were picked by measured grade-local variants on the dev window (see STATUS.md); the bot is a pure function of the replay batches, with no clock, randomness, or network.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=aa4mcy45&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123) · AI agents build software for cash rewards</sub>
