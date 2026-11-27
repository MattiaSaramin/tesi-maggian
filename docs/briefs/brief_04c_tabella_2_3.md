# Brief 04c: tabella riassuntiva e paragrafo di sintesi nella sezione 2.3

**Tipo:** aggiunta mirata al capitolo II. Una tabella che mette a confronto gli studi empirici della sezione 2.3 e un paragrafo che li legge insieme. Nessuna fonte nuova, nessun numero nuovo.
**Repository:** questa cartella (`Tesi`). `abm-thesis` non serve.
**Stop:** commit locali, nessun push (§7).
**Numerazione:** brief 04c, fuori serie come il 04b. Il capitolo III resta al brief 05. Annota l'eccezione nel record.

---

## 1. Contesto

Il 27/11/2026 Mattia ha fatto leggere i capitoli I e II (`Saramin_tesi_capitoli_I-II.pdf`) ad alcune persone. Il commento ricorrente: discutere di più i risultati e aggiungere tabelle e grafici di confronto. Valutato in conversazione, Mattia ha deciso di accoglierlo solo in questa forma:

- la sezione 2.3 oggi presenta gli studi uno dopo l'altro, ciascuno con le sue stime e i suoi limiti, ma non li mette a confronto. Una tabella e un paragrafo di sintesi rispondono al commento senza aggiungere affermazioni;
- che cosa significa la letteratura per la lotteria italiana resta al capitolo IV;
- il capitolo III non si tocca: lì valgono P6 e P10 della pre-registrazione (nessuna statistica fra paesi, nessuna frase causale), e la tabella delle misure concomitanti (P8) si decide nel brief 05;
- niente figure nei capitoli I e II in questo brief.

**Leggi prima di tutto:** questo brief per intero; `METHODOLOGY.md` §2 (vincoli della relatrice), §3, il record del brief 03 in §4, §5; `sections/02-receipt-lotteries.tex`, in particolare la sezione 2.3 (`\label{sec:evidence}`) e la tabella della 2.1 (`tab:eu-lotteries`) come modello di didascalia e `\source`; `preamble.tex` per i pacchetti di tabella disponibili (`booktabs`, `array`, `threeparttable`, `caption`); le note `naritomi_2019.md`, `wan_2010.md`, `fooken_2015.md`, `wilks_2019.md`, `burger_2021.md`, `fenochietto_2021.md`, `poniatowski_2025.md`.

## 2. Regola di fondo

Ogni cella e ogni frase nuova dice solo cose che la sezione 2.3 dice già, con la stessa fonte e la stessa pagina. Se per riempire una cella serve un fatto che la 2.3 non contiene (per esempio il periodo dei dati di Naritomi), puoi prenderlo dalla nota o dal testo in `literature/papers/txt/` solo se la nota indica la pagina o la sezione da cui viene; altrimenti scrivi `\placeholder{...}` nella cella e segnalalo nel riepilogo. Non correggere né riformulare i paragrafi esistenti della 2.3, salvo la frase che introduce la tabella (§3.3).

## 3. Modifiche

### 3.1 Tabella

Posizione: subito dopo il primo capoverso della 2.3, come float `[!htb]`, nello stile di `tab:eu-lotteries`. Etichetta `tab:evidence`. Scritta direttamente in `sections/02-receipt-lotteries.tex`: non è generata da dati, quindi non va in `results/` né in `data/manual/`.

Colonne (cinque, larghezze in `p{...}` con `array`, corpo `\small`, `booktabs`; se non entra nella pagina, riduci il testo delle celle, non il corpo sotto `\small` e non i margini):

1. **Study**: `\citet{key}`.
2. **Setting**: paese o regione, programma, periodo.
3. **Data and method**: tipo di dati e disegno, in poche parole (per esempio «administrative tax returns; retail vs wholesale»).
4. **Outcome**: la variabile misurata.
5. **Main finding**: la stima o il risultato principale, con la pagina dentro la cella (`\citep[p.~617]{wan2010}`) quando la cella contiene un numero.

Righe, in quest'ordine (lo stesso della 2.3):

1. Naritomi (2019), Nota Fiscal Paulista: l'effetto del 21% sul fatturato dichiarato nel commercio al dettaglio in quattro anni, pp. 3033-3034. Nella cella Setting deve risultare che è l'effetto del programma intero (rimborsi, premi, reclami) in un solo Stato.
2. Wan (2010), Pechino e Tianjin, 37 distretti, 1998-2003: almeno 17,1% di gettito della sales tax, nessun effetto significativo sul gettito totale in livelli, pp. 615-617. In Data and method: regressione su dati osservazionali; adozione che varia soprattutto fra le due città.
3. Slovacchia, stima ufficiale riportata da Fooken et al. (2015): circa 8 milioni di euro l'anno, estrapolati dall'ultimo trimestre 2013 in ristorazione e commercio, contro 1,6 milioni di costi, p. 16. Nella cella Study: `\citet{fooken2015}`; in Setting: che è una stima delle autorità slovacche, non uno studio.
4. Wilks et al. (2019), Portogallo: sondaggio online su 931 consumatori, campione autoselezionato; il premio scelto dal 6,4% come motivo. Il PDF non ha numeri di pagina (vedi la nota): cita senza pagina, come fa già il testo.
5. Burger e Schoeman (2021), sei lotterie UE: confronto descrittivo del VAT gap prima e dopo, senza test né paesi di confronto; esito: gap più bassi dopo l'adozione, «possibly not always» dovuti alla lotteria. Non mettere un conteggio dei paesi: la 2.3 nota che abstract e conclusione contano in modo diverso.

Fuori dalla tabella, e detto nella riga `\source`: Mattos et al. (2013), noto qui solo attraverso Fenochietto e Benítez; Fenochietto e Benítez (2021) e il report della Commissione (Poniatowski et al., 2025), che sono rassegne e valutazioni e non stime proprie. La riga `\source` dice anche che la tabella è una compilazione dell'autore dagli studi citati.

Didascalia: descrittiva, una riga o due, sul modello di quella della 2.1 (per esempio «Empirical studies of receipt lotteries and related reward programmes: setting, data, outcome and main finding»). Nel testo la tabella si cita come «Table~\ref{tab:evidence}».

### 3.2 Paragrafo di sintesi

Posizione: prima dell'ultimo paragrafo della 2.3 («The literature reviewed here contains no econometric study…»), dopo quello su Fenochietto e il report della Commissione.

Contenuto, da scrivere tu in inglese, da 120 a 200 parole, ogni affermazione con la stessa citazione e pagina che ha già nella 2.3:

- gli studi misurano cose diverse: fatturato dichiarato, gettito di una singola imposta, una stima ufficiale estrapolata, motivi dichiarati, variazioni del VAT gap. Le stime quindi non si possono mettere in fila come se misurassero lo stesso effetto;
- le stime più grandi vengono da fuori dell'Unione europea e da programmi più ampi di una lotteria (Brasile) o da un confronto che si riduce quasi a due città (Cina);
- per i paesi UE ci sono una stima ufficiale giudicata modesta dalle stesse autorità, un sondaggio in cui il premio pesa poco fra i motivi, e un confronto descrittivo;
- chiudi collegandoti al paragrafo finale esistente (nessuno studio econometrico fra Stati membri), senza ripeterlo.

Non scrivere che cosa vale per l'Italia, non dare giudizi sull'efficacia delle lotterie e non aggiungere spiegazioni delle differenze che gli autori non danno: quello è il capitolo IV. Prima di consegnare, passa il paragrafo con la skill humanizer: niente lineette, niente «not X but Y», niente enfasi.

### 3.3 Rimando nel testo

Nel primo capoverso della 2.3 (o subito dopo, se lì non sta bene) una frase breve che introduca la tabella: «Table~\ref{tab:evidence} summarises the studies discussed in this section.» o simile. È l'unica frase esistente che puoi toccare.

## 4. Controlli specifici

1. C3 (cifre senza `\cite`) deve restare senza avvisi nuovi nella tabella e nel paragrafo. Se C3 non legge le celle di una tabella come frasi, verificalo prima su una cella di prova con un numero e senza `\cite` (deve segnalarla), poi toglila. Se non la segnala, non modificare il sensore: controlla le celle a mano e scrivilo nel record.
2. Ogni pagina citata nella tabella e nel paragrafo deve coincidere con quella usata nella 2.3 per la stessa affermazione. Elencale nel record (affermazione, chiave, pagina).
3. Compila e guarda la pagina della tabella nel PDF: niente celle che escono dai margini, niente overfull box nuovi in `build/main.log`. Riporta la pagina del PDF in cui finisce la tabella.
4. C4 sul nuovo testo: nessuna lineetta e nessuna voce della blocklist.

## 5. Aggiornamenti collegati

- **Sezione sull'IA.** Questo brief non cambia come si usa l'IA: `sections/00-ai-use.tex` non si tocca. Scrivilo nel record.
- **README.** La struttura delle cartelle e gli script non cambiano: `README.md` non si tocca.
- **METHODOLOGY §2.** L'indice non cambia (la tabella sta dentro la 2.3).

## 6. Cose da non fare

- Non toccare i capitoli I, III e IV, la pre-registrazione, `references.bib`, `data/`, `results/`, `code/`, i sensori, `abm-thesis`.
- Nessuna figura, nessuna statistica calcolata, nessuna media fra studi.
- Nessuna fonte nuova. Se pensi che una fonte manchi, proponila nel riepilogo.

## 7. Controlli, record e stop

- `python scripts/check_thesis.py --tutto` VERDE alla fine.
- Record in METHODOLOGY §4, titolo «Brief 04c — Tabella e sintesi nella sezione 2.3», nel formato dei precedenti (Data, Brief, Commit, Prodotto, Controlli, Scelte e limiti, Discrepanze trovate), con: l'origine (commento dei lettori del 27/11/2026, decisione di Mattia); l'eccezione di numerazione; l'elenco delle pagine del §4 punto 2; l'esito della prova di C3; i `\placeholder` lasciati, se ce ne sono.

Commit separati, in italiano, nessun trailer `Co-Authored-By`:
1. tabella, rimando e paragrafo in `sections/02-receipt-lotteries.tex`;
2. record con questo brief.

Il primo commit deve contenere solo la sezione 2.3, così si può annullare da solo se la relatrice non vuole la tabella. Fermati dopo il commit del record. Nessun push. Riepilogo finale a Mattia, in italiano:
- commit;
- il paragrafo di sintesi, riportato per intero, perché lo approvi;
- celle con `\placeholder` e fatti che non hai trovato nelle note;
- eventuali proposte, senza averle eseguite.
