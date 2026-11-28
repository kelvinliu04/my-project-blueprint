#!/usr/bin/env python3
"""Check a project against my-project-blueprint.

Usage: python3 check.py [PROJECT_DIR]   (default: the current folder)
Prints FAIL / WARN / OK lines and exits 1 when anything FAILs.
"""
import os, re, sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(SKILL, "template")
ENTRY = ["RULES.md", "AGENTS.md", "TOOLS.md", "INDEX.md"]  # loaded every session through CLAUDE.md
STAGES = ["Simple", "POC", "Implement"]
NEEDS = {  # files each stage adds (RULES.md, Stages)
    "Simple": ENTRY + ["CLAUDE.md", "00_docs/requests.md", "00_docs/references.md", "00_docs/plan.md"],
    "POC": ["00_docs/handoff.md", "00_docs/architecture.md"],
    "Implement": ["README.md", "00_docs/history.md", "*_agent/playbook.md"],
}
BUDGET = 1500  # words across ENTRY; above this the always-loaded context gets heavy
DATA_EXT = (".json", ".jsonl", ".csv", ".txt", ".log", ".db", ".sqlite", ".lock")


def read(*parts):
    try:
        return open(os.path.join(*parts), encoding="utf-8").read()
    except OSError:
        return ""


def exists(root, rel):
    if rel.startswith("*_agent/"):
        return any(d.endswith("_agent") and os.path.isfile(os.path.join(root, d, rel[8:])) for d in os.listdir(root))
    return os.path.isfile(os.path.join(root, rel))


def main_files(root):
    """Files a reader opens on purpose: no `_` or dot name on the path, and not a data file."""
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith(("_", ".")))
        for f in sorted(files):
            if not f.startswith(("_", ".")) and not f.endswith(DATA_EXT):
                yield os.path.relpath(os.path.join(dirpath, f), root)


def check(root):
    fails, warns, oks = [], [], []
    m = re.search(r"\*\*Stage:\*\*\s*(Simple|POC|Implement)", read(root, "AGENTS.md"))
    stage = m.group(1) if m else "Simple"
    if not m:
        fails.append("AGENTS.md needs a '**Stage:** Simple|POC|Implement' line")
    for st in STAGES[: STAGES.index(stage) + 1]:
        fails += [f"missing {rel} (needed from stage {st})" for rel in NEEDS[st] if not exists(root, rel)]

    if read(root, "RULES.md") and read(root, "RULES.md") != read(TEMPLATE, "RULES.md"):
        warns.append("RULES.md differs from the blueprint template; copy template/RULES.md over it")
    if re.findall(r"^@(\S+)", read(root, "CLAUDE.md"), re.M) != ENTRY:
        fails.append("CLAUDE.md must import exactly @" + " @".join(ENTRY) + ", in that order")
    for f in ENTRY + ["README.md"]:
        if "<Project name>" in read(root, f):
            warns.append(f"{f} still has the <Project name> placeholder")

    index = read(root, "INDEX.md")
    paths = set()
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d != ".git"]
        rel = os.path.relpath(dirpath, root)
        paths.update(os.path.normpath(os.path.join(rel, x)) for x in files)
        paths.update(os.path.normpath(os.path.join(rel, x)) + "/" for x in dirs)
    for rel in main_files(root):
        if rel == "INDEX.md":
            continue
        parts = rel.split(os.sep)
        names = ["/".join(parts[i:]) for i in range(len(parts))]  # x.md, prompts/x.md, 04_agent/prompts/x.md
        folders = [p + "/" for p in parts[1:-1]]  # a listed subfolder covers its files; top-level parts do not
        if not any(f"`{n}`" in index for n in names + folders):
            warns.append(f"not in INDEX.md: {rel}")
    for tok in sorted(set(re.findall(r"`([^`\s()]+)`", index))):
        if ("/" in tok or re.search(r"\.[a-z]{1,5}$", tok)) and not tok.startswith(("/", "$", "http")):
            if not any(p == tok or p.endswith("/" + tok) for p in paths):
                fails.append(f"INDEX.md names `{tok}`, which is not on disk")

    words = sum(len(read(root, f).split()) for f in ENTRY)
    (warns if words > BUDGET else oks).append(f"always-loaded files: {words} words (budget {BUDGET})")
    oks.append(f"stage: {stage}")
    return fails, warns, oks


if __name__ == "__main__":
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    fails, warns, oks = check(root)
    for tag, items in (("FAIL", fails), ("WARN", warns), ("OK", oks)):
        for line in items:
            print(f"{tag}  {line}")
    print(f"\n{len(fails)} FAIL, {len(warns)} WARN")
    sys.exit(1 if fails else 0)
