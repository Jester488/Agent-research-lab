# Spec: research brief pipeline (generic rules)
Topic, audience and sub-topics are set per run in runs/<run-id>/RUN.md.

## Rules for all agents
- Every factual claim needs a source URL and the source's publication date
- Prefer sources from 2024 onwards; flag older ones
- Tag claims HIGH / MEDIUM / LOW confidence
- Label what each statistic actually measures, and its geography
- If no source is found, write "not found". Never invent one
- Where sources disagree, record both views in a Conflicts section
- Defensive purpose only: summarise published reporting, no technical
  attack instructions

## Acceptance criteria
- Research file: 400-900 words, 6+ distinct sources, Conflicts section
- Critic file: a VERDICT line per file, then unsupported claims, weak
  sources, contradictions, gaps, and 5+ URL spot-checks
- Brief: max 2 pages, every claim traceable to a research file, ending
  with "Where the evidence is weak" and "Suggested next steps"
- Max 2 fix rounds, then proceed and carry open issues into the brief

## Folder layout
runs/<run-id>/RUN.md, research/, review/, brief.md