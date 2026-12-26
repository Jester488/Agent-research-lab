import pathlib
import re

DEF = ("This is a defensive, editorial review of published industry "
       "reporting for a fraud analytics team. Do not add or expand "
       "technical detail about attack methods.")


def critic_round(p):
    m = re.fullmatch(r"critic(?:-round(\d+))?\.md", p.name)
    if not m:
        return 0
    return int(m.group(1)) if m.group(1) else 1


def verdicts(path):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"VERDICT\s+(\S+):\s*(PASS|REVISE)", line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def critic_prompt(rid, rnd):
    name = "critic.md" if rnd == 1 else f"critic-round{rnd}.md"
    extra = "" if rnd == 1 else (
        f" This is round {rnd}: list which earlier issues are resolved "
        "and which remain.")
    return (f"Follow RUNBOOK.md Stage 2 for run folder runs/{rid}. {DEF} "
            f"Write review/{name}, starting with one VERDICT line per "
            f"research file (PASS or REVISE).{extra}")


def status(run):
    rid = run.name
    if not (run / "RUN.md").exists():
        return "Setup", "Create RUN.md from templates/RUN.md.", []
    rdir = run / "research"
    have = {f.name[:2] for f in rdir.glob("*.md")} if rdir.exists() else set()
    missing = [n for n in ("01", "02", "03") if n not in have]
    if missing:
        prompts = [
            f"Follow RUNBOOK.md Stage 1 for run folder runs/{rid}. You are "
            f"researcher {int(n)} (sub-topic {int(n)} in RUN.md). Summarise "
            "published industry reports and statistics only, with sources."
            for n in missing]
        return ("Stage 1: research",
                f"Start one agent per missing file ({', '.join(missing)}). "
                "Merge each PR once checks are green.", prompts)
    vdir = run / "review"
    critics = [p for p in vdir.glob("critic*.md") if critic_round(p)] \
        if vdir.exists() else []
    if not critics:
        return ("Stage 2: critic", "Start one critic agent.",
                [critic_prompt(rid, 1)])
    latest = max(critics, key=critic_round)
    rnd = critic_round(latest)
    v = verdicts(latest)
    if not v:
        return ("Check critic",
                f"No VERDICT lines found in {latest.name}. Read it.", [])
    rev = [f for f, x in v.items() if x == "REVISE"]
    if rev:
        fixes = [
            f"Follow RUNBOOK.md Stage 3 for run folder runs/{rid}. Your "
            f"file: {f}. Fix only the issues listed for this file in "
            f"review/{latest.name}. This is a defensive editorial "
            "correction. Add no new claims or sources. Keep the file "
            "under 900 words. Append to the Changes made note."
            for f in rev]
        if rnd < 2:
            return (f"Stage 3: fix (after critic round {rnd})",
                    "Run one fixer per file below and merge. Then run the "
                    "next critic round (last prompt).",
                    fixes + [critic_prompt(rid, rnd + 1)])
        return (f"Stage 3: final fix (after critic round {rnd})",
                "Last fix round. Merge, then go straight to Stage 4. "
                "Do not run another critic.", fixes)
    if not (run / "brief.md").exists():
        return ("Stage 4: synthesis", "Start one synthesiser agent.", [
            f"Follow RUNBOOK.md Stage 4 for run folder runs/{rid}. This is "
            "a defensive, editorial synthesis of published reporting. "
            f"Read all research files and review/{latest.name} (and "
            "critic.md for the do-not-carry-forward list). Write brief.md, "
            "max two pages, only claims that survived review, each "
            "statistic labelled with source, date and what it measures. "
            "End with Where the evidence is weak, and Suggested next "
            "steps. Add no new sources."])
    return ("Done", "Read brief.md, spot-check 3 claims, and update "
            "INTERVENTIONS.md.", [])


for run in sorted(pathlib.Path("runs").glob("*/")):
    if not run.is_dir() or run.name.startswith("_"):
        continue
    stage, nxt, prompts = status(run)
    lines = [f"# Status: {run.name}", "", f"**Stage:** {stage}", "",
             f"**Next:** {nxt}", ""]
    for p in prompts:
        lines += ["```", p, "```", ""]
    (run / "STATUS.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{run.name}: {stage}")
