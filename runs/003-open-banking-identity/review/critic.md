VERDICT runs/003-open-banking-identity/research/01-adoption-market-trends.md: REVISE
VERDICT runs/003-open-banking-identity/research/02-use-in-checks.md: REVISE
VERDICT runs/003-open-banking-identity/research/03-regulation-consumer-impact.md: REVISE

# Critic review: open banking data in UK identity and fraud checks, run 003

Reviewed 26 December 2026. This is a defensive, editorial review of published reporting for a fraud analytics team. It adds no technical detail about attack methods. The research files were not edited.

## Summary

The sourcing is strong. I opened all 38 cited URLs, and nearly every figure matches its source. No invented figures or dead links were found. All three files also pass the automated check (645, 697 and 631 words; 15, 15 and 16 URLs).

The REVISE verdicts are about how some claims are framed, not about bad numbers. Each file has at least one point that would mislead the brief if it were carried forward unchanged. The fixes that matter most:

1. **File 03** leaves out FCA guidance, in a document it already cites, that account data can be passed on for credit scoring if the customer agrees. For a credit data business this is the most important gap in the run.
2. **File 02** suggests bank-sourced data could reduce reliance on documents, but omits a contrary caution from the same paragraph of a source it cites.
3. **File 01** rates "one in five" HIGH while criticising "one in three" for a weakness both figures share.

## Fixes needed, by file

### 01-adoption-market-trends.md: REVISE (light)

1. **"One in five" is over-rated.** The file tags Open Banking Limited's (OBL's) one in five as HIGH, then says the FCA's "nearly 1 in 3 adults" is probably overstated because the counts are connections, not people. The same weakness applies to one in five. OBL's release bases it on 13.3 million "users" in March 2025, and OBL's own data page shows 13.31 million *connections* for that month. Lower the tag to MEDIUM and add the same caveat. The release does not explain how the share was calculated.
2. **Sponsors are not named.** "Commercial sponsor" (98% of lenders) is LexisNexis Risk Solutions, with research by Chartis. "Vendor survey" (73%) is SmartSearch. Both sell products related to the finding, so name them.
3. **The 71% source is understated.** The file says the figure "appears to come from" Equifax. The Plaid-sponsored paper cites that Equifax report in its footnotes, so say so directly, as file 02 does.

### 02-use-in-checks.md: REVISE

1. **Missing caution on documents (Fraud checks).** The file infers that bank-sourced data could reduce reliance on false documents. Source 15, paragraph 379, says a statement obtained through open banking is *not* equivalent to one issued by the provider unless it contains full identity information, because the lender needs to verify that the account belongs to the applicant. The file cites this paragraph for name matching but leaves this part out. Add it next to the inference.
2. **GPG 45 date and status.** The file dates version 1.0 to 3 March 2026. That was the pre-release. The cited page says "Updated 9 June 2026", when it became the final release. Give both dates.
3. **Two framework versions are mixed.** The "5 of 42" survey ran to mid-May 2026 and covers services certified against version 0.4 of the trust framework. The file sets it beside version 1.0 scoring without saying so. Add the survey date and version.
4. **The money-laundering guidance quote is cut short.** Paragraph 5.3.50 also allows a check that uses multiple sources over time, or qualitative checks on the strength of the information. It says a single source may be enough where, for example, it was issued by a government authority and has cryptographic security features. The file mentions only the provider criteria.
5. **The £280 million figure needs a label.** EY's model presents it as a potential opportunity, with about £28 million delivered in the latest year. Say it is modelled potential, and that EY produced it for OBL.
6. **Tag the 98% figure LOW.** It is a vendor-published survey of 100 lenders, and file 01 already uses LOW.

### 03-regulation-consumer-impact.md: REVISE

1. **Key guidance on reuse is missing.** The file says account data may be used "only for the service the customer requested". That is what regulation 70 requires of the account information provider. But paragraph 5.9 of the FCA Approach Document, which this file cites twice, says the provider may pass information to a third party for a *different* service, "such as credit scoring or loan application", subject to the customer's agreement. It adds that the third party does not need to be authorised for this. Add this under Regulation and in the "Purpose limits" conflict. The narrower "not found", on guidance reconciling payment rules with the new data protection basis, can stay.
2. **Two regulatory timetables are merged.** The Q4 2026, Q1 2027 and Q3 2027 dates apply only to the FCA's open banking *interface* rules. The same document has a separate line for wider payment services reform: Treasury response in Q1 2027, then FCA consultations and policy statements in 2027–2028. As written, a reader could think all reform ends in Q3 2027. Also say that the Treasury consultation closed on 6 October 2026.
3. **The Bank of England paper uses a broad proxy.** "Users of credit-related open banking" are people who said they use tailored lending firms, *credit reference agencies* or price comparison sites. That does not confirm they shared data through open banking. State the definition, because the audience runs this kind of service. The authors also say reverse causality could partly explain the result.
4. **Wrong link for "one lender".** The cited ClearScore page says "some lenders" saw 25% higher near-prime approvals. "One major lender" is in the ClearScore and EY white paper, which the file cites elsewhere. Move the link and note that the two sources differ.
5. **Fraud data condition is missing.** The cited ICO page says data that amounts to criminal offence data, including suspicion of crime, needs an additional legal condition. This matters for fraud markers, so add it to the "recognised legitimate interest" entry.

## Weak sources

| Source | Used in | Concern |
| --- | --- | --- |
| LexisNexis / Chartis lender survey, October 2026 | 01, 02 | Vendor-published, 100 lenders, reported use only |
| ClearScore, February 2026 | 02, 03 | Sells open banking services; own data; 30% consent rate not defined |
| SmartSearch survey via IFA Magazine, January 2024 | 01 | Secondhand report of a 2023 vendor survey; source of funds, not identity |
| Plaid-sponsored paper, June 2025 | 01, 02 | Recycles 2022 Equifax data; correctly flagged in both files |
| Fair Finance scorecard slides, August 2023 | 02 | One small lender, vendor co-authored; correctly tagged LOW |
| OneID and Leeds Building Society case studies, 2025 | 02 | Promotional, single firm, no independent check |
| Startup Coalition poll, December 2025 | 03 | Advocacy group; data sharing in general, not open banking |
| OBL data page and Cifas Fraudscape | 01, 02 | Reliable but undated. Cifas has a companion newsroom page for the six-month update dated 4 August 2026 |

Older sources (2017 to 2023) are generally flagged as such. The Bank of England paper is dated 2024 but uses 2020 data, which file 03 states.

## Contradictions between files

- **Same source, different tags.** The 98% survey is LOW in file 01 and MEDIUM in file 02. ClearScore's 14% is MEDIUM in file 02, while its 25%, from the same page, is LOW in file 03. Use LOW for both.
- **How far data can be reused.** File 03's strict reading sits awkwardly with the lender and identity uses in file 02. Paragraph 5.9, described above, largely resolves this.
- **Willingness to share.** The files give 67%, 31%, 22%, about 30% and about 50%. The first three are survey attitudes and the last two are consent rates in real journeys. They are not competing estimates of one number, and the brief should not average or rank them.
- **"5 of 42" appears in all three files.** The figures agree, but they are one finding, not three confirmations.

## Gaps a fraud analytics leader would expect

These are questions the research does not answer, not new findings.

- **Performance:** match rates, false positives, or fraud caught in identity checks using open banking. Files 02 and 03 correctly say "not found" on the main points. This is the biggest limit on the whole run.
- **Fraud use is thin.** File 02's fraud section has one inference and one pilot on payments. Neither shows open banking data used in an identity or application fraud check.
- **Role of credit reference agencies:** how bureaux receive, combine and retain this data, and under which permissions.
- **Related account checks:** the survey behind "5 of 42" also shows 4 providers accepting "bank account details". No file mentions this or explains how it differs. Account-name checking services are not covered either.
- **Who is left out:** the effect on people without a suitable account, or who refuse consent.
- **Scale:** Cifas loan filings rose 33%, but no case count is given. All false-application filings came to just over 6,300, so the base may be small.
- **Automated declines:** what the December 2026 ICO guidance means for a decision based on open banking data.

## URL spot-checks

All 38 distinct URLs were opened. These 14 matter most to the verdicts.

| # | Source | Claim checked | Result |
| --- | --- | --- | --- |
| 1 | https://www.openbanking.org.uk/api-performance/ | 19.86m and 10.76m connections; 20% and 30% growth (01) | **Supports.** Read from the page's chart data |
| 2 | https://www.openbanking.org.uk/wp-content/uploads/Historic-Data-Download-csv-November-2026.csv | 44.8m payments, up 36% (01) | **Supports.** Recalculated: 44.85m against 32.94m |
| 3 | https://www.openbanking.org.uk/insights/obl-impact-report-7-open-banking-delivers-real-world-impact-as-adoption-accelerates-year-on-year/ | One in five (01) | **Supports the quote, not the HIGH tag.** Based on 13.3m "users" |
| 4 | https://www.gov.uk/government/publications/inclusion-monitoring-report-2026/inclusion-monitoring-report-2026 | 5 of 42; passports 38; credit data 8; bank statements 8 (01, 02, 03) | **Supports.** Survey closed mid-May 2026, version 0.4 |
| 5 | https://lexisnexisrisk.com/en-gb/business-services/press-room/2026/uk-lending-gap-study | 98% and 87% (01, 02) | **Supports.** Vendor release |
| 6 | https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release | Strength score 3 (02) | **Supports the score; date is incomplete.** Final release 9 June 2026 |
| 7 | https://www.jmlsg.org.uk/wp-content/uploads/2026/10/JMLSG-Guidance-Part-I_Oct-2026.pdf | Single-source checks (02) | **Partly supports.** Other routes and the exception omitted |
| 8 | https://www.fca.org.uk/publication/market-studies/ms19-1-2-annex-2.pdf | Matching "challenging" (02) | **Supports, but selective.** Caution on statements omitted |
| 9 | https://www.fraudscape.co.uk/ | Loans up 33%; all false applications down 26% (02) | **Supports.** |
| 10 | https://www.fca.org.uk/publication/finalised-guidance/payment-services-electronic-money-approach.pdf | 90-day consent; two consent regimes (03) | **Supports both.** Paragraph 5.9 omitted |
| 11 | https://www.fca.org.uk/publication/corporate/regulatory-initiatives-grid-november-2026.pdf | Reform dates (03) | **Partly supports.** Dates cover interface rules only |
| 12 | https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2024/customer-data-access-and-fintech-entry-early-evidence-from-open-banking.pdf | 12.6 and 10.8 points (03) | **Supports the figures.** User definition omitted |
| 13 | https://www.clearscoregroup.com/future-of-the-uk-credit-market | "One lender", 25% (03) | **Does not support "one".** Page says "some lenders" |
| 14 | https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/a-guide-to-lawful-basis/recognised-legitimate-interest | Fraud basis and its limits (03) | **Supports.** Criminal offence data condition omitted |

**Limits of this check.** Six pages on the ICO, UK Finance, JMLSG and IFA Magazine sites blocked direct download and were read through a web-reading tool. The full OBL Impact Report could not be read as text, so the "one in five" method is unconfirmed. "Not found" statements were not independently searched.

## Do not carry into the brief unchanged

- "One in five" or "one in three" as a share of people.
- 98% or 71% as the share of *applications* using open banking, or as a trend.
- Open banking statements as a like-for-like replacement for provider-issued statements.
- "Only for the service requested" without paragraph 5.9.
- Q3 2027 as the end date for all payment services reform.
- ClearScore's 14% and EY's £280 million as two separate findings. File 02 correctly explains that one relies on the other.
- Any suggestion that published evidence shows open banking data reduces identity fraud. None was found.
