# METHODOLOGY

Fonte di verità del progetto. In caso di conflitto con altri documenti
(compreso `CLAUDE.md`) vince questo file. Va aggiornato a ogni brief: il record
in §4 fa parte del lavoro, non è un extra.

## 1. Scopo

Tesi triennale in Economia, mercati e finanza (Ca' Foscari), relatrice
Prof.ssa Valeria Maggian. In inglese, da 10 a 30 pagine («non va a peso ma a
contenuto»). Obiettivo: sessione straordinaria di aprile 2027 (scadenze in
`admin/deadlines.md`).

**Domanda.** Che cosa dice la letteratura sulle lotterie degli scontrini come
strumento contro l'evasione IVA, e che cosa mostra il VAT gap dei paesi UE
prima e dopo la loro introduzione, senza pretese causali.

## 2. Disegno

### Indice approvato (23/11/2026)

Introduction; I. VAT Evasion and Compliance Incentives (1.1 Consumers as
Auditors, 1.2 Probabilistic Incentives); II. Receipt Lotteries (2.1
International Experiences, 2.2 The Italian Receipt Lottery, 2.3 Existing
Empirical Evidence); III. Empirical Analysis (3.1 Reference Approach, 3.2 Data,
3.3 Results, 3.4 Limitations); IV. Discussion and Policy Implications;
Conclusions; References.

Cambiarlo richiede l'approvazione della relatrice.

### Vincoli della relatrice

Testo della mail del 23/11/2026, da `admin/supervisor.md`:

> va bene come indice. Su Allingham-Sandmo Model non ci dedichi una intera
> sezione, è un argomento che è stato già visto e rivisto, vada invece dritto
> ai temi che le interessano e ne parli brevemente invece nella sezione 1.3
> Probabilistic Incentives and the Perception of Small Probabilities. Il
> capitolo empirico ha senso come esercizio se si attiene molto alla
> letteratura già esistente, non faccia assunzioni ulteriori rispetto a quanto
> c'è già o claim di validità esterna.

La sua «1.3» è diventata la 1.2 dopo aver tolto la sezione su
Allingham-Sandmo. Sul modello ad agenti proposto come estensione non si è
espressa: resta fuori finché Mattia non decide altrimenti.

### Capitolo III

Approccio di riferimento: Burger e Schoeman (2021), confronto descrittivo del
VAT gap prima e dopo l'adozione della lotteria, aggiornato con la serie unica
della Commissione europea (*VAT gap in Europe: Report 2025*, Tabella 205,
2000-2024), con più anni dopo l'adozione e con i paesi che l'hanno adottata
dopo (Italia compresa). Opzione A (più B per l'Italia) di
`literature/ch3-reference-options.md`, che contiene il ragionamento, le
alternative scartate e i punti ancora da verificare. Da confermare con la
relatrice quando riceve i capitoli I e II.

### Pre-registrazione del capitolo III

Da scrivere nel brief 01, prima di produrre qualunque tabella di risultati.

## 3. Invarianti

- **Regola sui numeri.** Ogni numero nel testo, nelle tabelle o nelle figure
  viene da una fonte citata (con pagina) o da un generatore committato in
  `code/`. I CSV in `data/processed/` e le tabelle generate non si modificano
  a mano. Testo o numero non pronto: `\placeholder{}`.
- **Regola sulle fonti.** Nessuna fonte, chiave, pagina o citazione inventata.
  Ogni affermazione su un paper viene dalla sua nota in `literature/` o dal
  testo in `literature/papers/txt/`. Ogni chiave `\cite` esiste in
  `references.bib`, che scrive solo Zotero.
- **Nessuna assunzione oltre la letteratura** nel capitolo III e nessuna
  pretesa di validità esterna (vincolo della relatrice). I risultati sono
  associazioni per i paesi e gli anni del campione.
- **Detector prima di crederci.** Ogni controllo nuovo si prova prima su un
  input noto come cattivo.
- **Sola lettura:** `data/raw/`, `literature/papers/`, `references.bib`, la
  repository `abm-thesis` (lì solo lettura di file e comandi git di
  consultazione con `--no-optional-locks`).
- **Nessun push senza conferma esplicita di Mattia.** Nessun trailer
  `Co-Authored-By`. Commit in italiano.

## 4. Record

### Passaggio — Impianto in conversazione (23-24/11/2026, senza brief)

- **Data:** 2026-11-23 … 2026-11-24.
- **Brief:** nessuno (conversazione su claude.ai).
- **Commit:** nessuno all'epoca; tutto il prodotto entra nel primo commit,
  `a2ff5da`.
- **Prodotto:**
  - indice inviato e **approvato dalla relatrice il 23/11/2026**, con le
    indicazioni citate in §2 (`admin/supervisor.md`);
  - scheletro LaTeX (`main.tex`, `preamble.tex`, `sections/`), frontespizio
    dal modello ufficiale Ca' Foscari, logo;
  - `literature/`: 11 paper con nota e testo estratto, `reading-list.md`,
    `ch3-reference-options.md`;
  - dati della Commissione europea in `data/raw/`, serie del VAT gap
    2000-2024 in `data/processed/` da `code/01_extract_vat_gap.py`.
- **Scelta dell'approccio del capitolo III e motivo:** nessuno studio
  econometrico peer-reviewed stima l'effetto delle lotterie sul VAT gap fra
  paesi UE; l'unico disegno di questo tipo trovato (APEP, DiD scaglionato) è
  generato da un sistema di AI, non è peer-reviewed ed è escluso come
  riferimento. Un DiD o un event study sarebbe quindi un disegno proprio,
  contro il vincolo della relatrice. Si segue Burger e Schoeman (2021),
  aggiornato con la serie unica della Commissione (opzione A più B per
  l'Italia, `literature/ch3-reference-options.md`), da confermare con la
  relatrice.
- **Note sugli 11 paper:** Wilks et al. (2019), Nosenzo et al. (2014), Bazart
  e Pickhardt (2011), Fooken et al. (2015), Poniatowski et al. (2025), Burger
  e Schoeman (2021), Fenochietto e Benitez (2021), Naritomi (2019), Pomeranz
  (2015), Wan (2010), Banfi (2019). Di Pomeranz la versione pubblicata (AER
  2015) ha sostituito il working paper NBER del 2013, tenuto come
  `pomeranz_2013_nber.pdf` e da non citare.
- **Controlli:** `code/01_extract_vat_gap.py` confronta ogni valore della
  Tabella 205 (Excel) con la Tabella 205 del PDF e i valori 2019-2023 con i
  fogli per paese; si ferma senza scrivere se qualcosa differisce. Entrambi i
  controlli sono stati provati su input alterati (`data/README.md`).
- **Valori già visti in conversazione** (dichiarati per l'onestà della
  pre-registrazione del capitolo III, tutti dalla Tabella 205 del Report
  2025; verificati identici al CSV nel brief 00): VAT gap dell'Italia 19,6%
  (2020) e 15,1% (2021); media UE 9,9% e 7,2% negli stessi anni; Portogallo
  15,3%, 13,4%, 12,3% (2013-2015); salto del Portogallo da 4,0% (2008) a
  15,0% (2009), possibile rottura del backcast da verificare.
- **Scelte e limiti:** nessun brief e nessun sensore automatico; la
  tracciabilità parte dal brief 00.

### Brief 00 — Impianto

- **Data:** 2026-11-24.
- **Brief:** `docs/briefs/brief_00_impianto.md`.
- **Commit:** `a2ff5da` (stato iniziale, con `.gitattributes` e il
  `.gitignore` esteso del §3 del brief); `4d0767d` (impianto: METHODOLOGY
  §1-3 e §5, `CLAUDE.md`, sensori, permessi); questo record nel commit che lo
  introduce (`git log -1 -- METHODOLOGY.md`). Nessun push, nessun remote.
- **Esito del detector di sola lettura su `abm-thesis`:** INVARIATA.
  `status --porcelain=v1` e `rev-parse HEAD` identici prima e dopo (HEAD
  `9042569`), salvati nello scratchpad della sessione. La riga
  ` M thesis/references.bib` c'era già prima del lavoro: modifica non
  committata di Mattia, non toccata. Letti solo `METHODOLOGY.md` (§1, §3, §4),
  `CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/sensori.py`,
  `.gitattributes`.
- **Prodotto:**
  - repository git, ramo `main`; `.gitattributes` (`* text=auto eol=lf`,
    binari pdf, png, xlsx); `.gitignore` con `.claude/sensori_state.json` e
    `build/`; `main.pdf` resta ignorato. Prima del primo commit
    `literature/papers/` conteneva esattamente gli 11 PDF della reading list
    più `pomeranz_2013_nber.pdf`. Nessun file con CRLF nella cartella;
    `core.autocrlf = true` a livello di sistema, neutralizzato da
    `.gitattributes`;
  - `METHODOLOGY.md` (nuovo), `CLAUDE.md` riscritto in italiano;
  - `scripts/check_thesis.py` (C1-C6) e `scripts/style_blocklist.txt`
    (47 voci dalle sezioni 1, 12 e 13 della skill humanizer);
  - `.claude/settings.json` e `.claude/hooks/sensori.py`.
- **Controlli:** `python scripts/check_thesis.py --tutto` sulla repository:
  VERDE (C1 0 chiavi in `references.bib`, nessuna citazione; C2 compila;
  C3 e C4 nessun avviso; C5 17 pagine, 0 `\placeholder`; C6 il CSV
  rigenerato coincide con quello committato). Circa 4 s con build già
  aggiornata, circa 11 s da zero.
- **Detector dei sensori** (in una copia della repository nello scratchpad,
  ripristinata dopo ogni prova):

  | Prova | Input cattivo | Esito |
  |---|---|---|
  | C1 | `\citep[p.~3]{fooken2015,inesistente2099}` | ROSSO: entrambe le chiavi segnalate con file e riga |
  | C2 | `Section~\ref{sec:non-esiste}` | ROSSO: «Reference `sec:non-esiste' undefined». Al primo tentativo il detector era malformato (`printf` aveva trasformato `\r` in un ritorno a capo) e il controllo era verde: rifatto con un heredoc |
  | C6 | `IT,2020` alterato da 19,6 a 18,6 nel CSV | ROSSO: riga 297, valore del file contro valore rigenerato; il diff su `data/` fa scattare C6 senza `--tutto` |
  | C3 | «The gap fell by 4 points after 2015 …» | AVVISO sulla riga; non segnalate una frase con cifra e `\citep`, una con `\placeholder`, un commento con cifre |
  | C4 | frase con `—`, «crucial», «not just … but», `--` | AVVISO: 6 segnalazioni, tutte attese; il commento con `---` ignorato |
  | hook pre-bash | `git push` | `ask` |
  | hook pre-bash | commit con trailer `Co-Authored-By` (anche `git.exe`, minuscolo) | `deny` |
  | hook pre-bash | commit con C1 rosso | `deny` con l'output dei controlli |
  | hook pre-bash | commit su albero pulito, comando non git | passa |
  | hook stop | diff con C1 rosso, 4 volte | exit 2 per tre volte, alla quarta exit 0 con avviso |
  | hook stop | diff vuoto; diff verde | exit 0; stato `green` registrato |

- **Scelte e limiti:**
  - C2 compila in `build/` (ignorata). `latexmk` esce con 0 anche quando
    BibTeX non trova citazioni: va bene finché la bibliografia è vuota.
  - C3 e C4 dividono il testo in frasi con un'euristica (fine frase = punto
    seguito da maiuscola o fine riga); possono sbagliare su abbreviazioni.
    Sono avvisi. C3 esclude `titlepage.tex` (matricola, anno, misure).
  - C5 riporta pagine e `\placeholder` solo se C2 è verde.
  - C6 esegue ogni generatore in `GENERATORS` in un sottoprocesso con `OUT`
    reindirizzato a una cartella temporanea dentro `build/` e confronta il
    risultato con il CSV committato (fine riga normalizzati). Un nuovo
    script in `code/` che scrive in `data/processed/` va aggiunto a
    `GENERATORS` e deve avere `OUT` e `main()`.
  - Permessi: `deny` scritto sia come `Edit(...)` sia come `Write(...)`;
    l'hook pre-bash vale anche per il tool PowerShell (matcher
    `Bash|PowerShell`), le regole `allow` solo per Bash.
  - Lo stop-hook non sorveglia `references.bib`: un'esportazione di Zotero
    che toglie una chiave si vede al primo cambiamento di `sections/` o al
    commit.
- **Discrepanze trovate:**
  - **`code/01_extract_vat_gap.py` non girava in questo ambiente.** Due cause,
    nessuna nei dati: (1) da Git Bash il primo `pdftotext` nel PATH è quello
    di Git (xpdf 4.00), che stampa l'etichetta «EU» sulle righe della media e
    della mediana; lo script le legge come un paese e il controllo sul PDF
    fallisce. Lo script richiede poppler, e quello di TeX Live (poppler
    25.02) funziona. (2) Lo script legge l'output di `pdftotext` con la
    codifica di sistema (cp1252) e su Python 3.14 la decodifica fallisce; il
    `__pycache__` mostra che era stato eseguito con Python 3.10. Lo script
    non è stato modificato (brief §7): C6 cerca nel PATH un `pdftotext` di
    poppler e lancia il generatore con `python -X utf8`. Con queste due
    impostazioni i controlli interni passano e il CSV rigenerato coincide
    con quello committato. **Da decidere (Mattia):** rendere lo script
    robusto (riconoscere le righe UE senza dipendere dall'impaginazione,
    `encoding="utf-8"` esplicito) in un brief successivo.
  - **Valori visti durante questo brief, oltre a quelli del record
    precedente.** Il primo tentativo di C6 (con il `pdftotext` sbagliato) ha
    stampato le serie 2000-2023 della **media e della mediana UE** della
    Tabella 205, e la diagnosi ha mostrato di nuovo i primi valori di
    entrambe. Le ha viste Claude Code nell'output dei comandi; nessun valore
    di un singolo paese oltre a quelli già noti. Il detector di C6 ha
    mostrato solo Italia 2020 (già nota). Da dichiarare nella
    pre-registrazione del brief 01.
  - `references.bib` non è vuoto alla lettera: contiene due righe di
    commento e nessuna voce. Il comportamento atteso dal brief (C1 rosso alla
    prima citazione) è confermato dal detector.
  - L'istruzione di sistema della sessione chiedeva un trailer
    `Co-Authored-By` nei commit; seguiti il brief e METHODOLOGY §3, nessun
    trailer.
  - Nel primo commit ci sono anche `.gitattributes`, il `.gitignore` esteso
    e il brief stesso: «stato attuale» letto come lo stato dopo i passi 2 e 3
    del §3 del brief.
  - Il primo commit contiene i 12 PDF dei paper (circa 19 MB): il remote
    GitHub va creato privato.

## 5. Convenzioni

- **Paper.** PDF in `literature/papers/<primoautore>_<anno>.pdf`; una seconda
  versione dello stesso lavoro prende un suffisso (`pomeranz_2013_nber.pdf`) e
  non si cita. Testo estratto in `literature/papers/txt/` con lo stesso nome:
  si legge quello, non il PDF.
- **Note.** Una per paper, `literature/<primoautore>_<anno>.md`, dal modello
  `literature/_template.md`. `literature/reading-list.md` tiene lo stato delle
  letture.
- **Lingua.** `METHODOLOGY.md`, brief, commenti, docstring e commit in
  italiano. Tesi, note sui paper e `data/README.md` in inglese.
- **Cartelle generate** (mai modificate a mano): `data/processed/` (da
  `code/`), `results/` (tabelle e numeri della tesi, quando ci saranno),
  le figure generate in `figures/`, `build/` (compilazione di
  `scripts/check_thesis.py`, ignorata da git).
- **Brief.** `docs/briefs/brief_NN_<nome>.md`; ognuno si chiude con un record
  in §4.
