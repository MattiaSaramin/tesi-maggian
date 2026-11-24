# Chapter III: which study to follow

Constraint (Maggian, 23/11/2026): the chapter "ha senso come esercizio se si attiene molto alla letteratura già esistente", with no extra assumptions and no claims of external validity.

## What the search found (23/11/2026)

- No peer-reviewed study estimates the effect of receipt lotteries on the VAT gap across EU countries with an econometric design.
- The European Commission's VAT gap report (2025, Section IV.d) treats the Malta and Portugal lotteries as descriptive case studies. It says the Portuguese lottery's effect has never been estimated and that it cannot be separated from measures adopted at the same time (e-Fatura, QR codes, invoice-based deductions).
- Burger and Schoeman (2021) compare the VAT gap before and after adoption in six EU countries (four show a decrease afterwards; two had no post-adoption data). Descriptive, no counterfactual.
- Peer-reviewed causal evidence exists only outside the EU: Naritomi (2019) on Brazil, Wan (2010) on China. Their data are not public.
- The only cross-country staggered DiD found is an AI-generated, non peer-reviewed paper (APEP). It cannot be the reference study.

Consequence: a staggered DiD or event study on the VAT gap would be a design of my own, not one taken from the literature. That is what Maggian asked to avoid.

## Options

A. Follow Burger and Schoeman (2021) and update it.
   Same before/after comparison of the VAT gap around adoption, extended with the latest EC VAT gap series (2025 report) and with the countries that adopted later (Italy included). Purely descriptive; the limitations section says why nothing causal follows. Feasible in the time available and fully inside the constraint.

B. Follow the EC report's case-study format for Italy.
   Describe the Italian lottery like Section IV.d does for Malta and Portugal: design, participation over time, cost, the VAT gap series, and the measures adopted in the same years. Pairs well with A.

C. Keep an event study on the VAT gap.
   Only with explicit approval from Maggian, since no published study does it.

Proposed: A as the core of 3.1-3.3, with B for the Italian case. Then the chapter matches the approved index without changes.

## Check of Burger and Schoeman (2021), done 24/11/2026 (note: burger_2021.md)

- Confirmed: qualitative "systematised review"; for each EU country, design of the lottery plus the VAT gap in the years around adoption, read off the 2017 and 2018 EC reports. No test, no control countries.
- Their approach can be followed as it is. What the thesis can add without new assumptions: a single vintage of the EC series, more years after adoption, the later adopters, and the EU-wide trend shown alongside as context (not as a control group).
- Vintages matter: for Portugal 2013-2014, Wilks et al. (2019) quote 16% to 12% (EC 2015 report), Burger and Schoeman 16% to 14% (EC 2017 report). Same years, different numbers.
- Their abstract (four of six countries decrease) and their conclusion (all except Malta) disagree; the abstract's count is the defensible one.

Decision proposed: option A (+ B for Italy) stands. To confirm with Maggian when sending chapters I-II.

## Still to check

- That the 2025 EC report's data annex gives a consistent series for all adopting countries and years.
- [done 24/11/2026, brief 01] Adoption (and end) years of the later lotteries from primary sources: see `data/manual/lottery_dates.csv`.
- Primary source for Italian participation data.
