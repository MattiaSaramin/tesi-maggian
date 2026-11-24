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
