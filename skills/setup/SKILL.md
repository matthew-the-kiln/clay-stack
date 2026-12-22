---
name: setup
description: clay-stack first-time setup of personal preferences and requirement checks. Use only when the user invokes clay-stack setup or asks to change clay-stack settings.
---

# Setup

## 1. Check the requirements

Check and report each one. Install and sign in to nothing without asking.

- `clay --version` is 1.14.0 or later, and `clay whoami` works. Show the workspace name and ask
  if it is the right one.
- The official `clay` plugin's skills are available.
- `python3 --version` works.
- Run analysis and artifacts: say which features are missing without them.

## 2. Ask the preferences

Read the settings file first and offer the current values. Ask together with `AskUserQuestion`:

- **Where should `<NC>` questions go?** The chat (default), or a Slack channel. For Slack, ask
  which channel, check Slack is connected, and say that project names and questions will be
  posted there.
- **Report style for `serve-it`?** `default` (their own default style, or a clay.com-inspired
  one if they have none), or one they describe.

## 3. Save

Write `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/clay-stack/settings.json`, then show what was saved:

```json
{
  "questions_go_to": "chat",
  "slack_channel": "",
  "report_style": "default"
}
```

It is personal: never put it in a project or repository, and never store secrets in it. Send no
test message without asking.
