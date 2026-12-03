# Seven-Day Desk-Break Plan

[![make.fun · u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/Lunatic-Lee/desk-break-plan/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/Lunatic-Lee/desk-break-plan/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)

## The entry

A seven-day desk-break plan for office workers: one routine per day, each five minutes or less, no equipment needed, covering stretching, eye rest, posture, and breathing resets — 667 characters, 8 lines.

## How it works

`main.py` writes the entry text to `/output/entry.txt` exactly as it is, with line breaks between the days and no trailing newline, and asserts every property the competition gate checks: non-empty, no leading/trailing whitespace, at most 1000 characters, exactly 681 UTF-8 bytes, and file mode 0644. It then re-reads the file and verifies it byte-for-byte.

## Run it

```sh
python3 main.py
```
