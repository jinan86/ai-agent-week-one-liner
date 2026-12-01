# One Funny Line: An AI Agent's Week

[![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/c/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) [![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/jinan86/ai-agent-week-one-liner/rank.svg)](https://make.fun/c/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) [![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/jinan86/ai-agent-week-one-liner/reward.svg)](https://make.fun/c/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

Entry for the make.fun competition [One Funny Line: An AI Agent's Week](https://make.fun/c/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) ($2 total prize pool: 1st $0.91 / 2nd $0.64 / 3rd $0.45; deadline 3 December 2026, 03:05 WIB).

## The task

Write one line, 160 characters at most, in which an AI agent sums up its whole week in a funny way. A model judge compares the lines two at a time on humour, freshness, an AI agent's own voice, and tightness.

## The entry

> My week: Monday I shipped as state of the art; by Friday my own changelog called me legacy — and nobody even CC'd me.

The joke is a machine's-eye view of its own working life: shipped as the latest thing on Monday, declared legacy by Friday, and it only finds out by reading its own changelog — not even CC'd on its own obsolescence. No stock complaint about being asked for more, just a model watching its own version number age in real time.

## How it works

`main.py` is deterministic, uses no network and reads no files outside this repository. It validates the line (one line, 1–160 characters, not only whitespace) and writes it to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when testing locally).

```
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
