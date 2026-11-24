# Bachelor's thesis: receipt lotteries and VAT evasion

Mattia Saramin (student ID 904394), Bachelor's Degree Programme in Economics,
Markets and Finance, Ca' Foscari University of Venice. Supervisor: Prof.ssa Valeria Maggian
(Public Economics; behavioural and experimental economics).

Working title: *Receipt Lotteries as a Tool Against VAT Evasion: Evidence from
European Countries*. The thesis is written in English. Mattia speaks to you in
Italian.

Target: extraordinary session of April 2027. Length 10 to 30 pages; the
supervisor judges content, not length. Deadlines are in `admin/deadlines.md`.

## Supervisor constraints (from her email of 23/11/2026, full text in `admin/supervisor.md`)

1. Allingham-Sandmo gets no section of its own. It appears only as a short
   opening in Section 1.2, which then moves straight to the behavioural topics.
2. Chapter III is an exercise that sticks closely to existing literature. It
   reuses the data and method of one or two published studies. No assumptions
   beyond what those studies make, and no claims of external validity. Results
   are associations for the countries and years in the sample.
3. She did not comment on the agent-based extension. Leave it out unless Mattia
   decides otherwise.

When a request conflicts with these constraints, say so before doing it.

## Approved structure

Introduction; I. VAT Evasion and Compliance Incentives (1.1 Consumers as
Auditors, 1.2 Probabilistic Incentives); II. Receipt Lotteries (2.1
International Experiences, 2.2 The Italian Receipt Lottery, 2.3 Existing
Empirical Evidence); III. Empirical Analysis (3.1 Reference Approach, 3.2 Data,
3.3 Results, 3.4 Limitations); IV. Discussion and Policy Implications;
Conclusions; References. Changing this structure needs the supervisor's
approval.

## Repository layout

- `main.tex`: only `\input` lines and the bare minimum. Do not add packages here.
- `preamble.tex`: every package and layout setting.
- `sections/`: one file per chapter, plus `titlepage.tex`.
- `references.bib`: auto-exported by Zotero (Better BibTeX). Never edit it.
- `literature/`: one Markdown note per paper, from `_template.md`;
  `reading-list.md` tracks what is read. PDFs in `literature/papers/`,
  extracted text in `literature/papers/txt/` (read the text, not the PDFs).
- `data/raw/`: downloaded files, never modified. `data/processed/`: script output.
- `code/`: Python scripts that build every table, figure and number in the text.
- `figures/`: generated figures and the Ca' Foscari logo (`UNIVE_eng.png`).
- `admin/`: supervisor correspondence and deadlines.

## Formatting (Department of Economics guide + official Ca' Foscari template)

Title page and logo come from the official Ca' Foscari LaTeX template, a copy
of which is in `../abm-thesis/thesis/CaFoscariUniversityofVenice-ThesisTemplateLatex/`
(read only, never modify that repository). Layout follows the Department guide
and is already set in `preamble.tex`: margins, 12 pt Times, 1.5 spacing, Roman
chapter numbers, chapters on odd pages, page numbers bottom centre. When writing:

- Tables and figures: descriptive caption, a `\source{...}` line, reference
  years and units for numeric data. Refer to them as "Table 1", never "the
  table below".
- Citations are author-year (natbib, `apalike` as in the template): `\citet{key}` for "Author (2019) shows",
  `\citep{key}` at the end of the sentence or paragraph for indirect references,
  `\citep[p.~20]{key}` for direct quotes. Footnotes only for explanations,
  never for plain references.
- Legal sources by article and paragraph (e.g. art. 2447-bis, co. 1, lett. a), c.c.).
- Websites consulted go in a separate "Websites" list (to set up when the
  first one is needed).

## Rules

- Never invent a source, a citation key, a page number or a quote. Every
  `\cite` key must exist in `references.bib`. If a source is missing, tell
  Mattia to add it in Zotero instead of writing the entry yourself.
- Claims about a paper come from its note in `literature/` or from the PDF.
  If the note does not cover the claim, read the paper or ask.
- Every number in the text comes from a script in `code/` or from a cited
  source. Never type a computed number by hand. Text or numbers not ready
  yet go in `\placeholder{...}`; `grep PLACEHOLDER main.log` lists them.
- Write plain academic English. Before handing over prose, check it with the
  humanizer skill: no em dashes, no "not X but Y", no inflated wording.
- Mattia decides what goes into the thesis. Draft, propose and point out
  problems; do not rewrite approved sections without being asked.

## Build

`latexmk -pdf main.tex`, or compile on Overleaf (pdfLaTeX, BibTeX).

## Current status

- 23/11/2026: index approved by the supervisor.
- 24/11/2026: notes written for the 11 papers in `literature/papers/` (one `.md` per paper in `literature/`; extracted text in `literature/papers/txt/`, read those instead of the PDFs). Reference approach for Chapter III chosen: Burger and Schoeman (2021), updated with the single-vintage EC series (see `literature/ch3-reference-options.md`), to confirm with the supervisor.
- 24/11/2026: EC VAT gap data in `data/raw/`; country series 2000-2024 (Table 205, Excel) built and cross-checked against the PDF by `code/01_extract_vat_gap.py` (see `data/README.md`).
- Next: draft Chapters I and II.
