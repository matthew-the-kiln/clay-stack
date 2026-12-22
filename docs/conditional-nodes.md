# Conditional nodes: how we build them

## The rules

1. Every path name says what lands there.
2. No otherwise/else path unless someone explicitly asks for one.
3. Paths and conditions are agreed before they are built.
4. A record that matches no path fails the run, unless the outcomes are clearly fixed.
5. A workflow that goes live should have an alert for failed runs.

## Why there is no otherwise

An else path takes everything the other conditions missed, including records nobody thought
about: an empty field, a number stored as text, a new value from the CRM. The run finishes,
looks successful and has done the wrong thing.

Without it, that record stops the run. A failure can be seen, fixed and re-run. A record on
the wrong path may never be noticed.

## When we do end the run quietly

If a value can only be one of a known set, such as yes/no, we tick **End run when no rule
matches**. Only the paths that do something are built, so the workflow stays small. The trade-off:
if an unexpected value does arrive, the run ends without an error. So this is not for free text
or raw CRM data.

## Example

| Path name | Condition |
|---|---|
| Employee count missing | `employee_count` is empty |
| More than 200 employees | `employee_count > 200` |
| 200 employees or fewer | `employee_count <= 200` |

Order matters. Rules run top to bottom and the first match wins. Clay turns text into a number
to compare it, so a blank may count as 0 and land in "200 employees or fewer". Checking for
empty first avoids that.

A record that fits none of these fails the run, and that is intended.

## This differs from Clay's advice

Clay's own workflow guidance says to always give a conditional a fallback. We choose not to.
Expect a run with an unmatched record to fail with "no default route connected". That message
means a case is missing from the paths. Do not silence it by adding an else.

## Fixing a failed run

1. Add the missing path or correct the condition.
2. Publish. Re-runs use the published version.
3. Preview: `clay workflows runs rerun <workflowId> <runIds> --dry-run`
4. Re-run the same command without `--dry-run`. It starts at the failed step, so earlier
   steps do not repeat.

If the mistake is in an earlier node, add `--from node --node <nodeId>`. Everything from that
node runs again, including steps that succeeded, so emails, CRM writes and paid lookups after
it repeat.

Do not use `nodes test` to recover a run. It runs one node, skips the rest and still reports
the run as completed.

These steps and the alert apply to every workflow, not only conditional nodes. Claude follows
them from [cook-workflows](../skills/cook-workflows/SKILL.md).

## Alerts

Nobody can fix a failure they do not see. When the workflow goes live, set up a workflow alert.
