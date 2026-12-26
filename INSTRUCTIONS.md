# How to run a research brief

Each topic is a "run". You create a folder, then follow STATUS.md.
Agents run in Cursor (cloud agents). GitHub holds everything.

## Before you start
- Work from the **repo root** when creating files, so paths are right.
- Frame the topic **defensively** in RUN.md (see example below). This
  avoids the provider's safety filter on fraud topics.
- Always start a **new agent** for each prompt. Never reuse a thread.

## The routine

1. **Create the run.** Add a file named `runs/<number>-<short-name>/RUN.md`,
   copying `templates/RUN.md` and filling it in.
2. **Wait about a minute**, then open `runs/<number>-<short-name>/STATUS.md`.
   It names the current stage and gives the prompt(s) to run.
3. **Run the prompts.** Tap the copy icon on each box, start a new
   agent in Cursor, and paste. If a stage lists several prompts of the
   same kind, run them in parallel.
4. **Gate and merge.** For each finished agent, open its PR, check the
   checks are green, skim the diff (only the expected file changed),
   and merge.
5. **Wait a minute, then reopen STATUS.md** and do what it now says.
6. **Repeat until STATUS.md says Done.**
7. **Read `brief.md`.** Spot-check 3 claims against their sources.
8. **Log it** in `INTERVENTIONS.md` (template below).

## Stages STATUS.md will walk you through
| Stage | What runs | Who |
|---|---|---|
| 1. Research | 3 researchers, one per sub-topic, in parallel | 3 agents |
| 2. Critic | Independent review, VERDICT per file | 1 agent |
| 3. Fix | One fixer per REVISE file, then critic round 2 | 1 per file |
| 4. Synthesis | Brief written from reviewed research | 1 agent |

Max 2 fix rounds. Unresolved issues go into the brief's
"Where the evidence is weak" section.

## Known quirks
- After critic round 1 marks files REVISE, STATUS.md lists the fixer
  prompts **and** the next critic prompt together. Run the fixers
  first, merge them, and only then run the critic prompt.
- STATUS.md updates when the "Update run status" workflow finishes.
  If it looks stale, check the Actions tab.
- If an agent is blocked by the safety filter, restate the defensive
  purpose in the prompt or RUN.md and start a new agent. Log it.
- A red check on a PR means a file broke the rules (word count
