# Internet Time Machine — Agent Skill

An evidence-aware, agent-portable skill for exploring the history of the Internet and connected life, comparing eras, and discussing possible futures responsibly.

## What it does

- Explains historical developments in computing, the Internet, communication, mobile technology, entertainment, education, and digital culture.
- Compares eras using consistent dimensions and geographic context.
- Produces source-aware timelines and research summaries.
- Discusses 2030 and 2050 only as clearly labeled scenarios.
- Includes a starter Pakistan digital-history timeline while identifying remaining research gaps.

## Package contents

- `SKILL.md`: agent instructions and Agensi-compatible listing metadata.
- `references/`: historical foundations, selected global milestones, Pakistan timeline, research method, source register, future-scenario method, and website content audit.
- `data/archive-content.json`: 66 extracted website year/category records with provenance labels.
- `templates/era-comparison.md`: reusable comparison format.
- `scripts/compare_eras.py`: deterministic comparison-request formatter.
- `scripts/validate_archive.py`: validates the extracted website content.
- `scripts/package_skill.py`: validates and creates an upload-ready ZIP using Python's standard library.
- `tests/`: automated tests for the helper, archive data, and package builder.
- `marketplace/listing.md`: proposed Agensi listing copy and honest limitations.
- `marketplace/test-cases.md`: trigger examples and near-miss cases for manual agent testing.

## Important distinction

The original website is an interactive digital museum. This skill is a separate interface for compatible AI agents to perform research and explanation tasks using the same subject area. It does not replace, copy, or require the website's frontend or backend to run.

## Accuracy policy

This is a starter research corpus, not an exhaustive encyclopedia. Claims should be traceable to reliable sources. Dates must specify what happened, statistics must specify their scope and measurement, and uncertain or disputed claims must be labeled. Future content is scenario analysis, not prediction. The website's original UI strings are not automatically verified historical facts.

## Run locally

From the repository root:

```bash
python agent-skill/scripts/compare_eras.py 1990 2020 --topic Internet --region Pakistan
python -m unittest discover -s agent-skill/tests -v
python agent-skill/scripts/validate_archive.py
python agent-skill/scripts/package_skill.py
```

The package script writes `agent-skill/dist/internet-time-machine.zip`. It includes the skill instructions, references, templates, data, and runtime helper scripts; it excludes tests, repository metadata, and the listing draft.

## Marketplace readiness

The ZIP structure and frontmatter are prepared for Agensi's published packaging format. Marketplace submission, listing approval, pricing, creator payout setup, and cross-agent live behavior testing are separate steps. No listing has been submitted or published.

## Current limitations

- Three website categories (Daily Life, Digital Culture, Online Services) still contain generic frontend fallback labels rather than researched year-specific history.
- Historical UI copy for the other categories is preserved as source content but is not independently verified claim by claim.
- The Pakistan timeline is selective and contains open research questions.
- The skill does not require ElevenLabs, Perplexity, paid API keys, or external services; it is a research/explanation skill. Optional live research depends on the host agent's own available tools.
