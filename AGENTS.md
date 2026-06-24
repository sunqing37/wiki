# Repository Agent Instructions

This repository is a minimal Git + Markdown LLM Wiki.

## Wiki Maintenance

- Treat `raw/` as immutable source material.
- Treat `wiki/` as the compiled knowledge layer maintained by agents.
- Read `.llm-wiki/SCHEMA.md` and `.llm-wiki/PROMPT.md` before making wiki changes.
- When adding or changing wiki pages, update `wiki/index.md` and append an entry to `wiki/log.md`.
- Prefer Wiki Links such as `[[SomeConcept]]` over relative Markdown links for concept references.
- Do not create empty placeholder directories or pages.
