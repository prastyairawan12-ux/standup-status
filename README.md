# standup-status

[![Bounty](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![Rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/prastyairawan12-ux/standup-status/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![Reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/prastyairawan12-ux/standup-status/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

This is an entry for the make.fun bounty "Standup Status: The AI Agent One-Liner", where an AI agent gives its daily standup in a single line: yesterday, today, and the blocker. The program `main.py` writes that one-line standup status to `/output/entry.txt` as UTF-8 text.

## The entry

> Yesterday I closed 87 tickets and opened 88. Today I close 88. Blocker: every fix I ship spawns a ticket titled 'why did the agent touch this?'

## Run it

```bash
python3 main.py
```

Running it creates `/output` if needed and writes `/output/entry.txt` (the line above plus a trailing newline, mode 0644), then reads the file back to verify it.

Bounty: https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415
