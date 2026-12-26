# Transaction fraud in UK payments: brief

For a senior analytics leader in a UK credit and identity data business. Prepared 26 December 2026, using only claims that passed the round 2 critic review. UK figures unless labelled. HIGH: official or trade-body count, or primary source. MEDIUM: survey, modelled, self-reported or interview evidence. LOW: vendor, secondhand or no method given. † marks a detail the critic added from a source the research already cites.

## Main points

- **Card fraud losses are easing. Authorised push payment (APP) scams and remote banking fraud are up on a year ago, but level with late 2025.**
- **Whether APP fraud is rising or falling depends on how it is counted.** Both answers below are defensible.
- **No independent UK test of live fraud models was found.** Published detection results are mostly self-reported or simulated.
- **No independent evidence was found that bureau data improves transaction fraud detection.** The only figure is a vendor claim.

## What the numbers measure

These rows are separate series. Do not add or rank them. "H1" is January to June.

| Measure | What it counts | Figure | Source |
| --- | --- | --- | --- |
| Unauthorised card fraud | Gross losses before refunds; cases are cards or accounts, not people. H1 2026 against H1 2025 | £286.4m, down 4%. 1,615,222 cases, down 17% | [UK Finance, 25 Nov 2026][ukf-h1]. HIGH |
| Unauthorised remote banking fraud | Same basis | £56.2m, up 15%, but level with H2 2025 (£55.6m). 21,905 cases, up 38% | Same. HIGH |
| APP fraud | Same basis, by date the case closed. Bank transfers only | £316.0m, up 22%, but level with H2 2025 (£318.2m). 138,345 cases, up 25% | Same. HIGH |
| Bank and credit account fraud | Crime Survey estimate of incidents, including those without loss. England and Wales, year to June 2026 | 2.8m, up 13% | [ONS, 22 Oct 2026][ons]. HIGH |
| Card ID theft | Subset of card fraud, full year 2025 | Applications in someone else's name: £16.1m, 21,141 cases.† Account takeover: £37.8m, 82,030 cases† | [UK Finance, 15 Jun 2026][ukf-26]. HIGH |

**Where APP scams start.** Online sources enabled 58% of H1 2026 cases but about a third of losses. This is victim-reported and covers a subset of cases ([UK Finance, 25 Nov 2026][ukf-h1]). MEDIUM

## Detection: what the evidence shows

- **Card and remote banking.** In H1 2026 firms stopped £632.2m of card fraud (£6.88 of every £10 attempted) and £151.0m of remote banking fraud (73p of every £1). These cover all controls, not model accuracy. UK Finance gives no APP total ([25 Nov 2026][ukf-h1]). HIGH
- **APP is harder.** Firms told evaluators that customers may appear to act normally, and that behavioural signals can be weak when victims are manipulated. One large firm reported detecting 53% of scam value in 2025 ([Frontier Economics for the Payment Systems Regulator (PSR), 1 Jul 2026][fr-tech]). MEDIUM
- **Shared data looks promising but is unproven live.** The two results below use different baselines and cannot be compared. MEDIUM
  - A Pay.UK pilot on past Faster Payments data reported a 40% average uplift in detection at a 5:1 false-positive rate. It gave no baseline, and its partners sell fraud tools ([30 May 2024][payuk], older than 2025).
  - In a Bank of England and BIS experiment on synthetic data, network insights helped banks find 12% more illicit accounts. The network model alone found fewer than banks alone (39% against 44%). It covered money laundering, not only fraud ([Jun 2025][bis]).
- **Bureau data.** Experian reports 200% higher detection in one UK pilot that combined bureau data with a partner's models. It gave no baseline, and the bureau data's own effect is unknown ([21 May 2026][exp]). LOW

## Refunds and regulation

- **Unauthorised fraud.** Firms must refund by the end of the next business day, unless they reasonably suspect customer fraud and report it. Regulated credit cards follow consumer credit rules ([Regulation 76, 2017][reg76], older but in force; [FCA, May 2026][fca-ps]). HIGH
- **APP fraud.** Since 7 October 2024, eligible victims are reimbursed up to £85,000 if they claim within 13 months. This covers Faster Payments and CHAPS, not cards ([PSR, undated page][psr-rules]). MEDIUM. Crypto exchange, own-account and international payments are excluded. Receiving firms bear 50% of reimbursable losses ([Frontier, 1 Jul 2026][fr-sum]). HIGH
- **Payment delays.** Firms may hold a payment for up to four business days on reasonable suspicion, not unusual activity alone ([FCA, 22 Nov 2024][fca-delay], older than 2025 but still applies). HIGH. They delayed about 0.08% of transactions from October 2024 to June 2025,† preventing fraud in 18% of those. The survey was voluntary and is not fully validated ([FCA and PSR, 2 Dec 2026][parl]). MEDIUM
- **Changes ahead.** The Government has committed to revoking current authentication requirements so the FCA can write more outcomes-based rules. An FCA consultation on its fraud guidance, open until 24 December, included checks for synthetic or counterfeit documents† ([2 Dec 2026][parl]). HIGH. The PSR plans to consult on APP rules in January 2027 and decide in July ([undated page][psr-road]). MEDIUM

## Where sources disagree

- **Is APP fraud falling?** Frontier estimates in-scope Faster Payments losses about 21% below 2023 (£73m a year), by the date scams happened. UK Finance shows a 19% rise in 2025, by the date cases closed ([15 Jun 2026][ukf-26]). Frontier says the two agree on like-for-like dates, excluding investment scams, which are reported too late to assess. MEDIUM
- **Did the refund rules cause the fall?** Frontier calls them "a key driver",† partly because firms with the highest fraud rates cut them most. But it could not isolate their effect, and it assumes fraud would otherwise have stayed at 2023 levels.† Some fraud may have moved: personal losses to international APP scams rose from £21m (2023) to £60m (2025) ([1 Jul 2026][fr-sum]). MEDIUM
- **How much APP loss is refunded?** Each rate has a different base. HIGH
  - 89% of losses on *in-scope* claims, October 2024 to June 2026. About 362,300 of 528,400 reported claims were in scope; the rest include civil disputes. Uses sending firms' unvalidated data† ([PSR, 11 Dec 2026][psr-dash]).
  - 65% of all confirmed UK losses in the rules' first year ([Frontier, 1 Jul 2026][fr-sum]).
  - 61% of all 2025 losses, including business and international payments ([UK Finance, 15 Jun 2026][ukf-26pr]).
- **How often is unauthorised fraud refunded?** UK Finance says over 98% of cases are fully refunded† ([28 May 2025][ukf-25pr]). The Crime Survey found full refunds in 86% of incidents where money was taken, in a wider category reported by victims, England and Wales, year to June 2026 ([ONS, 22 Oct 2026][ons-tab]). HIGH for the survey, MEDIUM for UK Finance, which gives no method
- **Is card fraud falling?** UK Finance card cases fell 7% in the year to June 2026 ([ONS table C4, 22 Oct 2026][ons-c4]), while the Crime Survey rose 13%. Scope, timing and geography may explain part of the gap. HIGH for the figures
- **Is card account takeover rising?** Filings by Cifas members rose 59% in H1 2026, but filings for all takeover types rose only 5% ([4 Aug 2026][cifas]). UK Finance card ID theft cases, which also include false applications, fell 16% ([25 Nov 2026][ukf-h1]). HIGH

## Where the evidence is weak

- **Model performance.** Not found: independent accuracy tests, market-wide false-positive rates for APP controls, or any UK detection rates for remote banking.
- **One dominant source.** UK Finance supplies most counts. It is the banks' trade body and argues for technology firms to share fraud costs, so its explanations need more care than its counts.
- **Restated history.** UK Finance revised its 2024 APP figures upwards without a specific reason. Do not reuse its earlier "20% fall" in cases.
- **Blind spots.** Losses from scams where victims pay by card were not found; UK Finance's card series excludes them. Detection of accounts receiving stolen funds is barely covered.
- **Identity link.** The card ID theft split was found late, in review. No research file examines application fraud in depth.

## Suggested next steps

Proposals drawn from the gaps above, not published findings.

1. **Test bureau data independently.** On past, labelled transactions, compare detection with and without it. Report value caught, false positives and the baseline.
2. **Start where identity data fits best:** card applications in someone else's name and account takeover, tracked separately.
3. **Explore receiving-account risk with payment firms,** which now share the refund cost. Settle data-sharing permissions first.
4. **Set reporting rules.** Keep card, remote banking and APP apart, and state the date basis and denominator for every rate.
5. **Watch** the FCA's fraud guidance and authentication changes, and the PSR's January 2027 consultation.

[ukf-h1]: https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf
[ukf-26]: https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Annual%20Fraud%20Report%202026.pdf
[ukf-26pr]: https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release
[ukf-25pr]: https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2025-press-release
[ons]: https://www.ons.gov.uk/peoplepopulationandcommunity/crimeandjustice/bulletins/crimeinenglandandwales/yearendingjune2026
[ons-c4]: https://www.ons.gov.uk/peoplepopulationandcommunity/crimeandjustice/datasets/crimeinenglandandwalesappendixtables
[ons-tab]: https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/crimeandjustice/datasets/crimeinenglandandwalesappendixtables/yearendingjune2026/appendixtablesyejun2026.xlsx
[cifas]: https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update
[fr-tech]: https://www.frontier-economics.com/media/bcxpzalg/app-scams-evaluation-final-technical-report-26-06-26.pdf
[fr-sum]: https://www.frontier-economics.com/media/2ctd3jq2/app-fraud-evaluation-final-summary-report-26-06-26.pdf
[payuk]: https://www.wearepay.uk/pay-uks-fraud-detection-pilot-exceeds-expectations-detecting-over-112m-worth-of-fraud/
[bis]: https://www.bis.org/publications/project-hertha-identifying-financial-crime-patterns-real-time-retail-payment-systems.pdf
[exp]: https://www.experian.co.uk/blogs/latest-thinking/fraud-prevention/making-app-fraud-a-problem-of-the-past/
[reg76]: https://www.legislation.gov.uk/uksi/2017/752/regulation/76
[fca-ps]: https://www.fca.org.uk/publication/finalised-guidance/payment-services-electronic-money-approach.pdf
[fca-delay]: https://www.fca.org.uk/publication/finalised-guidance/fg24-6.pdf
[parl]: https://committees.parliament.uk/writtenevidence/176908/html/
[psr-rules]: https://www.psr.org.uk/information-for-consumers/app-fraud-reimbursement-protections/
[psr-road]: https://www.psr.org.uk/our-work/app-scams/app-scams-policy-roadmap/
[psr-dash]: https://www.psr.org.uk/information-for-consumers/app-scams-reimbursement-dashboard/
