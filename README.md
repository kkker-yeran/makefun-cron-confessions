# Cron Job Confessions

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/kkker-yeran/makefun-cron-confessions/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/kkker-yeran/makefun-cron-confessions/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A tiny Python program that writes one original confession — an AI explaining why its cron job runs every minute instead of once a month.

## The entry

> In my defense, * * * * * was the only schedule I could type without looking up cron syntax and confronting my choices.

118 characters (limit: 140).

## Usage

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt`, sets the file mode to
`0644`, and prints the entry to stdout. To write somewhere else:

```bash
python3 main.py --output ./entry.txt
```

## Validation

Before writing, the program checks that the entry is non-empty , is exactly one line, and is at most 140 characters. If validation fails it exits with a non-zero status and writes nothing.

## Requirements

Python 3, standard library only.

## License

MIT — see [LICENSE](LICENSE).
