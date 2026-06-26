# Personal Achievement Wiki Skill

A Codex skill for building and maintaining evidence-linked Markdown wikis for personal annual achievements.

It is designed for folders that contain proof materials such as PDFs, DOCX files, certificates, award images, project notices, paper files, and teaching or college-work records. The skill preserves source evidence and creates a `_wiki/` layer that Codex can update over time.

## What it does

- Initializes a personal achievement wiki in an existing evidence folder.
- Creates `AGENTS.md` rules for future Codex sessions.
- Maintains category pages for projects, papers, student competitions, teaching work, college work, and honors.
- Maintains an evidence inventory with links back to original files.
- Produces concise, evidence-backed annual summary drafts.
- Marks uncertain facts as `待核实` / `To verify` instead of inventing details.

## Install

Copy the `personal-achievement-wiki/` folder into your Codex skills directory, for example:

```powershell
Copy-Item -Recurse .\personal-achievement-wiki $env:USERPROFILE\.codex\skills\
```

Then ask Codex:

```text
Use $personal-achievement-wiki to initialize this folder as my annual achievement wiki.
```

## Repository contents

- `personal-achievement-wiki/SKILL.md`: skill instructions.
- `personal-achievement-wiki/assets/template-vault`: starter Markdown wiki layout.
- `personal-achievement-wiki/scripts`: helper scripts for file inventory and PDF text extraction.
