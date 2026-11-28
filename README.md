# my-project-blueprint

One folder layout for every project you build with AI agents, and a skill that sets it up. It asks only the questions that matter and plans the work as milestones.

Without a shared layout, agents scan every folder, re-read long docs and guess where new things go, and each new session starts from zero. This blueprint gives every project the same shape. The agent reads four short files, learns the rules and the map, and continues where the last session stopped.

## Why it works

- **One entry point.** In every project the agent reads `RULES.md`, `AGENTS.md`, `TOOLS.md` and `INDEX.md`, in that order.
- **A map instead of a scan.** `INDEX.md` lists every main file in one line each. The agent opens files from the map.
- **A small context that loads every session.** The four entry files stay under about 1,500 words. Details go in `_` docs that load only when a task needs them.
- **Handoff built in.** `00_docs/handoff.md` holds the current state, so work can move between sessions and between agents.
- **Updates at checkpoints.** The user's requests are logged right away. The plan, history and handoff change only at a checkpoint, not on every turn.
- **Grows with the work.** A project moves from Simple to POC to Implement, and each stage adds only the files it needs.
- **Checked by a script.** `check.py` fails on files missing for the stage, broken imports, and index entries that are not on disk.

## The layout

```
your-project/
├── RULES.md       the standard, the same in every project
├── AGENTS.md      this project: what it is, its stage, how to run it, its guardrails
├── TOOLS.md       the outside tools the agent can use
├── INDEX.md       the map: one line per main file
├── CLAUDE.md      imports the four files above
├── README.md      for people
├── run.sh
├── 00_docs/       requests, references, plan, handoff, architecture, history, _project docs
├── 01_frontend/   part folders, numbered in work order
├── 02_backend/
├── 03_data/
└── 04_agent/      playbook.md, prompts/, tools/ (the agent folder always comes last)
```

A name that starts with `_` marks detail: a project-specific doc, an internal module or a build output. A name without `_` is a template doc or an entry point. The full rules are in [`template/RULES.md`](template/RULES.md).

## Install

**Claude Code:**

```bash
git clone https://github.com/kelvinliu04/my-project-blueprint ~/.claude/skills/my-project
```

Then type `/my-project`, or ask for a new project.

**Other agents (Codex, Cursor, Gemini CLI, …):** copy `template/` into your project. Those tools read `AGENTS.md`, which sends them to `RULES.md` first.

## Use

| Mode | Ask for | What it does |
|---|---|---|
| New | "new project: …" | It works out the goal and asks at most 4 questions, mostly which tools to use and where their access comes from. Then it copies the template, writes the plan as milestones and runs the check. |
| Adopt | "move this project onto the standard" | It maps each old path to a new one and waits for your OK. Then it moves the files and runs the tests before and after. |
| Check | "check the structure" | It runs the check, fixes each FAIL and suggests a fix for each WARN. |

To check a project yourself (Python 3, standard library only):

```bash
python3 ~/.claude/skills/my-project/scripts/check.py path/to/project
```

Each milestone in `plan.md` has the same shape, and each one ends in a gate where you approve the next step:

```markdown
### M1: <outcome you can see>
- Delivers: <files or features>
- Done when: <a check you or a command can confirm>
- Needs: <tools, inputs, answers>
```

## Make it yours

Two optional files are git-ignored, so your own setup never reaches the repo:

- `references/tools.local.md` lists the tools on your machine, such as TTS, image generation, browser control and local services. The intake suggests tools from it. It uses the table shape described in [`references/tools.md`](references/tools.md).
- `references/defaults.local.md` holds guardrails that go into every new project's `AGENTS.md`, such as memory limits or the language for replies.

To change the standard, edit `template/RULES.md` and bump its version line. `check.py` then warns about every project whose copy of `RULES.md` differs from the template.

## What is in this repo

| Path | Purpose |
|---|---|
| `SKILL.md` | the procedure the agent follows: New, Adopt, Check, milestones |
| `template/` | the files a new project starts with, each holding one line about its purpose |
| `references/intake.md` | the rules for the questions asked at the start |
| `references/tools.md` | the capabilities a project may need, and the kinds of tool that cover them |
| `scripts/check.py` | checks a project against the standard |
