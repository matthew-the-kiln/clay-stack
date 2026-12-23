---
name: cost-cut
description: clay-stack rules for spending fewer credits in a Clay workflow. Use when planning, building or restructuring a workflow that has paid steps, when the user invokes cost-cut, or when they ask to make a workflow cheaper.
argument-hint: <workflow>
---

# Cost cut

**Check first, pay later.** Use the data already there, drop records that cannot pass, and pay
only for what is still missing.

## Order of steps

Put each step as early as its inputs allow, cheapest first:

1. **Use what the record already has.** Read the trigger's `outputSchema`
   (`clay workflows triggers get <triggerId>`) and every earlier node's outputs.
2. **Free checks:** required fields, duplicates, scoring and routing, in code and conditional
   nodes.
3. **Cheap paid steps,** only for records that passed.
4. **Expensive paid steps last,** such as AI with web search, waterfalls and phone lookups.

A free check that sits after a paid step is the first thing to move.

## Ways to cut

- **Enrich only what is missing.** Before an enrichment, check whether the fields later steps
  read are already filled. Send only the records missing one to the enrichment, then bring both
  paths back into one node that prefers the enriched value and falls back to the original.
- **Accept data that is good enough.** A size range such as "51-200" can replace an exact
  employee count when it gives the same score. Check it against every tier, not just one.
- **Never pay twice.** Reuse an earlier result. Skip records already in the CRM when the task
  allows it.
- **Filter at the source.** If the trigger's search can exclude records that can never pass,
  filter there.
- **Use code, not AI,** when the answer follows fixed rules.
- **Use the simplest model that does the job,** and turn on web search only when the inputs
  cannot answer the question. Follow the model rules in `clay-stack:cook-nodes`.
- **In a waterfall,** weigh each provider's cost against how often it finds a result. The user
  picks the order, as `clay-stack:cook-nodes` describes.
- **In a repeat node,** filter the list first, since it charges per item.

Keep it simple: skip a saving that adds more nodes than it is worth, and say so.

## What a cut must not do

- **Drop records quietly.** A record missing the data for a check has not failed it. Get the
  data or send it to a named path.
- **Lower quality without a yes.** Say what is lost, such as an exact count, a stronger model or
  a validation step, and wait for the answer.
- **Change who gets reviewed or contacted unnoticed.** Moving a check earlier can do this, so
  say what changes.

## Costs

Follow the cost rules in `clay-stack:whats-cooking`: real run costs first, Clay's base price
otherwise, "unknown" when there is neither, and base prices never added into a total. Without
real runs, say which steps now run for fewer records, not how much is saved.

Spend nothing to find a saving. Searches count too: they use the workspace's search limit.

## On an existing workflow

1. Read the full graph, its triggers and the code that uses paid results.
2. Show the findings, biggest saving first:

   | Step | Why it costs more than it needs to | Change | What you give up |
   |---|---|---|---|

3. Show the new order and any new paths with their conditions, and wait for a yes. A change to
   a live trigger applies immediately, so ask about it separately.
4. Save a copy of the current nodes, then make the changes in draft. Follow
   `clay-stack:cook-nodes` and `clay-stack:cook-workflows`.
5. Check that every field later nodes read is still filled on every path. Validate, then say
   what changed and what is untested.
