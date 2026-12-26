# Account takeover fraud: brief for UK credit and identity analytics

For a senior analytics leader in a UK credit and identity data business. Prepared 26 December 2026, using only claims that passed the critic review of 21 December 2026. Figures are UK unless labelled. HIGH means a dated statistic, regulator text or law. MEDIUM means a definition, a judgement, draft text or an undated page.

## Main points

- **No official UK series counts account takeover** across banking, cards, telecoms and retail. The two published series count different things and moved in opposite directions in 2025.
- **No independent UK study shows how well takeover controls work.** Published prevention figures cover wider fraud.
- **A shared-database match is a reason to investigate, not proof.**

## What the numbers measure

**Account takeover series. Never add or average these two rows:** they cover different products and count different events.

| Series | What it counts | Figures | Source |
| --- | --- | --- | --- |
| Cifas facility takeover | Member filings where stolen details were used to hijack an existing account, including telecoms, retail and cards | 2024: over 74,000, up 76%. 2025: more than 78,000, up 6%, and 18% of all filings. Jan–Jun 2026: nearly 40,000, up 5% | Cifas, [3 Apr 2025](https://www.cifas.org.uk/newsroom/fraudscape-2025-record-fraud-levels), [12 Mar 2026](https://www.cifas.org.uk/newsroom/fraudscape2026), [4 Aug 2026](https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update) (released 5 Aug). HIGH |
| UK Finance card account takeover | Takeover of a genuine card account. A case is a card or account, [not a customer](https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release) (15 Jun 2026) | Cases: 121,650 in 2023, 90,919 in 2024, 82,030 in 2025 (down 10%). Losses in 2025: £37.8m (down 10%). Jan–Jun 2026: not published separately | UK Finance, [12 Jun 2026](https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Annual%20Fraud%20Report%202026.pdf) and [24 Nov 2026](https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf). HIGH |

**Wider fraud series. These are not account takeover figures:**

| Series | What it counts | Figures | Source |
| --- | --- | --- | --- |
| UK Finance card ID theft | Card account takeover combined with third-party card applications | Jan–Jun 2026: 44,110 cases (down 16%), £29.6m losses (up 7%) | UK Finance, [24 Nov 2026](https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf). HIGH |
| UK Finance remote banking fraud | Unauthorised internet, phone or mobile banking transfers. Takeover is one listed method | 2025: 37,646 cases (up 11%), £104.4m losses (down 27%). Jan–Jun 2026: 21,905 cases (up 38%), £56.2m losses (up 15%) | UK Finance, [12 Jun 2026](https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Annual%20Fraud%20Report%202026.pdf) and [24 Nov 2026](https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf). HIGH |
| ONS bank and credit account fraud | Survey estimate for England and Wales, including false identity, card and cheque fraud | Year to June 2026: 2.8 million incidents (up 13%) | ONS, [22 Oct 2026](https://www.ons.gov.uk/peoplepopulationandcommunity/crimeandjustice/bulletins/crimeinenglandandwales/yearendingjune2026). HIGH |

## What is changing

- **Cards: the sources differ.** Cifas plastic-card takeover filings rose 59% in January–June 2026 ([Cifas, 4 Aug 2026](https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update)). UK Finance card ID theft cases fell 16% over the same months, but that series also includes application fraud ([UK Finance, 24 Nov 2026](https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf)). Neither disproves the other. HIGH
- **Products.** Mobile phones, online retail and personal credit cards made up about 90% of 2025 Cifas takeover filings ([Cifas, 12 Mar 2026](https://www.cifas.org.uk/newsroom/fraudscape2026)). In January–June 2026, online retail takeover filings rose 84% ([Cifas, 4 Aug 2026](https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update)). HIGH
- **SIM swaps.** Cifas-recorded unauthorised SIM swaps rose 38% in 2025 ([Cifas, 12 Mar 2026](https://www.cifas.org.uk/newsroom/fraudscape2026)) and 402% in January–June 2026 ([Cifas, 4 Aug 2026](https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update)). No case count was given for either. HIGH
- **Filing reasons and age.** The leading reasons for 2025 Cifas takeover filings were unauthorised facility addition and unauthorised changes to security or personal details. People aged 61 and over were 31% of those filings, up 10% ([Fraudscape](https://www.fraudscape.co.uk/), undated page; its 2025 report was announced on 12 Mar 2026). MEDIUM

## Detection: what is published, and what is proven

- **Signals.** Draft FCA guidance lists device identifiers, IP address, geolocation and biometrics. Red flags include changed credentials, new devices and new contact details. The examples cover authorised push payment (APP) fraud and money mules, not takeover ([CP26/38, Oct 2026](https://www.fca.org.uk/publication/consultation/cp26-38.pdf)). It is still a draft: the consultation closed on 24 December 2026 and the [FCA page](https://www.fca.org.uk/publications/consultation-papers/cp26-38-financial-crime-guide-updates) showed no final text on 26 December. MEDIUM
- **Rules and models.** Simple rules can create many false positives, and machine learning needs suitable training data. This is general online-service guidance, older than 2024 ([NCSC, 2 Mar 2022](https://www.ncsc.gov.uk/guidance/transaction-monitoring-for-online-services)). HIGH
- **Shared data.** Cifas says a National Fraud Database match is not proof, and members must not simply reject a name ([Cifas, 18 Nov 2026](https://www.cifas.org.uk/insight/fraud-risk-focus-blog/rethinking-the-fight-against-fraud)). In an FCA review of money-mule controls, only one of 13 firms ran real-time database checks after onboarding ([FCA, 23 Jan 2025](https://www.fca.org.uk/publications/multi-firm-reviews/firms-use-national-fraud-database-money-mule-account-detection-tools)). HIGH
- **Telecoms.** A voluntary charter commits signatories to wider Cifas sharing and, within 12 months, to agreeing best practice on measures such as two-factor authentication before account transfers ([GOV.UK, 5 Nov 2025](https://www.gov.uk/government/publications/fraud-sector-charter-telecommunications/fraud-sector-charter-telecommunications-accessible-version)). The 12 months have passed; no evidence of delivery was found. HIGH for the commitment only.
- **Do controls work? The evidence conflicts.** UK Finance says members stopped 70p in every £1 of attempted unauthorised fraud in 2025 ([12 Jun 2026](https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Annual%20Fraud%20Report%202026.pdf)), and 73p in every £1 of remote banking fraud in January–June 2026 ([24 Nov 2026](https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf)). Neither is a takeover detection rate. Cifas takeover filings rose in both periods. HIGH

## Customer impact and rules

**Refunds: none of these is a takeover refund rate.** UK Finance says banks refund almost all unauthorised fraud cases, a statement, not a measured rate ([15 Jun 2026](https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release)). An FCA survey found 73% of cases recovered all the money where personal details were used without permission, excluding card fraud, in the 12 months to May 2024 ([FCA, May 2025](https://www.fca.org.uk/publication/financial-lives/fls-2024-fraud-scams-financial-promotions.pdf)). ONS found 86% were refunded in full where money was taken in bank and credit account fraud, England and Wales, year to June 2026 ([ONS, 22 Oct 2026](https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/crimeandjustice/datasets/crimeinenglandandwalesappendixtables/yearendingjune2026/appendixtablesyejun2026.xlsx)). HIGH

**Rules and markers.** For unauthorised payments, firms must refund by the end of the next business day, unless they suspect fraud by the user and report it ([Payment Services Regulations 2017](https://www.legislation.gov.uk/uksi/2017/752/regulation/76), older than 2024). Use of the payment instrument alone does not prove the customer authorised the payment ([FCA, Nov 2024](https://www.fca.org.uk/publication/finalised-guidance/fca-approach-payment-services-electronic-money-2017-november-2024.pdf)). APP reimbursement rules are separate. HIGH. Cifas Victim of Takeover markers stay on its databases for 13 months ([Cifas](https://www.cifas.org.uk/dsar), undated page). MEDIUM

## Where the evidence is weak

- **Measurement.** Not found: an official UK takeover series, a Cifas loss total, a customer count, one agreed definition, or a way to reconcile Cifas filings with UK Finance cases. Cifas volumes can also shift as its membership changes.
- **Control performance.** Not found: an independent UK hit rate, false-positive rate, referral rate or investigator yield. UK Finance prevention totals are unaudited, with no definition of a prevented case in the research.
- **Fit to our data.** Not found: which published controls a credit or identity firm can observe. Also not covered: what a bureau search of the Cifas database returns, how a takeover filing differs from a victim marker, and what happens to a victim's credit file.
- **Customer harm.** Not found: time to detect, restore access or refund, or any measure of non-financial harm. [Ombudsman](https://assets.publishing.service.gov.uk/media/6a4e55ae06e7256c331df7cb/FOS_Annual_Report_2025-26.pdf) fraud complaints (9 Jul 2026) are not split by takeover.
- **Regulation.** The Home Office [call for evidence](https://www.gov.uk/government/calls-for-evidence/unauthorised-fraud-in-the-uk/unauthorised-fraud-in-the-uk-call-for-evidence) on unauthorised fraud (updated 28 Jul 2026) has closed, with no published findings located. Consumer Duty expectations for locked-out customers, and the handling of disputed "unauthorised" claims, are not covered. No review of takeover-marker use like the FCA's money-mule review was found.
- **Source dates.** The Fraudscape and Cifas marker pages are undated. The NCSC guidance and 2017 regulations predate 2024.

## Suggested next steps for analytics

Proposals drawn from the gaps above, not published findings.

1. **Set working definitions.** Separate facility takeover, card account takeover, remote banking fraud, and identity fraud used to open new accounts.
2. **Report each series on its own,** with its source, date and scope, and no combined UK total.
3. **Map signals to our data.** List which we can see: device, contact-detail changes, added facilities, Cifas matches, victim markers. Ask Cifas what a bureau search returns.
4. **Measure our own controls.** Track hit rate, false positives, referral rate, investigator yield, and time from detail change to alert. Start with detail changes and added facilities, the leading Cifas filing reasons.
5. **Test the handling of matches.** Confirm they lead to investigation, not automatic decline, including on new applications.
6. **Check outcomes by age.** Compare detection and false positives for customers aged 61 and over with others.
7. **Track what is pending:** final CP26/38 text, Home Office findings and telecoms charter delivery.
