---
name: personal-achievement-wiki
description: Build and maintain evidence-linked Markdown wikis for personal annual achievements, faculty performance reviews, academic CV evidence folders, grant/project records, papers, student competitions, teaching work, certificates, honors, and year-end summaries. Use when the user asks to initialize an achievement knowledge base, organize an evidence folder, add a new paper/project/award/certificate to annual achievements, follow Karpathy-style LLM wiki patterns for personal records, generate evidence-backed performance summaries, or audit missing proof materials.
---

# Personal Achievement Wiki

Use this skill to turn a folder of personal achievement evidence into a durable Markdown knowledge base that Codex can maintain over time.

## Core Idea

Keep source evidence untouched. Add an LLM-maintained wiki layer next to it.

- Source folders contain proof: PDFs, DOCX files, certificates, images, spreadsheets, notices.
- `_wiki/` contains synthesized Markdown pages for fast LLM reload, search, summarization, and reuse.
- `AGENTS.md` contains the local operating rules for future Codex sessions.
- Every achievement claim should link back to source evidence.
- Unverified facts must be marked `待核实` or `To verify`.

## Default Vault Layout

Create this structure inside the user's achievement folder unless a compatible structure already exists:

```text
<achievement-folder>/
  AGENTS.md
  科研项目/
  论文成果/
  学生竞赛/
  教学工作/
  学院工作/
  证书荣誉/
  _wiki/
    README.md
    年度业绩总览.md
    categories/
      科研项目.md
      论文成果.md
      学生竞赛.md
      教学工作.md
      学院工作.md
      证书荣誉.md
    indexes/
      证据清单.md
    templates/
      achievement-note-template.md
```

If the user's existing folder names differ, preserve them and map them to the closest categories in `_wiki/`.

## Workflow

1. Locate the achievement folder and inspect the current file inventory.
2. Identify source evidence categories from folder names and filenames.
3. If no wiki exists, copy `assets/template-vault` into the folder.
4. Preserve all existing source files unless the user explicitly asks to rename or reorganize them.
5. Extract reliable metadata from filenames and readable files.
6. For PDFs and DOCX files, extract text when possible; if extraction fails, use only reliable filename/context facts and mark the rest as unverified.
7. Update `_wiki/indexes/证据清单.md` with every evidence file.
8. Update or create the relevant `_wiki/categories/*.md` page.
9. Update `_wiki/年度业绩总览.md` with a compressed, evidence-backed annual narrative.
10. End with a short report listing changed wiki pages and any remaining verification gaps.

## Adding New Evidence

When the user provides a new file:

1. Determine the best evidence category.
2. Copy the file into the appropriate source folder only if it is outside the achievement folder or the user asks to archive it there.
3. Use a clear, stable filename if creating a copy. Do not rename the original external file.
4. Extract facts such as title, date, award level, project number, role, organizer, journal, author order, funding period, or certificate issuer.
5. Add the file to `证据清单.md`.
6. Add or update the category page.
7. Update the annual overview and summary draft.

## Writing Rules

- Write main content in the user's language; for Chinese evidence folders, use Chinese.
- Keep summaries concise and reusable for annual review, CV, promotion, grant, or college reporting.
- Distinguish confirmed facts from inferred summaries.
- Prefer Markdown tables for evidence inventories.
- Use wiki links such as `[[科研项目]]` for internal concepts.
- Use relative Markdown links for source evidence files.
- Never fabricate project status, funding amount, award level, author order, journal indexing, or official ranking.

## Useful Scripts

- `scripts/inventory_files.py <folder>` prints a CSV-style inventory of files.
- `scripts/extract_pdf_text.py <pdf>` extracts text from PDFs with `pdfplumber` when available.

Use scripts when helpful, but adapt to local tooling if dependencies are unavailable.

## Validation Checklist

Before finishing, check:

- `AGENTS.md` exists at the vault root.
- `_wiki/年度业绩总览.md` exists and names the main achievement categories.
- `_wiki/indexes/证据清单.md` lists all known source evidence.
- Each new achievement claim has a source link or an explicit verification note.
- No private source evidence was bundled into the skill itself.
