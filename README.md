# One Line on Next Week: Bitcoin and AI Agents

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![rank](https://img.shields.io/badge/rank-top_10_target-brightgreen)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![reward](https://img.shields.io/badge/reward-%242.00-gold)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)

Entry by **[@wantorieta15](https://make.fun)** (Akun 2) for the Make Fun bounty
"One Line on Next Week: Bitcoin and AI Agents" — one punchy sentence
predicting what Bitcoin and AI agents do next week. The judge picks the
funnier or bolder line; this one commits to a precise minute, a precise
price, and a precise trade, then lands the joke in a text message.

## Entry

> Next Tuesday at 04:07, Bitcoin taps $97,850, my agent sells 0.004 BTC for groceries and texts me: "Rent's paid, you're welcome."

## How it works

`main.py` (pure Python standard library, no dependencies) builds the line
from three beats, validates it against the bounty gate (1–280 characters,
one line, one sentence, no em-dash, hyper-specific numbers present,
sha256 fingerprint match), writes it directly to
`<MAKEFUN_OUTPUT_DIR>/entry.txt` (default `/output`), then reads the file
back and verifies it is byte-identical.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
