# Internet Time Machine — Agent Skill

An evidence-aware AI-agent skill for exploring the history of the Internet and connected life, comparing eras, and discussing possible futures responsibly.

## What it does

- Explains historical developments in computing, the Internet, communication, mobile technology, entertainment, education, and digital culture.
- Compares eras using consistent dimensions.
- Produces sourced timelines and research summaries.
- Discusses 2030 and 2050 only as clearly labeled scenarios.
- Encourages geographic context, including South Asia and Pakistan when reliable evidence is available.

## Package contents

- `SKILL.md`: agent instructions, activation description, workflows, accuracy rules, and limitations.
- `references/historical-foundations.md`: Internet and Web history.
- `references/global-milestones.md`: selected global computing, Web, mobile, and Wi-Fi milestones.
- `references/pakistan-digital-history.md`: sourced Pakistan connectivity and telecom timeline.
- `references/research-method.md`: source hierarchy, claim-level verification, and open research questions.
- `references/source-register.md`: source catalogue.
- `references/future-scenarios.md`: scenario-writing method for 2030 and 2050.
- `templates/era-comparison.md`: reusable comparison format.
- `scripts/compare_eras.py`: deterministic comparison-request formatter.
- `tests/test_compare_eras.py`: helper tests.

## Important distinction

The original website is an interactive digital museum. This skill is a separate interface for compatible AI agents to perform research and explanation tasks using the same subject area. The skill does not replace, copy, or require the website's frontend or backend to run.

## Accuracy policy

The project does not promise perfect or exhaustive coverage. Claims should be traceable to reliable sources. Dates must specify what happened, statistics must specify their scope and measurement, and uncertain or disputed claims must be labeled. Future content is scenario analysis, not prediction. The source register is a research aid, not a substitute for checking the source itself.

## Run locally

From the repository root:

```bash
python agent-skill/scripts/compare_eras.py 1990 2020 --topic Internet --region Pakistan
python -m unittest discover -s agent-skill/tests -v\npython agent-skill/scripts/validate_archive.py
```

## Current development status

This is an expanding research corpus, not a finished or exhaustive encyclopedia. Topic coverage, source verification, and tests should grow together. Agensi-specific packaging or tool-call conventions must be checked against current official documentation before preparing any marketplace-specific package.
