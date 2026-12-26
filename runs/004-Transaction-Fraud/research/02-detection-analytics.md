# Detection analytics: transaction fraud

Researcher 2. UK focus; source 8 uses synthetic data. Checked 26 December 2026.

**Tags.** HIGH: official or trade-body source. MEDIUM: self-reported, modelled, simulated or older. LOW: vendor claim, or no method given.

## Unauthorised card fraud

- **Prevention:** £632.2 million stopped in the first half of 2026, or £6.88 of every £10 attempted, down 7% in value. [HIGH] 25 November 2026. [1]
- **Signals:** FCA rules allow low-risk remote payments to skip strong authentication. Firms must score spending history, unusual patterns and location, and check for device anomalies. [HIGH] Updated 19 March 2026. [2]
- **Limits:** criminals trick customers into sharing one-time passcodes, though these checks have cut average losses per case. [HIGH] 15 June 2026. [3]
- **Model evidence:** a NatWest model combining device, online and open banking signals caught 36% of confirmed card-not-present scams (48% by value), finding one fraud per four payments challenged. The vendor also calls this a "False Positive Rate of four", which could mean something different. LexisNexis case study. [LOW] January 2023, older than 2024. [4]

## Unauthorised remote banking fraud

- **Prevention:** £151.0 million stopped in the first half of 2026, or 73p of every £1 attempted, up 24% in value. Losses still rose 15%. [HIGH] 25 November 2026. [1]
- **Model evidence:** UK detection or false-positive rates not found.

UK Finance prevention figures cover all controls, not model accuracy.

## APP fraud

- **Prevention:** banks stop "substantial amounts", but UK Finance gives no total. [HIGH] 25 November 2026. [1]
- **Why it is harder:** customers may appear to act normally, and these payments carry less data than card payments. [HIGH] 1 July 2026. [5]
- **What firms added:** about 20 payment firms reported more in-house monitoring since 2023 (illustrative count). [MEDIUM] 1 July 2026. [5]
- **One bank's result:** a large firm reported detecting 53% of scam value in 2025, after adding analytics and staff. [MEDIUM] 1 July 2026. [5]
- **Name checking:** Pay.UK links Confirmation of Payee to 20–40% lower losses for "some types of fraud", not named. The PSR repeats this without giving a method. [LOW] July 2026. [6]

## Shared data

- **Network scoring:** a Pay.UK pilot on past Faster Payments data found an average 40% uplift in detection at a 5:1 false-positive rate. No baseline given; not a live test. Self-published; partners Visa, Synectics and Featurespace sell fraud tools. [MEDIUM] 30 May 2024, older than 2025. [7]
- **Illicit accounts:** in a Bank of England and BIS experiment, payment-network insights helped banks find 12% more. Working alone, the payment system model found fewer than banks alone (39% against 44%); the benefit came from combining the two. Data was synthetic, for a single jurisdiction modelled on the UK, and covered money laundering, not fraud alone. Network models trained on known cases found 39% of illicit accounts, against 6% without. [MEDIUM] June 2025. [8]
- **Bureau data:** Experian reports 200% higher detection and 80% fewer false positives in one UK firm's pilot, combining bureau data with Resistant AI's models. No baseline given; bureau effect unknown. [LOW] 21 May 2026. [9]
- **Status:** Pay.UK's planned "fraud data sharing service", Enhanced Data Exchange (EDEx), was still being designed. [HIGH] October 2026. [10]

## AI adoption

In the Bank of England and FCA survey, 43% of firms answering this question use AI for financial crime, fraud and identity. The full survey had 105 respondents, and the authors say it is not a complete assessment of the sector. This measures adoption, not results. [HIGH] 26 October 2026. [11]

## Not found

- Independent UK accuracy tests of live fraud models.
- Market-wide false-positive rates for APP controls; firms gave evaluators no comparable data. 1 July 2026. [5]
- Independent evidence that bureau data improves detection.

## Conflicts

**Is APP fraud falling?** Evaluators estimate Faster Payments losses fell £73 million a year after reimbursement rules began, compared with 2023. This modelled estimate misses long-running scams not yet reported, so investment scam trends cannot yet be assessed. [MEDIUM] 1 July 2026. [5] UK Finance shows losses up 22% in the first half of 2026. [HIGH] 25 November 2026. [1] The first counts by payment date, the second by claim closure date. Periods differ, and neither isolates analytics.

**Did detection cut card fraud?** UK Finance partly credits authentication, behavioural analytics and detection. It also says criminals get customers to make card payments themselves, which this series excludes. [HIGH] 25 November 2026. [1]

**Do behavioural signals work for scams?** The FCA called behavioural biometrics useful. [MEDIUM] 7 November 2023, older than 2024. [12] Evaluators heard signals can be weak when victims are manipulated. [HIGH] 1 July 2026. [5]

**How big is the uplift?** 40%, 12% and 200% use different data, targets and baselines, so cannot be ranked.

## Sources

1. https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf
2. https://handbook.fca.org.uk/technical-standards/s140c1226
3. https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Annual%20Fraud%20Report%202026.pdf
4. https://lexisnexisrisk.com/en/business-services/insights-resources/single-customer-view-cnp-natwest
5. https://www.frontier-economics.com/media/bcxpzalg/app-scams-evaluation-final-technical-report-26-06-26.pdf
6. https://www.psr.org.uk/media/ugtogbad/cp26-2-extending-specific-direction-17-july-2026.pdf
7. https://www.wearepay.uk/pay-uks-fraud-detection-pilot-exceeds-expectations-detecting-over-112m-worth-of-fraud/
8. https://www.bis.org/publications/project-hertha-identifying-financial-crime-patterns-real-time-retail-payment-systems.pdf
9. https://www.experian.co.uk/blogs/latest-thinking/fraud-prevention/making-app-fraud-a-problem-of-the-past/
10. https://www.wearepay.uk/wp-content/uploads/2026/10/General-Direction-4-Report.pdf
11. https://www.bankofengland.co.uk/report/2026/artificial-intelligence-in-uk-financial-services-2026
12. https://www.fca.org.uk/publications/multi-firm-reviews/anti-fraud-controls-complaint-handling-firms-focus-app-fraud

## Changes made

Critic round 1 fixes, 26 December 2026. Corrected dates for sources 1, 3 and 5. Lowered £73 million to MEDIUM with its late-reporting caveat, and Confirmation of Payee to LOW. Added the 39% against 44% result, Pay.UK pilot limits, survey limits and the vendor's alternative wording. Labelled source 8's data; its report names the UK. Replaced "pre-payment" with EDEx. No new sources.
