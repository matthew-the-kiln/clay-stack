---
name: lets-cook
description: clay-stack front door for building a Clay workflow. Use when the user invokes lets-cook. It asks what is missing, confirms, builds, then offers a taste test.
argument-hint: <what you want built>
---

# Let's cook

The user keeps control: ask, confirm, then build. Change nothing before the user confirms.

**Keep it simple.** Propose the simplest workflow that does the job. Add complexity only when
the task needs it, and say why.

## 1. Read the project

Find the project name. If the description does not give it, ask first.

Read and reuse only what belongs to that project, such as workflows, functions and Claygents
whose names start with `[<Project>]` or, for functions, `[FN-<Project>]`. Older functions may
not have the `FN-`, so look for both. Show what you found so the user can add or remove items. Ask before
using anything shared or from outside the project, such as a CRM connection.

## 2. Ask what is missing

Use whatever is already there. Ask only what the description and the project do not answer.

- Ask first anything that later questions depend on, such as the trigger.
- Then ask in batches of related questions with `AskUserQuestion`, up to four per batch, so
  they show as tabs with one submit. One topic per batch, in order.
- Offer choices and put the recommended one first.

Cover only the topics the task needs, taking the details from `clay-stack:cook-workflows` and
`clay-stack:cook-nodes`. If it has paid steps, plan their order with `clay-stack:cost-cut`:

| Batch | Asks about |
|---|---|
| Basics | workflow name, trigger |
| Data | what comes in, what comes out, what gets written where |
| Paths | each condition, and where low-confidence records go |
| Paid steps | providers, models and costs |
| Outputs | which fields, and which are nullable |

If the user says "your call", choose the simplest option that works.

## 3. Confirm

Run `clay-stack:did-ya-get-it` as a build plan: play back every decision settled in step 2,
using its "Assuming:" and "My call:" markers. Wait for a yes.

The approved playback is the plan the build follows. Do not ask again about anything in it.
Still show what it does not contain, such as an agent's prompt and examples.

## 4. Cook

Build the confirmed plan in draft with `clay-stack:cook-workflows` and
`clay-stack:cook-nodes`, group by group, without test runs. If something new or different from
the plan comes up, ask. Flag what the user cannot answer yet with `<NC>`, as
`clay-stack:back-burner` describes.

Checking code in Clay's sandbox and running `clay workflows graph validate` are not test runs.
Still do both, as set out in those skills.

Some changes take effect outside the draft. Get the user's approval before each one, as set
out in `clay-stack:cook-workflows`.

Finish by tidying the workflow, as `clay-stack:cook-workflows` describes.

## 5. Offer a taste test

When everything is built, ask whether to run `clay-stack:taste-test`. Run it only on a yes.
Publish only when the user says so.
