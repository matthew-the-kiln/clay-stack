---
name: serve-it
description: clay-stack results report for a Clay workflow, published as an artifact with a summary, total cost and counts. Use when the user invokes serve-it, or asks for a report or export of a workflow's run results.
argument-hint: <workflow> [time period or style]
---

# Serve it

Turn a workflow's run results into an artifact. Reading only: change, run and rerun nothing in
Clay.

## 1. Scope

Know which workflow and which runs. If not said, ask for the period (such as the last run, the
last 7 days or all time) and say whether older versions are included.

## 2. Gather

Read `run-analysis.md` in `clay:workflows`.

- Totals and credits: `clay workflows analysis aggregate`, grouped by status, then by node.
- Paths taken: `clay workflows analysis traffic`.
- Values to count, such as a status or a tier: each run's outputs. Follow pagination to the end.
- If analysis is unavailable, use `runs list` and `runs get`.

Note that analysis defaults to the latest version that has run. Set the version scope to match
the period.

## 3. Report

Save the figures to a file and compute every number from it with a script, not by hand.

- **Summary:** what ran, over which period, and what came out of it, in a few plain lines.
- **Total cost:** credits used, cost per record and by step.
- **Counts:** records in, completed, failed, per path and per value of each important output,
  and how many records have each field filled.
- **Failures:** grouped by cause.

A figure you cannot get is "unknown", never zero. If only part of the runs were read, say how
many.

## 4. Publish

Pick the style in this order:

1. The one the user named now.
2. `report_style` in `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/clay-stack/settings.json`, unless it
   is `default`.
3. The user's own default style, if they have one, such as a default artifact style skill or a
   standing preference.
4. Otherwise [the fallback style](style.md).

Report totals and counts only. Ask before including names, emails or other record details.
Publish as a private artifact and give the link. Do not share it.
