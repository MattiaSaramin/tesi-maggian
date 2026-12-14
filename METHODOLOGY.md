# METHODOLOGY

Fonte di verità del progetto. In caso di conflitto con altri documenti
(compreso `CLAUDE.md`) vince questo file. Va aggiornato a ogni brief: il record
in §4 fa parte del lavoro, non è un extra.

## 1. Scopo

Tesi triennale in Economia, mercati e finanza (Ca' Foscari), relatrice
Prof.ssa Valeria Maggian. In inglese, da 10 a 30 pagine («non va a peso ma a
contenuto»). Obiettivo: sessione straordinaria di aprile 2027 (scadenze in
`admin/deadlines.md`). La sessione appartiene all'a.a. 2025/2026; la tesi va
caricata dal 5 all'11 marzo 2027.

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

Testo della mail del 14/12/2026, risposta ai capitoli I e II (da
`admin/supervisor.md`; il «file allegato» sono le istruzioni del
Dipartimento per la prova finale):

> ci sono alcune referenze mancanti --> ? e va inserita la pagine del rif.
> bibliografico solo per citazioni letterali, come indicato nel file
> allegato. Per il resto va bene.
>
> Rispetto all'ultimo capitolo, il paper che cita non è affidabile, dato il
> giornale in cui è stato pubblicato (non un top journal). Non ho capito cosa
> vuole fare: nel paper lei cita altri studi che hanno dimostrato gli effetti
> della lotteria nei paesi che l'hanno implementata. Fare un confronto tra
> paesi implica un approccio econometrico di tipo ad esempio diff in diff,
> dato che deve tenere in considerazione il trend del paese. Inoltre il modo
> in cui è stato introdotto ha un peso (quanto è difficoltoso partecipare dal
> punto di vista pratico, ad esempio). Di che tipo di dati sta parlando? Ha
> un VAT gap per anno per paese? Può provare a fare questo esercizio, con
> tutti i limiti del caso: la scelta di introdurre questo tipo di strumento
> non è casuale, ad esempio.

Le correzioni formali ai capitoli I e II (pagine, «?») sono nel brief 05a.

### Capitolo III

Approccio di riferimento: Burger e Schoeman (2021), confronto descrittivo del
VAT gap prima e dopo l'adozione della lotteria, aggiornato con la serie unica
della Commissione europea (*VAT gap in Europe: Report 2025*, Tabella 205,
2000-2024), con più anni dopo l'adozione e con i paesi che l'hanno adottata
dopo (Italia compresa). Opzione A (più B per l'Italia) di
`literature/ch3-reference-options.md`, che contiene il ragionamento, le
alternative scartate e i punti ancora da verificare. Da confermare con la
relatrice quando riceve i capitoli I e II.

Aggiunta del 14/12/2026 (mail della relatrice, sopra; brief 05a). La
relatrice non considera affidabile il paper di riferimento, per la rivista
in cui è pubblicato, e chiede un approccio tipo diff in diff, che tenga conto
del trend di ciascun paese e del modo in cui la lotteria è stata introdotta
(per esempio quanto è difficile partecipare in pratica), con i limiti del
caso (la scelta di adottare la lotteria non è casuale). Burger e Schoeman
(2021) non è più il riferimento metodologico del capitolo III. La nuova
impostazione andrà in un'aggiunta alla pre-registrazione (P13 in poi) prima
di qualunque stima, dopo la conferma della relatrice; P1-P12 restano come
sono. Brief 05.

### Pre-registrazione del capitolo III

Fissata il 24/11/2026 nel brief 01, prima di calcolare qualunque confronto (commit: quello che introduce questa sezione, `git log -1 -- METHODOLOGY.md` alla chiusura del brief 01). Questo testo non si riscrive: ogni scostamento va nel record del brief che lo introduce, con il motivo.

**P1. Variabile.** VAT compliance gap in % della VTTL, Tabella 205 del Report 2025 (`data/processed/vat_compliance_gap_2000_2024.csv`), una sola edizione. Nessun'altra misura (gettito IVA sul PIL, C-efficiency o altro). Valori usati come pubblicati, a una cifra decimale, senza correzioni né interpolazioni. Il 2024 (stima rapida) non entra in nessuna media; compare solo nelle figure, segnato come stima rapida.

**P2. Paesi.** Gli Stati membri UE con una lotteria nazionale degli scontrini elencati in `data/manual/lottery_dates.csv`: MT, SK, PT, RO, PL, SI, CZ, EL, LT, LV, IT, HR. Entrano nel confronto i paesi con almeno un anno prima e almeno un anno dopo fino al 2023: dieci. MT e HR si descrivono e basta (motivi nel CSV). I paesi extra-UE della Tabella 205 sono esclusi. Un paese trovato dopo questa data entra solo con un record che lo dichiari.

**P3. Date.** Inizio: primo giorno da cui gli acquisti danno diritto a partecipare, secondo l'atto o l'annuncio ufficiale; se non è noto, la prima estrazione. t0 è l'anno solare dell'inizio. Fine: ultimo giorno di acquisti ammessi; se non è noto, il mese dell'ultima estrazione. Una lotteria è in funzione in un anno se lo è per almeno un giorno di quell'anno. Se una lotteria si interrompe e riparte, conta solo il primo periodo.

**P4. Finestre, versione principale (come Burger e Schoeman 2021, che contano l'anno di adozione nel dopo).** Prima: t0−3, t0−2, t0−1. Dopo: t0, t0+1, t0+2, troncata all'ultimo anno in funzione e al 2023.

**P5. Variante, dichiarata ora.** t0 escluso: dopo = t0+1, t0+2, t0+3, con gli stessi troncamenti; prima uguale. Le due versioni stanno affiancate nella stessa tabella.

| Paese | t0 | Fine | Prima | Dopo (P4) | Dopo (P5) |
|---|---|---|---|---|---|
| SK | 2013 | 2021 | 2010-2012 | 2013-2015 | 2014-2016 |
| PT | 2014 | 2023 | 2011-2013 | 2014-2016 | 2015-2017 |
| RO | 2015 | 2020 | 2012-2014 | 2015-2017 | 2016-2018 |
| PL | 2015 | 2017 | 2012-2014 | 2015-2017 | 2016-2017 |
| SI | 2016 | 2020 | 2013-2015 | 2016-2018 | 2017-2019 |
| CZ | 2017 | 2020 | 2014-2016 | 2017-2019 | 2018-2020 |
| EL | 2017 | in corso | 2014-2016 | 2017-2019 | 2018-2020 |
| LT | 2017 | 2019 | 2014-2016 | 2017-2019 | 2018-2019 |
| LV | 2019 | 2022 | 2016-2018 | 2019-2021 | 2020-2022 |
| IT | 2021 | in corso | 2018-2020 | 2021-2023 | 2022-2023 |

**P6. Calcoli.** Per paese e finestra: media aritmetica dei valori disponibili e numero di anni. Differenza: media dopo meno media prima. Calcoli a precisione piena; arrotondamento a una cifra decimale (metà per eccesso) solo per la presentazione. Conteggio dei paesi con differenza arrotondata negativa, nulla o positiva, per P4 e per P5. Nient'altro: nessun test statistico, nessuna media fra paesi, nessuna regressione, nessun gruppo di controllo. Un anno mancante nella Tabella 205 riduce la finestra e si segnala; una finestra senza valori toglie il paese da quella versione.

**P7. Andamento UE.** Media e mediana UE della Tabella 205, sulle stesse finestre di ogni paese, in colonne accanto, come contesto. Nessuna differenza fra paese e UE, nessuna stima al netto dell'andamento UE. Gli aggregati comprendono anche i paesi con la lotteria.

**P8. Misure adottate negli stessi anni.** Per ogni paese, le misure contro l'evasione IVA entrate in vigore nelle finestre (registratori telematici, fatturazione elettronica, detrazioni per chi chiede la fattura e simili), solo da fonti citate. Dove non se ne trovano si scrive «nessuna nelle fonti consultate», non «nessuna». Non si prova a separarle dalla lotteria.

**P9. Anni particolari.** Nessun anno escluso o corretto: né il 2020, né possibili rotture del backcast. Le rotture si discutono in 3.4 solo se documentate dal report (pp. 202-203). Il salto del Portogallo fra 2008 e 2009 resta fuori da tutte le finestre.

**P10. Come si leggono i risultati.** Associazioni descrittive per i paesi e gli anni del campione. Nessuna frase causale, nessuna generalizzazione ad altri paesi o periodi (vincolo della relatrice, §2). I valori di Burger e Schoeman (2021), presi da edizioni precedenti del report, si citano solo in 3.4 come esempio di revisione delle stime, senza ricalcolarli.

**P11. Prodotti (brief 03).** Tabella: per paese lotteria, inizio, fine, t0, finestre, medie prima e dopo, differenza e numero di anni per P4 e P5, media e mediana UE sulle stesse finestre. Figura: serie 2000-2024 per paese, una linea verticale a t0 e una alla fine, 2024 segnato come stima rapida, mediana UE come riferimento. Tutto da uno script in `code/`.

**P12. Valori già visti prima di questa pre-registrazione.** Dalla Tabella 205, in conversazione o durante il brief 00: Italia 2020 e 2021; media UE 2020 e 2021; Portogallo 2008, 2009 e 2013-2015; l'intera serie 2000-2023 della media e della mediana UE. Dentro le finestre cadono quindi Italia 2020 (prima) e 2021 (dopo), Portogallo 2013 (prima) e 2014-2015 (dopo); le colonne UE di P7 sono già note per intero. Le regole P4 e P5 sono state scelte da Mattia il 24/11/2026, quando questi valori erano già noti. La finestra di tre anni è stata preferita a «tutti gli anni disponibili» anche perché con tutti gli anni il salto del Portogallo 2008-2009 sarebbe entrato nel prima.

## 3. Invarianti

- **Regola sui numeri.** Ogni numero nel testo, nelle tabelle o nelle figure
  viene da una fonte citata (con pagina) o da un generatore committato in
  `code/`. I CSV in `data/processed/` e le tabelle generate non si modificano
  a mano. Testo o numero non pronto: `\placeholder{}`.
  Aggiunta del 14/12/2026 (brief 05a): «fonte citata (con pagina)» resta
  vero, ma la pagina si trova nel commento `% <chiave> p. N` sulla stessa
  riga del sorgente; nel testo stampato la pagina compare solo nelle
  citazioni letterali (istruzioni del Dipartimento, §3; relatrice,
  14/12/2026). Vedi §5, «Pagine nelle citazioni».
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

### Brief 01 — Pre-registrazione del capitolo III

- **Data:** 2026-11-24.
- **Brief:** `docs/briefs/brief_01_preregistrazione.md` (committato insieme
  alla pre-registrazione).
- **Commit:** `95063a2` (correzione di `code/01_extract_vat_gap.py`);
  `72599d7` (date delle lotterie e pre-registrazione: è la data della
  pre-registrazione); questo record nel commit che lo introduce. Nessun push.
- **Prodotto:**
  - `code/01_extract_vat_gap.py`: una riga della Tabella 205 del PDF con
    codice `EU` o senza codice è un aggregato (media, poi mediana); se gli
    aggregati non sono esattamente due lo script si ferma senza scrivere.
    `pdftotext` lanciato con `-enc UTF-8` e letto con `encoding="utf-8"`,
    `errors="replace"`;
  - `data/manual/lottery_dates.csv` (12 righe, colonne del brief §4);
  - METHODOLOGY §2, pre-registrazione P1-P12 (testo del brief, solo
    formattazione); §5, `data/manual/`; `data/README.md`, sezione `manual/`;
    `CLAUDE.md`, riga della mappa; `literature/ch3-reference-options.md`,
    punto sulle date segnato come fatto.
- **Controlli:**
  - Script, verifica senza valori (copia della repository nello scratchpad,
    hash SHA-256 contro `git show HEAD:` del CSV): CSV **identico** nei
    quattro casi (xpdf 4.00 di Git o poppler 25.02 di TeX Live primo nel PATH,
    con e senza `-X utf8`); in tutti «Check 1» e «Check 2» OK, 925 righe.
    Prima, un confronto Excel/PDF che stampava solo conteggi: 925 righe, 37
    codici, 0 differenze con entrambi i `pdftotext`.
  - Detector 1 (brief §3): cella AT 2005 della Tabella 205 (G23) alterata con
    `openpyxl` (+1 punto) nella copia: exit 1, «1 mismatches», CSV non
    scritto. La riga del messaggio con i valori è stata mascherata prima di
    leggerla.
  - Detector 2 (regola nuova sugli aggregati): output di `pdftotext` con la
    seconda riga aggregata tolta, con poppler e con xpdf: lo script si ferma
    («1 aggregate rows found, 2 expected»).
  - Valori mancanti nelle finestre (P4 e P5, conteggio senza valori, dopo il
    commit `72599d7`): **0 in tutte le finestre** dei dieci paesi. Anni per
    finestra: prima 3 ovunque; dopo P4 3 ovunque; dopo P5 3, tranne PL, LT e
    IT con 2 (troncamento previsto dalla tabella P5). Nessuna finestra vuota.
  - `python scripts/check_thesis.py --tutto`: VERDE prima del commit
    `95063a2` e alla chiusura.
- **Verifica delle fonti** (24/11/2026, WebFetch e ricerca web; «verificata»
  = la data del CSV è sulla pagina):

  | Paese | Fonte | Esito |
  |---|---|---|
  | MT | mga.org.mt/?p=2576 | verificata: «introduced in 1990» (pagina del 22/09/2022) |
  | MT | finanzi.gov.mt VLR_2024_03.pdf | non raggiungibile (403); «in corso» non verificato |
  | SK | sita.sk (16/09/2013) | verificata per gli scontrini dal 1/9/2013 e l'avvio del 16/9; prima estrazione solo «a fine mese» |
  | SK | noviny.sk (27/08/2013) | verificata: scontrini dal 1/9, registrazione dal 16/9, prima estrazione il 30/9 (annunciata) |
  | SK | spectator.sme.sk | non raggiungibile (redirect a un altro host); lo snippet della ricerca dice «September 2013 until February 2021», concorde |
  | PT | diariodarepublica.pt DL 26-A/2014 | non leggibile (pagina vuota, JavaScript) |
  | PT | diariodarepublica.pt Portaria 44-A/2014 | non leggibile (pagina vuota) |
  | PT | portaldasfinancas faqs-00983 | non raggiungibile (404). La FAQ faqs-00632 dello stesso portale conferma DL 26-A/2014 e il «primeiro sorteio regular de abril de 2014», non la data di inizio degli acquisti né la sospensione |
  | RO | legeaz.net OG 10/2015 | verificata per M.Of. 81 del 30/01/2015; il 2/2/2015 non è nell'atto; discorde: art. 8, co. 1 fissa la prima estrazione mensile a luglio 2015 |
  | RO | capital.ro (10/04/2015) | verificata: scontrini «2 februarie – 28 martie 2015»; estrazione «luni în a doua zi de Paşte», cioè il 13/4/2015 (data implicita) |
  | RO | avocatnet 54487 (21/04/2020) | verificata: OUG 48/2020, ultima estrazione il 22/3/2020 per gli scontrini di febbraio 2020 |
  | RO | avocatnet 61691 (20/06/2022) | verificata: abolita con OUG 85/2022 dal 17/6/2022; OUG 153/2020 citata per il termine di ripresa, non come atto di sospensione |
  | PL | infor.pl 746299 (14/09/2016) | verificata: inizio 1/10/2015, fine 31/03/2017 (come fine della lotteria, non delle registrazioni); giugno 2017 non trovato |
  | PL | gazetaprawna.pl | non raggiungibile (403) |
  | SI | fu.gov.si | verificata: legge applicata dal 2/1/2016, gioco introdotto insieme ai registratori; nessuna data del gioco |
  | SI | gov.si 21/12/2020 | verificata: gioco interrotto, nel 2021 non previsto; «od leta 2016 dalje» |
  | SI | gov.si 20/05/2021 | verificata: estrazione degli scontrini del 2020, «zadnje žrebanje» |
  | CZ | mfcr.cz presentazione (redirect a mf.gov.cz) | verificata dal PDF estratto in locale: «Spuštění hry – 1.10.2017», prima estrazione 15 novembre |
  | CZ | mf.gov.cz 14/04/2020 | verificata: ultima estrazione il 15/4/2020, avvio 1/10/2017; «scontrini di marzo 2020» non scritto |
  | EL | aade.gr ΠΟΛ 1161/2017 | non raggiungibile (403) |
  | EL | cnn.gr 107706 (30/11/2017) | verificata: prima estrazione il 30/11/2017, transazioni di ottobre |
  | EL | forin.gr | non raggiungibile (403); il titolo parla di «10 estrazioni concluse», contenuto non letto |
  | LT | anyksta.lt (02/01/2019) | verificata: «nuo 2017 metų lapkričio» |
  | LT | alkas.lt (28/11/2017) | verificata: «nuo šiandien», cioè dal 28/11/2017 (data implicita) |
  | LT | tv3.lt | verificata: ultimi vincitori il 5/11/2019, «paskutinė galimybė» (29/10/2019); fine di ottobre non scritta alla lettera |
  | LV | tapportals.mk.gov.lv (legge) | non raggiungibile (ECONNRESET, tre tentativi) |
  | LV | lvportals.lv (21/02/2023) | verificata: estrazione finale il 19/2/2023; avvio «2019. gada otrajā pusē» |
  | LV | lsm.lv (05/01/2023) | concorde nella sostanza: gli scontrini di dicembre 2022 si potevano inviare fino al 5/1/2023 (termine di invio, non di acquisto) |
  | IT | temi.camera.it | verificata: dal 1/2/2021, prima estrazione l'11/3/2021; la l. 232/2016 e il rinvio dal 1/1/2021 non sono sulla pagina |
  | IT | ilfattoquotidiano.it (30/01/2021) | verificata: «parte come previsto lunedì 1° febbraio», prima estrazione l'11/3/2021 |
  | HR | novilist.hr (08/07/2024) | verificata: gara del 2024 vinta da chi ha più punti (uno per scontrino) |
  | HR | porezna-uprava.gov.hr | verificata (dal riassunto dello strumento, non dal testo alla lettera): «Svaki račun se računa!» dal 1/7/2026, estrazione a sorte |

  Pagine ufficiali cercate per PL (gov.pl), RO (legislatie.just.ro), LT
  (vmi.lt), SK (financnasprava.sk): nessuna trovata con la data;
  `sources` invariato. Fonti in più lette per la verifica, non aggiunte al
  CSV: cnn.gr 306798 (30/03/2022, estrazione delle transazioni di febbraio
  2022: EL in corso almeno fino al 2022); eco.sapo.pt (05/01/2024, ultima
  estrazione PT il 28/12/2023); podatki.biz (04/04/2017, fine PL «w piątek»,
  dopo un anno e mezzo).
- **Scelte e limiti:**
  - `errors="replace"` e `-enc UTF-8` non sono nel brief, che chiedeva solo
    `encoding="utf-8"`: con xpdf l'uscita di default è Latin-1 e anche con
    `-enc UTF-8` xpdf 4.00 emette byte non validi fuori dalla tabella, e
    `subprocess` restituiva `stdout = None`. Le righe della Tabella 205 sono
    ASCII; il CSV identico nei quattro casi lo conferma.
  - Colonne del CSV non fissate dal brief: `end_basis` con i valori
    `last_eligible_purchases` e `last_draw` (PT `last_draw`: ultima
    estrazione del 28/12/2023; gli altri dal mese o giorno degli ultimi
    acquisti ammessi); `end_date` per CZ `2020-03` (scontrini di marzo 2020),
    RO `2020-02`, SI `2020-12-31`; `t0` di MT scritto `before_2000`;
    `start_date` di MT vuoto (quattro date discordanti in `notes`); HR
    `start_date` `2024` (il lancio del 8/7/2024 è in novilist.hr ma non nel
    brief), `end_status` `ongoing` riferito al gioco del 2026.
  - `source_type`: `official` dove la data viene da un atto o da una pagina
    di un'amministrazione (MT, PT, SI, CZ, EL, LV, IT, HR); per SK, RO, PL e
    LT `press_citing_official` (la riproduzione dell'OG 10/2015 su legeaz.net
    non è il sito ufficiale).
  - Molti link alle fonti ufficiali non si leggono con WebFetch (403,
    JavaScript, connessione chiusa): vanno aperti a mano da un browser prima
    di citarli nella tesi.
- **Discrepanze trovate** (nessuna cambia un `t0` o un `end_year`, quindi
  nessuna domanda a Mattia; CSV e pre-registrazione come nel brief):
  - RO: l'OG 10/2015 (art. 8, co. 1) fissa la prima estrazione mensile del
    2015 a luglio; quella del 13/4/2015 è un'estrazione occasionale (art. 2,
    co. 2, lett. a), ipotesi non scritta nelle fonti). t0 resta 2015.
  - PT: le estrazioni si sono fermate dal 27/01/2023 e sono riprese il
    30/03/2023 (eco.sapo.pt), prima della sospensione di dicembre 2023. Per
    P3 («conta solo il primo periodo») la fine cadrebbe comunque nel 2023:
    `end_year` resta 2023, e le finestre del PT finiscono nel 2017.
  - LV: il termine del 5/1/2023 riguarda l'invio degli scontrini di
    dicembre, non gli acquisti; `end_date` 2022-12-31 resta.
  - PL: la fonte dà il 31/03/2017 come fine della lotteria, il brief come
    fine delle registrazioni; le estrazioni di giugno 2017 non sono state
    trovate. `end_year` 2017 in entrambi i casi.
  - EL: il titolo dell'articolo di forin.gr («10 estrazioni concluse») non è
    stato letto; la lotteria risulta in corso almeno fino a febbraio 2022,
    oltre la fine della finestra P5 (2020).
  - MT «in corso» e la data di inizio di LV dalla legge non verificati
    (fonti irraggiungibili); per LV l'avvio nella seconda metà del 2019 è
    confermato da lvportals.lv.
  - **Valori visti nonostante la regola di cecità (§2 del brief):** nessuno.
    Il messaggio del detector 1 conteneva il valore di AT 2005 (alterato e
    originale), mascherato prima della lettura; tutti gli altri comandi
    stampavano solo conteggi, hash, codici e intestazioni.

### Brief 02 — Bozze dei capitoli I e II

- **Data:** 2026-11-24.
- **Brief:** `docs/briefs/brief_02_bozze_cap1_cap2.md` (committato con questo
  record).
- **Commit:** `447aad2` (`references.bib`); `38e3232` (macro `\act`,
  multibib, sensori C1 e C3); `473c159` (`lottery_dates.csv`,
  `legal-sources.md`, note nuove e note corrette, PDF e testi di Allingham e
  Kahneman); `c023060` (script e Table 1); `2709b5c` (bozze e
  `websites-to-add.md`); questo record con `CLAUDE.md` e METHODOLOGY §5 nel
  commit che lo introduce. Nessun push.
- **Bibliografia (correzioni fatte in Zotero in conversazione il 24/11/2026,
  entrate con `447aad2`):** `fenochietto2021` con il secondo autore Benítez;
  `fooken2015` con gli autori Fooken, Hemmelgarn, Herrmann, titolo ripulito,
  serie «Taxation Papers» n. 51, editore e luogo, anno 2015; `poniatowski2025`
  con gli 11 autori persona e il titolo «VAT gap in Europe: Report 2025»;
  `banfi2019` con nome, data e sito; `nosenzo2014` con nomi per esteso e «van
  der Veen»; nuove `allingham1972` e `kahneman1979`. 20 voci; tutte le chiavi
  delle note in `literature/` esistono. Controlli verdi prima del commit.
- **Prodotto:**
  - `preamble.tex`: `\act{}` e multibib (`\newcites{web}{Websites}`,
    `\bibliographystyleweb{apalike}`); `main.tex`: elenco Websites dopo i
    References, con voce nell'indice. Nessun `latexmkrc`: latexmk (TeX Live
    2026) lancia già BibTeX su `web.aux` (in `build/` compare `web.bbl`).
  - `scripts/check_thesis.py`: C1 riconosce le varianti `web` e `\nocite`;
    C3 accetta `\act{` come fonte; C6 con il secondo generatore e `results/`
    fra le cartelle sorvegliate.
  - `literature/allingham_1972.md`, `literature/kahneman_1979.md`
    (formule e passi controllati sulle immagini delle pagine del PDF, non sul
    testo OCR); `reading-list.md`; `legal-sources.md`; `websites-to-add.md`
    (13 pagine).
  - `code/02_lottery_table.py` → `results/tab_eu_lotteries.tex` (Table 1).
  - `sections/01-vat-evasion.tex` (1.1, 1.2), `sections/02-receipt-lotteries.tex`
    (2.1, 2.2, 2.3). Passate con la skill humanizer: tolte le etichette in
    corsivo a inizio paragrafo, una frase d'annuncio, un passaggio fuori posto.
- **Controlli e detector** (copia della repository nello scratchpad):

  | Prova | Input cattivo | Esito |
  |---|---|---|
  | C3 | «The lottery started in 2021.» e «The lottery started in 2021 \act{Law 232/2016}.» | AVVISO solo sulla prima frase |
  | C1 | `\citepweb{chiave_inesistente}` | ROSSO: chiave segnalata con file e riga; anche C2 rosso («Citation `chiave_inesistente' undefined») |
  | multibib | `\citepweb{banfi2019}` | Banfi nel PDF sotto «Websites», assente dai References; copia buttata |

  `python scripts/check_thesis.py --tutto`: VERDE alla chiusura.
- **Portogallo, data di fine (brief §6.1):** nessuna fonte letta dice se le
  fatture emesse durante l'interruzione del 2023 generavano cupões. Lette:
  Portal das Finanças, «Retoma dos Sorteios Fatura da Sorte» (9/6/2023: tutte
  le estrazioni del primo semestre 2023 recuperate in giugno e luglio; quelle
  di gennaio l'8/6); dnoticias.pt (2/2/2023: le estrazioni di gennaio con i
  cupões delle fatture «desde o início do ano»); noticiasaominuto.com (nessuna
  risposta). Il PDF «Fatura_Sorte_Sorteios_Dez_2023» non è stato letto come
  testo. Decisione: `end_date` resta `2023-12`; la nota del CSV dice che la
  questione è aperta. `end_year` e finestre invariati.
- **Fonti normative** (dettagli in `legal-sources.md`). Lette (estratti,
  WebFetch del 24/11/2026): l. 232/2016, art. 1, co. 540-544, **testo
  originario** dalla Gazzetta Ufficiale; DL 34/2020, art. 141 (Normattiva);
  DL 183/2020, art. 3, co. 9-10 (Normattiva); l. 178/2020, art. 1, co. 1095
  (Gazzetta Ufficiale: la limitazione ai pagamenti elettronici cercata dal
  brief). Non lette: testo vigente e modifiche successive dei co. 540-544
  (blocco «commi 501-600» di Normattiva non raggiungibile, HTTP 500); terzo
  periodo del co. 540 come modificato; provvedimento ADM-Agenzia delle
  Entrate del 29/1/2021 (numero e testo non trovati; citato solo nella guida
  dell'Agenzia delle Entrate); provvedimento del 5/3/2020. Al CSV, riga IT,
  aggiunti gli URL della Gazzetta Ufficiale (l. 232/2016) e di Normattiva
  (DL 183/2020).
- **Dati di partecipazione italiani:** non trovati in fonti primarie (una
  ricerca: solo stampa e siti di consumatori). La frase non c'è.
- **Pagine del PDF:** 25 in tutto; capitolo I pp. 3-6, capitolo II pp. 7-12
  (sotto le lunghezze indicative del brief: circa 4 e 6 pagine contro 4-5 e
  7-8).
- **Segnaposto aperti (17):** 1.1 e 1.2 nessuno; 2.1 undici `WEB:` (MT, SK,
  RO, PL, SI, CZ, EL, LT, LV, HR due volte); 2.2 sei (`WEB:` camera.it e due
  volte la guida dell'Agenzia delle Entrate; provvedimento del 29/1/2021;
  rimborso al consumatore; terzo periodo del co. 540).
- **Avvisi rimasti:** C3 nessuno. C4 uno, «robust» in 2.3: è il termine
  statistico usato da Fenochietto e Benítez per Mattos et al. (2013),
  lasciato. Overfull box solo per gli URL lunghi dentro i `\placeholder`
  (spariscono con le citazioni).
- **Scelte e limiti:**
  - Burger e Schoeman e Wilks et al. citati senza pagina (pagine del
    postprint o assenti), nessuna citazione letterale da loro. Nessun valore
    del VAT gap dei paesi nelle bozze.
  - Nosenzo et al.: il brief diceva che i bonus «funzionano meno di quanto
    prevede ciascuna delle due teorie». La nota e il testo (pp. 628, 633,
    635) dicono un'altra cosa: i bonus non riducono lo shirking (50% contro
    44%, non significativo) e non lo alzano quanto prevede Nash (70%); i
    modelli con avversione alle perdite (IBE, QRE) descrivono meglio i dati.
    La bozza scrive questo.
  - Kahneman e Tversky distinguono la sovrappesatura (overweighting) dalla
    sovrastima (overestimation) delle probabilità piccole (p. 281); Banfi
    parla di «sovrastimare». La bozza usa «overweighted» e cita la
    distinzione.
  - Table 1: nome greco reso in inglese («Programme of public draws»), perché
    T1 non stampa l'alfabeto greco; nome croato senza date. Grecia con inizio
    gennaio 2017 (acquisti retroattivi, dal CSV) e stato «Ongoing» come nel
    CSV.
  - In 2.2 il confronto con il Brasile è più sfumato di quanto previsto dal
    brief: la guida dell'Agenzia delle Entrate (giugno 2021) descrive un
    controllo degli scontrini sul portale e la segnalazione degli esercenti
    che rifiutano il codice; il DL 183/2020, art. 3, co. 10, fa partire dal
    1/3/2021 il terzo periodo del co. 540. L'assenza di rimborso al
    consumatore resta un segnaposto.
  - Il titolo della bibliografia nel PDF è «Bibliography» (`\bibname` della
    classe report), mentre l'indice dice «References»: difetto precedente,
    non toccato. Da decidere (Mattia).
  - Overleaf con multibib: non provato (lo controlla Mattia).
- **Discrepanze trovate:**
  - **Pagine sbagliate nelle note, corrette:** Fenochietto e Benítez una
    pagina più alte dei numeri stampati (sezione sulle lotterie pp. 14-17;
    meccanismo p. 14, non 15; conclusione p. 22, non 23; Mattos et al. e
    Argentina p. 15). Fooken et al. una o due pagine più basse (Malta
    pp. 12-13; Slovacchia pp. 14-16, costi e benefici p. 16; Portogallo
    pp. 18-20, «no evaluation» p. 20; Georgia pp. 20-21). Poniatowski et al.:
    costi della lotteria maltese a p. 54, non pp. 52-53. Le pagine del brief
    (§7: Fenochietto p. 15 e p. 23; Fooken pp. 13-15 e p. 19; Poniatowski
    pp. 52-53 per i costi) seguono le note vecchie: nelle bozze ci sono le
    pagine corrette.
  - Slovacchia: la registrazione non era solo a mano; Fooken et al.
    (pp. 14-15) elencano anche la registrazione automatica da parte del
    venditore.
  - Portogallo: la ripresa delle estrazioni il 30/03/2023 (record del brief
    01) non è confermata dal Portal das Finanças, che data all'8/6/2023 le
    estrazioni di gennaio.
  - Fenochietto e Benítez danno per il Brasile un rimborso del 20% (p. 15),
    Naritomi del 30% (p. 3044): il 20% è il valore dopo agosto 2015
    (Fenochietto, p. 15). La bozza usa Naritomi.

### Passaggio — Siti in Zotero e fonti normative (24/11/2026, in conversazione, senza brief)

- Mattia ha inserito in Zotero le 13 pagine di `websites-to-add.md` con le
  chiavi proposte e la lingua impostata sulle 10 non inglesi; `references.bib`
  committato come `9adf259` e pushato da Mattia (unico push; `main` =
  `origin/main`).
- Pagine riaperte il 24/11/2026 (riassunto in brief 03, §4): confermano quanto
  le bozze prendevano da loro, salvo lvportals.lv, che dà l'ultima estrazione
  nel febbraio 2023 ma non dice che valevano gli scontrini fino a fine 2022.
  CNN Grecia conferma pagamenti con carta e bonifici; le regole croate
  (`porezna2026`) fissano il gioco dal 1/7/2026 all'11/1/2027 con estrazione
  casuale; Camera e guida dell'Agenzia delle Entrate: solo premi, nessun
  rimborso.
- Letti su Normattiva con il browser integrato (non WebFetch): testo vigente
  della l. 232/2016, art. 1, co. 540-544; d.lgs. 117/2026, art. 78, co. 3, che
  dal 1/1/2027 riprende il co. 540 (abrogato).
- Mattia ha copiato dal PDF ufficiale il testo della determinazione ADM-AdE
  32051/RU del 29/1/2021 in `literature/legal/`.
- Revisione delle bozze con Mattia; decisioni: i numeri aggregati di Naritomi
  restano solo in 2.3; la data di fine degli scontrini lettoni viene da
  lsm.lv, da mettere in Zotero; la percentuale di Banfi (0,0048% del gettito
  IVA) esce dal testo; l'abrogazione del co. 540 dal 2027 va in una nota a piè
  di pagina, non nel testo; la revisione diventa il brief 03 e il capitolo III
  passa al brief 04.
- *Nota aggiunta con il brief 04 (26/11/2026):* il brief 04 è diventato
  l'adeguamento alle regole d'Ateneo; il capitolo III e le misure concomitanti
  italiane passano al brief 05. Il testo sopra resta com'era.

### Brief 03 — Revisione dei capitoli I e II

- **Data:** 2026-11-24.
- **Brief:** `docs/briefs/brief_03_revisione_cap1_cap2.md` (committato con
  questo record).
- **Commit:** `095fcc0` (`literature/legal/`); `3045f5f` (preambolo);
  `71ace05` (`references.bib` con la voce `lsm2023`, aggiunta da Mattia in
  Zotero prima del brief e trovata non committata: committata a parte, file
  non modificato); `781f8fc` (`legal-sources.md`, `websites-to-add.md`, note
  di Banfi e Fooken, `lottery_dates.csv`); `816061a` (testo); questo record con
  il brief. Nessun push.
- **Prodotto:**
  - `preamble.tex`: `combelow` (titolo rumeno di `avocatnet2022`: nel PDF la
    «ț» esce con la virgola sotto); `\bibname` = «References», anche dentro
    `\captionsenglish` perché babel lo reimposta a `\begin{document}`.
  - 1.1: paragrafo su Naritomi senza il 21%, con rinvio alla 2.3; tolto
    l'ultimo paragrafo («the firm … receives nothing»).
  - 1.2: Nosenzo (IBE e QRE con avversione alle perdite, pp. 629-630, 635);
    Bazart con il premio all'esercente italiano; Banfi e Kahneman-Tversky
    riscritti come da brief; «Survey evidence from Portugal».
  - 2.1: frase senza fonte sui «most countries» tolta; Grecia da `cnngr2017`;
    misure portoghesi precedenti la lotteria (Fooken p. 18, Banfi p. 4); gli
    11 segnaposto `WEB:` diventati `\citepweb`, più `lsm2023` (già in
    `references.bib`) per la Lettonia; Croazia fino all'11/1/2027; nota della Table 1 nuova.
  - 2.2 riscritta sul testo del brief (determinazioni 80217/RU, attraverso la
    32051/RU, e 32051/RU; nota a piè di pagina sul d.lgs. 117/2026).
  - 2.3: Wan «at least 17.1 percent, depending on the specification»; limiti
    di Burger e Schoeman; ultimo paragrafo senza la frase sulla conferma.
  - `legal-sources.md`: righe aggiornate (l. 232/2016 vigente, l. 178/2020,
    32051/RU con le pagine, 80217/RU), riga nuova per il d.lgs. 117/2026,
    «Acts not yet looked for» con 168441/RU, d.lgs. 127/2015 e cashback;
    definizione di «letto» con il browser in conversazione.
  - `websites-to-add.md`: colonna «Inserted» (13 righe, correzione su
    lvportals.lv) e riga di lsm.lv (già inserita come `lsm2023`).
  - Note: avviso sulla percentuale in `banfi_2019.md`; in `fooken_2015.md` la
    pagina (18) della detrazione portoghese del 15%, che era già nell'intervallo
    della nota.
  - **`data/manual/lottery_dates.csv`, riga IT:** aggiunto l'URL del PDF della
    32051/RU alle `sources` e, nelle `notes`, che la data di avvio segue dal
    suo calendario (art. 1, lett. r, nn. 4-5). Date invariate; C6 rigenera la
    Table 1 identica.
- **Controlli:** `python scripts/check_thesis.py --tutto` VERDE alla chiusura
  (C1, C2, C6 OK). Nessun controllo nuovo, quindi nessuna prova su input
  cattivi. Segnaposto aperti: zero. PDF di 26 pagine: capitolo I pp. 3-6,
  capitolo II pp. 7-12; References a p. 19 con quel titolo, Websites a p. 21
  (titolo e voce dell'indice «Websites»); le 13 pagine più `lsm2023` sono
  nell'elenco Websites e non nei References; Table 1 con la nota nuova; nota a
  piè di pagina in 2.2 (p. 11), accettata da C3 grazie a `\act{}`.
  `\citepweb{camera2021,ade2021}` compila con due chiavi.
- **Avvisi rimasti:**
  - C4: solo «robust» in 2.3 (Mattos et al.), come previsto.
  - C3: tre avvisi nuovi, tutti su testo dato dal brief e quindi lasciato:
    nota della Table 1 («Status as of November 2026», una data); 2.2, «The
    rules in force since 2021 give consumers part of this» (una data); 2.2,
    la frase sugli importi dei premi, la cui fonte (\act sulla 32051/RU,
    lett. l) è nella frase seguente. Per l'ultima Mattia può decidere se
    spostare o duplicare il rinvio alla lett. l).
- **Scelte e limiti:**
  - 1.2, fine del paragrafo su Fooken e Wilks: con «Survey evidence from
    Portugal» il seguito «in Portugal the lottery» diventava ripetitivo; resta
    «the lottery ranks…». Nessun'altra parola fuori dal brief. La prosa è
    quella del brief (già passata con la humanizer); le sole aggiunte mie sono
    di una parola, per questo non ho ripassato la skill.
  - 2.1, Portogallo: Banfi (p. 4) dice che, come in Brasile, la lotteria
    portoghese venne con altre misure, che possono aver contribuito al calo
    dell'evasione; l'inferenza regge per Portogallo e Brasile. La Mongolia non
    è in Banfi: il confronto si appoggia a Fenochietto e Benítez (p. 14),
    citati nel paragrafo precedente. Frase lasciata come da brief.
  - URL dei siti in `howpublished` senza `\url`: nessun overfull, ma righe
    molto spaziate nell'elenco Websites (18 underfull box). Da risolvere in
    Zotero o nella rifinitura.
- **Discrepanze trovate:**
  - Banfi (p. 1): 53 milioni pari allo «0,0048 per cento del gettito IVA nel
    2018» è incoerente (implicherebbe un gettito di circa 1.100 miliardi). Tolta
    dal testo, avviso nella nota; valore giusto non calcolato.
  - `legal-sources.md` descriveva i co. 1096-1097 della l. 178/2020 come
    trattamento fiscale del cashback: per le premesse della 32051/RU il
    co. 1096 modifica l'art. 18, co. 2 del DL 119/2018. Corretto; i due commi
    restano non letti.
  - La bozza del brief 02 faceva segnalare ai consumatori «irregolarità»
    negli scontrini: la guida descrive il controllo degli scontrini, l'art. 13
    nuovo l'assistenza tecnica e le segnalazioni del co. 540 (rifiuto del
    codice). Tolto.
  - lvportals.lv non dice che gli scontrini valevano fino a fine 2022: ora la
    frase cita `lsm2023`.
  - «The firm whose compliance is at stake receives nothing» (1.1) è smentito
    dai premi agli esercenti italiani (32051/RU, lett. h e l). Tolto.
  - Pagine della 32051/RU: il brief (§5.3) dà c) p. 3, l) p. 4, n) pp. 5-6,
    p) p. 6, r) p. 7, leggendo i numeri in linea come inizio di pagina.
    L'intestazione del file dice che sono a fine pagina, la copia finisce con
    «8» dopo le firme e il testo prima del «2» è lungo circa due pagine: in
    `legal-sources.md` ci sono c) p. 4, h) e l) p. 5, n) pp. 6-7, p) p. 7,
    r) p. 8. Da confermare sul PDF (Mattia).
  - Non corretto (fuori dal brief): il commento di `preamble.tex` sul
    multibib rinvia a un `latexmkrc` che non esiste (il record del brief 02
    dice che non serve).
- **Correzioni dopo il riepilogo** (decise in conversazione il 24/11/2026):
  - 2.2, premi: il rinvio segue subito gli importi (co. 542; art. 9 della
    80217/RU come sostituito dalla 32051/RU, lett. l); la frase sul biglietto
    vincente ha il suo (art. 7, co. 7-bis, aggiunto dalla 32051/RU, lett. h,
    n. 4). Avviso C3 risolto.
  - 2.2: «The rules in force since 2021…» diventa «The rules adopted when the
    lottery started…». Avviso C3 risolto.
  - 2.1, Portogallo: ogni paese di confronto ha la sua fonte, cioè il Brasile
    Banfi (p. 4) e la Mongolia Fenochietto e Benítez (p. 14).
  - `preamble.tex`: il commento del multibib non rinvia più a un
    `latexmkrc` inesistente (latexmk lancia BibTeX su `web.aux` senza
    configurazione).
  - L'avviso C3 su «Status as of November 2026» nella nota della Table 1
    resta, accettato come «robust»: la data serve perché ad aprile 2027 il
    gioco croato sarà finito.
  - Le pagine della 32051/RU in `legal-sources.md` sono corrette (numeri a
    fine pagina): il brief 03 sbagliava di uno.
  - Il messaggio del commit `71ace05` dice «aggiunta in Zotero da Mattia», ma
    la voce `lsm2023` l'ha aggiunta Claude in conversazione. La storia non si
    riscrive.
  - `check_thesis.py --tutto` VERDE: C3 un avviso (la data della Table 1),
    C4 un avviso («robust»), zero segnaposto.

### Brief 04 — Adeguamento alle regole d'Ateneo

- **Data:** 2026-11-26.
- **Brief:** `docs/briefs/brief_04_regole_ateneo.md` (committato con questo
  record).
- **Commit:** `d4729ad` (frontespizio e sezione sull'IA); `0103a84`
  (impaginazione, script, Table 1 rigenerata); `4642c7b` (scadenze,
  METHODOLOGY §1, `CLAUDE.md`, `.gitignore`, numerazione); questo record con
  il brief. Nessun push.
- **Prodotto:**
  - `sections/titlepage.tex`: Academic Year 2025/2026. Il resto invariato.
  - `sections/00-ai-use.tex` (nuovo), incluso in `main.tex` dopo l'indice:
    `\chapter*` con voce nell'indice, testo del brief §3.2 alla lettera, tre
    `\placeholder` lasciati aperti.
  - `code/02_lottery_table.py`: colonne «Lottery» e «End or status» con
    `>{\raggedright\arraybackslash}p{...}`; `array` in `preamble.tex`;
    `results/tab_eu_lotteries.tex` rigenerato (cambia solo la riga
    `tabular`).
  - `sections/02-receipt-lotteries.tex`: Table 1 da `[htbp]` a `[!htb]`.
    Contenuto, didascalia e `\source` invariati.
  - `preamble.tex`: `etoolbox` e `\AtBeginEnvironment{thebibliography}{\raggedright}`.
  - `main.tex`: `\pagenumbering{gobble}` spostato prima del frontespizio.
  - `admin/deadlines.md` riscritto; METHODOLOGY §1; `CLAUDE.md` (mappa,
    regola sulla sezione IA, a.a. nel frontespizio); `.gitignore` con
    `Saramin_*.pdf`; numerazione dei brief (sotto).
- **Impaginazione, voce per voce** (PDF di `build/`, 28 pagine):

  | Voce | Esito |
  |---|---|
  | Ordine delle parti | frontespizio, indice, sezione IA, introduzione, capitoli I-IV, conclusioni, References, Websites. OK, invariato salvo la sezione IA |
  | Margini e giustificazione | `geometry` 3/3/2,5/2,5 cm; testo giustificato (default). OK, invariato |
  | Carattere e interlinea | `mathptmx` (font incorporati: NimbusRomNo9L, cioè Times), 12 pt, `\onehalfspacing`. OK, invariato |
  | Note a piè di pagina | `\footnotesize` ridefinito a 11 pt; `setspace` le tiene a interlinea singola. OK, invariato |
  | Numeri di pagina | in basso al centro. **Corretto:** la pagina bianca dopo il frontespizio stampava «2»; ora frontespizio, pagina bianca e indice non hanno numero |
  | Titoli dei capitoli | 14 pt, grassetto, centrati, «Chapter II» poi titolo, pagina nuova. OK, invariato |
  | Titoli dei paragrafi | 12 pt, grassetto, rientrati, «2.1.» poi titolo. OK, invariato |
  | Sottoparagrafi | 12 pt corsivo, stesso rientro (formato in `preamble.tex`; nessun sottoparagrafo nel testo per ora). OK, invariato |
  | Parti principali su pagina dispari | tutte su pagina fisica dispari (sezione IA p. fisica 5, numero 1), con pagina bianca prima se serve. OK |
  | Tabelle | Table 1 con numerazione propria, didascalia, nota e `\source` sotto, date a livello di mese. **Corretto:** prima stava da sola in una pagina (p. 10, metà vuota); ora è in cima a p. 10, la pagina dopo il rinvio (p. 9), seguita dal testo. Colonne senza spazi larghi |

  Elenchi bibliografici (prova §4.3): con le voci allineate a sinistra gli
  underfull `\hbox` passano da 13 (3 nei References, 10 nei Websites; il
  brief ne contava 18, conteggio di prima) a 0, senza overfull nuovi; titoli,
  voci dell'indice (References p. 21, Websites p. 23) e ordine invariati.
  Tenuta.
- **Prova PDF/A** (copia nello scratchpad, build vera intatta):
  `\usepackage[a-2b]{pdfx}` dopo `babel`, `\usepackage[hidelinks]{hyperref}`
  sostituito da `\hypersetup{hidelinks}` (pdfx carica hyperref: caricarlo di
  nuovo con opzioni darebbe un conflitto), `main.xmpdata` con titolo,
  autore, lingua `en-GB`, soggetto e parole chiave.
  - Compila senza errori (latexmk, 28 pagine). Testo estratto identico a
    quello della build vera; titoli e voci «References» e «Websites» e
    citazioni multibib invariati.
  - Il PDF dichiara la conformità: XMP con `pdfaid:part` 2 e
    `pdfaid:conformance` B, PDF 1.7, output intent `GTS_PDFA1`, metadati
    (titolo, autore, soggetto) letti da `pdfinfo`, font tutti incorporati.
  - Nessun validatore disponibile (veraPDF, qpdf, Ghostscript assenti):
    conformità dichiarata, non verificata.
  - Nella build vera cambierebbero: la riga di `pdfx` in `preamble.tex`, la
    riga di `hyperref` diventata `\hypersetup`, un file `main.xmpdata` nella
    radice (anche su Overleaf). Avvisi in più: pdfx porta i colori in RGB
    (`\placeholder` rosso compreso). L'avviso `Hfootnote.1` c'è già nella
    build vera.
- **Numerazione dei brief:** il rinvio al «brief 04» per il capitolo III non
  è nel record del brief 03 ma nel passaggio del 24/11/2026 che lo precede:
  testo lasciato com'era, con una riga di nota sotto. In
  `literature/legal-sources.md` («Acts not yet looked for») ora c'è brief 05.
- **Controlli:** `python scripts/check_thesis.py` dopo ogni gruppo;
  `--tutto` VERDE alla chiusura (C1, C2, C6 OK; C6 con la Table 1 nuova).
  C3: un avviso, quello già accettato nel brief 03 (data della Table 1);
  nessun avviso sulla sezione IA. C4: un avviso («robust»), già noto.
  Segnaposto aperti: i tre della sezione IA. Nessun controllo nuovo.
  Pagine (numeri stampati): sezione IA p. 1, introduzione p. 3, capitolo I
  pp. 5-8, capitolo II pp. 9-14, References p. 21, Websites p. 23.
- **Scelte e limiti:**
  - `[!htb]` invece di `[!htbp]`: con la `p` la tabella finiva comunque in
    una pagina di soli float, perché a p. 9 non c'è spazio.
  - In `admin/deadlines.md` le fonti sono l'elenco del brief §9 in fondo al
    file, non una per riga: il brief non dice quale pagina dà ogni data.
  - Non corretti, fuori dalle voci del brief: le pagine bianche fra le parti
    stampano il numero (stile `plain`); l'ultima riga della `\source` della
    Table 1 è centrata dal `\centering` della tabella; tre avvisi pdfTeX
    «destination with the same identifier (name{page.})» per le pagine senza
    numero, già presenti prima del brief; due underfull `\vbox` (pp. 7 e
    10), non esaminati.
- **Discrepanze trovate (bozza della sezione IA rispetto ai record):**
  - «searching for sources»: i record documentano ricerche web per le date
    delle lotterie (brief 01) e per i dati italiani (brief 02); che la
    ricerca dei paper sia stata fatta con l'IA non è scritto (il passaggio
    del 23-24/11 dice solo che le note sono state scritte in conversazione).
  - «The author decided … the method of Chapter III»: il record del passaggio
    del 23-24/11 spiega la scelta di Burger e Schoeman ma non dice chi l'ha
    presa.
  - «Claims about a paper were checked against the paper's text»: la regola
    di §3 ammette anche la nota del paper come fonte; il controllo sul testo
    è documentato per alcune affermazioni (brief 02 e 03), non per tutte.
  - Usi documentati che la bozza non nomina: correzioni e una voce
    (`lsm2023`) inserite in Zotero in conversazione (brief 02, brief 03);
    lettura di Normattiva con il browser integrato; compilazione di
    `data/manual/lottery_dates.csv` dalle fonti verificate (brief 01).
  - Nessuna correzione fatta: decide Mattia.
- **Correzione della sezione IA** (decisa in conversazione il 26/11/2026):
  testo di `sections/00-ai-use.tex` sostituito con quello dato da Mattia,
  commento iniziale e tre `\placeholder` invariati.
  - Ricerca delle fonti: ora «searching for literature beyond the papers
    suggested by the supervisor», cioè la letteratura oltre i paper indicati
    dalla relatrice.
  - Metodo del capitolo III: ora l'autore «chose the approach … among
    options prepared with the AI tools», coerente con
    `literature/ch3-reference-options.md` preparato in conversazione.
  - Controllo delle affermazioni sui paper: ora ognuna viene dal testo o da
    una nota scritta da quel testo, con le pagine, come dice la regola di §3.
  - Usi non nominati: punto nuovo sulla raccolta delle date delle lotterie e
    dei testi ufficiali degli atti e sull'inserimento delle voci in Zotero.
  - `check_thesis.py --tutto` VERDE: C3 e C4 con i soli avvisi già noti,
    nessuno sulla sezione IA; segnaposto aperti i tre della sezione IA;
    PDF ancora di 28 pagine.
  - Commento in testa a `sections/00-ai-use.tex` aggiornato: rinvia a
    questa correzione.

### Brief 04b — README della repository

- **Data:** 2026-11-26.
- **Brief:** `docs/briefs/brief_04b_readme.md` (committato con questo
  record).
- **Commit:** `4be0707` (`README.md`, `CLAUDE.md`, METHODOLOGY §5); questo
  record con il brief. Nessun push: Mattia controlla prima come GitHub
  mostra il README.
- **Numerazione:** brief 04b, fuori serie. Il capitolo III resta al brief
  05, come già scritto in questo §4 e in `literature/legal-sources.md`.
- **Prodotto:**
  - `README.md` (nuovo, 135 righe), in inglese: titolo e paragrafo iniziale,
    Status, Repository layout, Requirements, Building the PDF, Data and
    tables, Checks, Bibliography and sources, How the work is organised,
    Access and copyright. Nessun risultato, nessuno stato dei capitoli,
    nessun numero dai dati, nessun dato di `admin/`, niente matricola né
    email.
  - `CLAUDE.md`: riga di `README.md` nella mappa; regola «README» (si
    aggiorna nello stesso brief che cambia cartelle, comandi di build o
    script di `code/`); `README.md` fra i documenti in inglese nella
    sezione Lingua, per restare allineato a §5 (non chiesto dal brief).
  - METHODOLOGY §5, Lingua: `README.md` fra i documenti in inglese.
  - Sezione sull'IA: il brief non cambia come si usa l'IA;
    `sections/00-ai-use.tex` non toccato.
- **Lingua:** inglese, come `data/README.md` e la tesi (brief §2.1), da
  confermare con Mattia.
- **Verifica da un clone pulito** (`git clone` della repository locale al
  commit `4be0707` nello scratchpad, PowerShell, comandi come scritti nel
  README; primo `pdftotext` nel PATH quello di TeX Live):

  | Comando | Esito |
  |---|---|
  | `latexmk -pdf main.tex` | exit 0; `main.pdf` nella radice, 28 pagine; BibTeX eseguito su `main.aux` e `web.aux` |
  | `latexmk -pdf -outdir=build main.tex` | exit 0; `build/main.pdf`, 28 pagine; BibTeX su entrambi |
  | `python -X utf8 code/01_extract_vat_gap.py` | exit 0; i due controlli OK, 925 righe scritte |
  | `python code/02_lottery_table.py` | exit 0; 12 righe scritte |
  | `python scripts/check_thesis.py` | VERDE; C6 saltato (nessuna modifica di contenuto) |
  | `python scripts/check_thesis.py --tutto` | VERDE; C6 OK, 2 generatori |

  Nessun file non tracciato mancante (logo, `references.bib` e PDF del
  report sono tracciati). Dopo lo script 01, `git status` segna il CSV
  come modificato: pandas su Windows lo scrive con fine riga CRLF, git lo
  normalizza a LF (`.gitattributes`) e `git diff` è vuoto. Comportamento
  dello script, non del README; non corretto. Clone cancellato alla fine.
- **Percorsi e link** (script nello scratchpad: link Markdown relativi e
  percorsi in `` `...` `` contro `git ls-files`, più `README.md` stesso;
  provato prima su un file con `docs/nonexistent.md` e `code/03_fake.py`,
  entrambi segnalati): 23 link, tutti esistenti. Dei 31 percorsi in codice,
  7 segnalati e accettati: sono nomi relativi alla cartella della stessa
  riga o frase (`raw/`, `processed/`, `manual/` in `data/`; `txt/` in
  `literature/papers/`; `check_thesis.py`, `style_blocklist.txt` in
  `scripts/`) e l'estensione `.xlsx`. `main.pdf` e `build/` non sono
  tracciati: il README li dà come generati e ignorati.
- **Stile** (C4 non legge il README; regole applicate a mano con uno
  script nello scratchpad, stesse espressioni di C4 per lineette e
  blocklist; provato prima su una riga con «—» e «crucial», entrambi
  segnalati): 9 segnalazioni, tutte accettate. Lineette: i separatori
  `|---|` delle tabelle Markdown e l'opzione `--tutto`. Blocklist: «key»
  una volta, come sostantivo (chiave di `\cite`). Prosa riletta con la
  skill humanizer: nessuna modifica.
- **Controlli:** `python scripts/check_thesis.py --tutto` VERDE prima del
  primo commit e alla chiusura: C1, C2, C6 OK; C3 e C4 con i soli avvisi già
  noti (data della Table 1, «robust»); 28 pagine, 3 `\placeholder` aperti.
- **Scelte e limiti:**
  - Python: nessuna versione minima scritta nella repository; il README
    dice «Python 3» e la versione con cui gli script sono stati eseguiti
    (3.14.10). Pacchetti esterni: pandas e openpyxl (quest'ultimo non è
    importato: lo usa pandas per gli `.xlsx`, come dice la docstring di
    `code/01_extract_vat_gap.py`). TeX Live 2026 dal percorso di latexmk.
  - Università: il frontespizio ha solo il logo; «Ca' Foscari University of
    Venice» viene dal nome del modello ufficiale e da METHODOLOGY §1.
  - Relatrice scritta come nel frontespizio («Ch.ma Prof.ssa Valeria
    Maggian»).
  - Ordine degli script: 01 poi 02, come numerati; 02 non usa l'output di
    01.
  - Condizioni di riuso dei dati della Commissione non lette: il README
    indica solo la fonte.
  - Nessun `requirements.txt` né altro file di ambiente.
- **Discrepanze trovate (mappa di `CLAUDE.md` rispetto a `git ls-files`):**
  - `figures/`: la mappa dice «figure generate e logo»; tracciato c'è solo
    il logo (e `.gitkeep`).
  - Tracciati ma non nella mappa: `literature/legal/` (testo della
    determinazione 32051/RU), `.claude/` (hook e impostazioni; l'hook è
    descritto nella sezione sui sensori), `.gitattributes`.
  - `build/` è nella mappa ma ignorato, come la mappa stessa dice.
  - Mappa non corretta: decide Mattia.
- **Correzioni di Mattia** (26/11/2026, in conversazione, dopo il record):
  nel README la relatrice è «Prof. Valeria Maggian» (non più come nel
  frontespizio) e la riga su Overleaf in «Building the PDF» è tolta.

### Brief 04c — Tabella e sintesi nella sezione 2.3

- **Data:** 2026-11-27.
- **Brief:** `docs/briefs/brief_04c_tabella_2_3.md` (committato con questo
  record).
- **Origine:** commento ricorrente di chi ha letto i capitoli I e II il
  27/11/2026 (discutere di più i risultati, tabelle e grafici di confronto).
  Mattia ha deciso di accoglierlo solo con una tabella e un paragrafo di
  sintesi nella 2.3; niente figure, capitoli III e IV non toccati.
- **Numerazione:** brief 04c, fuori serie come il 04b. Il capitolo III resta
  al brief 05.
- **Commit:** `b7ddbd7` (solo `sections/02-receipt-lotteries.tex`, annullabile
  da solo); questo record con il brief. Nessun push.
- **Prodotto:**
  - Table 2 (`tab:evidence`), float `[!htb]` dopo il primo capoverso della
    2.3: cinque colonne `p{}` (`booktabs`, `\small`), righe Naritomi, Wan,
    Slovacchia (da `fooken2015`), Wilks, Burger e Schoeman; riga `\source`
    con la compilazione dell'autore e gli studi lasciati fuori (Mattos et al.
    attraverso Fenochietto e Benítez; Fenochietto e Benítez e il report della
    Commissione come rassegne e valutazioni).
  - Rimando: frase nuova all'inizio del primo capoverso («Table~\ref{tab:evidence}
    summarises the studies discussed in this section.»). Nessun'altra frase
    esistente toccata.
  - Paragrafo di sintesi (145 parole senza le citazioni) prima dell'ultimo
    paragrafo della 2.3, passato con la skill humanizer (nessuna modifica).
  - Sezione sull'IA: il brief non cambia come si usa l'IA;
    `sections/00-ai-use.tex` non toccato. `README.md` e indice (§2) invariati.
- **Pagine citate** (brief §4.2; tutte uguali a quelle della 2.3 per la
  stessa affermazione):

  | Affermazione | Chiave | Pagina | Dove |
  |---|---|---|---|
  | +21% del fatturato dichiarato nel retail in quattro anni | `naritomi2019` | pp. 3033-3034 | tabella, paragrafo |
  | programma con rimborsi, premi e reclami | `naritomi2019` | pp. 3033-3034 | paragrafo |
  | periodo dei dati, 2004-2011 | `naritomi2019` | p. 3046 | tabella (fatto nuovo, vedi sotto) |
  | 37 distretti, 1998-2003; almeno 17,1%; nessun effetto sul gettito totale | `wan2010` | pp. 615-617 | tabella, paragrafo |
  | stima slovacca: ultimo trimestre 2013, 8 milioni contro 1,6, giudicata modesta | `fooken2015` | p. 16 | tabella, paragrafo |
  | 931 consumatori, campione autoselezionato, premio al 6,4% | `wilks2019` | nessuna (PDF senza numeri di pagina) | tabella, paragrafo |
  | confronto descrittivo, gap più bassi «possibly not always» | `burger2021` | nessuna, come nella 2.3 | tabella, paragrafo |
  | Mattos et al. noto attraverso Fenochietto e Benítez | `fenochietto2021` | p. 15 | `\source` |

  «Close to one between two cities» (Wan) è un'osservazione della nota, non
  di Wan: senza citazione, come nella 2.3.
- **Controlli:**
  - Prova di C3 (brief §4.1): una riga di prova con «1998» e nessuna
    `\cite` dentro la tabella non è stata segnalata. Il sensore divide in
    frasi solo su punto, riga vuota o comando d'ambiente: le righe della
    tabella diventano una frase sola e la `\cite` della riga di Naritomi
    copre la cifra. Sensore non modificato; riga tolta. Controllo a mano:
    ogni cella con una cifra ha la sua citazione nella stessa cella
    (Setting di Naritomi e Wan, Data and method di Slovacchia e Wilks, tutte
    le Main finding con cifre); le celle di Burger e Schoeman non hanno
    cifre.
  - C4: nessun avviso nuovo (resta solo «robust»); intervalli scritti «to»
    nelle celle, trattini solo dentro le opzioni di `\citep`, che C4 toglie.
  - Compilazione: nessun overfull box nel log. Table 2 su una pagina intera,
    p. 13 della numerazione (p. 17 del PDF), compilata con il `main.tex` di
    lavoro di Mattia (sezione IA commentata, modifica non committata e non
    toccata): con `main.tex` di HEAD la pagina può spostarsi. La riga
    `\source` arriva vicina al numero di pagina, senza sovrapporsi.
  - `python scripts/check_thesis.py --tutto` VERDE: C1, C2, C6 OK; C3 e C4
    con i soli avvisi già noti; 28 pagine, 1 `\placeholder` aperto (quello
    della tabella; la sezione IA era esclusa dalla compilazione).
- **Segnaposto:** cella Setting di Wilks, `\placeholder{survey period}`: né
  la nota né il testo danno il periodo del sondaggio (il testo ha solo le
  date di ricezione e revisione dell'articolo, 2018).
- **Scelte e limiti:**
  - Naritomi, periodo dei dati: non è nella 2.3 né nella nota. La nota
    indica la sezione II per il programma; nella sezione II del testo
    (`literature/papers/txt/`) i dati delle imprese vanno da gennaio 2004 a
    dicembre 2011, p. 3046. Preso da lì, con la pagina.
  - Naritomi, «retail vs wholesale, before and after»: dalla nota (p. 3033),
    come nell'esempio del brief.
  - Ogni cella con cifre ha la sua citazione, anche dove la riga ne ha già
    una: più ingombro, ma ogni numero ha la fonte accanto.
  - «Fatura da Sorte» viene dalla Table 1, non dalla 2.3.
  - Main finding di Naritomi: solo il 21%, come dice il brief; il 25,9% e il
    9,3% restano nel testo.
  - C3 legge una tabella scritta nel testo come una sola frase: una `\cite`
    in qualunque riga copre le cifre di tutte le altre. Per le tabelle del
    capitolo III il controllo riga per riga (o cella per cella) va previsto
    nel brief 05.
- **Discrepanze trovate:** nessuna nuova fra 2.3, note e testi.
- **Correzione del 27/11/2026** (in conversazione, dopo il riepilogo; commit
  `475ccf2`, solo `sections/02-receipt-lotteries.tex`):
  - Wilks: la data del sondaggio non c'è. Verificato in
    `literature/papers/txt/wilks_2019.txt`, sezione «Data and method»
    (righe 318-326: n = 942, snowball, questionario online, nessuna data) e
    nel resto del testo: le sole date sono quelle editoriali (ricezione
    18/7/2018, revisione, download 2019) e quelle del contesto portoghese.
    Il segnaposto diventa «survey date not reported»; `\placeholder` aperti:
    zero.
  - Celle cambiate (nessun fatto tolto o aggiunto, citazioni e pagine
    uguali): Setting di Naritomi («São Paulo state, Brazil; Nota Fiscal
    Paulista, whole programme (rebates, lottery prizes, complaints)») e sua
    Data and method («Administrative tax returns of firms in a single state,
    2004 to 2011 (p. 3046); retail vs wholesale, before and after»); Setting
    di Wan («Beijing and Tianjin, China; lottery receipt system») e Data and
    method («Panel of 37 districts, 1998 to 2003 (pp. 615-617); regression
    on observational data; adoption varies mainly between the two cities»);
    Setting della Slovacchia («Slovakia, national receipt lottery») e Data
    and method («Estimate of the Slovak authorities, not a study:
    extrapolation from the last quarter of 2013 in restaurants and retail
    (p. 16)»); Setting di Wilks («Portugal, Fatura da Sorte; survey date not
    reported»); Setting di Burger e Schoeman («Six EU lotteries») e Data and
    method («Descriptive comparison of the Commission's VAT gap figures
    before and after each start, country by country; no tests, no countries
    without a lottery»). «Panel» viene da «observational panel data» della
    versione precedente.
  - Larghezze delle colonne da 2,1/2,7/2,9/2,1/3,5 cm a 2,0/2,4/3,6/1,9/3,4
    cm (totale invariato, 13,3 cm); corpo `\small`, margini e interlinea
    invariati.
  - Spazio: la tabella sta in cima a p. 12 della numerazione (p. 16 del
    PDF), circa quattro quinti della pagina, e sotto seguono due righe di
    testo. Compilata con il `main.tex` di lavoro (sezione IA commentata, non
    toccato né committato): con la sezione IA attiva la pagina può
    spostarsi.
  - `check_thesis.py --tutto` VERDE, solo gli avvisi già noti (data della
    Table 1, «robust»); nessun avviso C4 sulle celle; nessun overfull box.

### Brief 05a — Correzioni della relatrice ai capitoli I e II

- **Data:** 2026-12-14.
- **Brief:** `docs/briefs/brief_05a_correzioni_relatrice.md` (committato con
  questo record).
- **Origine:** mail della relatrice del 14/12/2026 sui capitoli I e II
  (testo in §2 e in `admin/supervisor.md`): riferimenti mancanti («?») e
  pagina solo nelle citazioni letterali, come nelle istruzioni del
  Dipartimento (§3); sul capitolo III, richiesta di un approccio tipo diff in
  diff, registrata in §2 e lasciata al brief 05.
- **Numerazione:** brief 05a, fuori serie come il 04b e il 04c. Il capitolo
  III resta al brief 05.
- **Commit:** `a4ebd8c` (pagine nelle citazioni, solo
  `sections/01-vat-evasion.tex` e `sections/02-receipt-lotteries.tex`);
  `f4ab5ab` (C7 in `scripts/check_thesis.py`, regole in §3 e §5,
  `CLAUDE.md`, `README.md`, `.gitignore`); `f4b92ec` (relatrice:
  `admin/supervisor.md` e §2); questo record con il brief. Nessun push.
- **Causa dei «?»:** il PDF inviato (`904394_tesi_capitoli_I-II.pdf`,
  1/12/2026) era compilato nella radice senza BibTeX su `web.aux`; le 17
  citazioni indefinite del suo log erano tutte `\citepweb` (diagnosi del
  brief §1). Il sorgente era giusto: C2 compila in `build/` con latexmk.
  Rimedio: regola sul PDF da consegnare (§5, `CLAUDE.md`, `README.md`);
  `904394_*.pdf` in `.gitignore`.
- **Prodotto:**
  - Pagine (brief §3.1), con uno script usa e getta non committato: 79
    citazioni con pagina nell'opzione prima (26 nel capitolo I, 53 nel II;
    righe: 26 e 52, perché la riga 68 del capitolo II ne ha due), 5 rimaste
    nelle citazioni letterali, 74 spostate nei commenti `% <chiave> p. N`.
    Per chiave (prima = letterali + commenti): allingham1972 2 = 0 + 2;
    banfi2019 5 = 0 + 5; bazart2011 4 = 1 + 3; fenochietto2021 8 = 0 + 8;
    fooken2015 17 = 0 + 17; kahneman1979 4 = 1 + 3; naritomi2019 12 = 0 +
    12; nosenzo2014 4 = 0 + 4; pomeranz2015 4 = 1 + 3; poniatowski2025 13 =
    2 + 11; wan2010 6 = 0 + 6. Verifica indipendente sul sorgente: le coppie
    (chiave, pagina) di HEAD coincidono con opzioni rimaste più commenti, e
    tolte opzioni e commenti nessuna riga cambia. Verifica sul PDF
    (`pdftotext`, confronto parola per parola con il PDF di prima): le sole
    differenze sono le pagine tolte, i numeri di pagina e le sillabazioni
    spostate. Nessuna citazione con pagina negli altri file di `sections/`.
  - Citazioni letterali tenute con la pagina: `pomeranz2015` p. 2544 (cap.
    I, riga 16), `bazart2011` pp. 135, 140--141 (riga 112), `kahneman1979`
    p. 281 (riga 129), `poniatowski2025` p. 53 (cap. II, riga 288),
    `poniatowski2025` p. 51 (riga 320).
  - C7 in `scripts/check_thesis.py` (avviso): citazione con «p.» o «pp.»
    nell'opzione senza un `\enquote` prima di lei nella stessa frase, con la
    segmentazione di C3; docstring aggiornata.
  - Regole: aggiunta datata alla regola sui numeri (§3); voci «Pagine nelle
    citazioni» e «PDF da consegnare» in §5; `CLAUDE.md` (riga sulle pagine,
    C7, sezione Build senza Overleaf e senza la compilazione nella radice);
    `README.md` (Building the PDF e riga di C7, in inglese).
  - `docs/rewrite/LEGGIMI.md` (file non tracciato di Mattia): solo il punto
    sulle citazioni riportate da Claude, ora senza pagina e con il commento.
  - Relatrice: `admin/supervisor.md` (Cronologia, Indicazioni, Prossimo
    contatto) e §2 (vincoli, capitolo III). P1-P12 non toccati.
  - Sezione sull'IA: il brief non cambia come si usa l'IA;
    `sections/00-ai-use.tex` non toccato.
- **Controlli:**
  - Prova di C7 (§3, detector prima di crederci), con file temporanei in
    `sections/` poi tolti: `\citep[p.~1]{...}` senza virgolette, 1 avviso;
    con `\enquote` prima, 0; citazione con pagina prima di un `\enquote`
    nella stessa frase, 1. Sulle versioni di HEAD dei capitoli I e II, 74
    avvisi: le stesse 74 citazioni spostate dallo script. Sui file nuovi, 0.
  - `python scripts/check_thesis.py --tutto` VERDE: C1, C2, C6 OK; C3 e C4
    con i soli avvisi già noti (stessi di prima della modifica: «Status as
    of November 2026», «robust»); C7 nessuno; 28 pagine, 0 `\placeholder`.
  - `build/main.log` senza citazioni o riferimenti indefiniti;
    `pdftotext build/main.pdf` senza «(?)».
  - Pagine del PDF (compilato con il `main.tex` di lavoro di Mattia, sezione
    IA commentata, non toccato né committato; numerazione stampata = pagina
    del PDF meno 4): Pomeranz p. 2544 a p. 7 del PDF; «last mile» p. 7, senza
    pagina (vedi sotto); Bazart e Pickhardt e Kahneman e Tversky p. 9;
    Poniatowski et al. p. 53 a p. 15, p. 51 a p. 17. Nessun'altra citazione
    nel testo ha la pagina.
  - Table 1 a p. 12 del PDF (rimandi a pp. 11 e 13), Table 2 a p. 16
    (rimandi a pp. 15 e 17): stesse pagine di prima della modifica.
- **Scelte e limiti:**
  - Regola di §3.1 applicata alla lettera: la citazione deve chiudere o
    seguire il `\enquote` nella stessa frase. Nel capitolo II, riga 286,
    `fooken2015` p. 20 sta nella stessa frase di «has never been estimated
    to date» ma prima della citazione, su un'altra affermazione: pagina
    spostata nel commento.
  - C7 è più stretto del brief («frase senza `\enquote`»): guarda se il
    `\enquote` viene prima della citazione, come la regola di §3.1; così
    segnala anche il caso di `fooken2015` p. 20. Limite come C3: una tabella
    scritta nel testo è una frase sola.
  - File di compilazione nella radice non cancellati (brief §3.3):
    `main.aux`, `main.bbl`, `main.blg`, `main.log`, `main.out`,
    `main.synctex.gz`, `main.toc`, `web.aux` (nessun `web.bbl`).
  - Le modifiche di lavoro di `main.tex`, `README.md` (riga su
    `docs/rewrite/`) e `admin/deadlines.md` non sono del brief e non sono
    nei commit; per il commit del `README.md` la riga di Mattia è stata tolta
    e poi rimessa identica nel file di lavoro.
- **Discrepanze trovate:**
  - «last mile» (capitolo I, riga 37) è una citazione letterale senza
    citazione nella sua frase: la pagina stava nella citazione di fine
    capoverso (`naritomi2019` pp. 3032--3033), che è una parafrasi ed è
    passata nel commento. Nel PDF la citazione letterale resta senza pagina,
    contro le istruzioni del Dipartimento. Nel testo di Naritomi
    (`literature/papers/txt/naritomi_2019.txt`, riga 96) l'espressione è a
    p. 3032. Proposta per Mattia, non applicata perché cambia il testo
    stampato: `\citep[p.~3032]{naritomi2019}` subito dopo «of the VAT».
  - Il brief conta «26 righe» e «52 righe»: giusto per le righe; le
    citazioni sono 26 e 53.
- **Correzione del 14/12/2026** (in conversazione, dopo il riepilogo; un
  commit con `sections/01-vat-evasion.tex`, `admin/supervisor.md` e questo
  punto):
  - «last mile» (capitolo I, riga 37): aggiunto `\citep[p.~3032]{naritomi2019}`
    dopo «of the VAT», prima del punto. Motivo: era una citazione letterale
    senza pagina (vedi Discrepanze sopra), contro le istruzioni del
    Dipartimento (§3) e la mail della relatrice del 14/12/2026. Pagina
    verificata in `literature/papers/txt/naritomi_2019.txt`: la riga 96 sta
    dopo il piè di pagina «3031» (riga 77) e l'intestazione di p. 3032 dopo
    il salto pagina (riga 78), prima di quella di p. 3033 (riga 138). Il
    commento `% naritomi2019 p. 3032` sulla riga precedente resta (riguarda
    la parafrasi). Nessun'altra parola del testo cambiata.
  - `admin/supervisor.md`: la mail con i capitoli I e II è del 2/12/2026
    (data confermata da Mattia), al posto di «Inizio dicembre 2026 (data da
    verificare)»; in Cronologia la risposta di Mattia del 14/12/2026 (dati
    sul VAT compliance gap per paese e anno dal Report 2025, proposta di diff
    in diff con adozione scaglionata e Stati membri senza lotteria come
    controllo, promemoria sull'accettazione 11-17 dicembre, richiesta di
    accordo sull'uso dell'IA; PDF corretto non allegato); «Prossimo
    contatto»: in attesa della conferma della relatrice sull'impostazione
    del capitolo III.
  - Controlli: `python scripts/check_thesis.py --tutto` VERDE, C3 e C4 con i
    soli avvisi già noti, C7 nessuno, 28 pagine, 0 `\placeholder`. Nel PDF
    (`build/main.pdf`, p. 7): «"last mile" of the VAT (Naritomi, 2019,
    p. 3032)». Nessuna citazione indefinita nel log, nessun «(?)».

## 5. Convenzioni

- **Paper.** PDF in `literature/papers/<primoautore>_<anno>.pdf`; una seconda
  versione dello stesso lavoro prende un suffisso (`pomeranz_2013_nber.pdf`) e
  non si cita. Testo estratto in `literature/papers/txt/` con lo stesso nome:
  si legge quello, non il PDF.
- **Note.** Una per paper, `literature/<primoautore>_<anno>.md`, dal modello
  `literature/_template.md`. `literature/reading-list.md` tiene lo stato delle
  letture.
- **Lingua.** `METHODOLOGY.md`, brief, commenti, docstring e commit in
  italiano. Tesi, note sui paper, `data/README.md` e `README.md` in inglese.
- **Tabelle manuali:** `data/manual/` contiene tabelle compilate a mano da
  fonti citate (non scaricate, non generate da uno script). Si modificano
  solo con un record in §4.
- **Cartelle generate** (mai modificate a mano): `data/processed/` (da
  `code/`), `results/` (tabelle e numeri della tesi, quando ci saranno),
  le figure generate in `figures/`, `build/` (compilazione di
  `scripts/check_thesis.py`, ignorata da git).
- **Brief.** `docs/briefs/brief_NN_<nome>.md`; ognuno si chiude con un record
  in §4.
- **Atti normativi** (decisione di Mattia, 24/11/2026, brief 02 §4). Si citano
  solo nel testo, per articolo e comma, con `\act{...}` (definita in
  `preamble.tex`, stampa il testo così com'è e serve a C3); mai in
  bibliografia né in un elenco a parte. Atti italiani: la prima volta per
  esteso in inglese («Law No. 232 of 11 December 2016, Article 1, paragraph
  540»), poi abbreviati («Law 232/2016»). Atti stranieri: designazione
  ufficiale come pubblicata, con una breve glossa in inglese la prima volta.
  Intervalli senza trattini («paragraphs 540 to 544»). Un atto entra nel testo
  solo se la sua riga in `literature/legal-sources.md` dice che il testo
  dell'articolo è stato letto; altrimenti `\placeholder{...}`. Le voci
  normative già in Zotero restano lì e non si citano.
- **Siti web** (decisione di Mattia, 24/11/2026, brief 02 §5). Elenco
  «Websites» separato dopo i References, con `multibib` sulla stessa
  `references.bib`: `\citepweb{key}`, `\citetweb{key}` (anche `\citeweb`,
  `\citealpweb`, `\citealtweb`, `\nociteweb`). latexmk lancia BibTeX anche su
  `web.aux` senza configurazione. Claude non scrive voci: una pagina che
  serve va come `\placeholder{WEB: <url>}` nel testo e come riga in
  `literature/websites-to-add.md`; Mattia la aggiunge in Zotero (tipo «Web
  Page») e in un passaggio successivo il segnaposto diventa citazione. Negli
  URL dentro `\placeholder` i caratteri `%` e `_` vanno scritti `\%` e `\_`.
- **Pagine nelle citazioni** (istruzioni del Dipartimento, §3; relatrice,
  14/12/2026; brief 05a). La pagina si stampa solo nelle citazioni
  letterali: la citazione chiude o segue, nella stessa frase, un
  `\enquote{...}` con il testo dell'autore, e resta `\citep[p.~N]{chiave}`.
  In tutte le altre citazioni la pagina non va nell'opzione: va in un
  commento in fondo alla stessa riga del sorgente, `% <chiave> p. N` (o
  `pp. N--M`; più citazioni sulla riga separate da `;`), con uno spazio
  prima del `%` e mai prima di testo che deve stampare. In una riga di
  tabella che finisce con `\\` il commento va dopo `\\`. Le citazioni dei
  siti non hanno pagina. C7 di `scripts/check_thesis.py` avvisa se una
  citazione con pagina non segue un `\enquote` nella stessa frase.
- **PDF da consegnare** (brief 05a). Un PDF da mandare a chiunque
  (relatrice, lettori) è solo `build/main.pdf` prodotto da
  `python scripts/check_thesis.py --tutto` VERDE, copiato con un nome
  `904394_tesi_<contenuto>.pdf` o `Saramin_tesi_<contenuto>.pdf` (ignorati
  da git). Mai un PDF compilato nella radice dall'editor: il PDF dei
  capitoli I e II dell'1/12/2026 era compilato così, senza BibTeX su
  `web.aux`, e le citazioni dei siti uscivano «?».
