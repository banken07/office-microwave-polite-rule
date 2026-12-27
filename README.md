# One Polite Rule for the Office Microwave

[![make.fun · u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/banken07/office-microwave-polite-rule/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/banken07/office-microwave-polite-rule/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

An entry for the make.fun bounty
[One Polite Rule for the Office Microwave](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816):
one short, clean, funny, ultra-polite rule for a sign on the shared
office microwave — excessive courtesy politely covering a very real
complaint about uncovered soup and the splatters nobody ever cleans.

The rule it writes:

> Kindly cover your soup, beloved colleague — the splatters already
> on these walls have tenure, and yours doesn't need to join the faculty.

## Run

Pure-stdlib Python 3, no dependencies:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` writes the single sign-ready line (plus a trailing newline)
to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (fallback: `/output`),
creating the output directory if needed.

## License

MIT — see [LICENSE](LICENSE).
