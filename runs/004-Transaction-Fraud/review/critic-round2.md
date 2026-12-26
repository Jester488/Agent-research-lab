VERDICT runs/004-Transaction-Fraud/research/01-prevalence-trends.md: PASS
VERDICT runs/004-Transaction-Fraud/research/02-detection-analytics.md: PASS
VERDICT runs/004-Transaction-Fraud/research/03-operational-response.md: PASS

# Critic review, round 2: transaction fraud in UK payments, run 004

Reviewed 26 December 2026. This is a defensive, editorial review of published reporting for a fraud analytics team. It adds no technical detail about attack methods. The research files were not edited. Round 1 is in `critic.md`.

## Summary

**All 21 fixes requested in round 1 are resolved.** I checked each one against the cited source, not just the fixers' notes. No sources were added or removed, and every changed figure matches its source.

PASS means a file is safe to use in the brief **if the points below travel with it**. The three that matter most:

1. **UK Finance has published a refund rate for unauthorised fraud.** File 03 says it "gives no rate". A press release cited in file 01 says more than 98% of cases are fully refunded. This was the closest call on a verdict.
2. **Remote banking does not explain the gap between the Crime Survey and UK Finance.** File 01 suggests it might. The numbers are far too small. Round 1 prompted this wording, so it is not the fixer's error.
3. **Frontier credits the reimbursement rules with part of the fall in APP fraud.** File 03 says only that the effect cannot be isolated, which is true but incomplete.

All three files pass the automated check, but there is almost no room left under the 900-word limit.

| File | Words | Distinct URLs |
| --- | --- | --- |
| 01 | 895 | 8 |
| 02 | 885 | 12 |
| 03 | 899 | 17 |

## Round 1 fixes: all resolved

### 01-prevalence-trends.md

| Round 1 issue | Status | What I found |
| --- | --- | --- |
| Card account takeover one-sided | **Resolved** | The 5%, 16% and 7% figures match. The Conflicts entry explains why the measures differ |
| Remote banking "turning up" | **Resolved** | Now "small, now level". All three half-year losses match |
| Online share of APP losses missing | **Resolved** | 34% added. See new point 5 |
| Card conflict compares different things | **Resolved** | Survey scope and the 35% rise are both correct. See new point 2 |
| 21% fall lacks its main caveat | **Resolved** | Late reporting and investment scams are covered |

### 02-detection-analytics.md

| Round 1 issue | Status | What I found |
| --- | --- | --- |
| Three source dates | **Resolved** | 25 November, 15 June and 1 July 2026 are all correct |
| £73 million over-rated | **Resolved** | Now MEDIUM, with the late-reporting caveat |
| Network scoring incomplete | **Resolved** | 39% against 44% added, and the benefit is credited to combining the two |
| Pay.UK uplift has no baseline | **Resolved** | Baseline, self-publication and partners' interests are stated |
| "UK only" label | **Resolved** | The fixer also corrected round 1: the report does name the UK |
| 43% AI figure | **Resolved** | Matches the chart's text description. See new point 4 |
| "Pre-payment" wording | **Resolved** | Now uses the report's own name and description |

### 03-operational-response.md

| Round 1 issue | Status | What I found |
| --- | --- | --- |
| 89% lacks its denominator | **Resolved** | 528,400 and 362,300 claims match. Faster Payments scope is stated |
| Exclusions and 13-month limit missing | **Resolved** | Both match their sources |
| 21% to 94% range | **Resolved** | Frontier's other causes are listed |
| Possible displacement missing | **Resolved** | £21 million and £60 million match, with the caveat |
| Ombudsman's explanation selective | **Resolved** | Both reasons are given |
| Payment delay evidence missed | **Resolved** | 0.08% and 18% match, with caveats. See new point 6 |
| Planned rule change missed | **Resolved** | Matches the Parliament evidence |
| Which? figure partial | **Resolved** | "Selected firms" added; now LOW |
| Contactless and romance fraud labels | **Resolved** | Both match the FCA pages |

## Round 1 cross-file points

| Point | Status |
| --- | --- |
| Same reports, different dates | **Resolved** |
| Same findings, different tags | **Resolved.** The £73 million is MEDIUM and Which? is LOW wherever they appear |
| Consultation date | **Resolved.** Use January 2027. The PSR roadmap says its timetable was revised; the evidence of 2 December still says December |
| "Is APP fraud falling?" in all three files | **Remains.** It is one finding, not three confirmations. Use file 03's version |

## New points from this round

None needs another fix round. The synthesiser should handle them in the brief.

**Matter most**

1. **Unauthorised refund rate (file 03).** UK Finance's release of 28 May 2025 says customers are "fully refunded in more than 98 per cent of unauthorised fraud cases". File 03 cites only the 2026 release, which says "almost all cases". The real conflict is over 98% (UK Finance) against 86% (Crime Survey). The survey is based on what victims report and covers a wider category. Drop "gives no rate".
2. **Card fraud conflict (file 01).** Crime Survey incidents rose by about 326,000. UK Finance remote banking cases rose by about 11,000, while card cases fell by about 273,000. Remote banking therefore cannot close the gap. Say the two sources disagree and that differences in scope, timing and geography may explain some of it.
3. **What caused the APP fall (file 03).** Frontier could not control for other factors. It still concludes that the reimbursement requirement "appears to have been a key driver", partly because firms with the highest fraud rates cut them most. Report both halves. The estimate also assumes fraud would otherwise have stayed at 2023 levels.

**Smaller**

4. **AI survey base (file 02).** The 43% is a share of the 100 firms that answered at least part of that question in the full survey. The short survey for smaller firms found 27% using or planning AI for financial crime. Do not apply 43% to the whole sector.
5. **Online share of losses (file 01).** UK Finance's text says 34%, but its table and press release say 33%. The series starts in 2022, at 36%, so "highest since 2022" covers a short period. Write "about a third".
6. **Payment delays (file 03).** The figures cover October 2024 to June 2025, from a survey sent to 50 firms. The number of replies is not given. Fraud was prevented in 18% of delayed payments, so most delays did not have that result.
7. **Growth without context (file 02).** It gives rises of 15% for remote banking and 22% for APP, but not that both are level with late 2025. Use file 01's version.
8. **Like-for-like refund rates (file 03).** Frontier puts UK Finance's 2025 rate for personal customers at 64%, close to its own 65%. Most of the gap to 89% comes from what each measure counts.
9. **Dashboard limits (file 03).** The 89% uses sending firms' own data, which receiving firms' records have not validated. It excludes payments between accounts at the same firm.
10. **HIGH tags on opinion (file 02).** "Why it is harder" and "signals can be weak" come from interviews with firms. Treat them as MEDIUM.
11. **Citation (file 01).** The linked 2025 release says "under 186,000" cases, not 185,733. The exact figure is in UK Finance's full 2025 report.

## Weak sources

Now better labelled, but no stronger:

- **Vendor or self-published:** LexisNexis and NatWest, Experian and Resistant AI, and the Pay.UK pilot.
- **No method given:** the 20–40% Confirmation of Payee figure.
- **Secondhand and partial:** Which?, for Ombudsman complaints about card payments.
- **Undated pages:** two PSR pages. The files say so.
- **Older than 2025:** LexisNexis (2023), the FCA review (2023) and Pay.UK (2024). FCA guidance on payment delays is also from 2024 but still applies.
- **Trade body:** UK Finance supplies most of the counts. It also argues for technology firms to share fraud costs.

## Gaps that remain

Round 1 listed the first six as gaps in the evidence, not as fixes. All are still open.

- **Model performance:** no independent UK accuracy tests, and no market-wide false-positive rates. This is the biggest limit on the run.
- **Identity fraud on cards:** no file uses UK Finance's split between third-party applications and account takeover. This is the closest link to a credit and identity data business.
- **Firm-level APP data:** the PSR's 2024 performance data is not mentioned.
- **Receiving accounts:** detection of mule accounts is barely covered.
- **Cost of controls:** Frontier's £44 million to £56 million a year is not used.
- **Business customers:** their £75.6 million of APP losses in 2025 is not mentioned.
- **New: FCA fraud guidance.** The Parliament evidence cited in file 03 describes a consultation (CP26/38), open until 24 December 2026. It covers fraud controls, including checks for synthetic or counterfeit documents.
- **New: crypto payments.** Frontier estimates that APP scams sent to crypto exchanges rose from about £59 million in 2023 to £153 million in 2025. Many are already inside its 21% estimate, so do not add them.

## URL spot-checks

All 33 distinct URLs opened. These 14 matter most to the verdicts.

| # | Source | Claim checked | Result |
| --- | --- | --- | --- |
| 1 | https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf | Remote banking by half year; card ID theft; online share (01) | **Supports.** Its text says 34% online, its table 33% |
| 2 | https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update | Card takeover up 59%, all takeover up 5% (01) | **Supports.** |
| 3 | https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/crimeandjustice/datasets/crimeinenglandandwalesappendixtables/yearendingjune2026/appendixtablesyejun2026.xlsx | Cards down 7%, remote banking up 35% (01); 86% and 8% refunds (03) | **Supports the figures.** Does not support using remote banking to explain the gap |
| 4 | https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2025-press-release | First-reported 2024 APP figures (01) | **Partly supports.** Rounded case count. Also gives the 98% refund rate |
| 5 | https://www.frontier-economics.com/media/2ctd3jq2/app-fraud-evaluation-final-summary-report-26-06-26.pdf | 21% fall, exclusions, displacement, 21% to 94% (01, 03) | **Supports.** "Key driver" conclusion omitted |
| 6 | https://www.frontier-economics.com/media/bcxpzalg/app-scams-evaluation-final-technical-report-26-06-26.pdf | Date; 20 firms; 53%; weak signals (02) | **Supports.** Cover date is 1 July 2026 |
| 7 | https://www.bis.org/publications/project-hertha-identifying-financial-crime-patterns-real-time-retail-payment-systems.pdf | 39% against 44%; 12% more; modelled on the UK (02) | **Supports.** |
| 8 | https://www.bankofengland.co.uk/report/2026/artificial-intelligence-in-uk-financial-services-2026 | 43%; 105 firms (02) | **Supports.** The base for 43% is 100 firms |
| 9 | https://www.wearepay.uk/wp-content/uploads/2026/10/General-Direction-4-Report.pdf | Name and status of the data sharing service (02) | **Supports.** |
| 10 | https://www.wearepay.uk/pay-uks-fraud-detection-pilot-exceeds-expectations-detecting-over-112m-worth-of-fraud/ | 40% uplift; historic data; partners (02) | **Supports.** No baseline given |
| 11 | https://www.psr.org.uk/information-for-consumers/app-scams-reimbursement-dashboard/ | 89%, claim counts, 82% and 2% (03) | **Supports.** |
| 12 | https://assets.publishing.service.gov.uk/media/6a4e55ae06e7256c331df7cb/FOS_Annual_Report_2025-26.pdf | 30,428 cases, down 14%, two reasons (03) | **Supports.** |
| 13 | https://committees.parliament.uk/writtenevidence/176908/html/ | Payment delays; authentication rules; investigation (03) | **Supports.** Survey period omitted |
| 14 | https://www.which.co.uk/news/article/watch-out-for-the-hybrid-payment-scam-that-banks-refuse-to-refund-aCKSM0r6cCYW | 3,653 complaints, 27% upheld (01, 03) | **Supports.** Selected firms only |

**Limits of this check.** Nine pages on the UK Finance, Pay.UK, Parliament and FCA Handbook sites blocked direct download and were read through a web-reading tool. I checked every changed claim, but did not recheck every unchanged one. "Not found" statements were not independently searched. The changes in new point 2 are my own subtraction from ONS tables A1a and C4.

## Do not carry into the brief unchanged

This list replaces the one in round 1.

- 89% as the share of *all* APP losses refunded.
- "UK Finance gives no rate" for unauthorised refunds.
- Remote banking growth as the reason the Crime Survey and UK Finance differ.
- "APP fraud is falling" or "APP fraud is rising" without saying how each source counts.
- The 21% fall as wholly caused by the reimbursement rules, or as having no link to them.
- The 15% and 22% rises without saying that losses are level with late 2025.
- The earlier "20% fall" in 2024 APP cases, which was restated.
- 59% as the general rate of growth in account takeover.
- 43% as the share of all UK financial firms using AI against fraud.
- 40%, 12% and 200% as comparable measures of model performance.
- Any total that adds card, remote banking and APP figures from different series.
- Any suggestion that published evidence shows bureau data reduces transaction fraud. The only figure is a vendor claim.
