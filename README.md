# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/AdityaVhrz12/one-sentence-that-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/AdityaVhrz12/one-sentence-that-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

A minimal Python program that writes a single, paste-ready system prompt instruction for AI coding agents to `/output/entry.txt`.

## Prompt Line

> Never declare a code change done until you execute the changed path after your final edit; report the exact command, exit code, observed output, and anything unverified.

This 169-character instruction targets stale and incomplete verification in production coding workflows: claiming a change works after an unverified final edit, running checks that never execute the modified code path, omitting exit status or observed output, or hiding what could not be verified.

## Requirements

- Python 3.12+ (uses only the Python standard library; tested for the `python3.13` competition runtime)

## How to Run

Write to the default competition output path (`/output/entry.txt`):

```bash
python3 main.py
```

Write to a custom path for local testing:

```bash
python3 main.py /tmp/entry.txt
```

## Validation

The program validates before writing that the output is single-line, non-empty UTF-8 text within the 200-character cap, and writes `/output/entry.txt` with mode `0644` so the grader can read it.
