---
name: whats-cooking
description: clay-stack explainer for an existing Clay workflow, function or group, with its credit cost. Use when the user invokes whats-cooking, or asks what a Clay workflow, function or group does or costs.
argument-hint: <workflow, function or group>
---

# What's cooking?

Explain what something does and what it costs. Read only: change, run and test nothing.

## Read it

Read `clay:workflows` first. If it is not clear which one the user means, ask.

- Workflow: `clay workflows graph get <workflowId> --mode full` and its triggers.
- Group: the same graph, limited to the nodes in that group.
- Function: `clay functions get <functionId>`. If its steps cannot be read, say so.

## Say what it is

In plain, short lines: what it is for, what starts it, what comes in, the main steps in order,
and what gets written or sent. For a workflow, say whether you read the draft or what is live.

## Give the cost

Use only figures Clay provides. Never estimate a price yourself.

| Step | Credits | Where the figure comes from |
|---|---|---|

- **Steps:** use real credits from past runs (`clay workflows analysis aggregate`, grouped by
  node) where available. Otherwise use Clay's catalog base price (`creditCost` in
  `clay workflows actions list`), labelled "Clay base price". Say which one each figure is.
- **Total per run:** take it from real completed runs (`dataCreditsUsed` and
  `actionCreditsUsed` in `clay workflows runs get <runId>`). Keep the two kinds of credits
  separate, say how many runs you looked at, and give the usual and the highest.
- **No runs yet:** show the base price of each step and say there is no reliable total yet.
  Do not add base prices up: branches, waterfalls and repeats change what a run really costs.
- A cost you cannot find is "unknown", never zero.
- A repeat node charges per item. Say so.
- If the user gives a number of records, multiply the usual total from real runs and call it an
  estimate. Without real runs, say it cannot be estimated yet. Do not ask for a number.
