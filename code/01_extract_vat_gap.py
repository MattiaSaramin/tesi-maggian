"""Build the country series of the VAT compliance gap (% of VTTL, 2000-2024)
from the European Commission's "VAT gap in Europe: Report 2025".

Primary source : data/raw/VAT-GAP-2025-Tables-Report.xlsx, sheet "Table 205"
Checks         : 1) every value against Table 205 in the PDF report
                    (literature/papers/poniatowski_2025.pdf, Annex I)
                 2) 2019-2023 against the country sheets in
                    data/raw/VAT-GAP-2025-Tables-of-Country-Chapters.xlsx
                 The script stops without writing anything if a check fails.
Output         : data/processed/vat_compliance_gap_2000_2024.csv

Run from the repository root:  python code/01_extract_vat_gap.py
Requires pandas, openpyxl, and pdftotext (poppler) for check 1.
"""
import re
import subprocess
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "data" / "raw" / "VAT-GAP-2025-Tables-Report.xlsx"
COUNTRY = ROOT / "data" / "raw" / "VAT-GAP-2025-Tables-of-Country-Chapters.xlsx"
PDF = ROOT / "literature" / "papers" / "poniatowski_2025.pdf"
OUT = ROOT / "data" / "processed" / "vat_compliance_gap_2000_2024.csv"

YEARS = list(range(2000, 2025))
AGGREGATES = {"EU (average)*": "EU_average", "EU (median)*": "EU_median"}


def series_type(year: int) -> str:
    # As in the table header: backcast 2000-2018, full estimates 2019-2023, forecast 2024.
    if year <= 2018:
        return "backcast"
    if year <= 2023:
        return "full_estimate"
    return "forecast"


def to_pct(cell):
    """Excel stores shares (0.153); missing values are '.' with stray non-breaking spaces."""
    if isinstance(cell, (int, float)):
        return round(cell * 100, 1)
    return None


def read_excel() -> pd.DataFrame:
    raw = pd.read_excel(TABLES, sheet_name="Table 205", header=None)
    header = raw.iloc[1].tolist()
    assert header[1:26] == YEARS, f"unexpected year header: {header}"
    rows = []
    for _, r in raw.iterrows():
        label = r[0]
        if not isinstance(label, str):
            continue
        label = label.strip()
        flagged = label.endswith("**")
        code = AGGREGATES.get(label, label.rstrip("*"))
        if not (re.fullmatch(r"[A-Z]{2}", code) or code in AGGREGATES.values()):
            continue  # section headings such as "EU Member States"
        for year, cell in zip(YEARS, r[1:26]):
            rows.append({"country": code, "year": year, "gap_pct": to_pct(cell),
                         "series": series_type(year),
                         "flag_limited_reliability": flagged})
    return pd.DataFrame(rows)


def read_pdf() -> pd.DataFrame:
    # Codifica esplicita, così non dipende dalla codifica di sistema né da `python -X utf8`.
    # -enc UTF-8: xpdf (il pdftotext di Git) scrive Latin-1 di default. Anche con -enc
    # xpdf 4.00 emette qualche byte non valido fuori dalla tabella: errors="replace"
    # li sostituisce; le righe della Tabella 205 sono ASCII e non cambiano.
    text = subprocess.run(["pdftotext", "-enc", "UTF-8", "-layout", str(PDF), "-"],
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace", check=True).stdout
    # The first occurrence of the title is in the list of tables at the start of the report.
    start = text.rindex("Table 205. VAT compliance gap")
    block = text[start:text.index("Table 206.", start)]
    rows, aggregates = [], []
    for line in block.splitlines():
        tokens = re.findall(r"(-?\d+\.\d%|\.)", line)
        if len(tokens) != len(YEARS):
            continue
        m = re.match(r"\s*([A-Z]{2})", line)
        code = m.group(1) if m else None
        if code in (None, "EU"):
            # Righe UE: senza codice con poppler, con l'etichetta «EU» con xpdf.
            aggregates.append(tokens)
            continue
        rows += pdf_rows(code, tokens)
    if len(aggregates) != len(AGGREGATES):
        sys.exit(f"Table 205 in the PDF: {len(aggregates)} aggregate rows found, "
                 f"{len(AGGREGATES)} expected (EU average, EU median). Nothing written.")
    for code, tokens in zip(AGGREGATES.values(), aggregates):  # average, then median
        rows += pdf_rows(code, tokens)
    return pd.DataFrame(rows)


def pdf_rows(code: str, tokens: list) -> list:
    return [{"country": code, "year": year,
             "gap_pct": None if tok == "." else float(tok.rstrip("%"))}
            for year, tok in zip(YEARS, tokens)]


def check_pdf(df: pd.DataFrame) -> int:
    pdf = read_pdf()
    merged = df.merge(pdf, on=["country", "year"], how="outer",
                      suffixes=("_xlsx", "_pdf"), indicator=True)
    problems = 0
    for _, r in merged.iterrows():
        a, b = r["gap_pct_xlsx"], r["gap_pct_pdf"]
        same = (pd.isna(a) and pd.isna(b)) or (pd.notna(a) and pd.notna(b) and abs(a - b) < 0.05)
        if r["_merge"] != "both" or not same:
            problems += 1
            print(f"PDF MISMATCH {r['country']} {r['year']}: xlsx={a} pdf={b} ({r['_merge']})")
    return problems


def check_country_sheets(df: pd.DataFrame) -> int:
    xl = pd.ExcelFile(COUNTRY)
    problems = 0
    for sheet in xl.sheet_names:
        t = xl.parse(sheet, header=0, index_col=0)
        row = [i for i in t.index if isinstance(i, str) and i.startswith("VAT compliance gap (percent")]
        if not row:
            continue
        for year in range(2019, 2024):
            try:
                ref = round(float(t.loc[row[0], year]) * 100, 1)
            except (TypeError, ValueError):
                continue  # 'X' or blank: nothing to compare
            ours = df.query("country == @sheet and year == @year")["gap_pct"]
            if ours.empty or pd.isna(ours.iloc[0]) or abs(ours.iloc[0] - ref) > 0.05:
                problems += 1
                print(f"COUNTRY-SHEET MISMATCH {sheet} {year}: table205={None if ours.empty else ours.iloc[0]} sheet={ref}")
    return problems


def main() -> None:
    df = read_excel()
    print(f"Table 205 (Excel): {df['country'].nunique()} countries/aggregates x {len(YEARS)} years")
    p1 = check_pdf(df)
    print("Check 1, all values vs PDF:", "OK" if p1 == 0 else f"{p1} mismatches")
    p2 = check_country_sheets(df)
    print("Check 2, 2019-2023 vs country sheets:", "OK" if p2 == 0 else f"{p2} mismatches")
    if p1 or p2:
        sys.exit(1)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Written {OUT.relative_to(ROOT)} ({len(df)} rows)")


if __name__ == "__main__":
    main()
