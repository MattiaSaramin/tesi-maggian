"""Table 1 della tesi: le dodici lotterie degli scontrini nell'UE.

Legge data/manual/lottery_dates.csv e scrive results/tab_eu_lotteries.tex
(threeparttable con tabular e note), incluso in sections/02-receipt-lotteries.tex
con \\input{results/tab_eu_lotteries}. Didascalia e riga \\source stanno nella
sezione, non qui.

Colonne: paese, nome della lotteria, inizio, fine o stato, presenza nel
confronto del capitolo III. Date a livello di mese (P3 di METHODOLOGY §2).
Le due colonne p{} (lotteria, fine o stato) sono allineate a sinistra
(pacchetto array in preamble.tex): giustificate davano spazi larghi.

Uso (dalla radice della repository):
    python code/02_lottery_table.py

Il controllo C6 di scripts/check_thesis.py riesegue lo script con OUT
reindirizzato e confronta il risultato con il file committato: OUT e main()
devono restare.
"""

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "manual" / "lottery_dates.csv"
OUT = ROOT / "results" / "tab_eu_lotteries.tex"

COUNTRY = {
    "MT": "Malta", "SK": "Slovakia", "PT": "Portugal", "RO": "Romania",
    "PL": "Poland", "SI": "Slovenia", "CZ": "Czechia", "EL": "Greece",
    "LT": "Lithuania", "LV": "Latvia", "IT": "Italy", "HR": "Croatia",
}

# Nomi che non si stampano così come sono nel CSV:
# EL in alfabeto greco (T1 non lo stampa): resa inglese del nome ufficiale
# «Πρόγραμμα Δημοσίων Κληρώσεων»; HR: due giochi, date tolte dal nome.
NAME_OVERRIDE = {
    "EL": "Programme of public draws (receipt lottery)",
    "HR": "Bez računa se ne računa; Svaki račun se računa!",
}

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# MT: le fonti danno anni diversi per l'inizio (nota del CSV); la tabella
# scrive il decennio e rimanda alla nota a.
MT_START = r"1990s\tnote{a}"

TEX_SPECIAL = {"&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
               "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}",
               "^": r"\textasciicircum{}", "\\": r"\textbackslash{}"}


def tex(text):
    return "".join(TEX_SPECIAL.get(c, c) for c in text)


def month(date):
    """'2013-09-01', '2013-09' -> 'Sep 2013'; '2024' -> '2024'; '' -> ''."""
    if not date:
        return ""
    parts = date.split("-")
    if len(parts) == 1:
        return parts[0]
    return f"{MONTHS[int(parts[1]) - 1]} {parts[0]}"


def end_cell(row):
    status = row["end_status"]
    if status == "ended":
        return month(row["end_date"])
    if status == "suspended":
        return f"Suspended (last draw {month(row['end_date'])})"
    if status == "ongoing":
        return "Ongoing"
    raise ValueError(f"{row['country']}: end_status sconosciuto '{status}'")


def start_cell(row):
    if row["country"] == "MT":
        return MT_START
    if not row["start_date"]:
        raise ValueError(f"{row['country']}: start_date vuoto")
    return month(row["start_date"])


def build(rows):
    lines = [
        r"% Generato da code/02_lottery_table.py da data/manual/lottery_dates.csv.",
        r"% Non modificare a mano.",
        r"\begin{threeparttable}",
        r"\small",
        r"\begin{tabular}{@{}l>{\raggedright\arraybackslash}p{4.3cm}l>{\raggedright\arraybackslash}p{3.2cm}c@{}}",
        r"\toprule",
        r"Country & Lottery & Start & End or status & In comparison \\",
        r"\midrule",
    ]
    for row in rows:
        code = row["country"]
        name = NAME_OVERRIDE.get(code, row["lottery_name"])
        cells = [COUNTRY[code], tex(name), start_cell(row), end_cell(row),
                 "Yes" if row["in_comparison"] == "yes" else "No"]
        lines.append(" & ".join(cells) + r" \\")
    lines += [
        r"\bottomrule",
        r"\end{tabular}",
        r"\begin{tablenotes}\footnotesize",
        r"\item[a] The sources disagree on the year of introduction; all of them place it before 2000 (see Section~\ref{sec:international}).",
        r"\end{tablenotes}",
        r"\end{threeparttable}",
    ]
    return "\n".join(lines) + "\n"


def main():
    with open(SRC, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 12:
        sys.exit(f"{SRC.name}: {len(rows)} righe, attese 12 (P2 di METHODOLOGY §2)")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(rows), encoding="utf-8", newline="\n")
    print(f"scritto {OUT.relative_to(ROOT).as_posix()} ({len(rows)} righe)")


if __name__ == "__main__":
    main()
