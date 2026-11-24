# Brief 00 — Impianto: git, METHODOLOGY, harness

**Tipo:** impianto del progetto. Nessun testo della tesi, nessun numero nuovo.
**Repository di lavoro:** questa cartella (`Tesi`), che diventa una repository git con questo brief.
**Repository consultabile:** `../../../abm-thesis` (cioè `C:\Users\recursivechaos\Documents\abm-thesis`), in **sola lettura assoluta** (§2).
**Stop:** commit locali, nessun push (§9).

---

## 1. Contesto

La tesi con la Prof.ssa Maggian (lotterie degli scontrini ed evasione IVA) è stata impostata in conversazione su Claude.ai il 23 e 24/11/2026, senza brief. Esistono già, non tracciati da git:

- scheletro LaTeX (`main.tex`, `preamble.tex`, `sections/`, frontespizio dal modello ufficiale di Ca' Foscari, logo in `figures/UNIVE_eng.png`);
- `CLAUDE.md`, `admin/` (corrispondenza con Maggian, scadenze);
- `literature/`: 11 PDF in `papers/`, testo estratto in `papers/txt/`, una nota per paper, `reading-list.md`, `ch3-reference-options.md`;
- dati della Commissione europea in `data/raw/`, serie del VAT gap 2000-2024 in `data/processed/`, prodotta da `code/01_extract_vat_gap.py` con due controlli incrociati (`data/README.md`).

Da qui in poi il lavoro segue il metodo della tesi con Teglio: una conversazione per passaggio, ogni passaggio eseguito da Claude Code tramite un brief in `docs/briefs/`, ogni brief chiuso da un record in `METHODOLOGY.md` §4. Questo brief crea l'impianto che lo rende possibile.

**Leggi prima di tutto:** questo brief per intero; `CLAUDE.md`; `admin/supervisor.md`; `literature/ch3-reference-options.md`; `data/README.md`. Dalla repository `abm-thesis`, solo per prendere il modello: `METHODOLOGY.md` §3 e il formato dei record in §4, `CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/sensori.py`.

## 2. Sola lettura su `abm-thesis`

Consentiti solo lettura di file e comandi git di consultazione con `--no-optional-locks`. Vietata qualunque scrittura, compresi file temporanei.
**Detector:** `git --no-optional-locks status --porcelain=v1` e `git rev-parse HEAD` di `abm-thesis` prima e dopo il lavoro, salvati fuori da entrambe le cartelle; esito nel record.

## 3. Git

1. `git init`, ramo `main`.
2. `.gitattributes` come in `abm-thesis` (`* text=auto eol=lf`, binari dichiarati: pdf, png, xlsx). Motivo: nel brief 02 della tesi con Teglio file scritti con CRLF hanno sporcato la copia di lavoro.
3. `.gitignore`: quello esistente, più `.claude/sensori_state.json` e la cartella di build di LaTeX se la usi.
4. `main.pdf` resta ignorato.
5. **Primo commit:** lo stato attuale così com'è, messaggio «Stato iniziale: impianto fatto in conversazione il 23-24/11/2026». Prima del commit verifica che `literature/papers/` non contenga file oltre agli 11 PDF elencati in `literature/reading-list.md` più `pomeranz_2013_nber.pdf`; se ne trovi altri, fermati e chiedi.
6. Nessun push. Il remote GitHub lo aggiunge Mattia.

## 4. `METHODOLOGY.md` (nuovo, in italiano)

Fonte di verità del progetto, sul modello di quella di `abm-thesis` ma molto più corta. Sezioni:

**§1 Scopo.** Tesi triennale, 10-30 pagine, in inglese, relatrice Maggian, sessione straordinaria di aprile 2027. Domanda: che cosa dice la letteratura sulle lotterie degli scontrini come strumento contro l'evasione IVA, e che cosa mostra il VAT gap dei paesi UE prima e dopo la loro introduzione, senza pretese causali.

**§2 Disegno.**
- Indice approvato (copialo da `CLAUDE.md`).
- Vincoli della relatrice, citati alla lettera da `admin/supervisor.md`.
- Capitolo III: approccio di riferimento Burger e Schoeman (2021), aggiornato con la serie unica della Commissione (Report 2025, Tabella 205). Rimanda a `literature/ch3-reference-options.md`.
- Sottosezione **«Pre-registrazione del capitolo III»** con il solo titolo e la frase: «Da scrivere nel brief 01, prima di produrre qualunque tabella di risultati.»

**§3 Invarianti.**
- **Regola sui numeri.** Ogni numero nel testo, nelle tabelle o nelle figure viene da una fonte citata (con pagina) o da un generatore committato in `code/`. I CSV in `data/processed/` e le tabelle generate non si modificano a mano. Testo o numero non pronto: `\placeholder{}`.
- **Regola sulle fonti.** Nessuna fonte, chiave, pagina o citazione inventata. Ogni affermazione su un paper viene dalla sua nota in `literature/` o dal testo in `literature/papers/txt/`. Ogni chiave `\cite` esiste in `references.bib`, che scrive solo Zotero.
- **Nessuna assunzione oltre la letteratura** nel capitolo III e nessuna pretesa di validità esterna (vincolo della relatrice).
- **Detector prima di crederci.** Ogni controllo nuovo si prova prima su un input noto come cattivo.
- **Sola lettura:** `data/raw/`, `literature/papers/`, `references.bib`, la repository `abm-thesis`.
- **Nessun push senza conferma esplicita di Mattia.** Nessun trailer `Co-Authored-By`. Commit in italiano.

**§4 Record.** Formato dei record di `abm-thesis` (Data, Brief, Commit, Prodotto, Controlli, Scelte e limiti, Discrepanze trovate). Scrivi due record:
1. **«Passaggio — Impianto in conversazione (23-24/11/2026, senza brief)».** Contenuto: indice approvato da Maggian il 23/11; scelta dell'approccio del capitolo III e motivo (nessuno studio econometrico peer-reviewed tra paesi; l'unico trovato, APEP, è generato da un'AI e va escluso); note sugli 11 paper; script dei dati con i due controlli, provati su input alterati; versione pubblicata di Pomeranz (2015) sostituita al working paper. Riporta anche, per onestà della pre-registrazione, **i valori già visti in conversazione**: VAT gap dell'Italia 19,6% (2020) e 15,1% (2021), media UE 9,9% e 7,2% negli stessi anni, Portogallo 15,3%, 13,4%, 12,3% (2013-2015), e il salto del Portogallo da 4,0% (2008) a 15,0% (2009).
2. **«Brief 00 — Impianto»**: questo lavoro.

**§5 Convenzioni.** Nomi dei file dei paper (`<primoautore>_<anno>.pdf`), note in `literature/`, lingua (vedi §6), cartelle generate.

## 5. Harness

### 5.1 Permessi (`.claude/settings.json`)

Sul modello di `abm-thesis`:
- `env`: `GIT_OPTIONAL_LOCKS=0`; `attribution` vuota.
- `deny` su Edit/Write di: `data/raw/**`, `data/processed/**`, `results/**`, `literature/papers/**`, `references.bib`, `figures/UNIVE_eng.png`, e della repository `abm-thesis`.
- `allow`: `python code/*`, `python scripts/check_thesis.py *`, `latexmk *`.
- `ask`: `git push *`.

### 5.2 Sensori (`scripts/check_thesis.py` più `.claude/hooks/sensori.py`)

`scripts/check_thesis.py` esegue i controlli sotto e stampa un riepilogo; codice di uscita diverso da zero se un controllo **bloccante** fallisce. Tempo totale atteso: pochi secondi più la compilazione.

| Codice | Controllo | Bloccante |
|---|---|---|
| C1 | Ogni chiave in `\cite`, `\citet`, `\citep` (anche multiple e con opzioni) esiste in `references.bib` | sì |
| C2 | Compilazione con `latexmk` (cartella di build fuori dalla repository o ignorata) senza citazioni o riferimenti non definiti | sì |
| C3 | Numeri scritti a mano: in `sections/*.tex`, fuori da commenti, `\label`, `\ref`, opzioni di `\cite` e file inclusi da `results/`, ogni cifra in una frase senza `\cite` né `\placeholder`. Elenca file e riga | no, avviso |
| C4 | Stile: lineette (`—`, `–`, `---`, `--` nel testo), e le parole e formule dell'elenco in `scripts/style_blocklist.txt` (crealo partendo dalle sezioni 1, 12 e 13 della skill humanizer) | no, avviso |
| C5 | Pagine del PDF e numero di `\placeholder` aperti (`grep PLACEHOLDER` nel log) | no, solo riepilogo |
| C6 | Se `code/` o `data/` sono cambiati: rilancia `python code/01_extract_vat_gap.py` | sì |

`.claude/hooks/sensori.py`, adattato da quello di `abm-thesis`:
- **stop:** se il diff di `sections/`, `preamble.tex`, `main.tex`, `code/` o `data/` rispetto a HEAD è cambiato dall'ultimo passaggio verde, lancia `check_thesis.py`. Rosso: exit 2. Dopo 3 blocchi sullo stesso diff lascia chiudere e avvisa Mattia.
- **pre-bash:** `git push` chiede conferma; `git commit` con trailer `Co-Authored-By` negato; `git commit` con controlli bloccanti rossi negato.

**Detector prima di crederci:** prova ogni controllo bloccante su un input cattivo, in una copia temporanea fuori dalla repository: una chiave `\cite` inesistente (C1), un `\ref` rotto (C2), un valore alterato nel CSV (C6). Prova anche C3 e C4 su una frase scritta apposta. Esiti nel record.

Nota: `references.bib` oggi è vuoto, quindi C1 fallirà appena si cita qualcosa finché Mattia non configura l'esportazione da Zotero. È voluto: niente citazioni senza la voce vera.

## 6. `CLAUDE.md`

Riscrivilo in italiano sul modello di quello di `abm-thesis`: dice dove guardare, le regole vere stanno in `METHODOLOGY.md`, che prevale in caso di conflitto. Tieni le informazioni utili dell'attuale (struttura, formattazione del Dipartimento, regole su citazioni e numeri) e aggiungi: mappa delle cartelle, sensori, chiusura di un brief (record in §4, commit locali, nessun push).
**Lingua:** `METHODOLOGY.md`, brief, commenti, docstring e commit in italiano; tesi, note sui paper e `data/README.md` in inglese.

## 7. Cose da non fare

- Non scrivere testo della tesi né toccare `sections/` oltre a quanto serve per provare i sensori (nella copia temporanea).
- Non rigenerare né modificare dati o note sui paper.
- Non aggiungere il remote, non fare push.

## 8. Record

In `METHODOLOGY.md` §4, i due record del §4 di questo brief. Nel record del brief 00: commit, esito del detector su `abm-thesis`, esito di ogni detector dei sensori, eventuali discrepanze trovate fra questo brief e lo stato reale della cartella.

## 9. Stop

Commit locali (almeno: stato iniziale; impianto; record). Nessun push. Riepilogo finale a Mattia: commit creati, sensori e loro esito, cose che restano da fare a lui (remote GitHub, Zotero).
