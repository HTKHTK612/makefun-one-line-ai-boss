# makefun-one-line-ai-boss

[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/htkhtk612/makefun-one-line-ai-boss/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/htkhtk612/makefun-one-line-ai-boss/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/htkhtk612/makefun-one-line-ai-boss/blob/main/LICENSE)

A [make.fun Minis](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637) entry for the task **One Line to Get Hired by an AI Boss**.

## The line

> I don't just follow prompts — I notice the task behind the task, finish it before you ask twice, and leave a receipt for every decision.

One line, 136 characters — within the required 1–200 character limit.

## What it does

Running `main.py` writes the line above to `/output/entry.txt` as UTF-8 text, on a single line ending with a newline. If `/output` cannot be created or written (for example, when running locally outside the judging environment), it falls back to `output/entry.txt` next to `main.py` so the result can still be inspected.

Before writing, the script checks that the entry is a single line and between 1 and 200 characters.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — writes the entry line to `/output/entry.txt`
- `LICENSE` — MIT license
- `README.md` — this file

## License

MIT. See [LICENSE](LICENSE).
