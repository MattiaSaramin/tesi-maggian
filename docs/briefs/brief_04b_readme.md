# Brief 04b: README della repository GitHub

**Tipo:** documentazione. Aggiunge `README.md` nella radice, la pagina che GitHub mostra aprendo `MattiaSaramin/tesi-maggian`. Non tocca la tesi.
**Repository:** questa cartella (`Tesi`). `abm-thesis` non serve.
**Stop:** commit locali, nessun push (§8).
**Numerazione:** brief 04b, fuori serie. Il capitolo III resta al brief 05, come già scritto in METHODOLOGY §4 e in `literature/legal-sources.md`: rinumerare di nuovo costerebbe più del brief stesso. Annota l'eccezione nel record.

---

## 1. Contesto

La repository è privata e resta privata. Oggi chi la apre su GitHub vede solo l'elenco dei file. Il README serve a una persona che la apre lì (Mattia da un altro computer, o la relatrice se un giorno avrà accesso) e deve dirle in poche schermate:

- di che tesi si tratta;
- come è organizzata la cartella;
- come si compila il PDF e come si rigenerano dati e tabelle;
- dove stanno le regole e lo stato del lavoro.

Non sostituisce `CLAUDE.md` (istruzioni per Claude Code) né `METHODOLOGY.md` (fonte di verità): rimanda a loro.

**Leggi prima di tutto:** questo brief per intero; `METHODOLOGY.md` §1, §2 (solo l'indice approvato e i vincoli), §3, §5 e il record del brief 04 in §4; `CLAUDE.md`; `data/README.md`; `sections/titlepage.tex`; `sections/00-ai-use.tex`; `main.tex`, `preamble.tex`; gli script in `code/` e `scripts/check_thesis.py` (per gli import e gli argomenti); `.gitignore`.

## 2. Lingua e stile

1. **Inglese**, come `data/README.md` e la tesi, così lo legge anche chi non parla italiano. È una scelta da confermare con Mattia: se nel riepilogo lui la cambia, si cambia in un passaggio successivo.
2. Inglese semplice. Prima di consegnare, passa il testo con la skill humanizer. Niente lineette, niente «not X but Y», niente enfasi, niente frasi promozionali.
3. Niente badge, emoji, indice automatico o sezioni vuote «coming soon».
4. Link relativi ai file della repository (`[METHODOLOGY.md](METHODOLOGY.md)`), così funzionano su GitHub.

## 3. Contenuto

Nell'ordine, con titoli di secondo livello brevi. Ogni fatto viene da un file della repository: se non lo trovi, non scriverlo e segnalalo nel riepilogo.

1. **Titolo e paragrafo iniziale.** Titolo provvisorio, autore, corso, relatrice e università copiati da `sections/titlepage.tex`, con «(working title)». Sessione: straordinaria di aprile 2027, a.a. 2025/2026 (METHODOLOGY §1). La domanda di ricerca tradotta da METHODOLOGY §1, senza aggiungere niente. Una frase sul fatto che il capitolo III è descrittivo e senza pretese causali (vincoli della relatrice, §2).
2. **Status.** Una o due frasi: lavoro in corso, struttura approvata dalla relatrice il 23/11/2026, stato di ogni passaggio nei record di METHODOLOGY §4. **Nessun elenco di capitoli fatti o da fare e nessun risultato:** invecchierebbero al primo brief. Nessun numero preso dai dati.
3. **Repository layout.** Tabella breve (cartella o file, una riga di descrizione). Parti dalla mappa di `CLAUDE.md`, ma controlla ogni voce con `git ls-files`: entra solo ciò che è tracciato. `build/` e i file ignorati non compaiono, salvo una riga che dica che la compilazione genera file ignorati da git. Per `admin/` scrivi solo «correspondence with the supervisor and deadlines», senza contenuti.
4. **Requirements.**
   - TeX: la distribuzione e gli strumenti che la build usa davvero (pdfLaTeX, BibTeX, latexmk). I pacchetti sono in `preamble.tex`: rimanda lì, non elencarli.
   - Python: la versione minima solo se la trovi scritta da qualche parte; altrimenti quella con cui hai eseguito gli script, detta come tale. I pacchetti esterni ricavati dagli import di `code/` e `scripts/`, uno per riga.
   - `pdftotext` di poppler (quello di TeX Live, non quello di Git) e il modo UTF-8 di Python (`python -X utf8`) per `code/01_extract_vat_gap.py`, come in `CLAUDE.md`.
   - Zotero e Better BibTeX servono solo a chi modifica la bibliografia, non a chi compila.
   - Non creare `requirements.txt` né altri file di ambiente: se pensi che servano, proponilo nel riepilogo.
5. **Building the PDF.** I comandi esatti, per PowerShell (la macchina di Mattia è Windows), e dove finisce il PDF in ciascun caso (`latexmk -pdf main.tex` e la variante con `-outdir=build`). Una riga: le bibliografie sono due (References e Websites, con multibib) e latexmk lancia BibTeX su entrambe.
6. **Data and tables.** Gli script di `code/` nell'ordine in cui vanno eseguiti, ciascuno con input e output (per esempio `data/raw/... → data/processed/...`, `data/manual/lottery_dates.csv → results/tab_eu_lotteries.tex`). Le regole in una frase ciascuna: `data/raw/` non si modifica; `data/processed/` e `results/` si scrivono solo con gli script; `data/manual/` si modifica solo con un record. Per fonti e colonne rimanda a `data/README.md`, senza copiarlo.
7. **Checks.** Come si lancia `scripts/check_thesis.py` (con e senza `--tutto`) e una riga per controllo, C1-C6, con quali bloccano. Una frase sull'hook di Claude Code in `.claude/hooks/sensori.py`: prima di scriverla, leggi l'hook e descrivilo come fa davvero.
8. **Bibliography and sources.** `references.bib` è l'esportazione automatica di Zotero (Better BibTeX, collezione «Tesi Maggian») e non si modifica a mano; i siti web vanno nell'elenco Websites; gli atti normativi si citano solo nel testo con `\act{}` e sono tracciati in `literature/legal-sources.md`; le note di lettura sono in `literature/`, una per paper.
9. **How the work is organised.** Lavoro per passaggi: ogni passaggio ha un brief in `docs/briefs/` e si chiude con un record in METHODOLOGY §4; METHODOLOGY è la fonte di verità; `CLAUDE.md` contiene le istruzioni per Claude Code. Sull'uso dell'IA una frase sola che rimanda a `sections/00-ai-use.tex`: non riassumerla e non aggiungere usi che lì non ci sono.
10. **Access and copyright.** La repository è privata e deve restarlo: `literature/papers/` contiene PDF di articoli coperti da diritto d'autore, alcuni scaricati da JSTOR con il timbro di download di Mattia su ogni pagina. Non c'è un file di licenza. Per i dati della Commissione europea indica la fonte (rimando a `data/README.md`) e non scrivere condizioni di riuso che non hai letto.

Lunghezza indicativa: da 100 a 200 righe di Markdown. Se ne servono di più, probabilmente stai copiando qualcosa che deve restare in METHODOLOGY o in `CLAUDE.md`.

## 4. Verifica da un clone pulito

Il README promette che la repository si compila e si rigenera. Prova la promessa:

1. In una cartella temporanea fuori dalla repository, `git clone` della repository locale (non da GitHub: niente rete, niente credenziali).
2. Nel clone, esegui uno per uno i comandi che hai scritto nelle sezioni Building, Data and tables e Checks, esattamente come sono scritti nel README.
3. Riporta nel record l'esito di ciascuno. Se un comando fallisce perché manca un file non tracciato (per esempio una figura o il logo), non aggiungere il file da solo: annotalo e segnalalo nel riepilogo.
4. Controlla che ogni percorso citato nel README esista in `git ls-files` e che ogni link relativo punti a un file esistente. Se scrivi un comando per questo controllo, provalo prima su un percorso inventato (deve segnalarlo) e poi sul README.
5. Cancella il clone temporaneo alla fine (è fuori dalla repository).

## 5. Stile: controllo

C4 non legge `README.md`. Applica a mano le stesse regole: cerca nel README le lineette e le voci di `scripts/style_blocklist.txt`. Prova il comando prima su una riga di prova che contenga una lineetta e una voce della lista, poi sul README. Riporta il risultato nel record. Non aggiungere controlli nuovi ai sensori.

## 6. Aggiornamenti collegati

1. **`CLAUDE.md`.** Nella mappa, una riga per `README.md` (pagina per chi apre la repository su GitHub; non contiene regole: le regole stanno qui e in METHODOLOGY). Nelle regole, una riga: il README si aggiorna nello stesso brief che cambia la struttura delle cartelle, i comandi di build o gli script di `code/`.
2. **`METHODOLOGY.md` §5, Lingua.** Aggiungi `README.md` tra i documenti in inglese.
3. **Sezione sull'IA.** Questo brief non cambia come si usa l'IA: `sections/00-ai-use.tex` non si tocca. Scrivilo nel record.

## 7. Cose da non fare

- Non toccare i capitoli, la pre-registrazione, `references.bib`, `data/raw/`, `data/manual/`, `results/`, i sensori, `abm-thesis`.
- Non aggiungere licenza, badge, file di ambiente, workflow di GitHub o impostazioni della repository.
- Non mettere nel README la matricola, indirizzi email, scadenze o contenuti di `admin/`.
- Non copiare nel README lo stato dei passaggi o i record: solo il rimando.

## 8. Controlli, record e stop

- `python scripts/check_thesis.py --tutto` VERDE alla fine (il README non è tra i file sorvegliati, ma `CLAUDE.md` e METHODOLOGY cambiano: verifica comunque).
- Record in METHODOLOGY §4, titolo «Brief 04b — README della repository», nel formato dei precedenti (Data, Brief, Commit, Prodotto, Controlli, Scelte e limiti, Discrepanze trovate), con: l'eccezione di numerazione; la scelta della lingua; l'esito di ogni comando del §4; il controllo di stile del §5; le voci della mappa di `CLAUDE.md` che non corrispondevano a `git ls-files`, se ce ne sono.

Commit separati, in italiano, nessun trailer `Co-Authored-By`:
1. `README.md`, `CLAUDE.md`, METHODOLOGY §5;
2. record con questo brief.

Fermati dopo il commit del record. Nessun push: Mattia controlla prima come GitHub mostra il README. Riepilogo finale a Mattia, in italiano:
- commit;
- esito della verifica dal clone pulito;
- fatti che non hai trovato nei file e quindi hai lasciato fuori;
- proposte (per esempio un `requirements.txt`), senza averle eseguite.
