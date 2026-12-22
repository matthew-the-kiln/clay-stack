---
name: back-burner
description: clay-stack needs-clarification (<NC>) flags. Use when something about a Clay workflow or node cannot be answered yet, when the user invokes back-burner, or answers an open <NC> question.
argument-hint: <project or workflow, or your answer>
---

# Back burner

Set aside what is not clear yet, and come back to it.

## Setting something aside

Ask first. If the user cannot answer yet, or does not know, flag it instead of guessing:

- **A node:** put `<NC>` at the start of its name, such as "<NC> Find Work Email". Leave the
  unclear part unconfigured, and carry on with what is clear.
- **The whole workflow,** such as an unclear trigger: put `<NC>` at the start of the name of the
  node the question affects first. If no node exists yet, record the question only.
- Add the question to the project's question list, and under "Open questions" in the
  workflow's description (`clay workflows update <workflowId> --description`) so teammates see
  it. Keep what is already there.

**The question list** is one file per project:
`${CLAUDE_CONFIG_DIR:-$HOME/.claude}/clay-stack/<Project>/questions.md`. It is the record of
what was asked. Add rows; never delete them.

| Asked | Workflow | Node | Question | Status | Answer |
|---|---|---|---|---|---|

`Asked` is the date, `Workflow` the name and id, `Status` is `open` or `answered`. Never write
secrets or record data such as names or emails in it.

Send the open questions together, once, where the settings file says
(`${CLAUDE_CONFIG_DIR:-$HOME/.claude}/clay-stack/settings.json`, written by `clay-stack:setup`).
Without one, use the chat. Post only to the channel named there, and fall back to the chat if
it cannot be reached.

## Coming back

1. Read the project's question list, described above, and take the `open`
   rows. If it is not clear which project, ask. Check them against the flagged nodes (names
   containing `<NC>` in `clay workflows graph get`) and "Open questions" in each workflow's
   description, which may hold a teammate's questions. Add any that are missing to the list.
2. Match any answer the user already gave to its question. Ask again for the rest, in batches
   with `AskUserQuestion`. Unanswered ones stay flagged.
3. Confirm with `clay-stack:did-ya-get-it` what you will build from the answers.
4. Finish those nodes with `clay-stack:cook-nodes`, remove `<NC>` from their names and mark
   their rows `answered` with the answer, and remove the questions from the description.
5. Tidy the workflow, and say what is still open.

Publishing stays blocked while any node is flagged. Do not rename a flag away to get past it.
