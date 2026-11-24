# Brief 02: bozze dei capitoli I e II

**Tipo:** scrittura. Prime bozze delle sezioni 1.1, 1.2, 2.1, 2.2 e 2.3, più le convenzioni e i controlli che servono per citare atti normativi e siti web. Chiude anche i punti aperti del brief 01.
**Repository:** questa cartella (`Tesi`). `abm-thesis` non serve.
**Stop:** commit locali, nessun push (§11).

---

## 1. Contesto

Il brief 01 è chiuso e la pre-registrazione del capitolo III è congelata (`72599d7`). Il passo successivo, deciso con Mattia in conversazione il 24/11/2026, è scrivere i capitoli I e II, rivederli in conversazione e mandarli alla relatrice insieme all'approccio del capitolo III. Questo brief produce le bozze. Che cosa resta nella tesi lo decide Mattia nella revisione: le bozze devono rendere facile tagliare o spostare, quindi niente frasi che legano una sezione all'altra più del necessario.

**Leggi prima di tutto:** questo brief per intero; `METHODOLOGY.md` (§2 con i vincoli della relatrice, §3, il record del brief 01 in §4, §5); tutte le note in `literature/` (non `_template.md`); `literature/reading-list.md`; `data/manual/lottery_dates.csv`; `admin/supervisor.md`.

## 2. Bibliografia: commit iniziale

`references.bib` è modificato e non committato. Contiene 20 voci. Il 24/11/2026, in conversazione, Claude ha corretto Zotero (collection «Tesi Maggian») su indicazione di Mattia:

- `fenochietto2021`: aggiunto il secondo autore, Benítez.
- `fooken2015`: autori Fooken, Hemmelgarn, Herrmann (dalla copertina) al posto delle due istituzioni; titolo ripulito; serie «Taxation Papers», numero 51; editore e luogo completi. L'anno resta 2015 (edizione PDF © 2015 con DOI 10.2778/609727; la copertina dice 2014).
- `poniatowski2025`: tolti i quattro autori istituzionali (Commissione, Syntesia, CASE, Intellera); restano gli 11 autori persona; titolo «VAT gap in Europe: Report 2025».
- `banfi2019`: nome Alessandro, data 2019-11-25, nome del sito completo.
- `nosenzo2014`: nomi per esteso; «van der Veen».
- Nuove: `allingham1972` (Allingham e Sandmo, *Journal of Public Economics*, 1972) e `kahneman1979` (Kahneman e Tversky, *Econometrica*, 1979), aggiunte dal DOI, chiavi fissate.

Primo compito: `python scripts/check_thesis.py --tutto`, poi un commit del solo `references.bib` («Bibliografia: correzioni in Zotero e due voci nuove»). Verifica che le chiavi di tutte le note in `literature/` esistano nel file.

## 3. Fonti nuove per la 1.2

Le note di Allingham e Sandmo (1972) e Kahneman e Tversky (1979) non esistono ancora. Mattia mette i PDF in `literature/papers/allingham_1972.pdf` e `literature/papers/kahneman_1979.pdf`, con il testo estratto in `literature/papers/txt/` (tu non puoi scrivere in `literature/papers/`).

- Se ci sono: scrivi le due note (`literature/allingham_1972.md`, `literature/kahneman_1979.md`) dal modello `_template.md`, con le pagine della rivista. Per la 1.2 servono solo: il modello di base di Allingham e Sandmo (che cosa decide il contribuente e da che cosa dipende); in Kahneman e Tversky, che cosa dicono sulle probabilità piccole (pesi di decisione, sovrastima delle probabilità basse). Aggiorna `reading-list.md`.
- Entrambi i testi vengono da scansioni con OCR: formule e alcuni numeri di pagina sono storpiati (in Allingham e Sandmo «321» sta per 327). Ricava la pagina dalla posizione nel file: un salto pagina (\f) per pagina; Allingham e Sandmo: pagina k del PDF = p. 322+k; Kahneman e Tversky: la pagina 1 del PDF è la copertina JSTOR, la pagina k = p. 261+k. Le formule si riportano dal PDF, non dal testo estratto.
- Se mancano: non fermarti. Scrivi le frasi che li citano con `\placeholder{...}` al posto dell'affermazione e della citazione, e segnalalo nel riepilogo finale.

## 4. Atti normativi

**Decisione (Mattia, 24/11/2026).** Gli atti normativi si citano solo nel testo, per articolo e comma, come chiede la guida del Dipartimento (leggi speciali: articolo, comma, data e numero; nei richiami successivi forma abbreviata). Non vanno in bibliografia né in un elenco a parte. Motivi: la guida prevede un solo elenco bibliografico; con apalike le voci senza autore escono storpiate (`\citet{l232_2016}` dà «l23 (2016)», verificato in conversazione).

1. **Macro.** In `preamble.tex`, con un commento: `\newcommand{\act}[1]{#1}`. Si usa per ogni riferimento normativo: `\act{Law No.~232 of 11 December 2016, Article~1, paragraphs 540 to 544}`. Stampa il testo così com'è e serve solo ai controlli.
2. **Forma.** Atti italiani: la prima volta per esteso in inglese («Law No. 232 of 11 December 2016, Article 1, paragraph 540»; «Decree-Law No. 183 of 31 December 2020, Article 3, paragraph 9»), poi abbreviati («Law 232/2016»). Atti stranieri: designazione ufficiale come pubblicata (Decreto-Lei n.º 26-A/2014, OG 10/2015, ΠΟΛ 1161/2017) con una breve glossa in inglese la prima volta. Niente trattini per gli intervalli: «paragraphs 540 to 544». Mattia può cambiare la forma in revisione.
3. **C3.** In `scripts/check_thesis.py` una frase che contiene `\act{` conta come frase con fonte, come una con `\cite`. Detector prima di crederci, in una copia temporanea di `sections/`: «The lottery started in 2021.» deve dare un avviso; «The lottery started in 2021 \act{Law 232/2016}.» no. Esito nel record.
4. **`literature/legal-sources.md`** (in inglese): una riga per atto citato nella tesi, con colonne: act, articles used, official URL, consulted (data), verified (che cosa risulta dal testo letto), used in (sezione). Un atto entra nel testo della tesi solo se la riga dice che il testo dell'articolo è stato letto (da te con WebFetch o da Mattia nel browser). Altrimenti la frase usa `\placeholder{...}`.
5. Le voci normative già in Zotero (`l232_2016`, `dl183_2020`, `dl26a2014`, `portaria44a2014`, `pol1161_2017`, `cekuloterijas2018`, `cekuloterijas2022`) restano dove sono e non si citano. OG 10/2015 e OUG 85/2022 non servono in Zotero.

## 5. Siti web

**Decisione (Mattia, 24/11/2026).** La guida chiede una sitografia separata dopo la bibliografia, in ordine alfabetico, con nome del sito e URL. Si fa con `multibib` sulla stessa `references.bib`: `\newcites{web}{Websites}`, citazioni con le varianti `web` (`\citepweb`, `\citetweb` o quelle che multibib definisce davvero con natbib: verificalo), `\bibliographystyleweb{apalike}` e `\bibliographyweb{references}` in `main.tex` dopo i References, con la sua voce nell'indice.

1. **Compilazione.** Verifica che `latexmk` lanci BibTeX anche su `web.aux`. Se non lo fa, aggiungi un `latexmkrc` nella radice che lo faccia, senza toccare il resto. In C2 nessuna citazione non definita deve sfuggire anche nel secondo elenco.
2. **C1.** L'espressione `CITE` deve riconoscere anche le varianti `web` (e `\nociteweb`). Detector: una `\citepweb{chiave_inesistente}` in una copia temporanea deve far diventare rosso C1.
3. **Prova del secondo elenco.** In una copia temporanea, cita `banfi2019` con `\citepweb` e controlla nel PDF che compaia sotto «Websites» e non sotto «References». Poi butta la copia: Banfi resta nei References.
4. **Voci.** Nessuna pagina web è ancora in Zotero e tu non scrivi voci. Quando una bozza ha bisogno di un sito, metti `\placeholder{WEB: <url>}` e aggiungi una riga a `literature/websites-to-add.md` (in inglese): URL, nome del sito, titolo della pagina, data della pagina se c'è, chiave proposta (minuscole ASCII, ente abbreviato più anno, per esempio `mfcz2020`), sezione in cui serve. Al massimo una o due pagine per paese, preferendo quelle ufficiali già verificate nel record del brief 01. Mattia le aggiunge in Zotero (tipo «Web Page») e in un passaggio successivo i segnaposto diventano citazioni.
5. Se multibib non funziona con latexmk o con i sensori dopo un tentativo ragionevole, fermati su questo punto, lascia le bozze con i segnaposto `WEB:` e chiedi a Mattia. Overleaf lo controlla Mattia.

## 6. Punti aperti del brief 01

1. **Portogallo, data di fine.** Le estrazioni si sono fermate dal 27/01/2023 e sono riprese il 30/03/2023 (eco.sapo.pt, nel record del brief 01). Verifica nelle fonti se le fatture emesse durante la pausa generavano comunque coupon.
   - Se sì, si sono fermate solo le estrazioni, la lotteria non si è interrotta: `end_date` resta `2023-12`.
   - Se no, per P3 conta solo il primo periodo: `end_date` diventa `2023-01` (con `end_basis` coerente).
   - Se le fonti non lo dicono, `end_date` resta com'è e la nota del CSV dice che la questione è aperta.

   In tutti i casi `end_year` resta 2023 e nessuna finestra cambia. La modifica del CSV va nel record (§5 di METHODOLOGY: `data/manual/` si modifica solo con un record).
2. **Italia, fonti.** Aggiungi a `sources` di IT gli URL di Normattiva (o della Gazzetta Ufficiale) per la l. 232/2016 e il DL 183/2020. Cerca e registra in `legal-sources.md`:
   - l. 232/2016, art. 1, co. 540-544 (avvio previsto e regole di base);
   - DL 34/2020 («decreto Rilancio»), art. 141 (rinvio al 1/1/2021);
   - DL 183/2020, art. 3, co. 9 (data rimessa a un provvedimento ADM entro il 1/2/2021);
   - il provvedimento ADM-Agenzia delle Entrate di gennaio 2021 che fissa l'avvio;
   - la norma della legge di bilancio 2021 che limita la partecipazione ai pagamenti elettronici (ancora da trovare);
   - se i co. 540-544 sono stati modificati dopo il 2021 (versione multivigente di Normattiva).

   Normattiva con WebFetch potrebbe non essere leggibile: in quel caso elenca gli URL nel riepilogo, perché Mattia li apra nel browser, e lascia i segnaposto. Le date del CSV non cambiano senza una fonte primaria che le contraddica; in quel caso fermati e chiedi.

## 7. Le bozze

Inglese accademico semplice. Prima di consegnare ogni sezione passala con la skill humanizer (niente lineette, niente «not X but Y», niente enfasi). Citazioni come in `CLAUDE.md` (Formattazione). Ogni affermazione su un paper viene dalla sua nota o dal suo testo in `txt/`; ogni numero ha `\cite` con pagina dove la nota la dà. Citazioni letterali poche, brevi, con `\citep[p.~n]{key}`, solo da pagine verificate: per Burger e Schoeman le pagine della nota sono del postprint e per Wilks il PDF non ha numeri di pagina, quindi da questi due niente citazioni letterali. Quando una fonte riporta un altro studio (Mattos et al. 2013 in Fenochietto e Benítez; Fabbri 2015 nel report della Commissione), scrivilo come riportato: «as reported by \citet{...}».

Lunghezza indicativa: capitolo I circa 4-5 pagine, capitolo II circa 7-8 (C5 le conta). Sostituisci i commenti `% TODO` dei file con il testo; tieni il commento sui vincoli della relatrice in testa alla 1.2.

### 1.1 Consumers as Auditors (circa 2 pagine)

Catena IVA: fra imprese gli incentivi di compratore e venditore sono opposti e la catena si controlla da sola; il meccanismo si rompe alla vendita finale (Pomeranz, pp. 2543-2544; la frase di p. 2544 si può citare alla lettera). Evidenza dal Cile: le lettere aumentano l'IVA versata più sulle vendite ai consumatori che su quelle fra imprese (pp. 2540-2541). La risposta: dare al consumatore un motivo per chiedere lo scontrino. Naritomi (2019): premi al consumatore più un canale di verifica e segnalazione; effetti maggiori dove le transazioni sono piccole e i clienti molti; il +21% è l'effetto dell'intero programma (rimborso, lotteria e segnalazioni insieme): dillo. Il meccanismo come lo descrivono Fenochietto e Benítez (p. 15). Chiudi notando che qui il premio va a un terzo, il consumatore, e non al contribuente controllato.
Fonti: `pomeranz2015`, `naritomi2019`, `fenochietto2021`.

### 1.2 Probabilistic Incentives and the Perception of Small Probabilities (2-3 pagine)

Vincolo della relatrice: Allingham e Sandmo solo come breve apertura, poche righe, nessuna derivazione. Poi:
- la gente rispetta le regole più di quanto il modello preveda (lo dice Bazart e Pickhardt, p. 125);
- premi e multe in laboratorio: Nosenzo et al. (2014), i bonus funzionano meno di quanto prevede ciascuna delle due teorie, con un ruolo dell'avversione alle perdite (IBE); Bazart e Pickhardt (2011), i premi a estrazione alzano la compliance, con l'«information rent». Per entrambi i limiti delle note: in Bazart la lotteria arriva insieme a più controlli e i blocchi sono sempre nello stesso ordine; in entrambi il premio va al contribuente e non a un terzo;
- perché una lotteria e non uno sconto: l'argomento di Banfi (2019, p. 2), il premio atteso non può battere uno sconto pari all'IVA, quindi la lotteria conta sulla sovrastima delle probabilità piccole; il fenomeno da Kahneman e Tversky (1979);
- evidenza sul campo del canale comportamentale: i vincitori di Naritomi, anche di 5 dollari, chiedono più scontrini;
- una frase su Wilks et al. (2019): fra i motivi dichiarati la lotteria è secondaria; i dettagli vanno nella 2.3.

Gli esperimenti di laboratorio stanno qui; la 2.3 li richiama soltanto.
Fonti: `allingham1972`, `kahneman1979`, `bazart2011`, `nosenzo2014`, `banfi2019`, `naritomi2019`, `wilks2019`.

### 2.1 International Experiences (2-3 pagine)

- Fuori dall'UE, breve: Cina (Wan 2010), Brasile (Naritomi 2019), Argentina e Mongolia (Fenochietto e Benítez 2021), Georgia (Fooken et al. 2015).
- UE, organizzata per caratteristiche e non paese per paese: che cosa dà diritto a partecipare (scontrino; pagamento elettronico in EL e IT); come si registra lo scontrino (a mano in SK; in automatico con il NIF in PT); premi e frequenza (MT: 100 volte il valore dello scontrino entro soglie; PT: auto, poi certificati del Tesoro); costi (MT, Poniatowski et al. pp. 52-53); fine delle lotterie (PL, CZ, LT, SI, RO, LV, SK chiuse; PT sospesa). Fonti: Fooken et al., Burger e Schoeman, Poniatowski et al., Wilks et al.; per i paesi senza fonte accademica le pagine di `lottery_dates.csv`, con `\placeholder{WEB: ...}` (§5).
- **Table 1.** Le 12 lotterie UE: paese, nome, inizio, fine o stato, se entra nel confronto del capitolo III. Generata da un nuovo script `code/02_lottery_table.py` che legge `data/manual/lottery_dates.csv` e scrive `results/tab_eu_lotteries.tex`, inclusa con `\input{results/...}`. Aggiungi la coppia a `GENERATORS` (C6). Date a livello di mese; MT «1990s» con rimando alla nota del CSV sulle date discordanti. Didascalia descrittiva e riga `\source{...}` che rimanda alle fonti citate nel testo e all'elenco Websites. Si cita come «Table 1».

### 2.2 The Italian Receipt Lottery (circa 2 pagine)

Storia normativa (punto 6.2; ogni passaggio con `\act`): l. 232/2016 fissava l'avvio; rinvii; DL 34/2020 art. 141 al 1/1/2021; DL 183/2020 art. 3 co. 9; avvio il 1/2/2021, prima estrazione mensile l'11/3/2021 (fonti di `lottery_dates.csv`); limitazione ai pagamenti elettronici. Regole del gioco solo dai testi primari letti. Costo previsto: Banfi (2019, p. 1). Confronto con il programma brasiliano descritto nella 1.1: in Italia nessun rimborso e nessun canale di verifica per il consumatore, scritto solo se risulta dalle fonti primarie, altrimenti `\placeholder`. Dati di partecipazione: solo da fonti primarie (ADM, Agenzia delle Entrate, MEF); niente stampa, niente CGIA. Se non li trovi la frase non c'è e lo dici nel riepilogo.

### 2.3 Existing Empirical Evidence (circa 3 pagine)

In quest'ordine:
1. effetti sulle dichiarazioni e sul gettito: Naritomi (programma nel suo insieme, +21% e +9,3% netto) e Wan (stime da un panel regionale, non un esperimento; il confronto è quasi Pechino contro Tianjin). Mattos et al. (2013) solo come riportato da Fenochietto e Benítez;
2. valutazioni ufficiali: Slovacchia (circa 8 milioni di euro l'anno contro 1,6 milioni di costi, effetto modesto, scontrini soprattutto dalle grandi catene; Fooken et al., pp. 13-15); Portogallo e Malta mai valutati (Fooken et al., p. 19; Poniatowski et al., pp. 52-53);
3. indagine sui consumatori: Wilks et al. (2019), con il campione non rappresentativo;
4. VAT gap prima e dopo: Burger e Schoeman (2021), con i limiti della nota (edizioni diverse del report, nessun confronto con paesi senza lotteria, conteggio dell'abstract diverso dal testo). Non riprendere la loro lettura del Portogallo come «strong evidence»;
5. costi e scetticismo: Fenochietto e Benítez (p. 23); il report della Commissione, che giudica la ricerca quantitativa ancora limitata (p. 51).

Esperimenti di laboratorio: un rimando alla 1.2. Chiusura: nessuno studio econometrico pubblicato confronta paesi UE, quindi il capitolo III segue l'approccio descrittivo di Burger e Schoeman, aggiornato. Una o due frasi, senza anticipare risultati e senza presentarlo come definitivo (va ancora confermato con la relatrice). Lo studio APEP non si cita.

## 8. Aggiornamenti collegati

- `METHODOLOGY.md` §5: convenzioni per atti normativi (§4) e siti web (§5), con i nomi dei file `legal-sources.md` e `websites-to-add.md`.
- `CLAUDE.md`: nella mappa le righe per `results/` e per i due file nuovi di `literature/`; in Formattazione, al posto di «da impostare al primo che serve», come si cita un sito (`\citepweb`) e un atto (`\act`).
- `literature/reading-list.md`: le due fonti nuove.

## 9. Cose da non fare

- Niente sul capitolo III, l'introduzione, il IV e le conclusioni. Nessun valore del VAT gap dei paesi nelle bozze.
- Non cambiare l'indice, i titoli delle sezioni o la pre-registrazione.
- Non scrivere voci in `references.bib` e non aggiungere chiavi inventate: segnaposto e liste per Mattia.
- Nessun modello ad agenti, nessuna affermazione causale sugli effetti delle lotterie in UE oltre a quanto dicono i paper citati.

## 10. Record

In METHODOLOGY §4, record «Brief 02» nel formato dei record esistenti (Data, Brief, Commit, Prodotto, Controlli, Scelte e limiti, Discrepanze trovate). Dentro: le correzioni a Zotero del §2 (fatte in conversazione, entrate con il primo commit); esito dei detector di C1 e C3 e della prova di multibib; la decisione sul Portogallo con la fonte; righe di `legal-sources.md` lette e non lette; avvisi di C3 e C4 rimasti e perché; pagine del PDF per capitolo; segnaposto aperti per sezione.

## 11. Stop

`python scripts/check_thesis.py --tutto` verde. Commit locali, in quest'ordine: `references.bib`; macro, multibib e sensori (con i detector già passati); `lottery_dates.csv`, `legal-sources.md` e note nuove; script e Table 1; bozze; record (con questo brief). Nessun push.

Riepilogo finale a Mattia:
- commit creati;
- `websites-to-add.md` da inserire in Zotero;
- atti da aprire nel browser perché WebFetch non li legge;
- PDF mancanti, se §3 è rimasto con i segnaposto;
- segnaposto aperti per sezione;
- dati di partecipazione italiani trovati o no.
