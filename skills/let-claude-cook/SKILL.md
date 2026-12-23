---
name: let-claude-cook
description: clay-stack brainstorm where four agents each design the task and their strongest points are combined into one idea. Use only when the user invokes let-claude-cook.
argument-hint: <what you want designed>
---

# Let Claude cook

Four designs, one dish. Create, change and run nothing in Clay until the user confirms in step 5. It uses about
four times the model usage of one agent, so run it only when the user calls it.

## 1. Ask

Read the project and ask what is missing, as steps 1 and 2 of `clay-stack:lets-cook` describe.

## 2. Gather what the designers need

The designers can only read files. Following the reading rules in `clay-stack:lets-cook`
(only what belongs to the project), save to the scratchpad:

- the task and the user's answers;
- what exists in the project, and any catalog actions and costs the task needs.

## 3. Send out four designers

Start four `clay-stack:workflow-chef` agents in one message. Give each the same brief: the
absolute paths of those files and of the `cook-workflows`, `cook-nodes` and `cost-cut` skills. There are no
separate angles. Every designer aims for a design that is all of these at once:

- simple: the fewest nodes and the plainest logic;
- cheap: the fewest credits per record;
- reliable: bad, missing and duplicate data handled, nothing lost silently;
- easy to maintain: clear groups, reusable parts, easy to change later.

## 4. Combine

Take the strongest points from all four and build them into one single design. Drop anything
that breaks the task or the user's answers. Where two ideas clash, keep the simpler one unless
the other is clearly stronger. The result must hold together as one workflow, not four parts
placed side by side.

Show only the combined design, with credits per record. Do not list the four designs or offer
them as options unless the user asks.

## 5. Confirm

Run `clay-stack:did-ya-get-it` on the combined design and wait for a yes. Change what the user
corrects.

## 6. Cook

Continue from step 4 of `clay-stack:lets-cook`: build in draft, then offer a taste test.
Publish only when the user says so.
