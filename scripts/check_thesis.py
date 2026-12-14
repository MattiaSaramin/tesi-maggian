"""Sensori della tesi: controlli sul sorgente LaTeX, sulla compilazione e sui dati.

Uso (dalla radice della repository):
    python scripts/check_thesis.py            # C6 solo se code/ o data/ sono cambiati
    python scripts/check_thesis.py --tutto    # C6 sempre

Controlli (METHODOLOGY §3, brief 00 §5.2):
    C1  ogni chiave di \\cite, \\citet, \\citep (varianti natbib e varianti
        «web» di multibib) esiste in references.bib                  bloccante
    C2  latexmk compila (build in build/, ignorata da git) senza citazioni o
        riferimenti non definiti                                     bloccante
    C3  numeri scritti a mano in sections/*.tex: frase con una cifra senza
        \\cite, \\act né \\placeholder                                avviso
    C4  stile: lineette e voci di scripts/style_blocklist.txt        avviso
    C5  pagine del PDF e \\placeholder aperti (dal log)               riepilogo
    C6  se code/ o data/ sono cambiati rispetto a HEAD: rigenera ogni CSV
        in una cartella temporanea e lo confronta con quello in
        data/processed/                                              bloccante
    C7  pagine nelle citazioni in sections/*.tex: citazione con «p.» o
        «pp.» nell'opzione senza un \\enquote prima di lei nella stessa
        frase (stessa segmentazione di C3). La pagina va stampata solo
        nelle citazioni letterali; nelle altre sta nel commento
        «% <chiave> p. N» a fine riga (METHODOLOGY §5, brief 05a)    avviso

Codice di uscita: 0 se tutti i controlli bloccanti sono verdi, 1 altrimenti.
"""

import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ROOT / "sections"
BIB = ROOT / "references.bib"
BLOCKLIST = ROOT / "scripts" / "style_blocklist.txt"
BUILD = ROOT / "build"
LOG = BUILD / "main.log"

# C3 non guarda il frontespizio: matricola, anno accademico e misure di
# impaginazione non sono numeri della tesi.
C3_EXCLUDED = {"titlepage.tex"}

# C6: generatore -> CSV committato. Ogni nuovo script in code/ che scrive in
# data/processed/ va aggiunto qui. Il generatore deve avere una costante
# globale OUT (percorso di uscita) e una funzione main().
GENERATORS = [
    ("code/01_extract_vat_gap.py", "data/processed/vat_compliance_gap_2000_2024.csv"),
    ("code/02_lottery_table.py", "results/tab_eu_lotteries.tex"),
]
C6_WATCHED = ["code", "data", "results"]

# Varianti natbib e, con il suffisso «web», quelle che multibib definisce per
# l'elenco Websites (\citepweb, \citetweb, \citeweb, \citealpweb, \citealtweb,
# \nociteweb; vedi preamble.tex). Il suffisso precede l'eventuale asterisco.
CITE = re.compile(
    r"\\(?:cite|citet|citep|citealt|citealp|citeauthor|citeyear|citeyearpar|nocite)"
    r"(?:web)?\*?"
    r"((?:\s*\[[^\]]*\]){0,2})\s*\{([^}]*)\}")
COMMENT = re.compile(r"(?<!\\)%.*$")


# --- utilità -----------------------------------------------------------------

def strip_comment(line):
    return COMMENT.sub("", line)


def tex_files():
    files = sorted(SECTIONS.glob("*.tex"))
    files += [p for p in (ROOT / "main.tex", ROOT / "preamble.tex") if p.exists()]
    return files


def rel(path):
    return path.relative_to(ROOT).as_posix()


def sentences(path):
    """Divide un file .tex (commenti tolti) in frasi. Restituisce (riga, testo).

    Una frase finisce con . ? ! seguiti da spazio e maiuscola o da fine riga,
    con una riga vuota, oppure attorno a un comando di sezione o di ambiente.
    È un'approssimazione: basta per degli avvisi."""
    out, buf, start = [], [], None

    def close():
        nonlocal buf, start
        text = " ".join(buf).strip()
        if text:
            out.append((start, text))
        buf, start = [], None

    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = strip_comment(raw).strip()
        if not line:
            close()
            continue
        if re.match(r"\\(chapter|section|subsection|paragraph|begin|end|label|input|caption)\b", line):
            close()
            out.append((n, line))
            continue
        pos = 0
        for m in re.finditer(r"[.?!](?=\s+[A-Z\\(]|\s*$)", line):
            piece = line[pos:m.end()]
            if start is None:
                start = n
            buf.append(piece)
            close()
            pos = m.end()
        rest = line[pos:].strip()
        if rest:
            if start is None:
                start = n
            buf.append(rest)
    close()
    return out


# --- C1 ----------------------------------------------------------------------

def bib_keys():
    text = BIB.read_text(encoding="utf-8") if BIB.exists() else ""
    keys = set()
    for m in re.finditer(r"@\s*(\w+)\s*[{(]\s*([^,\s]+)\s*,", text):
        if m.group(1).lower() not in {"comment", "string", "preamble"}:
            keys.add(m.group(2))
    return keys


def c1():
    keys = bib_keys()
    missing = []
    for path in tex_files():
        for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for m in CITE.finditer(strip_comment(raw)):
                for key in (k.strip() for k in m.group(2).split(",")):
                    if key and key not in keys:
                        missing.append(f"{rel(path)}:{n}: chiave '{key}' assente da references.bib")
    return not missing, missing, f"{len(keys)} chiavi in references.bib"


# --- C2 e C5 -----------------------------------------------------------------

UNDEFINED = re.compile(
    r"(Citation|Reference) `([^']*)' (?:on page \S+ )?undefined"
    r"|There were undefined (references|citations)")


def c2():
    cmd = ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
           "-outdir=build", "main.tex"]
    try:
        out = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                             encoding="utf-8", errors="replace", timeout=150)
    except FileNotFoundError:
        return False, ["latexmk non trovato nel PATH"], ""
    except subprocess.TimeoutExpired:
        return False, ["latexmk oltre 150 s"], ""
    problems = []
    if out.returncode != 0:
        tail = (out.stdout + out.stderr).strip().splitlines()[-15:]
        problems.append(f"latexmk uscito con codice {out.returncode}")
        problems += ["  " + t for t in tail]
    log = LOG.read_text(encoding="utf-8", errors="replace") if LOG.exists() else ""
    seen = set()
    for m in UNDEFINED.finditer(log):
        msg = m.group(0)
        if msg not in seen:
            seen.add(msg)
            problems.append(f"log: {msg}")
    return not problems, problems, "build/main.pdf"


def c5(built):
    if not built or not LOG.exists():
        return "non disponibile (compilazione non riuscita)"
    log = LOG.read_text(encoding="utf-8", errors="replace")
    pages = re.search(r"Output written on \S+ \((\d+) pages?", log)
    holders = re.findall(r"^PLACEHOLDER: (.*)$", log, re.M)
    pages = pages.group(1) if pages else "?"
    return f"{pages} pagine, {len(holders)} \\placeholder aperti"


# --- C3 ----------------------------------------------------------------------

def c3_clean(text):
    text = re.sub(r"\\(label|ref|eqref|pageref|autoref|cref|Cref)\{[^}]*\}", "", text)
    text = CITE.sub(lambda m: "\\cite{" + m.group(2) + "}", text)  # via le opzioni [p.~20]
    text = re.sub(r"\\input\{results/[^}]*\}", "", text)
    text = re.sub(r"\\(begin|end)\{[^}]*\}(\[[^\]]*\])?", "", text)
    text = re.sub(r"\b\d+(\.\d+)?\s*(mm|cm|pt|em|ex|in)\b", "", text)  # misure
    return text


def c3():
    warnings = []
    for path in sorted(SECTIONS.glob("*.tex")):
        if path.name in C3_EXCLUDED:
            continue
        for n, sent in sentences(path):
            if sent.lstrip().startswith("\\input{results/"):
                continue
            clean = c3_clean(sent)
            if not re.search(r"\d", clean):
                continue
            # \act{...} (atto normativo citato per articolo e comma) vale come fonte.
            if re.search(r"\\cite|\\placeholder|\\act\{", clean):
                continue
            warnings.append(f"{rel(path)}:{n}: {sent[:100]}")
    return warnings


# --- C4 ----------------------------------------------------------------------

def blocklist():
    if not BLOCKLIST.exists():
        return []
    pats = []
    for raw in BLOCKLIST.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line and not line.startswith("#"):
            pats.append(re.compile(line, re.I))
    return pats


DASHES = re.compile(r"—|–|-{2,}")


def c4():
    warnings = []
    pats = blocklist()
    for path in sorted(SECTIONS.glob("*.tex")):
        for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            line = CITE.sub("", strip_comment(raw))
            for m in DASHES.finditer(line):
                warnings.append(f"{rel(path)}:{n}: lineetta '{m.group(0)}'")
        for n, sent in sentences(path):
            text = CITE.sub("", sent)
            for p in pats:
                m = p.search(text)
                if m:
                    warnings.append(f"{rel(path)}:{n}: '{m.group(0)}' (blocklist: {p.pattern})")
    return warnings, len(pats)


# --- C7 ----------------------------------------------------------------------

PAGE = re.compile(r"\bpp?\.")


def c7():
    """Citazioni con pagina che non seguono un \\enquote nella stessa frase.

    Le frasi sono quelle di sentences(), quindi i commenti (dove stanno le
    pagine delle parafrasi) sono già tolti. Limite: una tabella scritta nel
    testo è una frase sola, e un \\enquote in una cella copre le citazioni
    delle celle successive."""
    warnings = []
    for path in sorted(SECTIONS.glob("*.tex")):
        for n, sent in sentences(path):
            for m in CITE.finditer(sent):
                if m.group(1) and PAGE.search(m.group(1)) and "\\enquote" not in sent[:m.start()]:
                    warnings.append(f"{rel(path)}:{n}: {m.group(0)} senza \\enquote prima, nella frase")
    return warnings


# --- C6 ----------------------------------------------------------------------

def git_changed(paths):
    """True se i percorsi differiscono da HEAD o contengono file nuovi.
    Fuori da una repository git (o senza HEAD) risponde True."""
    try:
        diff = subprocess.run(["git", "--no-optional-locks", "diff", "HEAD", "--quiet", "--", *paths],
                              cwd=ROOT, capture_output=True)
        if diff.returncode not in (0, 1):
            return True
        new = subprocess.run(["git", "--no-optional-locks", "ls-files", "--others",
                              "--exclude-standard", "--", *paths],
                             cwd=ROOT, capture_output=True, text=True)
        names = [n for n in new.stdout.splitlines() if "__pycache__" not in n]
        return diff.returncode == 1 or bool(names)
    except FileNotFoundError:
        return True


def normalized(path):
    return path.read_bytes().replace(b"\r\n", b"\n")


def poppler_dir():
    """Cartella del primo pdftotext di poppler nel PATH, o None.

    01_extract_vat_gap.py richiede poppler. Da Git Bash il primo pdftotext nel
    PATH è quello di Git (xpdf 4.00), che stampa l'etichetta «EU» sulle righe
    della media e della mediana UE nella Tabella 205: lo script le scambia per
    un paese e il suo controllo sul PDF fallisce (brief 00, record)."""
    seen = set()
    for d in os.environ.get("PATH", "").split(os.pathsep):
        for name in ("pdftotext.exe", "pdftotext"):
            exe = Path(d) / name
            if not exe.is_file() or exe in seen:
                continue
            seen.add(exe)
            try:
                v = subprocess.run([str(exe), "-v"], capture_output=True, text=True, timeout=10)
            except (OSError, subprocess.TimeoutExpired):
                continue
            if "poppler" in (v.stdout + v.stderr).lower():
                return str(exe.parent)
    return None


def c6(force):
    if not force and not git_changed(C6_WATCHED):
        return True, [], "saltato: code/ e data/ invariati rispetto a HEAD"
    pdir = poppler_dir()
    if pdir is None:
        return False, ["pdftotext di poppler non trovato nel PATH (serve a code/01_extract_vat_gap.py)"], ""
    return c6_run(dict(os.environ, PATH=pdir + os.pathsep + os.environ.get("PATH", ""),
                       PYTHONDONTWRITEBYTECODE="1"))


# Esegue un generatore con OUT reindirizzato. -X utf8: i generatori leggono
# l'output di pdftotext con text=True, che senza modo UTF-8 usa cp1252 su
# Windows e fallisce sui caratteri del report (brief 00, record).
WRAPPER = """
import importlib.util, sys
from pathlib import Path
spec = importlib.util.spec_from_file_location("gen", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
mod.OUT = Path(sys.argv[2])
mod.main()
"""


def c6_run(env):
    problems = []
    for script, csv in GENERATORS:
        # La cartella temporanea sta in build/ (ignorata da git): il generatore
        # stampa OUT relativo alla radice, quindi OUT deve stare sotto ROOT.
        BUILD.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=BUILD) as tmp:
            out = Path(tmp) / Path(csv).name
            run = subprocess.run([sys.executable, "-X", "utf8", "-c", WRAPPER, str(ROOT / script), str(out)],
                                 cwd=ROOT, env=env, capture_output=True, text=True,
                                 encoding="utf-8", errors="replace", timeout=120)
            if run.returncode != 0:
                tail = (run.stdout + run.stderr).strip().splitlines()[-8:]
                problems.append(f"{script}: fallisce (exit {run.returncode}); ultime righe:")
                problems += ["  " + t for t in tail]
                continue
            if not out.exists():
                problems.append(f"{script}: non ha scritto l'output atteso")
                continue
            committed = ROOT / csv
            if not committed.exists():
                problems.append(f"{csv}: manca")
            elif normalized(out) != normalized(committed):
                a = normalized(out).decode().splitlines()
                b = normalized(committed).decode().splitlines()
                diffs = [i for i in range(max(len(a), len(b)))
                         if i >= len(a) or i >= len(b) or a[i] != b[i]]
                problems.append(f"{csv}: diverso da quanto rigenera {script} "
                                f"({len(diffs)} righe, prima alla riga {diffs[0] + 1})")
                for i in diffs[:5]:
                    problems.append(f"  riga {i + 1}: file '{b[i] if i < len(b) else ''}' "
                                    f"rigenerato '{a[i] if i < len(a) else ''}'")
    return not problems, problems, f"{len(GENERATORS)} generatori rieseguiti"


# --- main --------------------------------------------------------------------

def report(code, label, ok, lines, note):
    state = "OK" if ok else "ROSSO"
    print(f"{code} {label}: {state}" + (f" ({note})" if note else ""))
    for line in lines:
        print(f"    {line}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tutto", action="store_true", help="esegue C6 anche senza modifiche")
    args = ap.parse_args()
    # Su Windows stdout è cp1252 quando è in pipe: le lineette di C4 uscirebbero
    # illeggibili per l'hook, che legge in UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    blocking_ok = True
    ok, lines, note = c1()
    report("C1", "chiavi di citazione", ok, lines, note)
    blocking_ok &= ok

    ok2, lines, note = c2()
    report("C2", "compilazione", ok2, lines, note)
    blocking_ok &= ok2

    w3 = c3()
    print(f"C3 numeri senza fonte: {'nessuno' if not w3 else f'AVVISO, {len(w3)}'}")
    for line in w3:
        print(f"    {line}")

    w4, npat = c4()
    print(f"C4 stile ({npat} voci in blocklist): {'nessun avviso' if not w4 else f'AVVISO, {len(w4)}'}")
    for line in w4:
        print(f"    {line}")

    w7 = c7()
    print(f"C7 pagine fuori dalle citazioni letterali: {'nessuna' if not w7 else f'AVVISO, {len(w7)}'}")
    for line in w7:
        print(f"    {line}")

    print(f"C5 riepilogo: {c5(ok2)}")

    ok, lines, note = c6(args.tutto)
    report("C6", "dati rigenerati", ok, lines, note)
    blocking_ok &= ok

    print("ESITO:", "VERDE" if blocking_ok else "ROSSO (controlli bloccanti falliti)")
    return 0 if blocking_ok else 1


if __name__ == "__main__":
    sys.exit(main())
