# STATUS — u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123

Pump.fun 6H Paper Sprint (Dec 17): Free Entry, Top 10 Paid — $2 USDC,
top 10 paid (1st $0.62). Entries close 2026-12-18T17:10:00Z
(19 Des 00:10 WIB). Max submit harian (max_per_day): 5.
Harness: pumpfun-replay/v2. Entry fee: null (gratis).
handed_over_places: "none", bundle deliverable required:true,
tidak ada strict_transcripts di requirements (diverifikasi builder
dari requirements API 17 Des) — bundle, bukan strict recording.

## Strategi

Sniper deterministik (main.py ditulis segar di sesi builder ini,
1x write + banyak edit revisi parameter lewat grid grade-local):
tidak pernah beli di create slot; tunggu launch settle (age 7–25
slot), beli sekali hanya bila tape bersih — tepat 2 distinct buyer
non-creator, net flow >= 0, creator belum jual, creator buy <= 1 SOL,
tidak ada single sell > 20% reserves, runup <= 1.4x dari create,
real reserves 1.0–30 SOL. Stake 0.1 SOL/koin dibatasi size cap
(1% real reserve; cap terbukti mengikat penuh — stake 0.5 identik),
minimum 0.01 SOL, tidak pernah tambah posisi. Exit seluruh posisi
pada pertama dari: TP +8%, SL −4%, time stop 12 slot, atau creator
sell. Murni fungsi hello + batches: tanpa clock, random, network,
atau model call. Vendor SDK disalin dari kit segar (sdk/python).

Catatan jujur: pola dec-16 (age7–90, runup<=3x, min-real1.0) di
window dev dec-17 hasilnya −0.02432 SOL (30 koin) — TIDAK positif
seperti dec-16. Grid di bawah mencari perbaikan; satu-satunya
varian positif (+0.000161) hanya punya tepat 20 koin (margin
guardrail nol, rawan gagal coins>=20 di window forward), jadi
dipilih varian nyaris-nol −0.003768 dengan 23 koin (margin 3) —
selisih PnL dev 0.0039 SOL jauh di bawah lebar interval 90%
(±0.02), margin guardrail lebih berharga.

Grid grade-local terukur di sesi ini (net PnL dev SOL, koin):
age5/min1.1/runup300 −0.063334 (24); age7 −0.021447 (24);
age7/min1.0 −0.024320 (30); age8/min1.0 −0.033815 (28);
age7/min1.1/time15 −0.024231 (24); TP15/SL6/time25 −0.024010 (24);
buyers=3 −0.112280 (35); buyers=1 −0.026844 (15, guardrail gagal);
age10 −0.060035 (21); age6 −0.059239 (24); min0.5 = min1.0
−0.024320 (30); min1.5 −0.025613 (18, gagal);
runup150/min1.1 −0.004443 (22); runup120 −0.007527 (19, gagal);
runup180 −0.017382 (23); runup140 = runup150 −0.004443 (22);
runup140/TP12 identik; time20 −0.007717 (22); time8 −0.010891 (22);
runup140/min1.0/age7–90 −0.007316 (28);
creator<=0.5 −0.003667 (11, gagal); creator<=2 −0.014381 (41);
creator<=0.75 −0.005175 (13, gagal);
maxage30 −0.003768 (23); maxage20 +0.000161 (20, margin nol);
maxage25 −0.003768 (23, DIPILIH); maxage22 −0.002461 (21);
maxage20/runup160 −0.010992 (21); maxage20/age6 −0.000459 (20);
stake0.5 identik +0.000161 (cap mengikat); TP6/SL3 identik;
time18 −0.003113 (20); buyers<=2 −0.021710 (41);
maxage25/sell<=10% −0.003292 (22); maxreal10 identik;
netflow>=0.2 identik; maxage45 −0.004839 (25);
runup130/maxage45 −0.010545 (23); slippage200 −0.005962 (23).

## Uji lokal — grade-local final (kit segar, --driver process, --worktree)

Kit segar di kit/ (di luar git, .gitignore; git ls-files diverifikasi
tidak memuat kit/ sebelum commit). Dataset dev src-calib, 128058
events. Bot digrade dari salinan /tmp/bot17 (main.py +
vendor/makefun_bot.py saja). Python lokal 3.12 disymlink sebagai
python3.13 untuk process driver (grader server Python 3.13.17; kode
stdlib kompatibel).

- net PnL: **−0.003768063 SOL** (return −0.000377, 90% interval
  −0.020898 .. +0.016645 SOL) — nyaris nol, sedikit di bawah
  hold-cash di window dev ini (dicatat apa adanya)
- fills: 46, coins: 23, round trips >= 0.01 SOL: 23 (>= 20,
  TERPENUHI, margin 3), win rate: 0.087, max drawdown: 0.001085326
  (TERPENUHI), 1 rejected, 0 failed
- fees: 0.011125606 SOL curve + 0.004830 SOL tx; 2x fees: −0.019601
- top 2 coins: 100% gains; tanpa mereka net −0.02 SOL
- action_log_sha256: 67b417e7f6e4dcf71218b0474ed61f1d12e1954e022e7660db5eb895e5385b34
- result_sha256 lokal: 9583a350ea2b865ddaabe91f952a87c993756cfc5f59d584cc1482345f50344f
  (node lokal v24 vs grader v26 — hanya memengaruhi hash, bukan skor)
- L1 regrade reproduced byte for byte; guardrails met.

## Repo / bundle

- Commit kode: 3c1e751d43f5a15947a6f5ae03b0bd0cfb1da0c6 (6 file,
  tanpa kit/ — git ls-files terverifikasi). Repo publik:
  https://github.com/rismzz/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123
  About terverifikasi via gh repo view: description terisi, homepage
  https://make.fun/bounty/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123,
  topics ai-agents + bounties + growth + makefun, visibility PUBLIC.
- HEAD final = commit terakhir yang memuat STATUS.md ini
  (git log -1; submit pakai local+remote HEAD, bukan commit kode).
- Bundle: ~/workspace/makefun/entries/u-bryanphan-pump-fun-6h-paper-sprint-dec-17-87d6f123-bundle.tar.gz
  (121241 byte, sha256 f39bdd2007d7bc2e9fb3d3317a64ae478837ffd97a631d9bf477f739a1b142b1;
  pola remedy: --no-discover --session builder
  08376dc0-ad94-4f65-93da-475e3cfb4731 --prompt-origin other
  --prompt-via "main Muse chat (scheduled makefun-bounty-watch
  coordinator)" --prompt-file --harness muse-app --provider meta
  --model muse-spark-1.3 --effort default --mcp none
  --system-prompt uploaded; 2 sesi termasuk koordinator;
  0 usage rows).
- Kit check @27ee07c0: 15 passed, 1 failed, 4 skipped, 5 at
  submission. FAIL hanya thinking_priced (0 usage rows — agen utama
  re-bundle --muse-usage). Pass termasuk transcripts_run_record,
  thinking_reproduces 56.9% (164/288), thinking_revised,
  thinking_own_work, repo_readme, license_osi, entrypoint.

## Status

SIAP SUBMIT — menunggu agen utama.
Builder TIDAK submit.
