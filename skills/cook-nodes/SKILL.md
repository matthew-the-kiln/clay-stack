---
name: cook-nodes
description: clay-stack standards for building Clay workflow nodes. Use before writing or editing a code node, conditional node or AI agent node, a delay node, a CRM or HTTP request node, naming a node, or adding a waterfall enrichment.
---

# Cook nodes

**Keep it simple.** Choose the plainest node and the shortest code that does the job.
Complexity is fine when the task needs it; say why.

## Needs clarification

Ask first. If the user cannot answer yet, do not guess: load `clay-stack:back-burner` and flag
the node as it describes.

## Node names

Start with a verb, say what the node does and write it in Title Case. Keep short words such as
"by", "in" and "for" lowercase, and keep acronyms such as "CRM" in capitals.

| Node | Good | Avoid |
|---|---|---|
| Code | Normalize Email | Email formatter |
| Code | Calculate Lead Score | Code 2 |
| Waterfall | Find Work Email | Waterfall |
| Tool | Enrich Company by Domain | Clearbit |
| Tool | Upsert Contact in CRM | HubSpot step |
| Conditional | Check Employee Count | Router |
| AI agent | Classify Job Title | Claygent |
| AI agent | Draft Outreach Email | AI step |

## Code nodes

**Readable and maintainable.** Small functions that each do one thing, clear names and a
`handler` that reads as the list of steps.

**Full words** for variables and functions. Use a short form only when it is the usual term,
such as `id`, `url`, `api`, `crm` or `csv`. Python casing: `snake_case` for variables and
functions, `UPPER_CASE` for constants.

**Booleans** start with `is_` or `has_`, including boolean output fields.

**Enums** for any value that comes from a fixed set, such as a status or a tier. The class is
`PascalCase` and its values are `UPPER_CASE`. Return `.value` in node outputs.

**No comments.** This includes `#` comments and docstrings. Make the code explain itself
through names and small functions.

**One argument per line when a line gets long.** Past 100 characters, put each parameter or
argument on its own line, with a trailing comma:

```python
def build_lead_summary(
    full_name,
    company_name,
    job_title,
    employee_count,
):
```

**Plain word lists, with patterns built where they are used.** Keep the values to match, such as
job titles or keywords, in plain lists at the top, one list per group. Never put regex symbols in
them. When matching needs regex, one small builder turns a list into a pattern, inside the
function that uses it. In a phrase, ` ... ` means any words can go in between:

```python
ANY_WORDS = " ... "

CTO_TITLES = ["cto", "chief ... technology ... officer"]
CIO_TITLES = ["cio", "chief information officer"]


def build_phrase_pattern(phrase):
    parts = [
        r"[ -]+".join(re.escape(word) for word in part.split())
        for part in phrase.split(ANY_WORDS)
    ]
    return r"\b" + r"\b.*\b".join(parts) + r"\b"


def build_pattern(phrases):
    phrase_patterns = [build_phrase_pattern(phrase) for phrase in phrases]
    return re.compile("|".join(phrase_patterns), re.IGNORECASE)


def keep_titles(people, phrases):
    pattern = build_pattern(phrases)
    return [person for person in people if pattern.search(person["job_title"])]
```

- Match whole words. A plain `"cto" in title` also matches "director".
- Use ` ... ` only where extra words are welcome. "chief ... information ... officer" would also
  match "Chief Information Security Officer".
- Build each pattern once per list, not once per record, since a code node stops after 1 second.
  When the input is a list, also test the code with the most records it can receive.
- When there is an order of preference, write it as steps that read top to bottom, not as rank
  numbers.
- When rewriting existing regex, compare old and new results on sample values and tell the user
  what changed.

**Shorten input reads.** Start `handler` with `get_input = context.get_input`, then use
`get_input("email")`. Keep the full name, not `gi`.

```python
def handler(context):
    get_input = context.get_input
    email = get_input("email")
    company_name = get_input("company_name")
```

Before saving code to a node:

1. Write the code to a local file.
2. Run `python3 -I "${CLAUDE_SKILL_DIR}/check_code_node.py" <file>`.
3. Fix every problem it reports by making the code clearer, then run it again.
4. Run it with sample inputs, once with typical values and once with blank ones:
   `clay workflows code test --file <file> --inputs <sample> --output-schema <schema>`.
   Use the output schema you will save on the node. This runs only the code in a sandbox, not
   the workflow, so it is allowed while building.
5. It passes only when `.isError != true` and `.outputSchemaValidated == true`. Do not go by
   the exit code, which is 0 even on failure. If you change the code, repeat from step 2.
6. Save the code to the node only when the check and the test both pass. Tests have a daily
   cap. If it is reached or the command is unavailable, save once the check passes and tell
   the user the code is untested. Never claim it works.

Put the node JSON in a file and pass its absolute path to `--input`. A hook runs the same check
and blocks a save that fails or that it cannot read.

The check catches what can be read from the code. It cannot tell whether code is readable,
where an enum is missing, where regex is mixed into a list, or every boolean or abbreviation, so
review those yourself.

When editing an existing node, run the check on its current code too, and tell the user
what it finds. Do not rename output fields that other nodes read without asking.

## Conditional nodes

**Path names say what lands there**, such as "More than 200 employees", never "Else" or
"Path 2".

**No otherwise/else path unless the user explicitly asks for one.** Every path states its own
condition. This replaces the advice in `clay:workflows` to always add a fallback: leave out
the default route and `endRunOnNoMatch`, so an unmatched record fails the run. A failure can
be fixed and re-run; a record on the wrong path may never be noticed.

**Exception: clearly fixed outcomes.** When the possible values are a known, closed set, such as
yes/no or a fixed list of statuses, tick **End run when no rule matches** (`endRunOnNoMatch`,
rules mode) so the workflow is not bloated with extra paths. Build only the paths that do
something, and tell the user which outcomes end the run. Do not tick it for open values, such
as free text or raw CRM data.

**Put the empty check first.** Rules run top to bottom and the first match wins. Comparisons
turn text into a number, so a blank may count as 0 and match `<= 200` before it reaches a
"missing" path. Whenever a path compares numbers, put the path for blanks above it.

**The user sees paths before they are built.** Show each path name and its condition,
including the cases for empty or unexpected values, and wait for the answer. Do not ask again
about paths and conditions the confirmed plan already shows. Ask about anything it leaves out
and any change from it.

Prefer rules mode. Before using agentic mode, tell the user that a model picks the path, so
it may put a record on a path it does not fit instead of failing.

Publishing and recovering failed runs are covered by `clay-stack:cook-workflows`. Follow it
before a workflow goes live, since failing loudly only works if someone sees the failure.

## AI agent nodes

Read `clay:workflows-claygent` first for how to create and wire them.

**Use one only when the user says so or the plan indicates it.** If you think a step needs
one and neither does, say why and ask.

**Reused Claygents are shared.** When reusing one, send only `agentClaygentId` and the node's
input wiring. Do not also send `agentName`, which can rewrite the shared prompt, or a prompt,
model or outputs. The rules for those below are for new Claygents. Before changing anything on
a shared one, including web search, say the change affects everywhere it is used and get
explicit approval.

**Model.** Set the model the user or the confirmed plan names. If the user delegates it, such
as "your call on the model", choose the simplest suitable one and state it with its credit
cost before creating the node. This replaces the advice in `clay:workflows-claygent` to set
only a model the user requests. Without a name or a delegation, ask, and you may suggest a
model with its cost. Never leave it silently on the workspace default.

If you cannot confirm the cost, say it is unknown and ask the user to check it in the Clay
app and change to another model if it is not appropriate. When editing a node, keep its saved
model unless the user asks to change it. After setting a model, read the node back to confirm
it.

**Effort.** Suggest a reasoning level (low, medium or high) and ask the user to set it in the
Clay app. Do not claim it is set.

**Outputs.** Take them from the plan. Otherwise ask which outputs the user needs and which of
them are nullable.

- Answer every field that is not nullable, including yes/no questions. Being unsure lowers
  the confidence; it never blanks the field.
- Only a nullable field may be blank, and only when there is nothing to base an answer on.
  Return it as `""`, so give a nullable field a text type.
- Always return `confidence`: `low`, `medium`, `high` or `very high`.

**Prompt.** Use this structure, in this order:

1. **Task:** one sentence on what to decide or produce.
2. **Inputs:** each field and what it means.
3. **Rules:** what counts, what does not and which sources to trust.
4. **Outputs:** each field, its type, its allowed values and whether it is nullable.
5. **When unsure:** give the best answer with low confidence. Blank only nullable fields that
   have nothing to go on.
6. **Examples:** four.

**Examples** use the node's real inputs and outputs, look like records the user would run
(take them from sample data where there is some) and cover the cases most likely to go wrong.
Each shows the decision on the most important outputs, with the reason in one line. Ask which
outputs matter most if the plan does not make it clear.

| Job title | In marketing? | Seniority (nullable) | Confidence | Reason |
|---|---|---|---|---|
| VP of Marketing | Yes | VP | very high | The title states both |
| Revenue Operations Manager | No | Manager | high | Works alongside marketing, but is its own function |
| Head of Partnerships | No | Head | low | Partnerships usually sits apart from marketing |
| Ninja | No | `""` | low | Nothing points to marketing, and no seniority is given |

Show the user the prompt and its examples before building the node.

**Low confidence.** Ask where low-confidence records should go, unless the confirmed plan
says. The conditional after the node needs a path for every confidence level and for any
blank it reads.

## Delay nodes

Add one only when a delay is asked for. Ask how long, unless the confirmed plan says.

## CRM nodes

Before building, ask what to create or update in the CRM, and which fields, unless the
confirmed plan says. Ask about any change from the plan.

## HTTP request nodes

If the user gives API documentation, work out as much of the request from it as you can. Ask
for whatever it does not settle:

- **Endpoint:** the URL and method.
- **Authorization:** how the API authenticates, and where the secret is stored or should be.
  Check for a connected account or key first.
- **Body:** the fields to send and where each value comes from. Headers and query parameters
  too, if needed.

Never ask for a secret in the chat, and never write one into a node's settings as plain text.
If none is stored yet, the user adds it in Clay themselves.

**Confirm before building,** even when the documentation answered everything. Show the method,
endpoint, how it authenticates (by the account's name, never the secret), headers and body,
and wait for a yes.

## Waterfall enrichments

The user sees the providers, their order and their costs before a waterfall is built or
changed. Ask only for what the confirmed plan does not already settle, and for any change from
it, such as a different cost or a provider that is not available.

1. Search the workspace's action catalog with `clay:workflows-discover-actions`, including
   installed waterfalls and functions.
2. **If a built-in or installed waterfall fits,** show it with its providers in order.
3. **If none fits,** propose a custom one from the available individual providers.
4. In both cases, show every provider with its cost:

   | Order | Provider | Cost per record | Connection needed |
   |---|---|---|---|

   - Take costs from `creditCost` and `usesPrivateKeyCost` in the catalog. They are base
     prices for the workspace's plan, not a quote.
   - A missing cost is "unknown", never free.
   - Name only providers the catalog returned, and mark any the workspace cannot use.
   - Below the table, give the worst case per record, when every provider runs, and say
     that a record found early costs less.
5. Ask which providers to use and in what order, and wait for the answer before building.
   Skip this if the confirmed plan already shows the providers, order and costs and nothing
   has changed.

In a custom waterfall, each provider runs only when the ones before it found nothing, and
all branches end in one merged result. An action that returns no data is not an error:
send that record to the next provider.
