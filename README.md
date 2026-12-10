# Charcoal portfolio migration preview

Static HTML/CSS preview of the supplied repository at commit `1c562611461506c37a75bc7ccd4646398379dde1`. Not deployed. Original ZIP and live repository are unchanged.

- Open `index.html` locally or serve this folder with `python -m http.server 8000`.
- Existing project HTML paths and `intro.html` are retained. B6 and Norway full source content is rendered from the original Markdown. Technical files and original Markdown remain at their original paths. Math rendering on those pages uses MathJax via CDN; external network availability is required for typesetting.
- LNG page uses December publication-checked files. Earlier workbook and original repository explicitly marked earlier edition.
- Original Jupyter Book config, intro and TOC retained under `source_archive/`. Legacy CSS and dashboard files retained for archival purposes but not loaded by new research pages. Missing About source replaced with a new page; missing UK gas sources page replaced by a directory of the available original documents.

## Deployment
Create a separate branch (e.g. `charcoal-preview`) in the existing repository, then copy this folder's contents into it. Review diff and links before switching GitHub Pages. The original GitHub Pages build workflow/branch settings were not included in this ZIP; inspect repository Settings > Pages and Actions before switching to static branch deployment. If using static branch publishing, select the reviewed branch and root folder. Do not overwrite the existing main branch or delete its deployment until review. `.nojekyll` enables static assets beginning with underscores. No remote changes have been made.

## Research scope
B6 and Norway results are preserved from source; they were not independently re-estimated. The B6 original report must be read with its corrections. External links not live-verified.

## Coordinated release addendum
The four new summary figures are built from saved B6 results and published Norway statistics. No new underlying model/event study was run. Core local reference checks: `release_docs/local-link-check.json`. The older `QA.json` records prior layout checks, not a fresh rendering of the new pages. See `release_docs/DEPLOYMENT.md`, `PUBLICATION_STANDARD.md`, `POSITIONING_AND_OUTREACH.md` and `INPUTS_NEEDED.md`. Deployment remains a user action; no remote changes were made.
