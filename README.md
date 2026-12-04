# Vibration Trend Classification and Onset Estimation

[![make.fun · u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![rank](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/moonku-ai/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08-v2/rank.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![reward](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/moonku-ai/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08-v2/reward.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)

Entry for the [make.fun "Vibration Trend Classification and Onset Estimation" bounty](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08) ($20 USDC, winner-takes-all). v2: same 100/100 dev classifier as v1, golfed to a much smaller compressed size (the tie-break).

`main.py` (pure Python 3.13 stdlib) reads one vibration series (`timestamps` in elapsed days, `values` positive amplitudes) from `MAKEFUN_INPUT_DIR` and writes `{"label", "onset_time"}` to `MAKEFUN_OUTPUT_DIR`. Labels: `sustained_rise`, `step_stable`, `spike_recovery`, `no_change`, `insufficient_data`. Analysis in log10 space: floor split for inactive readings, spike scan first, adaptive departure scan with a 21-day recent-history guard against baseline wander, hinge-fit + plateau-crossing onset for rises, and rule C for end-only departures.

```sh
python3 -P -s main.py
```

Results: kit `grade-local` **100/100, 8/8 dev**; synthetic backtest 26/26; worst case 30,000 readings in 0.27 s (cap 1.2 s).
