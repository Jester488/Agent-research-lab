# Synthetic identity fraud: brief for UK credit and identity analytics

For a senior analytics leader in a UK credit and identity data business. Claims survived the critic review of 19 December 2026. Bracketed numbers are sources in `/research`. Older than 2024 is flagged. US and global sources are labelled.

No official UK series exists for synthetic-identity cases or losses. Cifas identity fraud is the best UK volume series here. Cifas defines it as stealing and using a person’s details, so the total includes stolen-identity cases. A separate Cifas synthetic total, and an official UK loss figure, were not found. [1] [2] HIGH, UK.

## What is changing

A synthetic identity blends real and fake credentials, such as a real National Insurance number with fake details. [3] HIGH, UK, October 2023, older than 2024. DSIT says it can be fully fictional or partly genuine, and fake attributes can be made with AI. [4] HIGH, UK, updated 9 June 2026. A US Fed toolkit lists invented details, small edits, or a mix; a declined application can still open a credit file. [5] HIGH, US, toolkit release 8 February 2022, older than 2024; the PDF is undated. A Fed supplement says creation starts with stolen data, generative AI recombines identifiers and can retry after rejection, and accounts may stay open to raise limits before funds move for fraud, scams and money laundering. [6] HIGH, US, 18 November 2024. Cifas says AI lets criminals create synthetic identities quickly and at scale. [2] [7] HIGH, UK, 12 March 2026.

LexisNexis describes nurture, then loans, cards, vehicle finance or buy-now-pay-later with no intent to repay. Losses can look like credit defaults. The release also describes shared-address “farms” and “factories”. [8] MEDIUM, UK vendor, 12 June 2024. The Boston Fed describes US accounts opened, normal behaviour, then unpaid loans. [9] HIGH, US, 17 April 2025.

## UK volume and identity checks

Cifas recorded more than 242,000 identity-fraud cases in 2025, 54% of more than 444,000 National Fraud Database cases; exact counts 242,003 and 444,993 are on the companion site. [2] [7] HIGH, UK, 12 March 2026. Identity fraud fell 3% in 2025, which Cifas linked to account takeover, then rose 9% to nearly 130,000 cases in the first half of 2026, with concern about synthetics and manipulated documents. Newsroom date 4 August 2026; the text says released 5 August. [1] [2] HIGH, UK.

The NCSC reports AI deepfake video and audio, and falsified documents that can pass weak checks, in a general digital-identity review. [10] HIGH, UK, 14 October 2025. A partner foreword in UK Finance’s 2026 report says deepfakes appear at account opening, and synthetic identities plus “selfie injections” bypass checks. Partner-authored. [11] MEDIUM, UK, 15 June 2026. The FCA horizon scan says generative AI can help create synthetics, convincing images to match stolen documents, and automated credit applications; the FCA says the scan is not guidance. The sentence is in the linked PDF. [12] MEDIUM, UK, 10 June 2026. CP26/38, open from 23 October to 24 December 2026, proposes a warning on deepfakes, synthetics and AI spoofing. [13] [14] HIGH that this is the proposal, UK. GPG 45 version 1.0 says a suspected synthetic may need more evidence, once trust-framework 1.0 is in force. [4] HIGH, UK. A UK Cifas count of deepfake or AI-forged documents was not found.

Global vendor figures: Entrust put deepfakes at about one in five biometric fraud attempts, with deepfaked selfies up 58% and injection up 40%, and says the data may not mirror the wider market. [15] MEDIUM, global, 18 November 2025. iProov reported iOS injection attacks up 1,151% in the second half of 2025 versus a year earlier, and 741% for the full year. [16] MEDIUM, global, 8 April 2026.

## Detection analytics

Once a credit profile exists, ordinary checks can treat a mixed identity as legitimate, and usually no real victim watches the file. [17] [18] MEDIUM, UK vendor, 25 September 2025 and 15 April 2025. Fair4All Finance describes Cifas, National Hunter, internal lists, velocity checks and bureau fraud scores, and says screening misses first-time fraud, so it is paired with predictive scores and investigation. [19] MEDIUM, UK, May 2024. Experian’s notice lists application, Cifas, Hunter, bureau, electoral-register, search, device, leaked-data and score inputs. That is a data-use list. [20] HIGH that this is the list, UK, 11 July 2024. Cifas says its database holds about two million records, a match is not proof, and members must not simply reject a name. [21] HIGH, UK, 18 November 2026. Screening also looks for missing electoral-roll records, missing family links, and similar identities at one address. [8] MEDIUM, UK vendor, 12 June 2024.

Claimed methods: Equifax UK XGBoost on known fraud outcomes [22] LOW, PDF undated; Experian UK behavioural biometrics, device and email intelligence, and machine learning [23] MEDIUM, July 2024; TransUnion UK checks on identity, the back book, device, email, mobile and credit lines. [17] MEDIUM, 25 September 2025. The UK Finance foreword says behavioural and consortium data support earlier detection. [11] MEDIUM, 15 June 2026. CP26/38 lists holistic, behavioural, fraud-database and synthetic-document checks in an APP-fraud and money-mule section, and says firms should consider other fraud types. Proposals only. [14] MEDIUM, 23 October 2026. An independent UK study of how well these controls work was not found.

## Conflicts: both positions

**UK losses.** Jaywing’s guest blog says losses topped £300 million in 2024; the opinions are the author’s. [24] LOW, 23 May 2025. LexisNexis estimated about £4.2 billion by 2027. [8] LOW, 12 June 2024. The Payments Association repeated £300 million. [25] LOW, 23 September 2025. An official total was not found.

**UK share.** Experian–Cifas analysis says synthetics and AI-generated identities were 42% of identity-fraud cases, with no sample; the 18 November 2025 date is on the Financial IT write-up. [26] [34] MEDIUM. Experian on Finextra says a 60% rise in 2024 and 29% of identity fraud. [18] MEDIUM, 15 April 2025. The Payments Association says a 60% rise to nearly a third of cases, with no primary table. [25] LOW, 23 September 2025. An ID-Pal guest post says reports put synthetics at up to 80% of new-account fraud and losses above $23 billion by 2030; the primary was not found. [27] LOW, 24 August 2026.

**Direction.** Cifas identity fraud fell 3% in 2025 and rose 9% in early 2026. [1] [2] UK Finance card third-party application fraud fell 17% to £16.1 million and 13% to 21,141 cases in 2025, defined as stolen or fake documents used to open a card in someone else’s name. [11] HIGH, 15 June 2026. Experian reports a 42% synthetic share, and Cifas says synthetic use is becoming industrialised. [7] [26] These series count different events.

**US scale.** The Fed and Boston Fed carry a FiVerity estimate of $35 billion US losses in 2023. The genAI PDF names FiVerity; the Fed blog states the figure without that name. [6] [9] [28] MEDIUM, US, 18 November 2024 and 17 April 2025. TransUnion put US lender exposure above $3.3 billion in the year ending 2024. [29] MEDIUM, US vendor, 17 September 2025.

**Model performance.** An undated LexisNexis page says 85% of synthetics in its study were missed by third-party models, and over half had scores above 650; design, sample and year are absent. [30] LOW. Equifax UK, TransUnion UK and Experian UK describe dedicated scores and layered checks as usable. [17] [22] [23] No independent UK accuracy study was found.

**When to detect.** LexisNexis and TransUnion UK recommend application checks and later portfolio review. [8] [17] The Jaywing guest article says detection must continue after onboarding. [24] LOW, 23 May 2025. Both agree detection continues after application.

**Extra data.** TransUnion US finds missing relatives or vehicle records in 30–50% of synthetics in its analysis, and says those traits alone cannot confirm authenticity. [29] MEDIUM, US, 17 September 2025. Dark Reading quotes TransUnion: more data helps and is still not entirely sufficient. [31] MEDIUM, US, 19 September 2025.

**Shared databases.** Fair4All treats Cifas screening as useful and still needing investigation. [19] Cifas says a match is not proof. [21] CP26/38 lists fraud databases as good practice, and draft examples treat decline based only on historic markers as poor practice in the money-mule table. [14]

**Deepfakes.** A Cleafy guest post says mass deepfake pipelines are costly, so scaled fraud relies more on malware and authentication bypass. [32] MEDIUM, 10 November 2025. The UK Finance foreword, Cifas, the NCSC and vendor reports treat deepfakes, AI impersonation and injection as live identity-check threats. [1] [10] [11] [15] [16]

**Document fraud.** Entrust’s 2025 report said digital forgeries were 57% of document fraud. [33] MEDIUM, global, 19 November 2024. The 2026 report said 35% digital and 47% physical. [15] MEDIUM, global, 18 November 2025. No UK split was found.

## Where the evidence is weak

No official UK synthetic-identity count or loss total is in this pack. Commercial shares and loss claims rest on weak methods or missing primaries. Most detection claims come from vendors; two key pages are undated; no independent UK hit rate was found. Foreword lines are partner-authored. Entrust and iProov figures are global vendor telemetry. GPG 45 version 1.0 is not yet in force for every firm, and CP26/38 is still open. The clearest build descriptions are older than 2024. [3] [5] A search extract supported the parliamentary definition after a live fetch failed. The pack omits thin-file false positives, late labels, permissible purpose, and recoding of defaults.

## Suggested next steps for analytics

Operating questions from the critic’s gaps, not measured results. Separate fabricated identities, manipulated real identities, and impersonation, and keep Cifas identity fraud and UK Finance application fraud as their own series. Define UK cases and losses, including suspected synthetics now booked as credit defaults. Treat vendor scores as unaudited, and track referral rate, investigator yield, and thin-file false positives. Split onboarding checks from later credit behaviour, and keep identity-check results beside the bureau identity. Investigate a Cifas or Hunter match, because a match is not proof. Keep global deepfake rates in a vendor box until a UK filing count exists. After 24 December 2026, record whether CP26/38 is still draft and whether GPG 45 version 1.0 is in force.

## Sources

1. Cifas 4–5 Aug 2026. https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update
2. Cifas 12 Mar 2026. https://www.cifas.org.uk/newsroom/fraudscape2026
3. Cifas evidence, Oct 2023. https://committees.parliament.uk/writtenevidence/125691/html/
4. DSIT GPG 45, 9 Jun 2026. https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release
5. Fed creation PDF; release 8 Feb 2022. https://fedpaymentsimprovement.org/wp-content/uploads/how-is-a-synthetic-identity-created.pdf
6. Fed genAI supplement, 18 Nov 2024. https://fedpaymentsimprovement.org/wp-content/uploads/sif-toolkit-genai.pdf
7. Fraudscape, Mar 2026. https://www.fraudscape.co.uk/
8. LexisNexis, 12 Jun 2024. https://lexisnexisrisk.com/en-gb/business-services/press-room/2024/synthetics
9. Boston Fed, 17 Apr 2025. https://www.bostonfed.org/news-and-events/news/2025/04/synthetic-identity-fraud-financial-fraud-expanding-because-of-generative-artificial-intelligence.aspx
10. NCSC, 14 Oct 2025. https://www.ncsc.gov.uk/collection/ncsc-annual-review-2025/chapter-03-keeping-pace-with-evolving-technology/the-future-of-digital-identity
11. UK Finance 2026, 15 Jun 2026. https://www.ukfinance.org.uk/system/files/2026-06/UK+Finance+Fraud+Report+2026.pdf
12. FCA horizon scan, 10 Jun 2026. https://www.fca.org.uk/publications/corporate-documents/emerging-technology-horizon-scan-2026
13. CP26/38 page, 23 Oct 2026. https://www.fca.org.uk/publications/consultation-papers/cp26-38-financial-crime-guide-updates
14. CP26/38 PDF, 23 Oct 2026. https://www.fca.org.uk/publication/consultation/cp26-38.pdf
15. Entrust, 18 Nov 2025. https://www.entrust.com/company/newsroom/deepfakes-social-engineering-and-injection-attacks-on-the-rise
16. iProov, 8 Apr 2026. https://www.iproov.com/press/iproov-issues-annual-threat-intelligence-report
17. TransUnion UK, 25 Sep 2025. https://www.transunion.co.uk/content/dam/transunion/gb/business/collateral/ebook/transunion-synthethic-identity-fraud-guide.pdf
18. Experian/Finextra, 15 Apr 2025. https://www.finextra.com/blogposting/28289/ai-driven-synthetic-fraud-a-growing-threat-to-uk-financial-institutions
19. Fair4All RM06, May 2024. https://fair4allfinance.org.uk/wp-content/uploads/2024/10/RM06-Customer-Verification-and-Fraud-Prevention.pdf
20. Experian notice, 11 Jul 2024. https://www.experian.co.uk/crain/idf-information-notice
21. Cifas, 18 Nov 2026. https://www.cifas.org.uk/insight/fraud-risk-focus-blog/rethinking-the-fight-against-fraud
22. Equifax UK PDF, undated. https://assets.equifax.com/assets/unitedkingdom/reduce_fraud_synthetic_id.pdf
23. Experian UK, Jul 2024. https://www.experian.co.uk/blogs/latest-thinking/fraud-prevention/restore-customer-trust-in-the-deepfake-era/
24. Jaywing guest blog, 23 May 2025. https://www.ukfinance.org.uk/news-and-insight/blog/why-synthetic-identity-fraud-detection-must-go-beyond-onboarding
25. Payments Association, 23 Sep 2025. https://thepaymentsassociation.org/article/synthetic-id-fraud-payments-invisible-enemy/
26. Experian–Cifas PDF; date via Financial IT, 18 Nov 2025. https://www.experian.co.uk/content/dam/marketing/uki/uk/en/pdf/Experian-CIFAS-joint-report-Christmas-campaign-V3.pdf
27. ID-Pal guest post, 24 Aug 2026. https://www.cifas.org.uk/insight/fraud-risk-focus-blog/synthetic-id-rewritten-rules-of-fraud-financial-crime
28. Fed blog, 18 Nov 2024. https://fedpaymentsimprovement.org/news/blog/artificial-intelligence-insights-added-to-synthetic-identity-fraud-mitigation-toolkit/
29. TransUnion US, 17 Sep 2025. https://newsroom.transunion.com/transunion-research-highlights-power-of-public-data-in-uncovering-33b-synthetic-identity-threat/
30. LexisNexis hallmarks, undated. https://lexisnexisrisk.com/en-gb/business-services/insights-resources/seven-signs-for-spotting-synthetic-identities
31. Dark Reading, 19 Sep 2025. https://www.darkreading.com/cybersecurity-operations/synthetic-identities-finance-lending-sector
32. Cleafy guest blog, 10 Nov 2025. https://www.ukfinance.org.uk/news-and-insight/blog/ai-and-future-fraud-evolution-not-revolution
33. Entrust, 19 Nov 2024. https://www.entrust.com/company/newsroom/deepfake-attacks-strike-every-five-minutes-amid-244-surge-in-digital-document-forgeries
34. Financial IT, 18 Nov 2025. https://financialit.net/news/security/new-analysis-experian-and-cifas-reveal-latest-tactics-criminals-are-deploying-defraud
