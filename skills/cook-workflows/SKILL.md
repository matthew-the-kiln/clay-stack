---
name: cook-workflows
description: clay-stack standards for whole Clay workflows. Use before building or restructuring a Clay workflow, naming it or its functions, tidying its layout, choosing its trigger, grouping its nodes, publishing it or recovering its failed runs.
---

# Cook workflows

## Workflow and function names

Use Title Case. Functions start with `FN-`, so they stand out from workflows:

| Type | Format | Example |
|---|---|---|
| Workflow | `[Project] What It Does` | [Acme] Registrant Intake |
| Function | `[FN-Project] What It Does` | [FN-Acme] Find Work Email |

Ask for the project name if the user has not given it, then suggest the rest and wait for
confirmation. Do not rename an existing workflow or function unless asked.

## Triggers

Ask what starts the workflow, unless the plan says.

## Structure

Follow `clay-stack:cook-nodes` for every node.

**Keep it simple.** Use the fewest nodes and the plainest design that does the job. Complexity
is fine when the task needs it; say why.

**Check first, pay later.** Follow `clay-stack:cost-cut` whenever the workflow has paid steps:
use the data the trigger already gives, run free checks before paid steps, and enrich only what
is missing.

**Build in modules.** Build one group at a time. Do not test between groups: `clay-stack:taste-test`
comes last, and only if the user says yes.

**Functions.** Suggest one whenever steps could be a function, such as steps that repeat or
would be useful to other workflows. Use or make one only when the user agrees or the plan
indicates it. Look for an existing one first (`clay functions list`). The CLI cannot create
one, so the user may need to make it in the Clay app.

**One job per group.** If a group's name needs "and", split it.

**Group related nodes from the start,** whatever the size of the workflow. This replaces the
8 to 10 node threshold in `clay:workflows`. Related means the same job, even across node
types. Group as you build. A lone node stays ungrouped until a related one joins it, since a
group needs at least two nodes and cannot include the trigger. In an existing workflow,
propose the groups and wait for approval before changing them.

**Group names** start with a verb, plus what it acts on if needed, such as "Enrich Company".
These are examples, not a fixed list:

| Name | The group |
|---|---|
| Enrich | adds data to the record |
| Dedupe | finds existing or duplicate records |
| Route | decides where the record goes |
| Validate | checks the data is usable |
| Score | rates fit or priority |
| Write | saves to the CRM or elsewhere |
| Notify | tells a person, such as by Slack or email |

## Tidy up after every change

After changing nodes, edges or groups, arrange the workflow before reporting the change as
done. Once at the end of a set of edits is enough.

Run `clay workflows graph format <workflowId>`. It exits 0 even when something fails, so read
the output: the layout worked only if `suggestions` says the workflow was re-laid out. Report a
`prettier_layout_failed` warning, and any errors it returns, and fix nothing without asking.

After your own changes, do this without asking. If the user only asked to tidy a workflow you
have not changed, say first that it replaces any manual arrangement.

## Going live

**Validate before offering to publish.** Run `clay workflows graph validate <workflowId>`, fix
what it reports and tell the user the result. It passes only when `valid` is true. Do not go by
the exit code, which is 0 even when it finds errors. It is a read-only check of the structure,
not a test run, so passing does not prove the workflow works. If the taste test was skipped,
say so plainly when you ask about publishing.

**Publish only when the user says so.**

Never publish while a node is flagged `<NC>`. A hook blocks it.

For anything about the workflow the user cannot answer yet, load `clay-stack:back-burner` and
flag it as it describes.

**Some changes skip the draft.** They take effect without publishing. Say what will happen and
get explicit approval before each one:

- **Changing a live trigger's `dataSource`** applies immediately. Its next run uses the new
  source.
- **Pausing or resuming a trigger** applies immediately.
- **Running a CSV** runs the current draft, unpublished edits included, on real rows. A CSV
  trigger is live from creation, but creating it runs nothing.
- **Changing a shared Claygent** affects everywhere it runs. See `clay-stack:cook-nodes`.

Suggest a workflow alert (`clay:workflows-alerts`) so failed runs are seen. Create it only if
the user agrees.

## Recovering failed runs

1. Fix the cause and publish. Re-runs use the published version.
2. Run `runs rerun --dry-run`. Report the run count and estimated credits, then wait for the
   user's approval.
3. Re-run from the failed step, the default.
4. Use `--from node` only when the fix is in an earlier node, and say which steps will repeat,
   including emails, CRM writes and paid lookups.

Never use `nodes test` to recover a run. It runs one node, skips the rest and still reports
the run as completed.

## Gates and run conditions (WIP)

Not decided yet. Do not apply rules of our own here: ask the user how a gate or run
condition should behave.
