# Brief 05a: correzioni della relatrice ai capitoli I e II

**Tipo:** correzioni formali ai capitoli I e II chieste dalla relatrice, più le regole e il sensore che servono a non ripetere gli stessi errori. Nessuna frase nuova, nessuna fonte nuova, nessun numero nuovo.
**Repository:** questa cartella (`Tesi`). `abm-thesis` non serve.
**Stop:** commit locali, nessun push (§7).
**Numerazione:** brief 05a, fuori serie come il 04b e il 04c. Il capitolo III resta al brief 05. Annota l'eccezione nel record.

---

## 1. Contesto

A inizio dicembre 2026 Mattia ha mandato alla relatrice i capitoli I e II (`904394_tesi_capitoli_I-II.pdf`, nella radice della cartella, compilato l'1/12/2026). Risposta del 14/12/2026, testo della relatrice:

> ci sono alcune referenze mancanti --> ? e va inserita la pagine del rif. bibliografico solo per citazioni letterali, come indicato nel file allegato. Per il resto va bene.
>
> Rispetto all'ultimo capitolo, il paper che cita non è affidabile, dato il giornale in cui è stato pubblicato (non un top journal). Non ho capito cosa vuole fare: nel paper lei cita altri studi che hanno dimostrato gli effetti della lotteria nei paesi che l'hanno implementata. Fare un confronto tra paesi implica un approccio econometrico di tipo ad esempio diff in diff, dato che deve tenere in considerazione il trend del paese. Inoltre il modo in cui è stato introdotto ha un peso (quanto è difficoltoso partecipare dal punto di vista pratico, ad esempio). Di che tipo di dati sta parlando? Ha un VAT gap per anno per paese? Può provare a fare questo esercizio, con tutti i limiti del caso: la scelta di introdurre questo tipo di strumento non è casuale, ad esempio.

Il «file allegato» è `Istruzioni_per_la_redazione_della_prova_finale_del_Dipartimento_di_Economia.pdf`, ora nella radice. Il §3 dice che autore, anno e numero di pagina vanno dopo il testo originale riportato tra virgolette; per la citazione diretta («Piketty (2014) sostiene che…») e indiretta («(Piketty, 2014)») bastano autore e anno.

Diagnosi fatta in conversazione il 14/12/2026:

- **I «?».** Il PDF inviato non viene da `build/`: è stato compilato nella radice senza lanciare BibTeX su `web.aux`. Nel suo `main.log` le 17 citazioni indefinite sono tutte `\citepweb` (cnngr2017, infor2016, tv3lt2019, mfcr2020, govsi2021, avocatnet2022, spectator2021, lvportals2023, lsm2023, mga2022, novilist2024, porezna2026, camera2021 due volte, ade2021 tre volte), pp. 7-10 del PDF; le citazioni dei paper ci sono tutte. Il testo è giusto: C2 compila in `build/` con latexmk e controlla già le citazioni indefinite. Manca una regola su quale PDF si consegna.
- **Le pagine.** In `sections/01-vat-evasion.tex` (26 righe) e `sections/02-receipt-lotteries.tex` (52 righe) le citazioni con `[p.~...]` o `[pp.~...]` sono quasi tutte parafrasi. Le citazioni letterali (`\enquote{...}`) sono sei: 01 righe 14, 37, 110, 128; 02 righe 287, 318 (numeri di riga al 14/12/2026; ricontrollali).

Il capitolo III non si tocca in questo brief: la nuova impostazione chiesta dalla relatrice (diff in diff) va in un'aggiunta alla pre-registrazione dopo la sua conferma, nel brief 05.

**Leggi prima di tutto:** questo brief per intero; `METHODOLOGY.md` §2, §3, il record del brief 04c in §4, §5; `CLAUDE.md`; `scripts/check_thesis.py` (C2, C3); `docs/rewrite/LEGGIMI.md`; il §3 del PDF delle istruzioni del Dipartimento.

## 2. Regola di fondo

Cambiano solo le opzioni delle citazioni e i commenti accanto. Non cambia nessuna parola del testo stampato, nessuna chiave, nessuna pagina (le pagine si spostano nei commenti, identiche). Una pagina tolta dal testo deve restare tracciata.

## 3. Modifiche

### 3.1 Pagine nelle citazioni (capitoli I e II, tabelle e note comprese)

Per ogni `\cite`, `\citep`, `\citet` (e varianti natbib) con una pagina nell'opzione:

1. **Citazione letterale** (la citazione chiude o segue nella stessa frase un `\enquote{...}` con il testo dell'autore): la pagina resta com'è.
2. **Tutte le altre:** togli la pagina dall'opzione e mettila in un commento alla fine della stessa riga del sorgente, nella forma `% <chiave> p. N` (o `pp. N--M`; più citazioni sulla stessa riga separate da `;`). Esempi:
   - `\citep[p.~52]{poniatowski2025}` diventa `\citep{poniatowski2025}` con `% poniatowski2025 p. 52` a fine riga;
   - `\citep[see][p.~14]{fenochietto2021}` diventa `\citep[see][]{fenochietto2021}` con `% fenochietto2021 p. 14`;
   - in una cella di tabella che finisce con `\\`, il commento va dopo `\\`.
   Attento che un `%` a metà di un capoverso non mangi testo: il commento va sempre in fondo alla riga fisica, mai prima di testo che deve stampare.
3. Le citazioni dei siti (`\citepweb` e varianti) non hanno pagina: non toccarle.

Verifica con uno script usa e getta (non committato): numero di opzioni con pagina prima = pagine rimaste nelle citazioni letterali + pagine finite nei commenti, chiave per chiave. Riporta i conteggi nel record.

### 3.2 Sensore

Aggiungi a `scripts/check_thesis.py` un controllo, avviso e non errore (codice libero, per esempio C7): una citazione con pagina nell'opzione in una frase senza `\enquote` (usa la stessa segmentazione in frasi di C3). Prima di fidarti, provalo su un input noto come cattivo (una citazione con `[p.~1]` senza virgolette in un file di prova) e su uno buono (con `\enquote`), come chiede §3 di METHODOLOGY; poi togli i file di prova. Aggiorna la docstring in testa al file. Se aggiungerlo risulta complicato, non forzarlo: scrivi nel riepilogo che cosa serve e lascialo a dopo.

C3 toglie già le opzioni delle citazioni prima di guardare le cifre: verifica che dopo la modifica non dia avvisi nuovi.

### 3.3 PDF da consegnare

- In `METHODOLOGY.md` §5 e in `CLAUDE.md`: un PDF da mandare a chiunque è solo `build/main.pdf` prodotto da `python scripts/check_thesis.py --tutto` VERDE, copiato con un nome `904394_tesi_<contenuto>.pdf` o `Saramin_tesi_<contenuto>.pdf`. Mai un PDF compilato nella radice dall'editor. Correggi la riga di `CLAUDE.md` che cita Overleaf e `latexmk -pdf main.tex` senza `-outdir=build`, se dice ancora che si può compilare così.
- `.gitignore`: aggiungi `904394_*.pdf` accanto a `Saramin_*.pdf`.
- Non cancellare i file di compilazione nella radice (`main.aux`, `main.bbl`, `main.log`, `web.aux` e simili): elencali nel riepilogo e suggerisci a Mattia di cancellarli e di impostare l'editor su latexmk con `-outdir=build`.

### 3.4 Regole del progetto

- `METHODOLOGY.md` §3, «Regola sui numeri»: «fonte citata (con pagina)» resta vero, ma la pagina si trova nel commento `% <chiave> p. N` sulla stessa riga; nel testo stampato la pagina compare solo nelle citazioni letterali (istruzioni del Dipartimento §3, relatrice 14/12/2026). Scrivilo come aggiunta, con la data, senza cancellare la regola.
- `METHODOLOGY.md` §5: una voce «Pagine nelle citazioni» con la stessa regola e il formato del commento.
- `CLAUDE.md`: la stessa regola nelle istruzioni di scrittura, in una riga.
- `docs/rewrite/LEGGIMI.md`: nelle convenzioni, le citazioni riportate da Claude vanno senza pagina e con il commento; le citazioni letterali restano con `\citep[p.~N]{...}` come già scritto. È un file non tracciato di Mattia: cambia solo quelle righe e segnalalo nel riepilogo.

### 3.5 Relatrice

- `admin/supervisor.md`: in Cronologia, una voce per l'invio dei capitoli I e II (inizio dicembre 2026, PDF dell'1/12; la data esatta della mail chiedila a Mattia nel riepilogo, non inventarla) e una per la risposta del 14/12/2026. In Indicazioni, il testo della mail del 14/12 come citazione, tale e quale (§1). Aggiorna «Prossimo contatto»: risposta di Mattia con dati e impostazione della diff in diff, in attesa di conferma.
- `METHODOLOGY.md` §2, «Vincoli della relatrice»: aggiungi il testo del 14/12. In «Capitolo III» aggiungi, datato, che la relatrice non considera affidabile il paper di riferimento e chiede un approccio tipo diff in diff che tenga conto del trend di ciascun paese e del modo in cui la lotteria è stata introdotta; che Burger e Schoeman (2021) non è più il riferimento metodologico; che la nuova impostazione andrà in un'aggiunta alla pre-registrazione (P13 in poi) prima di qualunque stima, dopo la conferma della relatrice. **Non toccare P1-P12.**

## 4. Controlli specifici

1. `python scripts/check_thesis.py --tutto` VERDE; nessun avviso C3 o C4 nuovo; il nuovo controllo (se fatto) senza avvisi.
2. In `build/main.log` nessuna citazione o riferimento indefinito; `pdftotext build/main.pdf` non contiene «(?)».
3. Nel PDF, le sei citazioni letterali hanno la pagina e nessun'altra citazione ce l'ha. Riporta le pagine del PDF in cui stanno le sei.
4. Il numero di pagine del PDF e la posizione di Table 1 e Table 2: riportali; se una tabella si è spostata lontano dal suo rimando, segnalalo senza correggere.

## 5. Aggiornamenti collegati

- **Sezione sull'IA.** Non cambia l'uso dell'IA: `sections/00-ai-use.tex` non si tocca. La modifica di lavoro di `main.tex` (sezione IA commentata, non committata) resta com'è e non entra nei commit.
- **README.** Se descrive come compilare o i controlli di `check_thesis.py`, aggiorna solo quelle righe (in inglese). Le modifiche non committate già presenti in `README.md` e `admin/deadlines.md` non sono tue: non includerle nei commit e segnalale.

## 6. Cose da non fare

- Non toccare il capitolo III, la pre-registrazione P1-P12, `references.bib`, `data/`, `results/`, `code/`, `abm-thesis`.
- Non riformulare nessuna frase dei capitoli I e II, nemmeno per «sistemare» il testo dopo aver tolto la pagina.
- Nessuna fonte nuova. Nessuna mail alla relatrice.

## 7. Controlli, record e stop

Record in METHODOLOGY §4, titolo «Brief 05a — Correzioni della relatrice ai capitoli I e II», nel formato dei precedenti (Data, Brief, Commit, Prodotto, Controlli, Scelte e limiti, Discrepanze trovate), con: la mail del 14/12 come origine; la causa dei «?»; i conteggi del §3.1; l'esito della prova del sensore; le pagine del §4.

Commit separati, in italiano, nessun trailer `Co-Authored-By`:
1. pagine nelle citazioni, `sections/01-vat-evasion.tex` e `sections/02-receipt-lotteries.tex`;
2. sensore in `scripts/check_thesis.py`, regole in `METHODOLOGY.md` §3 e §5, `CLAUDE.md`, `.gitignore` (ed eventualmente `README.md`);
3. relatrice: `admin/supervisor.md` e `METHODOLOGY.md` §2;
4. record con questo brief.

Fermati dopo il commit del record. Nessun push. Riepilogo finale a Mattia, in italiano:
- commit;
- conteggi delle pagine spostate e le sei citazioni letterali con la pagina del PDF;
- file di compilazione nella radice da cancellare e come impostare l'editor;
- la data della mail di inizio dicembre, da chiedere;
- il nome del PDF da mandare alla relatrice, se Mattia vuole rimandarlo.
