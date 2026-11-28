# Rules

The standard for every project that uses agents. It comes from the `my-project` skill (version 1, 2026-11-28): keep it unchanged here and change it in the skill. What is specific to one project goes in `AGENTS.md`.

## Read order

1. `RULES.md`: this file.
2. `AGENTS.md`: the project, its stage, how to run it, and its guardrails.
3. `TOOLS.md`: what the agent can use from outside the project.
4. `INDEX.md`: the map. Open files from it, and list folders only when it lacks one.
5. `00_docs/handoff.md`, if it exists: the state now.
6. Only the files the task needs.

## Layout

- **Root:** only entry files.
  - `RULES.md`, `AGENTS.md`, `TOOLS.md`, `INDEX.md`.
  - `README.md`, for the user.
  - `CLAUDE.md`, which imports the first four.
  - `run.sh`, when the project has commands.
- **Folders:**
  - `00_docs/` comes first and holds everything to read.
  - The part folders come next, numbered in work order.
  - `NN_agent/` comes last: `playbook.md`, plus the agent's working folders (`prompts/`, `tools/`, …).
  - `_logs/` and `_archive/` are internal.
- **The `_` prefix:**
  - No `_`: a template doc, an entry point you run or open, or a data file.
  - A leading `_`: detail behind those, such as a project-specific doc in `00_docs/`, an internal module (even one with a CLI for tools) or a build output.
  - Files inside a `_` folder need no extra `_`. Dot folders (such as `.git`) belong to their tools, so keep their names.
- **One place per fact.** Other files point to it.

## Template docs

| File | Holds | Update |
|---|---|---|
| `TOOLS.md` | the outside tools the agent can use (skills, services, CLIs, APIs): what each does and how to call it | right away, when a tool is added or removed |
| `00_docs/requests.md` | the user's requests and feedback. Add each under the day's date, with tidied words and the same meaning. Mark standing ones **[standing]**; `AGENTS.md`, `RULES.md` or a `_` doc must cover each one. | right away |
| `00_docs/references.md` | the examples the user gave: a link or `references/<file>`, what it shows, why it matters | right away |
| `00_docs/handoff.md` | the state now, and what is blocked or waiting | at a checkpoint: rewrite it |
| `00_docs/plan.md` | the goal, what comes next, ideas | at a checkpoint |
| `00_docs/history.md` | one entry per milestone | at a checkpoint |
| `00_docs/architecture.md` | the parts, who owns which state, the decisions, the glossary | when a decision changes |
| `00_docs/_*.md` | the project's own docs | in the same change as what they describe |
| `NN_agent/playbook.md` | the recurring agent procedure | when the procedure changes |

- `INDEX.md` changes in the same change that adds, moves or removes a main file.
- `AGENTS.md` changes when the stage changes or a new guardrail appears.

## Checkpoint

A checkpoint is any of these:

- a milestone is verified;
- a session ends;
- work is handed off;
- the stage changes;
- the user says "checkpoint".

At a checkpoint:

1. Run the checks and read the output.
2. Rewrite `handoff.md`.
3. Update `plan.md` and `history.md`.
4. Compare `INDEX.md` with what is on disk.

## Stages

Start at Simple. Add a file only when the stage needs it. `AGENTS.md` names the current stage.

| Stage | Goal | Adds | Move on when |
|---|---|---|---|
| Simple | agree on what to build and why | `RULES.md`, `AGENTS.md`, `TOOLS.md`, `INDEX.md`, `CLAUDE.md`, `requests.md`, `references.md`, `plan.md` | the user agrees to the plan |
| POC | prove the core on real input, the fastest way | `handoff.md`, a short `architecture.md`, the first part folder or one script | the user has seen it work |
| Implement | something reliable for the long term | every part folder, tests, `run.sh`, `README.md`, `history.md`, the agent folder with `playbook.md` | this is the last stage |

List POC shortcuts in `handoff.md`, so that Implement redoes them.

## Writing

- Files that load every session stay short: one line per fact, with the details in `_` docs.
- Write `handoff.md` as the current state, not as a story.
