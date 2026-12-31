# Website content inventory and extraction notes

## Scope

This inventory was extracted from `frontend/js/app.js` on the `feature/internet-time-machine-agent-skill` branch. It records the current frontend content so the agent skill can distinguish what the website actually contains from what still needs research.

## What the site currently contains

- Six timeline coordinates: 1990, 2000, 2010, 2020, 2030 and 2050.
- Eleven category labels: Technology, Internet, Communication, Mobile Phones, Entertainment, Fashion, Lifestyle, Education, Daily Life, Digital Culture and Online Services.
- Eight categories have explicit year-specific value triplets for all six years.
- Three categories—Daily Life, Digital Culture and Online Services—do not have year-specific values. The frontend fills them with generic labels from `visualSubjects` for every year.
- 2030 and 2050 are explicitly labeled future simulations / AI-generated speculation in the UI and must remain speculative.

## Important data-quality findings

1. **Do not treat all displayed content as verified history.** The historical-era text is short editorial/product copy from the frontend, not a source-backed historical database.
2. **Placeholder categories need research.** Daily Life, Digital Culture and Online Services currently display generic labels such as “Morning routine” or “Service portal”; these are not documented milestones.
3. **Questionable statistic.** The 1990 Technology triplet contains the literal string `1.2B pages?`. Preserve it only as a legacy UI string; do not repeat it as a factual statistic.
4. **Broad era labels are not exact event dates.** A year coordinate such as 1990 or 2000 represents an era/theme, not a claim that every listed item began in that exact year.
5. **Future scenario discipline.** 2030 and 2050 items are imagined concepts, not forecasts, commitments or confirmed technological outcomes.

## Category coverage matrix

| Category | Current website coverage | What the skill should do |
|---|---|---|
| Technology | Year-specific copy for all six coordinates | Use as a description of the website, verify individual historical claims before presenting them as fact |
| Internet | Year-specific copy for all six coordinates | Same |
| Communication | Year-specific copy for all six coordinates | Same |
| Mobile Phones | Year-specific copy for all six coordinates | Same |
| Entertainment | Year-specific copy for all six coordinates | Same |
| Fashion | Year-specific copy for all six coordinates | Same |
| Lifestyle | Year-specific copy for all six coordinates | Same |
| Education | Year-specific copy for all six coordinates | Same |
| Daily Life | Generic fallback labels only | Explicitly say the archive has a content gap; research before giving a historical account |
| Digital Culture | Generic fallback labels only | Explicitly say the archive has a content gap; research before giving a historical account |
| Online Services | Generic fallback labels only | Explicitly say the archive has a content gap; research before giving a historical account |

## Structured extract

The machine-readable copy is in [`../data/archive-content.json`](../data/archive-content.json). Each year/category record includes an `content_status` and provenance note. The extract intentionally preserves original wording rather than silently correcting or expanding it.

## Next content work

- Add source-backed milestone records with event dates, geographies, evidence notes and direct source URLs.
- Prioritize filling the three placeholder categories.
- Add region-aware views, including Pakistan, without assuming that a global milestone happened locally at the same time.
- Keep editorial UI strings separate from evidence-backed historical claims.
