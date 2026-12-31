# Archive content data contract

The file `data/archive-content.json` is an inventory of current website strings, not an authoritative history dataset.

Each record in `eras` must contain:

- `year`: integer timeline coordinate.
- `era_title`: current UI era title.
- `era_type`: `historical-era-label` or `future-simulation`.
- `category`: one of the eleven declared categories.
- `items`: exactly three strings, matching the existing UI's three-value presentation.
- `content_status`: one of `website-authored-unverified`, `generic-placeholder-generated-by-frontend`, or `explicitly-speculative`.
- `provenance`: human-readable origin and caution.

When adding research claims in a future version, use a separate dataset and include at least: stable ID, claim text, event date (not just publication date), geography, category, source title, source URL, source publisher, source publication date when available, evidence status, and qualification/context. Do not put researched claims into this UI-copy inventory.
