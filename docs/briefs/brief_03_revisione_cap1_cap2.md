# Brief 03: revisione dei capitoli I e II

**Tipo:** correzione. Applica alle bozze del brief 02 le modifiche decise con Mattia nella revisione in conversazione (24/11/2026) e chiude i punti tecnici rimasti aperti dopo il brief 02: segnaposto `WEB:` diventati citazioni, `combelow`, titolo della bibliografia, nuove fonti normative.
**Repository:** questa cartella (`Tesi`). `abm-thesis` non serve.
**Stop:** commit locali, nessun push (§11).
**Numerazione:** il capitolo III (tabelle e figure) passa al brief 04.

---

## 1. Contesto

Il brief 02 ha prodotto le bozze delle sezioni 1.1, 1.2, 2.1, 2.2 e 2.3 (`2709b5c`, record in METHODOLOGY §4). Dopo il brief 02, in conversazione:

- Mattia ha inserito in Zotero le 13 pagine di `literature/websites-to-add.md` con le chiavi proposte e la lingua impostata sulle 10 non inglesi. `references.bib` è stato committato come `9adf259` e pushato (`main` = `origin/main`). Le pagine sono state riaperte il 24/11/2026: quello che dicono è riassunto al §4.
- È stato letto su Normattiva (browser integrato, 24/11/2026) il testo vigente della l. 232/2016, art. 1, co. 540-544, e il d.lgs. 117/2026 che dal 1/1/2027 abroga il co. 540.
- Mattia ha copiato dal PDF ufficiale il testo della determinazione interdirettoriale ADM-AdE del 29/1/2021, n. 32051/RU, in `literature/legal/adm-ade_2021-01-29_32051RU.txt` (non tracciato).

Poi la revisione delle bozze, sezione per sezione. Le decisioni sono al §3; dove il brief dà il testo inglese, usalo così com'è (è già passato con la skill humanizer). Dove dà solo l'indicazione, scrivi tu e passa il risultato con la skill humanizer.

**Leggi prima di tutto:** questo brief per intero; `METHODOLOGY.md` §3, il record del brief 02 in §4, §5; `sections/01-vat-evasion.tex` e `sections/02-receipt-lotteries.tex`; `literature/legal-sources.md`; `literature/websites-to-add.md`; `literature/legal/adm-ade_2021-01-29_32051RU.txt`; le note `banfi_2019.md`, `fooken_2015.md`, `nosenzo_2014.md`, `wan_2010.md`, `naritomi_2019.md`.

I numeri di riga qui sotto sono quelli dei file al commit `9adf259`.

## 2. Commit iniziale

`literature/legal/` non è tracciato. Primo compito: `python scripts/check_thesis.py --tutto`, poi un commit della sola cartella `literature/legal/` («Testo della determinazione ADM-AdE 32051/RU del 29/1/2021»). Non modificare il file: l'intestazione dice da dove viene.

Numeri di pagina della determinazione: nel file compaiono in linea (da 2 a 8) alla fine di ogni pagina del PDF. Ricavali da lì se servono (in `legal-sources.md`). Nel testo della tesi gli atti si citano per articolo e lettera, senza pagina.

## 3. Modifiche al testo

### 3.1 Sezione 1.1 (`sections/01-vat-evasion.tex`)

1. **Righe 43-53** (paragrafo con il 21% di Naritomi). Decisione: i numeri aggregati di Naritomi restano solo in 2.3; la 1.1 tiene il meccanismo e l'effetto dei reclami. Sostituisci il paragrafo con:

   > In Naritomi's estimates the effects of the programme were larger in sectors with many small transactions and in sectors with many different customers. This fits the idea that colluding with each consumer has a fixed cost and that more customers mean more potential whistle-blowers. After receiving its first complaint, a firm reported 7 percent more receipts and 3 percent more revenue \citep[p.~3033]{naritomi2019}. Section~\ref{sec:evidence} discusses the estimates of the overall effect of the programme.

2. **Righe 64-68** (ultimo paragrafo: «the firm whose compliance is at stake receives nothing»). Da togliere: in Italia l'esercente vince premi (§3.4). Il collegamento con gli esperimenti si sposta in fondo al paragrafo su Bazart (§3.2, punto 2). La 1.1 finisce con il paragrafo su Fenochietto e Benítez.

### 3.2 Sezione 1.2

1. **Righe 105-108** (fine del paragrafo su Nosenzo). Sostituisci l'ultima frase («Models in which a player's own payoffs…») con:

   > Two models in which choices are stochastic and losses weigh more than gains, the impulse balance equilibrium and the quantal response equilibrium with loss aversion, fit these results better than the Nash equilibrium \citep[pp.~630, 635]{nosenzo2014}.

   Controlla le pagine sulla nota (pp. 629-630 per i modelli, p. 635 per l'adattamento ai dati) e correggi la citazione se serve.

2. **Righe 124-126** (fine del paragrafo su Bazart). Sostituisci «In both experiments the reward goes to the taxpayer whose compliance is tested, while a receipt lottery rewards the consumer.» con:

   > In both experiments the reward goes to the taxpayer whose compliance is tested. A receipt lottery rewards a third party, the consumer. The Italian lottery also pays a prize to the seller of each winning receipt (Section~\ref{sec:italy}), so it rewards the taxpayer as well.

3. **Righe 128-135** (Banfi e l'inizio di Kahneman e Tversky). La frase su Banfi è ingarbugliata e attribuisce a Banfi più di quanto dice (p. 2: le persone tendono a sovrastimare le probabilità piccole e «potrebbe giocare a favore» della lotteria). Sostituisci da «A receipt lottery pays its reward…» fino a «…\citep[p.~281]{kahneman1979}.» (la frase con la citazione letterale compresa) con:

   > A receipt lottery pays its reward as a small chance of a large prize. \citet[p.~2]{banfi2019} argues that this cannot work through the expected prize alone. Without audits, buying without a receipt pays more than any tax deduction smaller than the tax itself, and the expected prize of a lottery is smaller than a discount equal to the VAT. Banfi adds that people tend to overestimate the probability of rare events, which could work in the lottery's favour. \citet{kahneman1979} found something close to this in their experiments on choice under risk: \enquote{very low probabilities are generally overweighted} \citep[p.~281]{kahneman1979}.

   Il resto del paragrafo (0,001 contro 5, gioco e assicurazione, distinzione fra sovrappesatura e sovrastima) resta com'è.

4. **Riga 156.** «Survey evidence points the other way for ordinary consumers:» diventa «Survey evidence from Portugal points the other way:». Il campione di Wilks non è rappresentativo (lo dice la 2.3).

### 3.3 Sezione 2.1 (`sections/02-receipt-lotteries.tex`)

1. **Righe 45-50.** Togli «In most countries any receipt or invoice for a purchase is eligible.» (senza fonte) e la frase separata sull'Italia. Il passo diventa:

   > The lotteries differ first in what gives the right to take part. Greece and Italy link participation to electronic payments. The Greek draws are based on payments made by card or by transfer \citepweb{cnngr2017}, and in Italy only purchases paid by electronic means have been eligible since the start of the lottery \act{(Law No.~178 of 30 December 2020, Article~1, paragraph~1095)}.

   La pagina di CNN Grecia (riletta il 24/11/2026) conferma pagamenti con carta e bonifici come base della lotteria greca.

2. **Dopo la riga 62** (fine della frase su Portugal e opt-out, prima di «The effort asked of consumers…»). Aggiungi:

   > The Portuguese lottery came after two other measures: an e-invoice system, under which traders issue an invoice for every transaction and report all invoices to the tax authority every month, and a tax benefit for consumers equal to 15 percent of the VAT paid on invoices in four sectors: car repair, motorcycle repair, accommodation and food services, and hairdressing and beauty treatment \citep[p.~18]{fooken2015}. As in Brazil and Mongolia, the effect of the lottery cannot be separated from that of the other measures \citep[p.~4]{banfi2019}.

   Controlla la pagina di Fooken et al. sulla nota e sul testo (nota: Portogallo pp. 18-20; la detrazione del 15% è nella prima pagina della sezione) e quella di Banfi (p. 4: «Come in Brasile, in Portogallo la lotteria degli scontrini venne introdotta nel 2014 insieme ad altre misure, quali sconti fiscali…»). Se la frase di Banfi non regge l'inferenza, togli la seconda frase e segnalalo.

3. **Righe 85-108** (durata e fine delle lotterie). Ogni `\placeholder{WEB: …}` diventa `\citepweb{<chiave>}` secondo la tabella del §4. In più:
   - **Lettonia (righe 98-99).** Decisione di Mattia: la data di fine degli scontrini viene da lsm.lv, che va in Zotero. Testo:

     > and Latvia held its final draw in February 2023 \citepweb{lvportals2023}, for receipts issued up to the end of 2022 \placeholder{WEB: https://www.lsm.lv/raksts/zinas/latvija/sodien-pedejo-reizi-var-iesniegt-cekus-loterijai.a490249/}.

     Se al momento del brief `references.bib` contiene già la voce lsm.lv (chiave che inizia con `lsm`), usa `\citepweb{<quella chiave>}` invece del segnaposto.
   - **Croazia (righe 104-108).** La seconda parte diventa: «…and runs a game with random draws from 1 July 2026 to 11 January 2027 \citepweb{porezna2026}.» Le regole (adottate il 17/6/2026, pubblicate il 29/6/2026) fissano il gioco dal 1/7/2026 all'11/1/2027 con estrazione casuale (art. 5, art. 11).

4. **Nota della Table 1 (righe 39-42).** Diventa:

   > Author's compilation from the sources cited in Sections~\ref{sec:international} and~\ref{sec:italy} and listed under Websites. Start: first month of eligible purchases. End: last month of eligible purchases; for Portugal, the last draw. Status as of November 2026.

   Le date italiane stanno nella 2.2; ad aprile 2027 il gioco croato sarà finito. Non toccare `lottery_dates.csv` per la Croazia.

### 3.4 Sezione 2.2: riscrittura

Sostituisci tutta la sezione (righe 118-162) con i tre paragrafi qui sotto. Convenzione degli atti (METHODOLOGY §5): la l. 178/2020 compare per esteso nella 2.1, quindi qui è abbreviata; le due determinazioni compaiono qui per la prima volta.

> The Italian lottery was provided for well before it started. The Budget Law for 2017 allowed resident individuals who make purchases to take part in a national lottery from 1 January 2018, and it raised the probability of winning by 20 percent for purchases paid by electronic means \act{(Law No.~232 of 11 December 2016, Article~1, paragraphs 540 and 542)}. The start was then postponed; in November 2019 it was expected for 2020 \citep[p.~1]{banfi2019}. A decree of May 2020 moved it to 1 January 2021 \act{(Decree-Law No.~34 of 19 May 2020, Article~141, paragraph~1)}, and a decree of December 2020 left the date to a joint measure of the Customs and Monopolies Agency and the Revenue Agency, to be adopted by 1 February 2021 \act{(Decree-Law No.~183 of 31 December 2020, Article~3, paragraph~9)}. The measure, adopted on 29 January 2021, amended the rules of the lottery issued in March 2020 \act{(Joint Determination of the Customs and Monopolies Agency and the Revenue Agency No.~80217/RU of 5 March 2020)}. It set the first monthly draw for 11 March 2021, among the receipts transmitted from 1 to 28 February 2021, and the first annual draw among the receipts transmitted from 1 February to 31 December 2021 \act{(Joint Determination of the Customs and Monopolies Agency and the Revenue Agency No.~32051/RU of 29 January 2021, Article~1, letter~r), numbers~4 and~5)}. Purchases have therefore been eligible since 1 February 2021 \citepweb{camera2021}.
>
> The Budget Law for 2021 limited participation to purchases paid by electronic means and set the prizes at up to 45 million euros a year \act{(Law 178/2020, Article~1, paragraph~1095, amending Law 232/2016, Article~1, paragraphs 540 to 542)}. Under the rules as amended in January 2021, a receipt takes part if it is for at least one euro and is paid exclusively and entirely by electronic means \act{(Determination 80217/RU, Article~2, paragraph~2, as replaced by Determination 32051/RU, Article~1, letter~c), number~2)}. To take part, a consumer gives the seller a personal lottery code at the time of purchase, and the seller transmits the receipt to the tax authority together with the code \citepweb{ade2021}. Prizes go to both sides of the sale. The annual draw pays 5 million euros to the buyer and 1 million to the seller; each monthly draw pays ten prizes of 100,000 euros to buyers and ten of 20,000 euros to sellers; each weekly draw pays fifteen prizes of 25,000 euros to buyers and fifteen of 5,000 euros to sellers. The winning virtual ticket, generated from a receipt, also identifies the winning seller \act{(Law 232/2016, Article~1, paragraph~542; Determination 80217/RU, Articles~7 and~9, as amended by Determination 32051/RU, Article~1, letters~h) and~l))}. Weekly draws started in June 2021 \act{(Determination 32051/RU, Article~1, letter~r), numbers~2 and~3)}. The cost planned in 2019 was 53 million euros, of which 48 million in prizes and 5 million for administration and communication \citep[p.~1]{banfi2019}.
>
> The Brazilian programme described in Section~\ref{sec:consumers-auditors} combines prizes with a rebate and a channel for complaints. Unlike that programme, the Italian lottery pays no rebate to the consumer, only prizes \act{(Law 232/2016, Article~1, paragraphs 540 to 544)} \citepweb{camera2021,ade2021}. Commenting on the design planned in 2019, \citet[pp.~2--3]{banfi2019} notes that in Brazil the consumer checks the amounts reported by the seller and can report differences, which the Italian design did not provide. The rules in force since 2021 give consumers part of this. Registered users can check on the lottery portal the receipts transmitted with their code \citepweb{ade2021}. From 1 March 2021 a consumer whose lottery code is refused by the seller can report it on the portal, and the Revenue Agency and the Guardia di Finanza use these reports in their analysis of the risk of evasion \act{(Law 232/2016, Article~1, paragraph~540, third sentence, as amended by Decree-Law 183/2020, Article~3, paragraph~10; Determination 80217/RU, Article~13, as replaced by Determination 32051/RU, Article~1, letter~p))}.\footnote{Paragraph 540 is repealed from 1 January 2027, and its content is restated in \act{Legislative Decree No.~117 of 19 June 2026, Article~78, paragraph~3}, the new consolidated text on income taxes. The rules described in this section are those in force from 2021 to 2026.} The channel covers the refusal of the lottery code, while in Brazil complaints concern receipts that the firm did not report \citep[p.~3032]{naritomi2019}.

Note per chi applica:

- **Percentuale di Banfi tolta** (decisione di Mattia). Banfi (p. 1) dice «0,0048 per cento del gettito IVA nel 2018». Il rapporto è incoerente: 53 milioni su un gettito IVA di quell'ordine danno circa dieci volte tanto. Non va nel testo. Segnalalo nel record fra le discrepanze e correggi la nota `banfi_2019.md` con un avviso, senza calcolare il valore giusto (servirebbe una fonte per il gettito).
- **Premi.** Gli importi vengono dal nuovo art. 9 (lett. l) della 32051/RU, che sostituisce per intero l'art. 9 della 80217/RU; l'esercente vincente dal nuovo co. 7-bis dell'art. 7 (lett. h, n. 4); il co. 542 vigente prevede premi anche per gli esercenti (lettura su Normattiva). Gli articoli 2 co. 2, 9 e 13 della 80217/RU sono stati sostituiti per intero, quindi il loro testo è noto anche senza aver letto la 80217/RU. Nient'altro della 80217/RU va citato nel merito.
- **Controllo degli scontrini nel portale:** viene dalla guida dell'Agenzia delle Entrate (riletta il 24/11/2026: descrive il controllo degli scontrini nel portale; la segnalazione del rifiuto del codice la descrive solo rinviando al DL 183/2020). Il nuovo art. 13 della determinazione copre due cose: l'assistenza per problemi nel funzionamento del sistema e del portale, e, dal 1/3/2021, le segnalazioni del co. 540. Non scrivere che i consumatori segnalano «irregolarità» negli scontrini.
- **Nessun rimborso:** nessun rimborso al consumatore nei co. 540-544 vigenti (Normattiva), nella 32051/RU, nella pagina della Camera e nella guida dell'Agenzia (solo premi, anche agli esercenti).
- **Esenzione fiscale dei premi:** non entra (non è chiaro da quale norma letta venga).
- **Nota a piè di pagina** (decisione di Mattia: nota, non frase nel testo). C3 deve accettarla grazie a `\act{}`; se non la accetta, segnalalo invece di cambiare il controllo.
- Se `\citepweb{camera2021,ade2021}` (due chiavi) non compila bene con multibib, usa due `\citepweb` separati.

### 3.5 Sezione 2.3

1. **Righe 175-179** (Wan). «finds sales tax revenue higher by over 17.1 percent in the areas…» diventa «finds sales tax revenue higher by at least 17.1 percent, depending on the specification, in the areas…». Le elasticità vanno da 0,171 a 0,213 (nota, p. 617).
2. **Righe 214-219** (limiti di Burger e Schoeman). Sostituisci da «Their study has three limits.» alla fine del paragrafo con:

   > Their figures come from two editions of the Commission's report, which revises past estimates, and they do not compare the countries that adopted a lottery with countries that did not. The abstract and the conclusion also count differently how many countries saw their gap fall.

   La vecchia frase affermava che il VAT gap scendeva anche nei paesi senza lotteria: è vero solo guardando i dati, che nel testo non ci sono.
3. **Righe 233-237.** Sostituisci l'ultimo paragrafo con:

   > The literature reviewed here contains no econometric study that compares receipt lotteries across EU Member States. Chapter~\ref{ch:empirical} therefore follows the descriptive approach of \citet{burger2021}, updated with a single edition of the Commission's data and with the lotteries started after their study.

   La frase «Whether this is the right reference approach is still to be confirmed» esce dal testo: la domanda va alla relatrice nella mail.

## 4. Siti web: da segnaposto a citazione

Le 13 pagine sono in `references.bib` con queste chiavi. Ogni `\placeholder{WEB: <url>}` di `sections/` diventa `\citepweb{<chiave>}`:

| URL (inizio) | Chiave | Riletta il 24/11/2026: che cosa conferma |
|---|---|---|
| mga.org.mt/?p=2576 | `mga2022` | lotteria maltese dal 1990 |
| spectator.sme.sk/… | `spectator2021` | Radka Minarechová, 19/4/2021: lotteria da settembre 2013 a febbraio 2021 |
| avocatnet.ro/articol_61691/… | `avocatnet2022` | sospesa nel 2020, abolita nel 2022 |
| ksiegowosc.infor.pl/… | `infor2016` | Polonia, da ottobre 2015 a marzo 2017 |
| gov.si/novice/2021-05-20-… | `govsi2021` | ultima estrazione, scontrini del 2020 |
| mf.gov.cz/…/uctenkovka-konci-… | `mfcr2020` | fine nel 2020 |
| cnn.gr/oikonomia/story/107706/… | `cnngr2017` | Newsroom, 30/11/2017: pagamenti con carta e bonifici |
| tv3.lt/gaires/kvitu-loterija | `tv3lt2019` | fine nel 2019 |
| lvportals.lv/norises/349206-… | `lvportals2023` | ultima estrazione nel febbraio 2023; NON dice degli scontrini fino a fine 2022 |
| novilist.hr/?p=1260528 | `novilist2024` | gioco del 2024 per chi raccoglie più scontrini |
| porezna-uprava.gov.hr/…/8599 | `porezna2026` | regole adottate il 17/6/2026, pubblicate il 29/6/2026; gioco dal 1/7/2026 all'11/1/2027, estrazione casuale (art. 5, art. 11) |
| temi.camera.it/…/OCD15_14294/… | `camera2021` | avvio 1/2/2021, prima estrazione mensile 11/3/2021; solo premi |
| www1.agenziaentrate.gov.it/…/lotteria_scontrini.html | `ade2021` | guida, giugno 2021: codice lotteria, controllo degli scontrini nel portale; segnalazione del rifiuto del codice solo per rinvio al DL 183/2020; solo premi |

In `literature/websites-to-add.md`:

- segna le 13 righe come inserite in Zotero il 24/11/2026 (colonna o sezione «Inserite», come preferisci, purché si capisca), con la correzione su lvportals.lv;
- aggiungi la riga di lsm.lv: URL sopra; sito «LSM» (Latvijas Sabiedriskie Mediji); titolo e data da leggere sulla pagina; chiave proposta `lsm` più l'anno della pagina; sezione 2.1; da controllare: scontrini validi fino al 31/12/2022.

## 5. Atti normativi: `literature/legal-sources.md`

Aggiorna le righe e aggiungine due. Le letture del 24/11/2026 su Normattiva le ha fatte Claude in conversazione con il browser integrato (non WebFetch): scrivilo nell'intestazione del file accanto alla definizione di «letto».

1. **l. 232/2016.** Aggiungi alla riga la lettura del testo vigente al 24/11/2026 (Normattiva, multivigente):
   - co. 540, terzo periodo: dal 1/3/2021 il consumatore il cui codice viene rifiutato può segnalarlo sul portale della lotteria dell'ADM; le segnalazioni sono usate dall'Agenzia delle Entrate e dalla Guardia di Finanza per l'analisi del rischio di evasione; nessun rimborso al consumatore;
   - co. 540 abrogato dal 1/1/2027 dal d.lgs. 117/2026 (riga nuova sotto);
   - co. 541, 542 (premi fino a 45 milioni l'anno, anche per gli esercenti) e 544 (provvedimenti ADM-AdE, lotterie istantanee e differite) ancora in vigore nel testo al 1/1/2027;
   - co. 543 abrogato dal DL 119/2018.

   «Used in»: 2.2.
2. **l. 178/2020.** Correggi la descrizione dei co. 1096-1097. Le premesse della 32051/RU dicono che il co. 1096 modifica l'art. 18, co. 2 del DL 119/2018 e destina a spese amministrative e di comunicazione le risorse previste per i premi ordinari con pagamento in contanti. Il co. 1096 non è stato letto nella legge, il co. 1097 nemmeno. Togli il riferimento al cashback.
3. **Provvedimento del 29/1/2021.** Diventa: determinazione interdirettoriale ADM-AdE 29/1/2021, prot. 32051/RU. URL: quello del PDF ufficiale nell'intestazione di `literature/legal/adm-ade_2021-01-29_32051RU.txt`. Letto: testo copiato da Mattia dal PDF il 24/11/2026, file in `literature/legal/`. Verificato, con le pagine del PDF:
   - un solo articolo di modifica alla 80217/RU (art. 1, lettere da a a r); l'art. 2 registra i pareri del Garante (n. 172 dell'1/10/2020, n. 33 del 27/1/2021);
   - lett. c), n. 2: nuovo art. 2, co. 2 (almeno un euro, pagato esclusivamente e interamente con strumenti elettronici), p. 3;
   - lett. h), n. 4: nuovo art. 7, co. 7-bis (il biglietto virtuale vincente determina anche l'esercente vincente);
   - lett. l): nuovo art. 9 (premi), p. 4;
   - lett. n): nuovo art. 11, co. 2-bis (prova del pagamento elettronico), pp. 5-6;
   - lett. p): nuovo art. 13 (assistenza e segnalazioni dal 1/3/2021, modalità da un provvedimento successivo), p. 6;
   - lett. r), nn. 2-5: calendario (settimanali dal 10/6/2021; prima mensile l'11/3/2021 sugli scontrini dall'1 al 28/2/2021; annuale 2021 sugli scontrini dal 1/2 al 31/12), p. 7;
   - la data di avvio non è scritta in parole: segue dal calendario.

   Le pagine delle lettere h) e r) controllale sul file. «Used in»: 2.2.
4. **Determinazione del 5/3/2020** (n. 80217/RU). Non letta. Gli articoli 2 co. 2, 9 e 13 e il co. 2-bis dell'art. 11 sono noti nel testo che gli dà la 32051/RU, che li sostituisce o li introduce per intero; l'art. 7 solo per il co. 7-bis aggiunto. «Used in»: 2.2 (solo attraverso la 32051/RU).
5. **Riga nuova: d.lgs. 19 giugno 2026, n. 117** (nuovo testo unico delle imposte sui redditi). Art. 78, co. 3: riprende il co. 540 della l. 232/2016 dal 1/1/2027, con rinvii al nuovo testo unico IVA (d.lgs. 19 gennaio 2026, n. 10). Letto su Normattiva il 24/11/2026 in conversazione. «Used in»: 2.2, nota.
6. **«Acts not yet looked for».** Aggiungi: determinazione 28/5/2021, n. 168441/RU (premi ulteriori, non letta). Aggiungi anche, per il brief 04 (misure concomitanti italiane): d.lgs. 127/2015, art. 2, co. 1 (trasmissione telematica dei corrispettivi, presupposto della lotteria secondo le premesse della 32051/RU) e il cashback del 2020-2021; nessuno dei due letto.

## 6. Preambolo e bibliografia

1. **`combelow`.** `avocatnet2022` esporta `\textcommabelow`: aggiungi `\usepackage{combelow}` in `preamble.tex`, con un commento che dice perché. Controlla nel PDF che il titolo rumeno esca con la virgola sotto la t.
2. **Titolo della bibliografia** (deciso il 24/11/2026): «References». In `preamble.tex`, `\renewcommand{\bibname}{References}`. Controlla nel PDF che i References abbiano quel titolo e che l'elenco dei siti resti «Websites», sia nel PDF sia nell'indice.
3. **URL dei siti** esportati in `howpublished` senza `\url`: difetto estetico, non si tocca `references.bib`. Se gli URL sforano il margine nell'elenco Websites, annotalo nel record; si risolve in Zotero o nel passaggio di rifinitura.

## 7. Aggiornamenti collegati

1. **`data/manual/lottery_dates.csv`, riga IT.** Aggiungi alle `sources` l'URL del PDF della 32051/RU e nelle `notes` che la data di avvio segue dal suo calendario (art. 1, lett. r, nn. 4-5). Le date non cambiano. È una modifica a `data/manual/`: va nel record. C6 rigenera la Table 1, che deve restare identica.
2. **`literature/banfi_2019.md`:** avviso sul rapporto 0,0048% (§3.4).
3. **`literature/fooken_2015.md`:** se la pagina della detrazione portoghese del 15% non è quella della nota, correggi la nota.
4. **METHODOLOGY §4, record:** come al §10.

## 8. Cose da non fare

- Non scrivere voci in `references.bib` e non modificarlo (lsm.lv la aggiunge Mattia).
- Non toccare `data/raw/`, `results/` a mano, la pre-registrazione (§2), `abm-thesis`.
- Non aggiungere numeri del VAT gap ai capitoli I e II.
- Non riscrivere parti delle bozze che il §3 non tocca, salvo i rinvii interni da aggiustare per le modifiche (es. un `\ref` rimasto senza oggetto). Se trovi altri problemi, elencali nel record e non correggerli.
- Non citare nel merito la 80217/RU fuori dagli articoli sostituiti, né la 168441/RU.

## 9. Controlli

- Dopo ogni gruppo di modifiche: `python scripts/check_thesis.py`. Alla fine: `--tutto` VERDE.
- Segnaposto aperti attesi alla fine: uno (lsm.lv) o zero se la voce è già in Zotero. Elenca quelli che restano con `grep PLACEHOLDER build/main.log`.
- C3: nessun avviso nuovo. C4: resta solo «robust» in 2.3 (Mattos et al., termine statistico).
- Nel PDF guarda: la nota a piè di pagina della 2.2, le citazioni Websites (compaiono nell'elenco Websites, non nei References), la Table 1 con la nota nuova, il titolo «References». Riporta le pagine dei capitoli I e II.
- Nessun controllo nuovo nei sensori, quindi nessuna prova su input cattivi.

## 10. Record

Record in METHODOLOGY §4 nel formato dei precedenti (Data, Brief, Commit, Prodotto, Controlli, Scelte e limiti, Discrepanze trovate). In più:

- una riga sul passaggio in conversazione dopo il brief 02: 13 pagine in Zotero con lingua impostata, `references.bib` committato come `9adf259` e pushato (unico push, fatto da Mattia); pagine rilette il 24/11/2026 (riassunto della tabella del §4); letture su Normattiva e testo della 32051/RU;
- le decisioni di Mattia nella revisione: numeri aggregati di Naritomi solo in 2.3; lsm.lv in Zotero; percentuale di Banfi tolta; nota a piè di pagina sul d.lgs. 117/2026; brief 03 per la revisione e capitolo III al brief 04;
- fra le discrepanze: la percentuale di Banfi; la descrizione sbagliata dei co. 1096-1097 in `legal-sources.md`; la bozza che faceva segnalare ai consumatori «irregolarità»; lvportals.lv che non dice degli scontrini fino a fine 2022; l'affermazione «the firm receives nothing» smentita dai premi agli esercenti.

Commit separati, in italiano, nessun trailer `Co-Authored-By`:

1. `literature/legal/` (§2);
2. preambolo (§6);
3. fonti: `legal-sources.md`, `websites-to-add.md`, note, CSV (§5, §7);
4. testo (§3, §4);
5. record con questo brief.

## 11. Stop

Fermati dopo il commit del record. Nessun push. Riepilogo finale a Mattia, in italiano:

- commit;
- segnaposto aperti;
- pagine dei capitoli;
- cose del §3 che non hai potuto applicare così come scritte, e perché.
