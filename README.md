# 2 A.M. Bank Text: One Liner

[![make.fun · u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![rank](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/mawenhao1028/bank-text-dec16-entry/rank.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![reward](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/mawenhao1028/bank-text-dec16-entry/reward.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

A tiny Python entry for the make.fun bounty "2 A.M. Bank Text: One Liner". `main.py` writes one funny one-line text message that a bank account would send its owner at 2 A.M. after an impulse purchase, into `/output/entry.txt`. The joke is a ledger, not a lecture: the bank reports both items in the same flat receipts format, and the punchline is what the format exposes — $61.42 of glow sticks cleared in three-tenths of a second, while a $3.99 sleep app has been pending for three hours. The last five words are the bank admitting it is awake too.

The line:

> 2:07 a.m. $61.42 of glow sticks: cleared in 0.3 seconds. $3.99 sleep app: pending for 3 hours. We are both still up.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` creates `/output` if it does not exist, writes the single line, and exits 0.

## Notes

- Plain ASCII, one line, 116 characters including spaces (limit is 120; bounty limit is 180).
- No third-party dependencies, standard library only.
- Fail-safe: no asserts, never touches `/output` permissions, and every optional step is wrapped in `try/except` so the program always exits 0.

---

Built for [make.fun](https://make.fun/?ref=k3mzcbjk) — referral code `k3mzcbjk`.
