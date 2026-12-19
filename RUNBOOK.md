# Runbook: research brief pipeline

Each run lives in runs/<run-id>/ and has a RUN.md defining the topic,
audience and 3 sub-topics. Rules in SPEC.md apply to every run.
Outputs go inside the run folder only. Never edit files in other runs.

## Stage 1: Researcher (3 agents in parallel, one per sub-topic)
Read SPEC.md and the RUN.md in the run folder. You are researcher N for
sub-topic N. Research only that sub-topic using web sources. Write
runs/<run-id>/research/0N-<slug>.md following SPEC.md rules (6+ distinct
sources with URLs and dates, confidence tags, Conflicts section,
400-700 words). Edit no other file. Open a pull request.

## Stage 2: Critic (1 agent, fresh context)
You did not write the research. Read SPEC.md, RUN.md and every file in
runs/<run-id>/research/. Write runs/<run-id>/review/critic.md.
Start with one line per research file: VERDICT <path>: PASS or REVISE.
Then list: unsupported or vaguely sourced claims, weak sources (vendor
marketing, undated, secondhand), contradictions between files, gaps a
fraud analytics leader would expect. Open and check at least 5 cited
URLs and report whether each supports its claim. Do not edit research
files. Open a pull request.

## Stage 3: Fixer (only for REVISE files, 1 agent per file)
Read runs/<run-id>/review/critic.md. Fix only the issues listed for
your file: <path>. Do not add new unsourced claims. Append a short
"Changes made" note at the end of the file. Open a pull request.
After merge, re-run Stage 2. Maximum 2 fix rounds.

## Stage 4: Synthesiser (1 agent)
Read SPEC.md, RUN.md, all research files and the final critic.md.
Write runs/<run-id>/brief.md (max 2 pages) using only claims that
survived review. Present both sides where the critic found conflicts.
End with "Where the evidence is weak" and "Suggested next steps for
analytics". Open a pull request.

## Human gates
After every stage: merge PRs only if the Research checks workflow is
green, and log any intervention in INTERVENTIONS.md with the run id.
