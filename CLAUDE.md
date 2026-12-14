# Tesi sulle lotterie degli scontrini: guida per Claude Code

Tesi triennale di Mattia Saramin (matricola 904394), Economia, mercati e
finanza, Ca' Foscari. Relatrice Prof.ssa Valeria Maggian (economia pubblica,
economia comportamentale e sperimentale). Titolo provvisorio: *Receipt
Lotteries as a Tool Against VAT Evasion: Evidence from European Countries*.
Mattia ti parla in italiano; la tesi è in inglese.

Questo file dice **dove guardare**; le regole vere stanno in `METHODOLOGY.md`.
Se una regola qui e una in `METHODOLOGY.md` divergono, vale `METHODOLOGY.md`.

## Prima di toccare qualcosa

- Il lavoro arriva da un brief: `docs/briefs/brief_NN_*.md`. Leggilo tutto,
  poi le sezioni di `METHODOLOGY.md` che cita.
- `METHODOLOGY.md`: §1 scopo e domanda; §2 indice approvato, vincoli della
  relatrice (testo alla lettera), capitolo III e sua pre-registrazione;
  §3 invarianti (vincolanti); §4 record dei passaggi e dei brief, cioè lo
  stato del progetto; §5 convenzioni.
- Vincoli della relatrice, in breve: Allingham-Sandmo solo come breve apertura
  della 1.2; capitolo III aderente a uno o due studi pubblicati, nessuna
  assunzione in più, nessuna validità esterna; niente modello ad agenti salvo
  decisione di Mattia. Se una richiesta li contraddice, dillo prima di farla.
  Cambiare l'indice richiede l'approvazione della relatrice.

## Mappa

| Dove | Cosa |
|---|---|
| `README.md` | pagina per chi apre la repository su GitHub, in inglese; non contiene regole: le regole stanno qui e in METHODOLOGY |
| `main.tex` | solo `\input` e lo stretto necessario: niente pacchetti qui |
| `preamble.tex` | tutti i pacchetti e l'impaginazione |
| `sections/` | un file per capitolo, più `titlepage.tex` |
| `sections/00-ai-use.tex` | dichiarazione sull'uso dell'IA (dopo l'indice, prima dell'introduzione) |
| `references.bib` | esportato da Zotero (Better BibTeX): **mai modificarlo** |
| `literature/` | una nota per paper (da `_template.md`), `reading-list.md`, `ch3-reference-options.md` |
| `literature/legal-sources.md` | una riga per atto normativo citato: che cosa è stato letto e dove |
| `literature/websites-to-add.md` | pagine web da inserire in Zotero (Mattia), con la chiave proposta |
| `literature/papers/` | PDF; `txt/` = testo estratto: leggi questo, non i PDF |
| `data/raw/` | file scaricati, mai modificati; `data/README.md` li descrive |
| `data/processed/` | solo output degli script in `code/` |
| `data/manual/` | tabelle compilate a mano da fonti citate (`lottery_dates.csv`); si modificano solo con un record in METHODOLOGY §4 |
| `code/` | script Python che producono ogni tabella, figura e numero del testo |
| `results/` | tabelle generate da `code/` (es. `tab_eu_lotteries.tex`), incluse con `\input{results/...}`: mai a mano |
| `figures/` | figure generate e logo Ca' Foscari (`UNIVE_eng.png`) |
| `scripts/` | `check_thesis.py` (sensori) e `style_blocklist.txt` |
| `admin/` | corrispondenza con la relatrice, scadenze |
| `docs/briefs/` | brief dei passaggi |
| `build/` | compilazione di `check_thesis.py`, ignorata da git |

Il modello ufficiale Ca' Foscari è in
`../abm-thesis/thesis/CaFoscariUniversityofVenice-ThesisTemplateLatex/`.
La repository `abm-thesis` è in **sola lettura assoluta**: solo lettura di
file e git di consultazione con `--no-optional-locks`.

## Regole che non si negoziano (dettagli in METHODOLOGY §3)

- **Fonti.** Mai inventare una fonte, una chiave, una pagina o una citazione.
  Ogni chiave `\cite` esiste in `references.bib`; se manca una fonte, chiedi a
  Mattia di aggiungerla in Zotero, non scrivere tu la voce. Le affermazioni su
  un paper vengono dalla sua nota o dal testo in `literature/papers/txt/`; se
  la nota non basta, leggi il testo o chiedi.
- **Numeri.** Ogni numero viene da uno script in `code/` o da una fonte
  citata con pagina. Mai scritto a mano. Testo o numero non pronto:
  `\placeholder{...}` (`grep PLACEHOLDER build/main.log` li elenca).
- **Detector prima di crederci.** Un controllo nuovo si prova prima su un
  input noto come cattivo.
- **Prosa.** Inglese accademico semplice. Prima di consegnarla passala con la
  skill humanizer: niente lineette, niente «not X but Y», niente enfasi.
- **Sezione sull'IA** (`sections/00-ai-use.tex`): deve restare coerente con i
  record di METHODOLOGY §4; si aggiorna a ogni brief che cambia come si usa
  l'IA.
- **README.** `README.md` si aggiorna nello stesso brief che cambia la
  struttura delle cartelle, i comandi di build o gli script di `code/`.
- **Decide Mattia** che cosa entra nella tesi: proponi, abbozza, segnala
  problemi; non riscrivere sezioni approvate senza che te lo chieda.
- **Git.** Commit locali sì, in italiano; push mai senza conferma esplicita
  di Mattia. Nessun trailer `Co-Authored-By`.

## Formattazione (guida del Dipartimento di Economia + modello Ca' Foscari)

Impaginazione già impostata in `preamble.tex`: margini, Times 12 pt,
interlinea 1,5, capitoli in numeri romani su pagina dispari, numeri di pagina
in basso al centro. Nel frontespizio l'anno accademico è 2025/2026 (sessione
straordinaria, a.a. precedente; brief 04). Scrivendo:

- Tabelle e figure: didascalia descrittiva, riga `\source{...}`, anni e unità
  dei dati. Si citano come «Table 1», mai «the table below».
- Citazioni autore-anno (natbib, `apalike`): `\citet{key}` per «Author (2019)
  shows», `\citep{key}` a fine frase o paragrafo, `\citep[p.~20]{key}` per le
  citazioni letterali. Note a piè di pagina solo per spiegazioni, mai per i
  riferimenti.
- Pagina stampata solo nelle citazioni letterali (dopo un `\enquote{...}`);
  nelle altre la pagina va in un commento a fine riga, `% <chiave> p. N`
  (METHODOLOGY §5; C7 avvisa).
- Atti normativi solo nel testo, per articolo e comma, dentro `\act{...}`:
  `\act{Law No.~232 of 11 December 2016, Article~1, paragraph~540}`. Mai in
  bibliografia. Prima di citarne uno, la sua riga in
  `literature/legal-sources.md` deve dire che il testo è stato letto
  (METHODOLOGY §5).
- Siti web nell'elenco «Websites» separato (multibib): `\citepweb{key}` o
  `\citetweb{key}`. Una pagina non ancora in Zotero va come
  `\placeholder{WEB: <url>}` più una riga in `literature/websites-to-add.md`.

## Sensori automatici (`.claude/hooks/sensori.py`)

- `python scripts/check_thesis.py [--tutto]` esegue: C1 chiavi `\cite` in
  `references.bib`; C2 compilazione `latexmk` in `build/` senza citazioni o
  riferimenti non definiti; C3 cifre in frasi senza `\cite`, `\act` né `\placeholder`
  (avviso); C4 lineette e voci di `scripts/style_blocklist.txt` (avviso);
  C5 pagine e `\placeholder` aperti; C6 se `code/` o `data/` sono cambiati,
  rigenera i CSV e le tabelle di `results/` in una cartella temporanea
  e li confronta con quelli committati; C7 citazioni con pagina che non
  seguono un `\enquote` nella stessa frase (avviso). Bloccanti: C1, C2, C6.
- **A fine turno:** se il diff di `sections/`, `preamble.tex`, `main.tex`,
  `code/` o `data/` è cambiato dall'ultimo verde, partono i controlli; rossi,
  il turno non si chiude (dopo 3 tentativi sullo stesso diff si chiude e
  avvisa).
- **Su `git commit`:** negato con controlli bloccanti rossi o con un trailer
  `Co-Authored-By`. `git push` chiede sempre conferma.
- Finché `references.bib` è vuoto, C1 è rosso appena si cita qualcosa: è
  voluto. Non aggirarlo; dillo a Mattia.
- `code/01_extract_vat_gap.py` vuole `pdftotext` di poppler (quello di TeX
  Live, non quello di Git) e il modo UTF-8 di Python (`python -X utf8`):
  C6 li imposta da sé.

## Chiusura di un brief

- Record in METHODOLOGY §4 nel formato dei record esistenti (Data, Brief,
  Commit, Prodotto, Controlli, Scelte e limiti, Discrepanze trovate).
- `python scripts/check_thesis.py --tutto` verde.
- Commit locali, nessun push.

## Build

`latexmk -pdf -outdir=build main.tex`, o `python scripts/check_thesis.py`
(C2 compila allo stesso modo). Un PDF da mandare a chiunque è solo
`build/main.pdf` prodotto da `python scripts/check_thesis.py --tutto` VERDE,
copiato come `904394_tesi_<contenuto>.pdf` o `Saramin_tesi_<contenuto>.pdf`.
Mai un PDF compilato nella radice dall'editor: senza BibTeX su `web.aux` le
citazioni dei siti escono «?» (brief 05a).

## Lingua

`METHODOLOGY.md`, brief, commenti, docstring e commit in italiano. Tesi, note
sui paper, `data/README.md` e `README.md` in inglese.
