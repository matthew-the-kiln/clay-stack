# clay-stack

## The problem

These problems are common in software engineering too:

1. How can I trust what the AI generated?
2. How can I reduce what I have to review?
3. How can I get as much information as possible from what the AI built?
4. Will the AI be able to generate exactly what I want?

For this kind of task, the question is no longer whether the AI can take in that much
information, but whether it really got my intention. Newer models can take in as much context
as we give them to produce what we specify.

## What it is

A set of skills that keeps you in control of how a Clay Workflow gets built.

Inspired by [pstack](https://github.com/cursor/plugins/tree/main/pstack) and
[superpowers](https://github.com/obra/superpowers).

## The idea

You decide, then the AI builds.

Keep it simple: the plainest workflow that does the job, with complexity only where it is
needed.

`/lets-cook` asks you about everything the current task needs before anything is built. The
questions might feel like a lot, but they make sure the build is on the right track. Once the
plan is settled, the AI builds it.

If you would rather the AI make a choice itself, say so explicitly, such as "your call on the
model". Without that, it asks.

Publishing and test runs still need your go-ahead.

> `taste-test` is still a work in progress.

## The flow

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/flow-dark.svg">
  <img src="docs/flow.svg" alt="The clay-stack flow: ask, confirm, build, QA, ship">
</picture>

Start with `/clay-stack:lets-cook` and say what you want:

    /clay-stack:lets-cook when someone registers on the Acme signup form, enrich them and add them to our CRM

| Step | What happens | You | Skill |
|---|---|---|---|
| 1. Ask | The AI asks about everything the task needs | Answer, or delegate with "your call" | `lets-cook` |
| 2. Confirm | The AI plays the plan back | Approve or correct it | `did-ya-get-it` |
| 3. Build | The AI builds it in draft, one group at a time | Answer anything new that comes up | `cook-workflows`, `cook-nodes`, `cost-cut` |
| 4. QA | If you want it, each group is tested | Say yes, then approve each test run | `taste-test` (WIP) |
| 5. Ship | The workflow is published and an alert is suggested | Say when to publish | `cook-workflows` |

Nothing is built before step 2 is approved, and nothing goes live without your word.

## Let Claude cook

For a task worth more than one idea. It asks first, four agents each design it, and their strongest
points are combined into one idea for you to approve before anything is built.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/flow-cook-dark.svg">
  <img src="docs/flow-cook.svg" alt="The let-claude-cook flow: ask, four ideas, confirm, build, QA, ship">
</picture>

## Skills

| Skill | What it does |
|---|---|
| `setup` | Checks requirements and saves where questions go and your report style |
| `lets-cook` | Reads the project, asks what is missing, confirms, builds, offers a taste test |
| `did-ya-get-it` | Plays your task back point by point, so you can fix anything that is off |
| `let-claude-cook` | Four agents each design the task, then their strengths are combined into one idea. Runs only when you call it |
| `back-burner` | Flags what you cannot answer yet as `<NC>`, and finishes it once you answer |
| `serve-it` | Publishes a run results report: summary, total cost and counts |
| `whats-cooking` | Explains a workflow, function or group and its credit cost |
| `cook-workflows` | Names, triggers, grouping, tidying, publishing and failed-run recovery |
| `cook-nodes` | Code, conditional, AI agent, waterfall, delay, CRM and HTTP nodes |
| `cost-cut` | Spends fewer credits: free checks first, and paid steps only for what is missing |
| `taste-test` (WIP) | Testing workflows and nodes |

Why there is no otherwise/else path: [conditional nodes](docs/conditional-nodes.md).

## Code check

A hook checks code before Claude saves it to a node, and blocks the save if it breaks a rule it
can check. It covers `clay` commands only, not edits made in the Clay app.

While building, Claude also runs new code on sample inputs in Clay's code sandbox. This runs
only the code, not the workflow, and does not wait for your go-ahead.

## Needs clarification

What you cannot answer yet is flagged `<NC>` on the node. The question is added to the
project's list, `clay-stack/<Project>/questions.md` in your Claude settings folder, and to the
workflow's description. A hook blocks Claude from publishing while any node is flagged.

## Requirements

| Need | For | Required |
|---|---|---|
| Claude Code with plugin support (tested on 2.1.356) | running the skills | Yes |
| Clay's official `clay` plugin | how to operate Clay | Yes |
| `clay` CLI 1.14.0 or later, signed in | reading and building workflows | Yes |
| A Clay workspace with Workflows | everything | Yes |
| `python3` on your PATH (tested on 3.9) | the code check and its hook | Yes |
| Clay run analysis enabled | costs and counts from past runs | Recommended |
| Artifacts in Claude | the `serve-it` report | For `serve-it` |

## Using it

Install it from its repository:

    claude plugin marketplace add matthew-the-kiln/clay-stack
    claude plugin install clay-stack@clay-stack

A private repository needs git access to it on your machine.

To get the latest version:

    claude plugin marketplace update clay-stack
    claude plugin update clay-stack@clay-stack

Then, in Claude Code, load it and run setup once:

    /reload-plugins
    /clay-stack:setup

Setup is optional: without it, questions go to the chat and
reports use your default style, or a clay.com-inspired one.

Commands are prefixed with the plugin name, such as `/clay-stack:lets-cook`.
