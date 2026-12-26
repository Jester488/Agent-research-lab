# How lenders and identity providers use open banking data in checks

Researcher 2. UK only. Checked 26 December 2026.

**Tags.** HIGH: official source or count, for what it states. MEDIUM: industry, vendor or survey claim. LOW: small, modelled or recycled evidence.

## Lenders

**Affordability is the main use.** The FCA said adoption was increasing, "mainly for affordability assessments". At the margin, it may also be a credit-risk proxy for thin-file consumers. Whether it will replace bureau data "remains an open question". [HIGH] December 2023, older than 2024. [1]

**Lenders report wide use.** In a survey of 100 UK lenders, 98% said they use both bureau and open banking data in affordability assessments. Bureau data still underpins 87% of credit decisioning. Measures reported use, not share of applications. Vendor co-published. [LOW] 1 October 2026. [2]

**Statement collection.** In a Leeds Building Society mortgage pilot, about 50% of sole applicants clicked through to consent, and 95% of those finished. Statement retrieval fell from four days to minutes. One broker, vendor case study. [MEDIUM] 15 July 2025. [3]

**Credit scoring.** One small lender's bureau-only scorecard beat its old one by 7.0 Gini points; adding open banking data made that 12.6. The open banking gain is therefore 5.6 points. Underserved borrowers, vendor co-authored. [LOW] August 2023, older than 2024. [4]

## Identity providers

**Few accept it so far.** Of 42 certified UK providers answering, 5 accept open banking as evidence, against 38 for UK passports and 8 for bank statements. The government added the category because of its "increasing use" in identity checking. Counts providers, not checks. Survey ran April to mid-May 2026, covering services certified against trust framework version 0.4, not 1.0. [HIGH] 13 October 2026. [5]

**It can count as strong evidence.** Government guidance (GPG 45, version 1.0) scores a current account shown through open banking at 3 out of 4 for strength, level with a UK photocard driving licence. Strength does not show that evidence is genuine or belongs to the applicant. [HIGH] Pre-release 3 March 2026; final release 9 June 2026. [6]

**One source is rarely enough.** Industry anti-money-laundering guidance says an electronic check can stand alone if it uses multiple sources over time, includes qualitative checks on the strength of the information, or is done through a provider meeting set criteria. A single-source check is "not normally enough on its own to verify identity". It may be sufficient where, for example, the source was issued by a government authority and has cryptographic security features. Open banking is not named. [HIGH] October 2026. [7]

**Example.** OneID reuses bank-verified details to confirm identity or age, after customer consent and bank login. Provider case study. [MEDIUM] 4 June 2025. [8]

## Fraud checks

**False documents.** Cifas false-application filings for loans rose 33% in the first half of 2026, particularly where documents were altered or false. All false-application filings fell 26%. [HIGH] Page undated; covers January to June 2026. [9] Bank-sourced data could reduce reliance on such documents. That is this note's inference, not a Cifas finding. The FCA cautions that a statement obtained through open banking is not equivalent to a provider-issued one unless it contains full identity information, which lenders need to verify that the account belongs to the applicant. [HIGH] November 2022, older than 2024. [15]

**Payment context.** A 2024 pilot concluded that sharing transaction risk indicators helps identify fraudulent open banking payments and reduces false positives. No rates given. Payment checks, not identity checks. [MEDIUM] December 2026. [10]

**Not found:** the share of UK credit applications using open banking data; the amount of identity or application fraud it catches; independent false-positive rates.

## Conflicts

**Wide or limited use?** 98% of surveyed lenders report using the data. [LOW] 1 October 2026. [2] ClearScore says consumer consent has stuck at around 30%. [MEDIUM] 17 February 2026. [11] The Leeds pilot reached about 50%. [MEDIUM] 15 July 2025. [3] The first counts lenders; the others count consumers.

**An old figure recycled.** A Plaid-sponsored report says 71% of institutions have implemented open banking. [LOW] June 2025. [12] Its footnote leads to an Equifax survey of 127 decision-makers from 2022. [LOW] Published 2023, older than 2024. [13]

**One uplift, quoted twice.** ClearScore reports 14% more marketplace lending where the data is used. Company's own figure. [LOW] 17 February 2026. [11] EY's £280 million consumer-credit figure, produced for Open Banking Limited, assumes that same 14%. It is modelled potential; the model puts the latest year at about £28 million. [LOW] March 2026. [14] These are not independent findings.

**Strong evidence, weak matching?** GPG 45 scores the account highly. [HIGH] Pre-release 3 March 2026; final release 9 June 2026. [6] The FCA found identity matching "challenging", because account providers must share a name but not full details. [HIGH] November 2022, older than 2024. [15]

## Sources

1. https://www.fca.org.uk/publication/market-studies/ms-19-1-3.pdf
2. https://lexisnexisrisk.com/en-gb/business-services/press-room/2026/uk-lending-gap-study
3. https://www.experian.co.uk/blogs/latest-thinking/automated-credit-decisions/open-banking-customer-journey-leeds-building-society/
4. https://www.crc.business-school.ed.ac.uk/sites/crc/files/2024-01/Combining%20Open-Banking-and-Credit-Bureau-Data-in-Credit-Scoring-Enables-a-Marked-Improvement-to-Assess-Credit-Risk-for-an-Underserved-Population-in-the-UK-slides.pdf
5. https://www.gov.uk/government/publications/inclusion-monitoring-report-2026/inclusion-monitoring-report-2026
6. https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release
7. https://www.jmlsg.org.uk/wp-content/uploads/2026/10/JMLSG-Guidance-Part-I_Oct-2026.pdf
8. https://www.openbanking.org.uk/insights/how-oneids-open-banking-powered-identity-verification-services-help-boost-productivity-for-small-businesses/
9. https://www.fraudscape.co.uk/
10. https://www.openbanking.org.uk/wp-content/uploads/Open-Banking-Payments-Fraud-Monitor-December-2026.pdf
11. https://www.clearscoregroup.com/future-of-the-uk-credit-market
12. https://assets.ctfassets.net/ss5kfr270og3/1n4SBj4Lhq0sg0Dd07whBp/a60f932f5d837b1a35d03704bffc100e/20250605_Cash_Flow_Underwriting_Reshaping_the_UK_Lending_Landscape_Plaid_White_Paper__1_.pdf
13. https://assets.equifax.com/assets/unitedkingdom/open_banking_expo_how_open_banking_is_transforming_lending_and_credit_risk-white_papers.pdf
14. https://www.openbanking.org.uk/wp-content/uploads/Unlocking-the-everyday-value-growth-opportunity-open-banking-UK.pdf
15. https://www.fca.org.uk/publication/market-studies/ms19-1-2-annex-2.pdf

## Changes made

Fix round 1, 26 December 2026. Added the FCA caution on statements, both GPG 45 dates, the provider survey's dates and framework version, and the omitted money-laundering guidance routes and exception. Labelled £280 million as EY modelled potential. Lowered 98% and 14% to LOW. No new sources.
