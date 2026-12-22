---
name: did-ya-get-it
description: clay-stack playback of the task, point by point, before acting. Use when the user invokes did-ya-get-it, or when lets-cook reaches its confirm step.
---

# Did ya get it?

Say back what the user asked for, briefly and in your own words, so they can correct it point
by point. Build, run and change nothing.

- One numbered point per line, each a single short sentence.
- One idea per point, so it can be corrected on its own.
- Cover the goal, what starts it, the main steps, what gets written where and what is left out.
  Skip any the task does not have.
- Start a point with "Assuming:" when it is your guess and the user has not addressed it.
- Start a point with "My call:" when the user explicitly left the choice to you, such as "your
  call".
- No preamble, no undecided design detail, no suggestions.

**Build plans.** When `clay-stack:lets-cook` runs this to confirm a build plan, also include
every decision that was settled, where the task has them:

- each path with its condition, and where low-confidence records go
- providers in order with their costs, saying "cost unknown" when it is
- models
- output fields, and which are nullable
- CRM and other writes, with their fields

Put each decision under its step as its own lettered point, such as 3a. Use a small table with
numbered rows if that is easier to correct. Otherwise, keep to the short list.

End with: "Did I get it? Tell me what to change." Then wait. The user can point to a point in
any way, so work out which one they mean, and ask if it could be more than one.

When the user corrects points, show the whole list again in the same order, marking what
changed. Continue only after they say it is right.

Example:

1. When someone registers on the Acme signup form, start the workflow.
2. Find their company details.
3. Skip anyone already in the CRM.
4. Add the rest to the CRM.
5. Assuming: no email is sent to them.

Did I get it? Tell me what to change.

Example of a build plan, where the user said "your call" on the provider:

1. When someone registers on the Acme signup form, start "[Acme] Registrant Intake".
2. Find their company details by email domain.
   - 2a. My call: use Clearbit only, cost unknown.
   - 2b. Return company name and employee count.
   - 2c. Employee count is nullable.
3. Check the employee count.
   - 3a. "Employee count missing": `employee_count` is empty, stop.
   - 3b. "More than 200 employees": `employee_count > 200`, go to step 4.
   - 3c. "200 employees or fewer": `employee_count <= 200`, stop.
4. Create a contact in the CRM.
   - 4a. Write email, company name and employee count.
5. Assuming: no email is sent to them.

Did I get it? Tell me what to change.
