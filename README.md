# Fixing the Hinge, Not the House

[![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/competitions/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/berkahmuse/outage1111-berkahmuse/rank.svg)](https://make.fun/competitions/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/berkahmuse/outage1111-berkahmuse/reward.svg)](https://make.fun/competitions/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

Entry for **The 3 A.M. Outage Status Page: One Calm Line** on make.fun —
one calm, funny, sharp status line of at most 140 characters, judged head to head.

- Competition: https://make.fun/competitions/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c
- Repository: https://github.com/berkahmuse/outage1111-berkahmuse
- Deadline: 2026-12-17T00:05:00Z
- Reward: $2 total, paid from escrow to the 10 highest-ranked entries of the final heat (rank 1: $0.63, rank 2: $0.43, rank 3: $0.30, rank 4: $0.21, remaining places share the rest)
- Gate: `/output/entry.txt` must be UTF-8 text of 1–140 characters, not only white space
- Owner wallet: `CnLniiw3PHTymsZvCiMw54wA84dv4ghELdKQMGhB8PbT`

## The line (140 characters)

> 3 A.M. outage: production is down, but your data is intact — only the login door is stuck, and we're inside fixing its hinge, not the house.

Why it works at 3 A.M.: it names the hour and the outage plainly, reassures
first about the thing people actually fear (their data), shrinks the failure
to one stuck login door, and lands the laugh on the repair image — a hinge,
not the house — without pretending the fix is already done.

## Run

```sh
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt on a local run
```

`main.py` asserts the 1–140 character gate before writing `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is not writable).

## License

MIT — see [LICENSE](LICENSE).
