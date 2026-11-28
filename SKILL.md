---
name: my-project
description: A standard for setting up and tidying any project, product or agent workflow. It sets up the layout (RULES/AGENTS/TOOLS/INDEX at the root, `00_docs/` first, numbered parts, agent folder last, `_` for detail), asks only the questions that matter (mostly which tools to use and where their access comes from), and plans the work as milestones. Use it when the user starts something new ("bikin project baru", "new project", "setup project"), wants an existing folder moved onto the standard ("rapihin project", "pakai struktur kita"), or asks to check a project against it ("cek struktur").
---

# My project

`template/RULES.md` is the only source of the standard. Do not restate it here. This skill applies the standard in one of three modes.

| Mode | When |
|---|---|
| **New** | a new project or folder |
| **Adopt** | an existing folder that does not follow the standard yet |
| **Check** | a project that already follows it |

`<skill>` below means this skill's folder.

## New

1. **Infer.** From the request, work out:
   - the goal and who it is for;
   - the parts;
   - the stage: Simple, unless the user asks to build now;
   - the capabilities the work needs.
2. **Ask.** Run `references/intake.md`: one round, at most 4 questions, only what you could not infer. This step is done when every needed capability has a tool, and every tool's access has a source.
3. **Copy.** Copy `<skill>/template/` into the project folder.
   - Rename `NN_agent/` to the next number after the part folders.
   - Keep only the files the stage needs (the Stages table in `RULES.md`).
   - Create part folders when their milestone starts.
4. **Fill.** Replace each file's purpose line with real content:
   - `AGENTS.md`: what the project is and for whom, the stage, the commands once they exist, and the guardrails. Start the guardrails from the defaults below, and add any that came out of the answers.
   - `TOOLS.md`: the chosen tools under In use, and the relevant others under Available, taken from `references/tools.local.md` if it exists, otherwise from `references/tools.md`.
   - `00_docs/requests.md`: the request and the answers, tidied, under today's date.
   - `00_docs/references.md`: every link or file the user gave.
   - `00_docs/plan.md`: the goal and the milestones (format below).
   - `INDEX.md`: one line per file created.

   Keep `RULES.md` and `CLAUDE.md` exactly as copied.
5. **Check.** Run `python3 <skill>/scripts/check.py <project>`. This step is done at 0 FAIL.
6. **Gate M0.** Show the user the tree and the milestones in 10 lines or fewer. Start M1 only on their OK.

## Adopt

1. **Map.** List the folder and read its docs. Write one table, `old path → new path`, that covers every file.
2. **Agree.** Show the table and wait for the user's OK.
3. **Move.** Use `git mv` for tracked files. For each move:
   1. Grep for the old path, and update every reference to it.
   2. Run the project's tests before and after the move. Both runs must pass.
4. **Fold.** Move the old docs' facts into the template docs and the `_` docs, so each fact sits in one place.
5. **Ask.** Run the intake only for tools that the project does not already show.
6. **Check.** Run `check.py`. This step is done at 0 FAIL and passing tests.

## Check

1. Run `check.py`.
2. Fix every FAIL.
3. Report each WARN with a one-line suggested fix.

## Milestones (`plan.md`)

Write each milestone in this shape:

```markdown
### M<n>: <outcome the user can see>
- Delivers: <files or features>
- Done when: <a check that the user or a command can confirm>
- Needs: <tools, inputs, answers>
```

- **Milestone order:**
  - M0 is the Simple stage: the plan agreed.
  - M1 is the POC: the core proven on real input.
  - M2 onwards are Implement, with one user-visible outcome each.
- **The end of every milestone** is a checkpoint (as `RULES.md` defines it) and a gate. Show what was done and what the next milestone is in a few lines, then continue on the user's OK.
- **New questions** come only at a gate, and only when the next milestone needs the answer.

## Default guardrails (copy into `AGENTS.md`)

- Run heavy jobs (scraping, rendering, a model) one at a time.
- Kill only processes you started, by PID.
- Ask before installing an always-on service or turning on a schedule.
- Also add every line of `references/defaults.local.md`, if that file exists. It holds this machine's limits and the user's language, and it is git-ignored.

## Changing the standard

1. Edit `template/RULES.md` and bump its version line.
2. Copy it into each project. `check.py` warns about any project whose `RULES.md` differs from the template.
3. Add each new tool a project brings to `references/tools.local.md`.
