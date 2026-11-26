# Brief 04: adeguamento alle regole d'Ateneo per la sessione straordinaria

**Tipo:** correzione e impianto. Porta la tesi in regola con le norme dell'Ateneo e del Dipartimento lette il 24/11/2026: anno accademico del frontespizio, sezione con la dichiarazione sull'uso dell'IA, controlli di impaginazione, scadenze in `admin/deadlines.md`. Non tocca i capitoli I e II nel merito.
**Repository:** questa cartella (`Tesi`). `abm-thesis` non serve.
**Stop:** commit locali, nessun push (§10).
**Numerazione:** questo è il brief 04. Il capitolo III (tabelle e figure) passa al brief 05.

---

## 1. Contesto

Il 24/11/2026, in conversazione, Claude ha letto le pagine dell'Ateneo e del Dipartimento sulla prova finale triennale. Le pagine sono elencate al §9 e il riassunto completo è nel documento «Laurea triennale: scadenze e burocrazia», che Mattia tiene fuori dalla repository. Quello che serve qui:

- La laurea di aprile è la **sessione straordinaria di marzo-aprile 2027**, che appartiene all'**anno accademico 2025/2026**. Per Mattia è una laurea in anticipo.
- Scadenze per le triennali:
  - domanda di laurea dal 1° al 10 dicembre 2026, con mora di 100 euro dal 5 al 12 gennaio 2027;
  - accettazione della relatrice dall'11 al 17 dicembre 2026, oppure dal 13 al 18 gennaio 2027 per le domande di gennaio;
  - esami dell'area economica entro il 13 febbraio 2027;
  - riconoscimento del tirocinio e rinuncia entro il 20 febbraio 2027;
  - caricamento della tesi e modifica di titolo e abstract dal 5 all'11 marzo 2027;
  - verbalizzazione dal 30 marzo al 3 aprile 2027.
- Non c'è discussione: la relatrice valuta l'elaborato e verbalizza.
- Il file caricato deve essere un **PDF/A** di al massimo 20 MB, chiamato `SARAMIN_MATTIA_904394`. Lo controlla Compilatio, che segnala alla relatrice una somiglianza dal 25% in su.
- **Frontespizio** (pagina d'Ateneo «Upload tesi, antiplagio e veste grafica»): livello del corso, nome del corso, titolo completo con eventuale sottotitolo, relatrice, autore preceduto da «laureando» o «candidato» con la matricola, anno accademico. Le tesi della sessione straordinaria «si riferiscono all'a.a. precedente».
- **IA**: l'uso è consentito, ma va dichiarato in una sezione metodologica all'inizio del lavoro (linee guida d'Ateneo, §1.3) e concordato con la relatrice. La dichiarazione si scrive seguendo il modello d'Ateneo «Dichiarazione utilizzo strumenti IA», che chiede:
  - strumenti con nome e versione;
  - finalità (revisione del testo, grafici, supporto alla scrittura, immagini, altro);
  - capitoli o sezioni coinvolti;
  - come sono state verificate correttezza e affidabilità;
  - in chiusura, una dichiarazione che il materiale generato è stato controllato e rielaborato dall'autore, che se ne assume la responsabilità.

  Un uso non dichiarato o improprio può essere considerato una violazione del Codice etico.

**Leggi prima di tutto:** questo brief per intero; `METHODOLOGY.md` §1, §3, il record del brief 03 in §4 (con le «Correzioni dopo il riepilogo»), §5; `CLAUDE.md`; `preamble.tex`, `main.tex`, `sections/titlepage.tex`; `admin/deadlines.md`; `code/02_lottery_table.py`.

## 2. Frontespizio

In `sections/titlepage.tex`:

1. L'anno accademico passa da `2026/2027` a **`2025/2026`**.
2. Il resto non si tocca. «Bachelor's Degree Programme in Economics, Markets and Finance» corrisponde al nome inglese del corso (ET4, curriculum Economics, Markets and Finance) nelle pagine dell'Ateneo. «Graduand» viene dal modello ufficiale. «(working title)» resta fino alla versione finale: il titolo si può cambiare fino all'11 marzo.

## 3. Sezione sull'uso dell'IA

1. **File e posizione.** Nuovo file `sections/00-ai-use.tex`, incluso in `main.tex` subito dopo l'indice e prima dell'introduzione. È un capitolo non numerato, come l'introduzione: `\chapter*{Use of Artificial Intelligence Tools}` più `\addcontentsline{toc}{chapter}{...}`. Comincia su pagina dispari come le altre parti.
2. **Testo.** Usa questa bozza, già passata con la skill humanizer. I fatti vengono dai record di METHODOLOGY §4: non aggiungere usi o verifiche che i record non documentano, e non toglierne. I `\placeholder` restano finché Mattia non li riempie.

   > This thesis was prepared with the help of generative artificial intelligence tools, as the Ca' Foscari guidelines for the final paper allow. Their use was agreed with the supervisor \placeholder{confirm after the supervisor's reply}. The tools were Claude, by Anthropic, used through the Claude apps and through Claude Code \placeholder{model names and versions, from Mattia}.
   >
   > The tools were used in these phases of the work:
   > \begin{itemize}
   > \item searching for sources and writing a reading note on each paper;
   > \item drafting the text of the chapters from an outline decided by the author, and revising its language;
   > \item writing the Python code that produces the tables and figures, and the LaTeX setup of the document;
   > \item checking citations, numbers and formatting with automatic scripts.
   > \end{itemize}
   > The chapters involved are \placeholder{chapters and sections, to update when the thesis is complete}.
   >
   > Claims about a paper were checked against the paper's text. Every number comes from a source cited with its page or from code kept with the thesis, and legal acts were cited only after reading their official text. The author decided the structure of the thesis, the method of Chapter~\ref{ch:empirical} and what entered the text, and reviewed and reworked all generated material. The author takes full responsibility for the quality, accuracy and scientific integrity of the work.

3. Se un passaggio della bozza non trova riscontro nei record, non correggerlo da solo: segnalalo nel riepilogo finale.
4. C3 può dare avvisi sulle cifre di questa sezione (non ce ne dovrebbero essere): se succede, riportali senza aggirarli.

## 4. Impaginazione: controllo con la guida del Dipartimento

`preamble.tex` già applica quasi tutta la guida. Confronta punto per punto il PDF con l'elenco qui sotto. Correggi solo quello che non torna e annota l'esito di ogni voce nel record, anche quando non cambia niente.

| Voce (guida del Dipartimento) | Atteso |
|---|---|
| Ordine delle parti | frontespizio, indice, (sezione IA), introduzione, capitoli, conclusioni, References, Websites |
| Margini | 3 cm a sinistra e a destra, 2,5 cm sopra e sotto; testo giustificato |
| Carattere e interlinea | 12 pt Times, interlinea 1,5 |
| Note a piè di pagina | 11 pt, interlinea singola |
| Numeri di pagina | in basso al centro; assenti su frontespizio e indice |
| Titoli dei capitoli | 14 pt, grassetto, centrati, numero romano poi titolo, pagina nuova |
| Titoli dei paragrafi | 12 pt, grassetto, a sinistra, rientrati, «1.1.» poi titolo |
| Titoli dei sottoparagrafi | 12 pt, corsivo, stesso allineamento |
| Parti principali | su pagina dispari, con pagina bianca a sinistra se serve |
| Tabelle | numerazione propria, titolo descrittivo, fonte in basso, anni e unità; se possibile nella stessa pagina del testo |

Due correzioni già decise:

1. **Table 1 nella sua pagina.** Ora resta da sola in una pagina quasi vuota. Fai in modo che stia vicino al testo che la cita (per esempio `[!htbp]`, o spostando il punto in cui è inserita), senza cambiarne il contenuto. Controlla nel PDF dove finisce.
2. **Colonne della Table 1.** «Lottery» e «End or status» sono colonne `p{}` giustificate, quindi alcune righe escono con spazi larghi («Narodowa      Loteria»). In `code/02_lottery_table.py` rendile allineate a sinistra (`>{\raggedright\arraybackslash}p{...}`, con il pacchetto `array` in `preamble.tex` se manca). Poi rigenera `results/tab_eu_lotteries.tex`: C6 deve tornare verde con la tabella nuova committata.

Una prova da fare:

3. **Elenchi bibliografici.** L'elenco Websites dà 18 underfull box per le righe con URL lunghi. Prova ad allineare a sinistra le voci di entrambi gli elenchi (per esempio con `etoolbox`: `\AtBeginEnvironment{thebibliography}{\raggedright}`). Tienila solo se gli underfull spariscono senza overfull nuovi e senza cambiare titoli o ordine. `references.bib` non si tocca. Se non basta, annota il risultato e lascia com'è.

## 5. PDF/A: solo una prova

L'upload vuole un PDF/A. Prova, **in una copia nello scratchpad e non nella build vera**, a produrre un PDF/A-2b, per esempio con `pdfx` e un file `.xmpdata` con titolo, autore e lingua. Il pacchetto carica `hyperref` da sé: controlla che non ci siano conflitti con `multibib`, `hidelinks` e i titoli dei due elenchi. Riporta nel record:

- se compila;
- se il PDF dichiara la conformità (`pdfinfo` o i metadati XMP);
- se hai un validatore a disposizione e cosa dice;
- che cosa cambierebbe nella build vera.

Non modificare `preamble.tex` né `main.tex` per questo: la scelta la fa Mattia nel brief di rifinitura finale.

## 6. Scadenze e riferimenti

1. **`admin/deadlines.md`.** Riscrivilo con le scadenze del §1, togliendo i «da verificare» risolti. Tieni le regole già presenti e aggiungi:
   - laurea in anticipo: richiesta di assistenza, categoria «Carriera studenti e laurea/Laurea»; la domanda la inserisce il Settore Carriere;
   - questionario AlmaLaurea prima della domanda;
   - due marche da bollo da 16 euro;
   - abstract al massimo 1500 caratteri;
   - file PDF/A di al massimo 20 MB, nome `SARAMIN_MATTIA_904394`;
   - nel frontespizio l'anno accademico è 2025/2026 (deciso con questo brief);
   - due domande aperte: rate 2026/2027 per chi si laurea in anticipo, e come si applica in quel caso il bonus di velocità.

   Fonti: gli URL del §9.
2. **`METHODOLOGY.md` §1.** Dopo «Obiettivo: sessione straordinaria di aprile 2027» aggiungi che la sessione appartiene all'a.a. 2025/2026 e che la tesi va caricata dal 5 all'11 marzo 2027.
3. **Numerazione dei brief.** Nei punti che rimandano al «brief 04» per il capitolo III o per le misure concomitanti italiane (METHODOLOGY §4, record del brief 03; `literature/legal-sources.md`, «Acts not yet looked for»), scrivi brief 05. I record restano come sono, ma aggiungi una riga che spiega il cambio.
4. **`CLAUDE.md`.** Nella mappa aggiungi `sections/00-ai-use.tex`. Nelle regole aggiungi una riga: la sezione sull'IA deve restare coerente con i record di METHODOLOGY §4 e si aggiorna a ogni brief che cambia come si usa l'IA. Nella sezione Formattazione: anno accademico 2025/2026 nel frontespizio.
5. **`.gitignore`.** Aggiungi `Saramin_*.pdf`: nella radice c'è un estratto per la relatrice, `Saramin_tesi_capitoli_I-II.pdf`, che è un file generato.

## 7. Cose da non fare

- Non toccare i testi dei capitoli I e II, la pre-registrazione, `references.bib`, `data/raw/`, `abm-thesis`.
- Non riempire i `\placeholder` della sezione sull'IA: modelli e versioni li conosce solo Mattia, e l'accordo con la relatrice non c'è ancora.
- Non attivare il PDF/A nella build vera.
- Non cambiare nome del corso, titolo o relatrice nel frontespizio.

## 8. Controlli

- `python scripts/check_thesis.py` dopo ogni gruppo di modifiche, `--tutto` VERDE alla fine.
- Segnaposto attesi alla fine: quelli della sezione sull'IA (tre). Nessun altro.
- Nel PDF controlla:
  - frontespizio con 2025/2026;
  - sezione sull'IA dopo l'indice, presente nell'indice, su pagina dispari;
  - Table 1 vicino al testo e senza spazi larghi;
  - elenchi bibliografici.

  Riporta le pagine dei capitoli I e II e della nuova sezione.
- Nessun controllo nuovo nei sensori.

## 9. Fonti lette il 24/11/2026

- Tesi di laurea, Dipartimento di Economia: https://www.unive.it/web/it/8234/tesi-di-laurea
- Prova finale: https://www.unive.it/pag/8750/
- Scadenze sessioni di laurea: https://www.unive.it/pag/8752/
- Ammissione, domanda di laurea e rinuncia: https://www.unive.it/pag/8749/
- Le fasi della procedura per laurearsi (Economia e commercio, immatricolazione fino al 2024/2025): https://www.unive.it/web/it/19669/le-fasi-della-procedura-per-laurearsi
- Valutazione e svolgimento prova finale: https://www.unive.it/pag/8329/
- Upload tesi, antiplagio e veste grafica: https://www.unive.it/pag/8751/
- Dichiarazione utilizzo strumenti IA: https://www.unive.it/pag/fileadmin/user_upload/ateneo/Laurea/esame_laurea/Dichiarazione_uso_IA.pdf
- Linee guida per elaborato finale e tesi di laurea (rev. 10/03/2026): https://www.unive.it/web/fileadmin/user_upload/ateneo/norme-regolamenti/studenti/Linee_guida_Tesi_def_09-03-2026.pdf
- Istruzioni per la redazione della prova finale, Dipartimento di Economia: https://www.unive.it/web/fileadmin/user_upload/dipartimenti/DEC/doc/tesi/Istruzioni_per_la_redazione_della_prova_finale_del_Dipartimento_di_Economia.pdf

## 10. Record e stop

Record in METHODOLOGY §4 nel formato dei precedenti (Data, Brief, Commit, Prodotto, Controlli, Scelte e limiti, Discrepanze trovate), con l'esito di ogni voce del §4 e della prova del §5.

Commit separati, in italiano, nessun trailer `Co-Authored-By`:
1. frontespizio e sezione sull'IA (§2, §3);
2. impaginazione, script e tabella rigenerata (§4);
3. scadenze, METHODOLOGY §1, CLAUDE.md, .gitignore, numerazione (§6);
4. record con questo brief.

Fermati dopo il commit del record. Nessun push. Riepilogo finale a Mattia, in italiano:
- commit;
- segnaposto aperti;
- pagine;
- esito della prova PDF/A;
- passaggi della bozza IA che non trovano riscontro nei record.
