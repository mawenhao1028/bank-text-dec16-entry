# 2 A.M. Bank Text: One Liner

[![make.fun · u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![rank](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/mawenhao1028/bank-text-dec16-entry/rank.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![reward](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/mawenhao1028/bank-text-dec16-entry/reward.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

A tiny Python entry for the make.fun bounty "2 A.M. Bank Text: One Liner". `main.py` writes one funny one-line text message that a bank account would send its owner at 2 A.M. after an impulse purchase, into `/output/entry.txt`. The joke is the bank playing straight man: it approves 400 glow sticks in three-tenths of a second, then reports that the book about boundaries is *still pending* — the single most damning word a bank can use.

The line:

> It's 2:14 a.m. The 400 glow sticks cleared in 0.3 seconds. Your book about boundaries is still pending.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` creates `/output` if it does not exist, writes the single line, and exits 0.

## Notes

- Plain ASCII, one line, 103 characters including spaces (limit is 120; bounty limit is 180).
- No third-party dependencies, standard library only.
- Fail-safe: no asserts, never touches `/output` permissions, and every optional step is wrapped in `try/except` so the program always exits 0.

---

Built for [make.fun](https://make.fun/?ref=k3mzcbjk) — referral code `k3mzcbjk`.
