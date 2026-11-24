# Brief 01: pre-registrazione del capitolo III

**Tipo:** pre-registrazione. Regole del confronto e date delle lotterie, fissate e committate prima di qualunque tabella di risultati. Più un compito preliminare sullo script dei dati.
**Repository:** questa cartella (`Tesi`). `abm-thesis` non serve.
**Stop:** commit locali, nessun push (§9).

---

## 1. Contesto

L'approccio del capitolo III è deciso (METHODOLOGY §2): confronto descrittivo del VAT gap prima e dopo l'adozione di ogni lotteria, come in Burger e Schoeman (2021), con la serie unica della Tabella 205 del *VAT gap in Europe: Report 2025*. Mancava la pre-registrazione: quali paesi, quali date, quali anni si confrontano, che cosa si calcola e che cosa no. Le regole sono state decise da Mattia in conversazione il 24/11/2026; le date vengono da una ricerca sulle fonti primarie fatta nella stessa conversazione. Questo brief le mette nella repository e le congela con un commit.

**Leggi prima di tutto:** questo brief per intero; `METHODOLOGY.md` (§2, §3, il record del brief 00 in §4, §5); `literature/burger_2021.md`; `literature/ch3-reference-options.md`; `data/README.md`.

## 2. Regola di cecità (vale per tutto il brief)

Fino al commit della pre-registrazione (§5) nessun valore del VAT gap di nessun paese si legge, si stampa o si disegna. Sui CSV di `data/processed/` sono ammessi solo: intestazione, elenco dei codici paese, numero di righe, hash, confronto fra due file che dice solo «uguali» o «diversi», conteggio dei valori mancanti dentro le finestre del §5 (P4, P5) senza mostrare i valori. Se un comando mostra comunque un valore (per esempio un controllo rosso), annota nel record quale valore e perché.

## 3. Compito preliminare: `code/01_extract_vat_gap.py`

Il record del brief 00 (Discrepanze trovate) descrive due difetti che non toccano i dati. Correggili nello script:

1. **Righe UE.** Con il `pdftotext` di xpdf (quello di Git) le righe della media e della mediana UE portano l'etichetta «EU», che lo script legge come codice paese. Una riga con codice `EU` o senza codice va trattata come aggregato, nell'ordine media e poi mediana, come oggi per le righe senza codice. Se le righe aggregate non sono esattamente due, lo script si ferma.
2. **Codifica.** `subprocess.run` di `pdftotext` con `encoding="utf-8"` esplicito, così lo script non dipende dalla codifica di sistema né da `python -X utf8`.

**Verifica (senza guardare i valori):** il CSV prodotto deve essere identico a quello committato in quattro casi: poppler o xpdf primo nel PATH, con o senza `-X utf8`. Confronta con hash o `cmp`, non stampare il file.
**Detector:** in una copia temporanea della repository, altera con `openpyxl` una cella della Tabella 205 di un paese fuori dal campione (AT, 2005) e verifica che lo script si fermi senza scrivere. Scegli quel paese apposta: se il messaggio d'errore stampa valori, non riguardano i paesi del capitolo III.
`scripts/check_thesis.py` (C6) può continuare a impostare poppler e `-X utf8`: non togliere niente che oggi funziona. Commit a parte, prima degli altri.

## 4. Date delle lotterie: `data/manual/lottery_dates.csv`

Nuova cartella `data/manual/`: tabelle compilate a mano da fonti citate. Non è `data/raw/` (non è un file scaricato) e non è `data/processed/` (non la scrive uno script). Una riga per paese, colonne:

`country` (ISO-2 come nella Tabella 205), `lottery_name`, `start_date`, `start_basis` (`eligible_purchases` o `first_draw`), `first_draw`, `end_date`, `end_basis`, `end_status` (`ended`, `suspended`, `ongoing`), `t0`, `end_year`, `in_comparison` (`yes`/`no`), `exclusion_reason`, `sources` (URL separati da ` | `), `source_type` (`official`, `press_citing_official`, `secondary`), `notes`.

Date in formato ISO; se si conosce solo il mese, `AAAA-MM`. Contenuto da questa tabella (fonti consultate il 24/11/2026):

| Paese | Lotteria | Inizio | Prima estrazione | Fine | t0 | Anno di fine | Fonti |
|---|---|---|---|---|---|---|---|
| MT | Fiscal Receipts Lottery | non certo: 1990 (Malta Gaming Authority), «mid-1990s» (Times of Malta via vatupdate.com), 1997 (Burger e Schoeman 2021), «since the 1990s» (EC 2025, p. 52) | | in corso (risultati del Ministero delle finanze del 2024) | prima del 2000 | | https://www.mga.org.mt/?p=2576 ; https://finanzi.gov.mt/wp-content/uploads/2024/03/VLR_2024_03.pdf |
| SK | Národná bločková lotéria | 2013-09-01 (scontrini emessi da quel giorno; registrazione dal 16/09) | 2013-09-30 | fine febbraio 2021 (portavoce dell'amministrazione finanziaria) | 2013 | 2021 | https://sita.sk/osial-na-slovensku-o-blockovu-loteriu-maju-ludia-zaujem/ ; https://www.noviny.sk/ekonomika/118125-7-veci-ktore-by-ste-mali-vediet-o-blockovej-loterii ; https://spectator.sme.sk/business/c/national-receipt-lottery-wrapped-up |
| PT | Fatura da Sorte | 2014-01-01 (fatture emesse dal 1° gennaio 2014; DL 26-A/2014, Portaria 44-A/2014 con effetti dal 1/1/2014) | 2014-04 | sospesa da dicembre 2023 (EC 2025, pp. 52-53) | 2014 | 2023 | https://diariodarepublica.pt/dr/detalhe/decreto-lei/26-a-2014-282680 ; https://diariodarepublica.pt/dr/detalhe/portaria/44-a-2014-244726 ; https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/questoes_frequentes/Pages/faqs-00983.aspx |
| RO | Loteria bonurilor fiscale | 2015-02-02 (scontrini ammessi alla prima estrazione; OG 10/2015, M.Of. 81 del 30/01/2015) | 2015-04-13 | ultimi scontrini: febbraio 2020 (estrazione del 22/03/2020); sospesa con OUG 48/2020 e OUG 153/2020; abolita con OUG 85/2022 | 2015 | 2020 | https://legeaz.net/monitorul-oficial-81-2015/og-10-2015-723-din-9122014 ; https://www.capital.ro/loteria-bonurilor-fiscale-cand-va-avea-loc-prima-extragere.html ; https://www.avocatnet.ro/articol_54487/Loteria-bonurilor-fiscale-se-suspend%C4%83-in-urm%C4%83toarea-perioad%C4%83.html ; https://www.avocatnet.ro/articol_61691/Loteria-bonurilor-fiscale-desfiin%C8%9Bat%C4%83-in-mod-oficial.html |
| PL | Narodowa Loteria Paragonowa | 2015-10-01 | | 2017-03-31 (registrazioni; ultime estrazioni a giugno 2017) | 2015 | 2017 | https://ksiegowosc.infor.pl/wiadomosci/746299,Loteria-Paragonowa-do-marca-2017-roku.html ; https://www.gazetaprawna.pl/podatki/artykuly/10802236,loteria-paragonowa-przedluzona.html |
| SI | Vklopi razum, zahtevaj račun! | 2016-01 (introdotta insieme ai registratori fiscali, obbligatori dal 2/1/2016) | | scontrini del 2020 estratti a maggio 2021; nel 2021 non si è svolta | 2016 | 2020 | https://www.fu.gov.si/nadzor/podrocja/davcne_blagajne_in_vezane_knjige_racunov_vkr ; https://www.gov.si/novice/2020-12-21-nagradna-igra-vklopi-razum-zahtevaj-racun-je-se-vedno-prekinjena/ ; https://www.gov.si/novice/2021-05-20-znani-nagrajenci-zrebanja-nagradne-igre-vklopi-razum-zahtevaj-racun-za-leto-2020/ |
| CZ | Účtenkovka | 2017-10-01 | 2017-11-15 | ultima estrazione 2020-04-15 (scontrini di marzo 2020) | 2017 | 2020 | https://www.mfcr.cz/assets/cs/media/Prezentace_2017-09-12_TK-MF-Uctenkovka.pdf ; https://mf.gov.cz/cs/ministerstvo/media/tiskove-zpravy/2020/uctenkovka-konci-zitra-se-bude-losovat-n-38153 |
| EL | Πρόγραμμα Δημοσίων Κληρώσεων («λοταρία αποδείξεων») | 2017-01-01 (transazioni con carta del 2017, estratte anche a posteriori; art. 70 par. 2 l. 4446/2016; ΠΟΛ 1161/2017) | 2017-11-30 (transazioni di ottobre 2017) | in corso | 2017 | | https://www.aade.gr/sites/default/files/2017-11/pol1161.pdf ; https://www.cnn.gr/oikonomia/story/107706/simera-i-proti-lotaria-apodeixeon-pos-1-000-tyxeroi-tha-kerdisoyn-apo-1-000-eyro ; https://www.forin.gr/articles/article/23153/oloklhrwthhke-h-diadikasia-twn-10-dhmosiwn-klhrwsewn-ths-lotarias-apodeiksewn2 |
| LT | Kvitų žaidimas (VMI) | 2017-11 | | ottobre 2019 (ultimi vincitori annunciati il 5/11/2019) | 2017 | 2019 | https://www.anyksta.lt/siemet-numatoma-plesti-kvit-loterija ; https://alkas.lt/2017/11/28/prasideda-ilgai-laukta-nacionaline-cekiu-loterija ; https://www.tv3.lt/gaires/kvitu-loterija |
| LV | Čeku loterija (VID) | 2019-07-01 (Čeku loterijas likums) | | scontrini fino al 2022-12-31; estrazione finale 2023-02-19 | 2019 | 2022 | https://tapportals.mk.gov.lv/attachments/legal_acts/document_versions/c2aeb973-1284-454f-9285-2e26d9691f1b/download ; https://lvportals.lv/norises/349206-ceku-loterija-noslegusies-un-aprekinats-ari-pienesums-valsts-budzetam-2023 ; https://www.lsm.lv/raksts/zinas/latvija/sodien-pedejo-reizi-var-iesniegt-cekus-loterijai.a490249/ |
| IT | Lotteria degli scontrini | 2021-02-01 (art. 1, co. 540, l. 232/2016; avvio rinviato dal 1/1/2021) | 2021-03-11 | in corso | 2021 | | https://temi.camera.it/leg18/post/OCD15_14294/lotteria-degli-scontrini.html ; https://www.ilfattoquotidiano.it/2021/01/30/lotteria-degli-scontrini-al-via-lunedi-firmato-il-provvedimento-dogane-entrate-ecco-come-partecipare-e-quanto-si-puo-vincere/6083149/ |
| HR | «Bez računa se ne računa» (2024); «Svaki račun se računa!» (dal 2026-07-01) | 2024 | | | | | https://www.novilist.hr/?p=1260528 ; https://porezna-uprava.gov.hr/hr/pravila-nagradne-igre/8599 |

`in_comparison = no` per MT (nessun anno prima nella serie, che parte dal 2000) e per HR (nessun anno dopo fino al 2023; quella del 2024 premia chi raccoglie più scontrini, non estrae a sorte). Tutti gli altri `yes`. In `notes`: per EL e IT, che la lotteria si basa sui pagamenti elettronici; per EL, che l'idoneità del 2017 è retroattiva; per SI e LT, che il giorno esatto di inizio non è nelle fonti; per MT, le quattro date discordanti.

**Verifica delle fonti.** Apri ogni URL (WebFetch, se lo hai) e controlla che la data riportata sia sulla pagina. Per ogni fonte annota nel record: verificata, non raggiungibile o discorde. Una fonte discorde non si corregge da sola: registra la discrepanza e, solo se cambierebbe un `t0` o un `end_year`, fermati e chiedi a Mattia. Se per PL, RO, LT e SK trovi la pagina ufficiale (gov.pl, legislatie.just.ro, vmi.lt, financnasprava.sk) con la stessa data, aggiungila a `sources` e aggiorna `source_type`.

Aggiungi `data/manual/` a `data/README.md` (in inglese), con le colonne e la regola: si modifica solo con un record in METHODOLOGY §4.

## 5. Pre-registrazione: testo da inserire in METHODOLOGY §2

Sostituisci la riga «Da scrivere nel brief 01, prima di produrre qualunque tabella di risultati.» sotto «### Pre-registrazione del capitolo III» con il testo seguente, senza cambiarne il contenuto (puoi sistemare solo la formattazione markdown):

> Fissata il 24/11/2026 nel brief 01, prima di calcolare qualunque confronto (commit: quello che introduce questa sezione, `git log -1 -- METHODOLOGY.md` alla chiusura del brief 01). Questo testo non si riscrive: ogni scostamento va nel record del brief che lo introduce, con il motivo.
>
> **P1. Variabile.** VAT compliance gap in % della VTTL, Tabella 205 del Report 2025 (`data/processed/vat_compliance_gap_2000_2024.csv`), una sola edizione. Nessun'altra misura (gettito IVA sul PIL, C-efficiency o altro). Valori usati come pubblicati, a una cifra decimale, senza correzioni né interpolazioni. Il 2024 (stima rapida) non entra in nessuna media; compare solo nelle figure, segnato come stima rapida.
>
> **P2. Paesi.** Gli Stati membri UE con una lotteria nazionale degli scontrini elencati in `data/manual/lottery_dates.csv`: MT, SK, PT, RO, PL, SI, CZ, EL, LT, LV, IT, HR. Entrano nel confronto i paesi con almeno un anno prima e almeno un anno dopo fino al 2023: dieci. MT e HR si descrivono e basta (motivi nel CSV). I paesi extra-UE della Tabella 205 sono esclusi. Un paese trovato dopo questa data entra solo con un record che lo dichiari.
>
> **P3. Date.** Inizio: primo giorno da cui gli acquisti danno diritto a partecipare, secondo l'atto o l'annuncio ufficiale; se non è noto, la prima estrazione. t0 è l'anno solare dell'inizio. Fine: ultimo giorno di acquisti ammessi; se non è noto, il mese dell'ultima estrazione. Una lotteria è in funzione in un anno se lo è per almeno un giorno di quell'anno. Se una lotteria si interrompe e riparte, conta solo il primo periodo.
>
> **P4. Finestre, versione principale (come Burger e Schoeman 2021, che contano l'anno di adozione nel dopo).** Prima: t0−3, t0−2, t0−1. Dopo: t0, t0+1, t0+2, troncata all'ultimo anno in funzione e al 2023.
>
> **P5. Variante, dichiarata ora.** t0 escluso: dopo = t0+1, t0+2, t0+3, con gli stessi troncamenti; prima uguale. Le due versioni stanno affiancate nella stessa tabella.
>
> | Paese | t0 | Fine | Prima | Dopo (P4) | Dopo (P5) |
> |---|---|---|---|---|---|
> | SK | 2013 | 2021 | 2010-2012 | 2013-2015 | 2014-2016 |
> | PT | 2014 | 2023 | 2011-2013 | 2014-2016 | 2015-2017 |
> | RO | 2015 | 2020 | 2012-2014 | 2015-2017 | 2016-2018 |
> | PL | 2015 | 2017 | 2012-2014 | 2015-2017 | 2016-2017 |
> | SI | 2016 | 2020 | 2013-2015 | 2016-2018 | 2017-2019 |
> | CZ | 2017 | 2020 | 2014-2016 | 2017-2019 | 2018-2020 |
> | EL | 2017 | in corso | 2014-2016 | 2017-2019 | 2018-2020 |
> | LT | 2017 | 2019 | 2014-2016 | 2017-2019 | 2018-2019 |
> | LV | 2019 | 2022 | 2016-2018 | 2019-2021 | 2020-2022 |
> | IT | 2021 | in corso | 2018-2020 | 2021-2023 | 2022-2023 |
>
> **P6. Calcoli.** Per paese e finestra: media aritmetica dei valori disponibili e numero di anni. Differenza: media dopo meno media prima. Calcoli a precisione piena; arrotondamento a una cifra decimale (metà per eccesso) solo per la presentazione. Conteggio dei paesi con differenza arrotondata negativa, nulla o positiva, per P4 e per P5. Nient'altro: nessun test statistico, nessuna media fra paesi, nessuna regressione, nessun gruppo di controllo. Un anno mancante nella Tabella 205 riduce la finestra e si segnala; una finestra senza valori toglie il paese da quella versione.
>
> **P7. Andamento UE.** Media e mediana UE della Tabella 205, sulle stesse finestre di ogni paese, in colonne accanto, come contesto. Nessuna differenza fra paese e UE, nessuna stima al netto dell'andamento UE. Gli aggregati comprendono anche i paesi con la lotteria.
>
> **P8. Misure adottate negli stessi anni.** Per ogni paese, le misure contro l'evasione IVA entrate in vigore nelle finestre (registratori telematici, fatturazione elettronica, detrazioni per chi chiede la fattura e simili), solo da fonti citate. Dove non se ne trovano si scrive «nessuna nelle fonti consultate», non «nessuna». Non si prova a separarle dalla lotteria.
>
> **P9. Anni particolari.** Nessun anno escluso o corretto: né il 2020, né possibili rotture del backcast. Le rotture si discutono in 3.4 solo se documentate dal report (pp. 202-203). Il salto del Portogallo fra 2008 e 2009 resta fuori da tutte le finestre.
>
> **P10. Come si leggono i risultati.** Associazioni descrittive per i paesi e gli anni del campione. Nessuna frase causale, nessuna generalizzazione ad altri paesi o periodi (vincolo della relatrice, §2). I valori di Burger e Schoeman (2021), presi da edizioni precedenti del report, si citano solo in 3.4 come esempio di revisione delle stime, senza ricalcolarli.
>
> **P11. Prodotti (brief 03).** Tabella: per paese lotteria, inizio, fine, t0, finestre, medie prima e dopo, differenza e numero di anni per P4 e P5, media e mediana UE sulle stesse finestre. Figura: serie 2000-2024 per paese, una linea verticale a t0 e una alla fine, 2024 segnato come stima rapida, mediana UE come riferimento. Tutto da uno script in `code/`.
>
> **P12. Valori già visti prima di questa pre-registrazione.** Dalla Tabella 205, in conversazione o durante il brief 00: Italia 2020 e 2021; media UE 2020 e 2021; Portogallo 2008, 2009 e 2013-2015; l'intera serie 2000-2023 della media e della mediana UE. Dentro le finestre cadono quindi Italia 2020 (prima) e 2021 (dopo), Portogallo 2013 (prima) e 2014-2015 (dopo); le colonne UE di P7 sono già note per intero. Le regole P4 e P5 sono state scelte da Mattia il 24/11/2026, quando questi valori erano già noti. La finestra di tre anni è stata preferita a «tutti gli anni disponibili» anche perché con tutti gli anni il salto del Portogallo 2008-2009 sarebbe entrato nel prima.

Poi, solo dopo aver scritto il testo, conta i valori mancanti in ogni finestra della tabella P5 (regola di cecità, §2) e riporta i conteggi nel record. Se una finestra è vuota, non cambiare il testo: segnalalo nel record e a Mattia.

## 6. Aggiornamenti collegati

- `METHODOLOGY.md` §5: alle cartelle aggiungi `data/manual/` (tabelle compilate a mano da fonti citate; si modificano solo con un record).
- `CLAUDE.md`, mappa: una riga per `data/manual/`.
- `literature/ch3-reference-options.md`, «Still to check»: segna come fatto il punto sulle date di adozione, con il rimando a `data/manual/lottery_dates.csv`. Gli altri due punti restano aperti.

## 7. Cose da non fare

- Nessuna tabella, figura o numero dei risultati: è il brief 03. Nessuno script di analisi in `code/` e niente in `GENERATORS`.
- Non cambiare regole o date di questo brief. Se qualcosa non torna, record e domanda a Mattia.
- Non aggiungere voci a `references.bib`. Gli atti normativi da citare nella tesi li aggiunge Mattia in Zotero (§9).

## 8. Record

In METHODOLOGY §4, record «Brief 01» nel formato dei record esistenti (Data, Brief, Commit, Prodotto, Controlli, Scelte e limiti, Discrepanze trovate). Dentro: commit; esito della verifica e del detector dello script (§3); esito della verifica di ogni fonte (§4); conteggi dei valori mancanti nelle finestre (§5); eventuali valori visti nonostante la regola di cecità (§2).

## 9. Stop

`python scripts/check_thesis.py --tutto` verde. Commit locali, in quest'ordine: correzione dello script; date e pre-registrazione (questo è il commit che fa da data della pre-registrazione); record. Nessun push.

Riepilogo finale a Mattia: commit creati, fonti non verificate o discordanti, finestre con valori mancanti, e l'elenco degli atti da aggiungere in Zotero quando serviranno: DL 26-A/2014 e Portaria 44-A/2014 (PT); OG 10/2015 e OUG 85/2022 (RO); l. 232/2016, art. 1, co. 540 (IT); l. 4446/2016, art. 70 (EL); Čeku loterijas likums (LV); Zakon o davčnem potrjevanju računov (SI).
