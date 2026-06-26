# Personal Achievement Wiki Rules

This folder is a Codex-maintained personal achievement knowledge base.

## Purpose

Maintain a compact, evidence-linked wiki for annual performance, academic achievements, grants, papers, teaching work, competitions, certificates, and honors.

## Operating Model

- Treat non-`_wiki` folders as source evidence.
- Do not rename, move, overwrite, or delete source evidence files unless explicitly asked.
- Add synthesized knowledge under `_wiki/` unless the user asks otherwise.
- Use Markdown pages as the durable memory layer.
- Keep pages concise enough for an LLM to reload and reason over quickly.
- Every achievement claim should link back to one or more source evidence files.

## Page Types

- `_wiki/年度业绩总览.md`: compressed annual narrative and category summary.
- `_wiki/categories/*.md`: category-level achievement pages.
- `_wiki/indexes/证据清单.md`: source evidence inventory.
- `_wiki/templates/achievement-note-template.md`: template for future entries.

## Style Rules

- Use the user's main language.
- Use clear dates when available.
- Separate confirmed facts from inferred summaries.
- Prefer short sections, bullet points, and tables.
- Use `[[Page Name]]` style links for wiki concepts and relative Markdown links for evidence files.
- When adding a note, update the relevant category page, evidence inventory, and annual overview.

## Safety Rules

- Source files are the record of proof.
- If a source document's content has not been read, describe only what is supported by filename and folder context.
- Mark uncertain fields as `待核实` or `To verify`.
- Never fabricate award levels, author order, project status, funding amount, dates, or official rankings.
