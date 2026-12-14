# Receipt Lotteries as a Tool Against VAT Evasion: Evidence from European Countries

Working title. Bachelor's thesis (Final Thesis) by Mattia Saramin,
Bachelor's Degree Programme in Economics, Markets and Finance, Ca' Foscari
University of Venice. Supervisor: Prof. Valeria Maggian. Planned for the
extraordinary session of April 2027, academic year 2025/2026.

The thesis asks what the literature says about receipt lotteries as a tool
against VAT evasion, and what the VAT gap of EU countries shows before and
after their introduction. Chapter III is a descriptive comparison that stays
close to published studies and makes no causal claims.

## Status

Work in progress. The table of contents was approved by the supervisor on
23 November 2026. The state of each step of the work is in the records of
[METHODOLOGY.md](METHODOLOGY.md), section 4.

## Repository layout

| Path | Contents |
|---|---|
| [main.tex](main.tex) | Main file: only `\input` commands and the two bibliographies |
| [preamble.tex](preamble.tex) | All packages and the page layout |
| [sections/](sections/) | One file per chapter, plus the title page and the statement on the use of AI tools |
| [references.bib](references.bib) | Bibliography exported from Zotero |
| [literature/](literature/) | One reading note per paper, the reading list, the notes on the reference approach of Chapter III, the list of legal sources and the web pages still to add to Zotero |
| [literature/papers/](literature/papers/) | PDFs of the papers; `txt/` holds the text extracted from each PDF |
| [literature/legal/](literature/legal/) | Text of a legal act copied from its official PDF |
| [data/](data/) | `raw/` (downloaded files), `processed/` (script output), `manual/` (tables compiled by hand from cited sources), described in [data/README.md](data/README.md) |
| [code/](code/) | Python scripts that produce the data files and tables used in the text |
| [results/](results/) | Tables written by the scripts in `code/` and included in the chapters |
| [figures/](figures/) | Ca' Foscari logo used on the title page; generated figures also go here |
| [scripts/](scripts/) | `check_thesis.py` (automatic checks) and `style_blocklist.txt` |
| [admin/](admin/) | Correspondence with the supervisor and deadlines |
| [docs/briefs/](docs/briefs/) | One brief per step of the work |
| [.claude/](.claude/) | Settings and hook for Claude Code |
| [METHODOLOGY.md](METHODOLOGY.md) | Rules of the project and records of each step |
| [CLAUDE.md](CLAUDE.md) | Instructions for Claude Code |

Compiling the thesis and running the checks create files that git ignores
(LaTeX auxiliary files, `main.pdf`, the `build/` folder); see
[.gitignore](.gitignore).

## Requirements

- A TeX distribution with pdfLaTeX, BibTeX and latexmk (the build was run
  with TeX Live 2026). The packages are listed in
  [preamble.tex](preamble.tex).
- Python 3. No minimum version is written in the repository; the scripts
  were last run with Python 3.14.10. External packages:
  - pandas
  - openpyxl (read by pandas for the `.xlsx` files)
- `pdftotext` from poppler, for `code/01_extract_vat_gap.py`. Use the one
  that comes with TeX Live: the one that comes with Git is xpdf and the
  script's check against the PDF fails with it. In PowerShell,
  `(Get-Command pdftotext).Source` shows which one runs first.
- Python's UTF-8 mode (`python -X utf8`) for the same script.
- Zotero with Better BibTeX only to change the bibliography. Compiling
  does not need them.

## Building the PDF

From the repository root, in PowerShell:

```powershell
latexmk -pdf -outdir=build main.tex
```

The PDF is `build/main.pdf`. There are two bibliographies, References
and Websites (package multibib), and latexmk runs BibTeX on both. A build
that does not run BibTeX on `web.aux` prints the website citations as "?".

A PDF sent to anyone is `build/main.pdf` after
`python scripts/check_thesis.py --tutto` has passed, copied as
`904394_tesi_<content>.pdf` or `Saramin_tesi_<content>.pdf` (git ignores
both).

## Data and tables

Run the scripts from the repository root, in this order:

```powershell
python -X utf8 code/01_extract_vat_gap.py
python code/02_lottery_table.py
```

1. `code/01_extract_vat_gap.py`:
   `data/raw/VAT-GAP-2025-Tables-Report.xlsx` (sheet "Table 205") →
   `data/processed/vat_compliance_gap_2000_2024.csv`. It checks every value
   against Table 205 in `literature/papers/poniatowski_2025.pdf` and the
   2019-2023 values against
   `data/raw/VAT-GAP-2025-Tables-of-Country-Chapters.xlsx`, and writes
   nothing if a check fails.
2. `code/02_lottery_table.py`: `data/manual/lottery_dates.csv` →
   `results/tab_eu_lotteries.tex` (Table 1, included in
   `sections/02-receipt-lotteries.tex`).

Rules for the data folders:

- `data/raw/` holds the downloaded files and is never modified.
- `data/processed/` and `results/` are written only by the scripts in
  `code/`.
- `data/manual/` changes only together with a record in
  [METHODOLOGY.md](METHODOLOGY.md), section 4.

Sources and columns of each file are described in
[data/README.md](data/README.md).

## Checks

```powershell
python scripts/check_thesis.py
python scripts/check_thesis.py --tutto
```

Without `--tutto`, C6 runs only if `code/`, `data/` or `results/` differ
from the last commit; with `--tutto` it always runs. The script exits with
an error if a blocking check fails.

| Check | What it does | Blocking |
|---|---|---|
| C1 | Every `\cite` key (natbib and multibib variants) exists in `references.bib` | yes |
| C2 | latexmk compiles the thesis into `build/` with no undefined citations or references | yes |
| C3 | Sentences in `sections/` with a digit and no `\cite`, `\act` or `\placeholder` | warning |
| C4 | Dashes and the phrases in `scripts/style_blocklist.txt` in `sections/` | warning |
| C5 | Number of pages and open `\placeholder` items, from the LaTeX log | summary |
| C6 | Runs each script in `code/` into a temporary folder and compares the output with the committed file | yes |
| C7 | Citations with a page number that do not follow a quotation (`\enquote`) in the same sentence; the page of a paraphrase goes in a source comment | warning |

The hook in [.claude/hooks/sensori.py](.claude/hooks/sensori.py) runs only
inside Claude Code. When Claude ends a turn, it runs `check_thesis.py` if
the changes to `sections/`, `preamble.tex`, `main.tex`, `code/` or `data/`
have changed since the last passing run; if a blocking check fails, Claude
cannot end the turn, up to three times on the same changes. Before a shell
command, it asks for confirmation on `git push`, and it refuses a
`git commit` with a `Co-Authored-By` line or with a blocking check failing
on the current changes.

## Bibliography and sources

- `references.bib` is exported automatically from Zotero (Better BibTeX,
  collection "Tesi Maggian") and is never edited by hand.
- Web pages go in the separate Websites list, cited with `\citepweb` or
  `\citetweb`.
- Legal acts are cited in the text only, by article and paragraph, with
  `\act{...}`, and never in the bibliography. Each one is tracked in
  [literature/legal-sources.md](literature/legal-sources.md).
- Reading notes are in [literature/](literature/), one per paper, from
  [literature/_template.md](literature/_template.md).

## How the work is organised

The work proceeds in steps. Each step has a brief in
[docs/briefs/](docs/briefs/) and closes with a record in
[METHODOLOGY.md](METHODOLOGY.md), section 4. METHODOLOGY.md is the
reference for every rule of the project, and [CLAUDE.md](CLAUDE.md) holds
the instructions for Claude Code. The use of AI tools is described in
[sections/00-ai-use.tex](sections/00-ai-use.tex).

## Access and copyright

The repository is private and must stay private. `literature/papers/`
contains PDFs of copyrighted articles, some downloaded from JSTOR with the
author's download stamp on every page. There is no licence file. The data
in `data/raw/` come from the European Commission, *VAT gap in Europe:
Report 2025*; see [data/README.md](data/README.md).
