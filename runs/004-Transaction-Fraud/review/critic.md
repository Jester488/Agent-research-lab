VERDICT runs/004-Transaction-Fraud/research/01-prevalence-trends.md: REVISE
VERDICT runs/004-Transaction-Fraud/research/02-detection-analytics.md: REVISE
VERDICT runs/004-Transaction-Fraud/research/03-operational-response.md: REVISE

# Critic review: transaction fraud in UK payments, run 004

Reviewed 26 December 2026. This is a defensive, editorial review of published reporting for a fraud analytics team. It adds no technical detail about attack methods. The research files were not edited.

## Summary

The sourcing is strong. I opened all 33 cited URLs, and the headline figures match their sources. I found no invented figures or dead links. All three files keep card, remote banking and authorised push payment (APP) fraud separate, as RUN.md asks, and none contains attack instructions.

The REVISE verdicts are about context left out, not wrong numbers. In several places a file quotes the more striking half of a source. The fixes that matter most:

1. **File 03** gives an 89% refund rate without saying that about three in ten reported claims fall outside it.
2. **File 01** reports a 59% rise in card account takeover, but not that a related UK Finance measure fell 16% in the same period.
3. **File 02** says network data helped banks find more illicit accounts, but not that the network model alone did worse than the banks alone.

Every fix below uses a source the file already cites, so no new research is needed. The files are 699, 698 and 745 words. The limit is 900, so keep additions short.

## Fixes needed, by file

### 01-prevalence-trends.md: REVISE (light)

1. **Card account takeover is one-sided (Related identity signal).** The Cifas page also says account takeover filings overall rose only 5%. UK Finance's half-year report shows card ID theft, which includes account takeover, *down* 16% by cases (44,110) and up 7% by losses (£29.6m). Add both. The measures differ, so record this in Conflicts.
2. **Remote banking is not clearly "turning up".** The rise is against a low first half of 2025. Losses were £55.6m in the second half of 2025 and £56.2m in the first half of 2026, so they are now level. They are also below the £76.7m of the first half of 2024. The file explains this "step up, then level" pattern for APP but not here.
3. **"Where APP starts" gives cases only.** Online sources enabled 58% of cases but only about a third of losses. UK Finance says that share of losses is the highest since 2022. As written, a reader could think online-enabled fraud is shrinking.
4. **The card fraud conflict compares different things.** The Crime Survey's "bank and credit account fraud" covers more than cards, including online accounts and cheque books. Say so. The same ONS table (C4) shows remote banking cases up 35% over the period, so the two sources may not disagree.
5. **The 21% fall needs its main caveat.** Frontier says its data misses long-running scams not yet reported, and that investment scam trends cannot yet be assessed. Add this.

### 02-detection-analytics.md: REVISE

1. **Three source dates need correcting.**
   - Source 1: UK Finance's press release is dated 25 November 2026, not 24 November.
   - Source 5: the report's cover says 1 July 2026, not June 2026. This appears several times.
   - Source 3: UK Finance's press release is dated 15 June 2026. Frontier's report says 12 June, which may explain the difference. Use 15 June, to match the other files.
2. **The £73 million estimate is over-rated.** It is tagged HIGH, but it is a modelled estimate with known gaps. Files 01 and 03 use MEDIUM. Use MEDIUM, and add the late-reporting caveat described under file 01.
3. **The network scoring result is incomplete (source 8).** Working alone, the payment system model found fewer illicit accounts than banks alone (39% against 44%). The benefit came from combining the two. Add this.
4. **The Pay.UK 40% uplift has no baseline.** The file says this about Experian's figure but not Pay.UK's. Also say that Pay.UK published its own result, and that its partners (Visa, Synectics and Featurespace) sell fraud tools.
5. **"UK only" is not quite right.** Source 8 used synthetic data for an unnamed single jurisdiction. Label it.
6. **The 43% AI figure is firmer than stated.** The chart's text description gives 43% for current use, so "about" and "chart reading" can go. Add that 105 firms answered the full survey, and that the authors say it is not a complete picture of the sector.
7. **"Pre-payment" is not in source 10.** The report describes a "fraud data sharing service" called Enhanced Data Exchange (EDEx). Use that name and wording.

### 03-operational-response.md: REVISE

1. **The 89% refund rate needs its denominator.** The same PSR page says customers reported about 528,400 claims, of which 362,300 were in scope. The rest include civil disputes, so not all are refused fraud victims. Also say that the dashboard covers Faster Payments only, not CHAPS.
2. **Key exclusions are missing (Refund rules).** Frontier's summary lists payments to crypto exchanges, payments between a customer's own accounts, international payments and civil disputes as out of scope. The PSR page also sets a 13-month limit for claims. Add these in one sentence.
3. **The 21% to 94% range has more than one cause.** The file gives only differences in recording. Frontier also names real differences: the mix of out-of-scope scams, how firms apply the caution test and the excess, and whether they pay above the cap.
4. **Possible displacement is missing (Did the APP rules cut fraud?).** Frontier estimates that personal losses to international APP scams rose from £21m in 2023 to £60m in 2025. It says some of the rise may be displacement, but it cannot measure how much. Without this, the 21% fall looks like a cleaner win than Frontier claims.
5. **The Ombudsman's explanation is selective.** The report gives two reasons for the 14% fall in cases. The first is fewer referrals from professional representatives. The file mentions only the APP rules.
6. **Published evidence on payment delays was missed.** The Parliament evidence this file cites says firms delayed about 0.08% of transactions, and prevented fraud in 18% of those delayed. Label it provisional, voluntary and not fully validated.
7. **A planned rule change was missed.** The same evidence says the Government has committed to revoking the current authentication requirements, so the FCA can write more outcomes-based rules. Add it under Regulatory expectations.
8. **The Which? figure is partial.** The 3,653 complaints cover "the firms in our analysis", not every firm. Say so, and use the same tag as file 01 (LOW).
9. **Two smaller labels.**
   - Contactless: the FCA says the flexibility is for firms "with strong fraud controls", and that most are likely to keep their current limits for now.
   - Romance fraud review: the 60 cases were all confirmed frauds, so they show what went wrong, not how often firms fail.

## Unsupported or vaguely sourced claims

No claim lacked a source. These are the weakest links between claim and source:

- "Pre-payment data exchange" (02): the wording is not in the cited report.
- Confirmation of Payee and "20–40% lower losses" (02): a Pay.UK figure repeated by the PSR, with no method, dates or fraud types. The file flags the missing types. Treat it as LOW.
- "53% of scam value" detected (02): one unnamed firm, using its own definition. Correctly shown as self-reported.
- "One fraud per four payments challenged" (02): the vendor also calls this a "False Positive Rate of four", which could mean something slightly different.

## Weak sources

| Source | Used in | Concern |
| --- | --- | --- |
| LexisNexis and NatWest case study, January 2023 | 02 | Vendor marketing, one bank, cites a 20-day period; correctly tagged LOW |
| Experian and Resistant AI pilot, May 2026 | 02 | Vendor marketing, one firm, no baseline; correctly tagged LOW |
| Pay.UK pilot, May 2024 | 02 | Self-published, historic data, no baseline |
| Which?, August 2026 | 01, 03 | Secondhand report of Ombudsman data; selected firms only |
| PSR victim survey, December 2025 | 03 | Victims identified themselves; correctly labelled |
| PSR consumer and roadmap pages | 03 | Undated; correctly labelled |
| FCA review, November 2023 | 02 | Older than 2024; correctly flagged |

UK Finance is the main source for all three files. It is the banks' trade body and argues for technology firms to share fraud costs, so treat its explanations with more care than its counts.

## Contradictions between files

- **Same report, different dates.** See file 02, fix 1.
- **Same finding, different tags.** The £73m estimate is HIGH in 02 and MEDIUM in 01 and 03. The Which? figure is LOW in 01 and MEDIUM in 03.
- **"Is APP fraud falling?" appears in all three files.** They agree, but this is one finding, not three confirmations. File 03 explains it best, because it says the two sources match once dates are aligned and investment scams are excluded. The brief should use that version.
- **Consultation date.** File 03 gives January 2027, from the PSR roadmap. The PSR's evidence of 2 December says December. The roadmap says its timetable was revised, so January looks right.

## Gaps a fraud analytics leader would expect

These are questions the research does not answer. Closing them may need new sources, so they are not required fixes.

- **Application and identity fraud on cards.** This is the closest link to a credit and identity data business. UK Finance's annual report splits card ID theft into third-party applications (21,141 cases, £16.1m) and account takeover (82,030 cases, £37.8m) for 2025. No file uses it.
- **Firm-level APP data.** The PSR published [2024 performance data](https://www.psr.org.uk/media/b50p3mlm/psr-2024-app-scam-performance-data-february-2026.pdf) in February 2026, including which firms receive the most fraud. No file mentions it.
- **Receiving accounts.** Receiving firms now bear half the cost, but detection of mule accounts is barely covered.
- **Cost of controls.** Frontier estimates £44m to £56m a year in extra costs for firms. This matters for any business case.
- **Business customers.** They lost £75.6m to APP fraud in 2025, and larger firms are outside the refund rules.
- **Model performance.** File 02 correctly says independent UK accuracy tests were "not found". This is the biggest limit on the run.

## URL spot-checks

All 33 distinct URLs were opened. These 15 matter most to the verdicts.

| # | Source | Claim checked | Result |
| --- | --- | --- | --- |
| 1 | https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf | First-half 2026 losses, cases and prevention (01, 02) | **Supports.** Every table figure matches |
| 2 | https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Annual%20Fraud%20Report%202026.pdf | 2025 totals; restated 2024 APP figures (01) | **Supports.** Changes against 2023 recalculated: up 5%, and flat |
| 3 | https://www.ukfinance.org.uk/news-and-insight/press-release/ps660-million-stolen-fraudsters-uk-finance-calls-tougher-action | 65% returned; publication date (03, 02) | **Supports 65%.** Date is 25 November, not 24 |
| 4 | https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update | Card takeover up 59% (01) | **Supports, but selective.** Overall takeover up 5% |
| 5 | https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/crimeandjustice/datasets/crimeinenglandandwalesappendixtables/yearendingjune2026/appendixtablesyejun2026.xlsx | Card cases down 7% (01); 86% and 8% refunds (03) | **Supports both.** Tables C4 and C2 |
| 6 | https://www.frontier-economics.com/media/2ctd3jq2/app-fraud-evaluation-final-summary-report-26-06-26.pdf | 21% fall; 65% refunded; 21% to 94% range (01, 03) | **Supports the figures.** Displacement and other causes omitted |
| 7 | https://www.frontier-economics.com/media/bcxpzalg/app-scams-evaluation-final-technical-report-26-06-26.pdf | 20 firms; 53% detected; weak signals (02) | **Supports.** Cover date is 1 July 2026 |
| 8 | https://www.bis.org/publications/project-hertha-identifying-financial-crime-patterns-real-time-retail-payment-systems.pdf | 12% more accounts; 39% against 6% (02) | **Supports, but selective.** 39% against 44% omitted |
| 9 | https://www.bankofengland.co.uk/report/2026/artificial-intelligence-in-uk-financial-services-2026 | 43% use AI for financial crime (02) | **Supports.** Exact figure is in the chart's text description |
| 10 | https://www.wearepay.uk/wp-content/uploads/2026/10/General-Direction-4-Report.pdf | Data exchange still in design (02) | **Supports the status.** "Pre-payment" not found |
| 11 | https://www.psr.org.uk/information-for-consumers/app-scams-reimbursement-dashboard/ | 89%, 82% and 2% (03) | **Supports.** Claims out of scope not mentioned |
| 12 | https://assets.publishing.service.gov.uk/media/6a4e55ae06e7256c331df7cb/FOS_Annual_Report_2025-26.pdf | 30,428 cases, down 14%, and why (03) | **Partly supports.** One of two reasons omitted |
| 13 | https://www.which.co.uk/news/article/watch-out-for-the-hybrid-payment-scam-that-banks-refuse-to-refund-aCKSM0r6cCYW | 3,653 complaints, 27% upheld (01, 03) | **Partly supports.** Covers selected firms only |
| 14 | https://committees.parliament.uk/writtenevidence/176908/html/ | Live investigation (03) | **Supports.** Useful payment delay data was missed |
| 15 | https://www.legislation.gov.uk/uksi/2017/752/regulation/76 | Next-business-day refunds (03) | **Supports.** |

**Limits of this check.** Nine pages on the UK Finance, Pay.UK, Parliament and FCA Handbook sites could not be read by direct download, so I used a web-reading tool. "Not found" statements were not searched in full.

## Do not carry into the brief unchanged

- 89% as the share of *all* APP fraud losses refunded.
- "APP fraud is falling" or "APP fraud is rising" without saying how each source counts.
- The earlier "20% fall" in 2024 APP cases. File 01 correctly says it was restated.
- 59% as the general rate of growth in account takeover.
- 40%, 12% and 200% as comparable measures of model performance. File 02 correctly says they cannot be ranked.
- Any total that adds card, remote banking and APP figures from different series.
- Any suggestion that published evidence shows bureau data reduces transaction fraud. The only figure is a vendor claim.
