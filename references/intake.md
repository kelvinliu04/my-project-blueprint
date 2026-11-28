# Intake questions

Ask these once, before building, in a single AskUserQuestion call. Every question you ask has to change what gets built.

## Before asking

1. Read the request, the folder if it exists, and `tools.local.md` (or `tools.md` when there is no local list).
2. Work out:
   - the goal and who it is for;
   - the parts;
   - the stage;
   - the capabilities the work needs.
3. Drop every question that the request, the folder or a safe default already answers.

## Rules

- **Count:** ask at most 4 questions, in one round. The layout is never a question, because it always applies.
- **Each question:** say what you found that raised it, and give 2–4 options. Put the recommended option first and mark it "(Recommended)".
- **Options:** offer only tools from the tool list that exist on this machine. Check the skill folder or the port before you offer one.
- **Secrets:** never ask for a secret in chat. Ask where it lives (an env var, a file, a logged-in browser), or whether to skip the tool that needs it.
- **Skipped questions:** take the recommended option, and note that in `requests.md`.
- **Later questions:** these wait for a milestone gate, and only when the next milestone needs the answer.

## Question bank (ask only what is still open)

| Ask when | Question | Options |
|---|---|---|
| the outcome is unclear | What must exist when this is done? | 2–3 outcomes you inferred |
| the work needs capabilities | Which capabilities does this need? (multi-select) | the ones the request implies, from the tool list |
| a capability has more than one tool | Which tool for <capability>? | the tools in the tool list, recommended first, each with its cost and where it runs |
| a chosen tool needs access that the project lacks | Where does <tool>'s access come from? | an existing env var or file / the user will provide it / skip this tool |
| the stage is unclear | Plan first, or build a quick proof? | Simple: plan first / POC: prove it now |

## After the answers

- Record the decisions in `00_docs/requests.md`.
- List the chosen tools under In use in `TOOLS.md`, and the rest under Available.
