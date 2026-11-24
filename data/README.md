# Data

## raw/ (downloaded, never modified)

- `VAT-GAP-2025-Tables-of-Country-Chapters.xlsx`: European Commission, VAT gap in Europe: Report 2025. One sheet per country, 2019-2024: VTTL, VAT revenue, compliance gap (EUR and % of VTTL), policy gap.
- `VAT-GAP-2025-Graphs-Report.xlsx`: data behind some figures of the same report. Figure 19 compares the EU-wide gap across report editions 2013-2025 and gives the backcast EU series.
- `VAT-GAP-2025-Tables-Report.xlsx`: the report's tables, including the statistical annex (Tables 197-221). Table 205 is the VAT compliance gap by country, 2000-2024: the series used in Chapter III.

## processed/ (written by scripts in code/, never edited by hand)

- `vat_compliance_gap_2000_2024.csv`, written by `code/01_extract_vat_gap.py`.
  Columns: country (ISO-2 as in the report; EU_average, EU_median), year, gap_pct (% of VTTL, one decimal as published), series (backcast 2000-2018, full_estimate 2019-2023, forecast 2024), flag_limited_reliability (LU, BA, MK, RS).
  Source: sheet "Table 205" of `VAT-GAP-2025-Tables-Report.xlsx`. The script checks every value against Table 205 in the PDF report and the 2019-2023 values against the country sheets; it stops without writing if anything differs. Both checks were tested on deliberately corrupted input.

## manual/ (compiled by hand from cited sources)

Tables that are neither downloaded (`raw/`) nor written by a script (`processed/`). They change only together with a record in METHODOLOGY §4 that says what changed and why.

- `lottery_dates.csv`: one row per EU member state with a national receipt lottery. Sources consulted on 24/11/2026; the check of each source is in the Brief 01 record of METHODOLOGY §4. Columns:
  - `country`: ISO-2 code as in Table 205;
  - `lottery_name`;
  - `start_date`: ISO date, or `YYYY-MM` when only the month is known;
  - `start_basis`: `eligible_purchases` (first day of purchases that count) or `first_draw`;
  - `first_draw`: date of the first draw, if known;
  - `end_date`; `end_basis`: `last_eligible_purchases` or `last_draw`; `end_status`: `ended`, `suspended` or `ongoing`;
  - `t0`: calendar year of the start; `end_year`: last calendar year in operation (empty if ongoing);
  - `in_comparison` (`yes`/`no`) and `exclusion_reason`;
  - `sources`: URLs separated by ` | `; `source_type`: `official`, `press_citing_official` or `secondary`;
  - `notes`.

## Caveats to state in Chapter III

- 2000-2018 values are backcast: levels anchored to the 2019-2023 estimates, year-on-year changes from earlier report editions (report p. 202-203). Not comparable with figures quoted from older reports (e.g. Burger and Schoeman 2021, Wilks et al. 2019).
- Breaks inside the backcast are possible where earlier editions were joined. Example to check before use: Portugal goes from 4.0% (2008) to 15.0% (2009).
- 2024 is a rapid estimate (forecast), not a full estimate.
