VERDICT runs/003-open-banking-identity/research/01-adoption-market-trends.md: PASS
VERDICT runs/003-open-banking-identity/research/02-use-in-checks.md: PASS
VERDICT runs/003-open-banking-identity/research/03-regulation-consumer-impact.md: PASS

# Critic review, round 2: open banking data in UK identity and fraud checks, run 003

Reviewed 26 December 2026. This is a defensive, editorial review of published reporting for a fraud analytics team. It adds no technical detail about attack methods. The research files were not edited. Round 1 is in `critic.md`.

## Summary

**All 14 fixes requested in round 1 are resolved.** I checked each one against the cited source, not just the fixers' notes. No new sources were added, and no figure checked was wrong.

PASS means a file is safe to use in the brief **if the limits below travel with it**. The three that matter most:

1. **There is still no published evidence that open banking data reduces identity fraud.** Fixing the wording did not change this.
2. **The FCA's reuse guidance is narrower than it may look.** It covers a third party using the data to provide a service to the customer. It does not address a bureau keeping or pooling the data.
3. **The "5 of 42" survey predates the current identity guidance.** Treat it as a baseline, not as a response to that guidance.

All three files pass the automated check. Files 02 and 03 are within 20 words of the 900-word limit.

| File | Words | Distinct URLs |
| --- | --- | --- |
| 01 | 777 | 15 |
| 02 | 881 | 15 |
| 03 | 884 | 16 |

## Round 1 fixes: all resolved

### 01-adoption-market-trends.md

| Round 1 issue | Status | What I found |
| --- | --- | --- |
| "One in five" over-rated | **Resolved** | Now MEDIUM, with the connections caveat in both places. Open Banking Limited's (OBL's) release says 13.3 million "users"; its data page shows 13.31 million connections |
| Sponsors not named | **Resolved** | LexisNexis Risk Solutions, Chartis and SmartSearch are named |
| 71% source understated | **Resolved** | The Plaid-sponsored paper's footnote does cite the Equifax report |

### 02-use-in-checks.md

| Round 1 issue | Status | What I found |
| --- | --- | --- |
| Missing FCA caution on statements | **Resolved** | Matches paragraph 379 and sits next to the inference it limits |
| Identity guidance (GPG 45) date and status | **Resolved** | Both dates match GOV.UK's update history |
| Two framework versions mixed | **Resolved** | Survey dates and version 0.4 are stated |
| Money-laundering guidance cut short | **Resolved** | All three routes and the exception match paragraph 5.3.50 |
| £280 million unlabelled | **Resolved** | Labelled as EY modelled potential, with £28 million for the latest year |
| 98% tag | **Resolved** | Now LOW in both places |

### 03-regulation-consumer-impact.md

| Round 1 issue | Status | What I found |
| --- | --- | --- |
| FCA reuse guidance missing | **Resolved** | Paragraph 5.9 is quoted accurately under Regulation and in "Purpose limits" |
| Two timetables merged | **Resolved** | Now separate and matching the FCA grid. The Treasury document confirms the 6 October closing date |
| Bank of England proxy not explained | **Resolved** | Definition and reverse causality added. See the new point on balance below |
| Wrong link for "one lender" | **Resolved** | The white paper says "one major lender"; the web page says "some lenders". Both are now cited |
| Criminal offence data condition missing | **Resolved** | Matches the ICO page, including the official authority exception |

## Round 1 cross-file points

| Point | Status |
| --- | --- |
| 98% survey tagged differently in files 01 and 02 | **Resolved.** LOW in both |
| ClearScore's 14% and 25% tagged differently | **Resolved.** LOW in both |
| How far data can be reused | **Mostly resolved.** The limit on paragraph 5.9 is described below |
| Willingness to share: 67%, 31%, 22%, about 30%, about 50% | **Remains.** Survey attitudes and real consent rates sit in different files. Do not average or rank them |
| "5 of 42" in all three files | **Remains.** It is one finding, not three confirmations |

## New points from this round

None needs another fix round. The synthesiser should handle them in the brief.

**Matter most**

1. **Paragraph 5.9 (file 03).** The FCA describes a third party using the information "to provide a (different) service to customers". File 03 leaves out "to customers". The paragraph names credit scoring and loan applications, not identity or fraud checks. It says nothing about retention or pooling, and data protection law still applies.
2. **Survey timing (files 01, 02, 03).** The survey ran in April and May 2026. Version 1.0 of GPG 45 took effect on 2 September 2026. It names open banking as a way to show a current account. The earlier version gave a current account the same score but mentioned only a bank card.
3. **Bank of England balance (file 03).** The file reports the authors' reverse causality concern but not their response: the results held after controlling for credit demand. They also call their usage rates a lower bound. It is still an association from 2020 data. Round 1 asked only for the concern, so this is not a fixer error.

**Smaller**

4. **ClearScore's 30% consent rate (file 02)** is still MEDIUM and undefined. The 14% from the same page is LOW. Treat both as LOW.
5. **File 02's tag key** puts vendor surveys at MEDIUM, but the 98% vendor survey is now LOW. LOW is right; the key was not updated.
6. **SmartSearch's 73% (file 01)** covers accountancy, property, finance and legal firms. Only 200 of the 501 respondents were in financial services, where the figure was 74%. Do not present 73% as a lender figure.
7. **OBL connection growth (file 01).** OBL says 19 brands have supplied data "since August 2026". That suggests coverage changed during the year, so the 20% and 30% growth rates may not be fully like for like.

## Weak sources

Now better labelled, but no stronger:

- **Vendor or promotional:** LexisNexis and Chartis, ClearScore, SmartSearch, Plaid, OneID, the Leeds Building Society case study and the Fair Finance scorecard.
- **Advocacy:** the Startup Coalition poll, which covers data sharing in general.
- **Undated pages:** OBL's data page and Cifas Fraudscape. Both files say so.
- **Older evidence:** the FCA credit market study (2022 and 2023), the Equifax survey (2022) and the fairness preprint (2023). The Bank paper is dated 2024 but uses 2020 data.

## Gaps that remain

Round 1 listed these as gaps in the evidence, not as fixes. All are still open.

- **Performance:** no match rates, false positives or fraud caught in identity checks.
- **Fraud use:** one inference and one payments pilot. Neither tests an identity or application check.
- **Credit reference agencies:** how they receive, combine and keep this data, and under which permissions.
- **Related checks:** 4 providers accept "bank account details" in the same survey, down from 7 in 2024. No file mentions this or account-name checking.
- **Exclusion:** the effect on people without a suitable account, or who refuse consent.
- **Scale:** loan filings rose 33%, but no loan case count is given. All false-application filings came to just over 6,300, so the base may be small.
- **Automated declines:** what the December 2026 ICO guidance means for decisions based on this data.

## URL spot-checks

All 38 cited URLs opened. These 14 matter most to the verdicts.

| # | Source | Claim checked | Result |
| --- | --- | --- | --- |
| 1 | https://www.openbanking.org.uk/api-performance/ | 19.86m, 10.76m and 13.31m connections (01) | **Supports.** Read from chart data |
| 2 | https://www.openbanking.org.uk/insights/obl-impact-report-7-open-banking-delivers-real-world-impact-as-adoption-accelerates-year-on-year/ | One in five; 13.3m "users" (01) | **Supports.** Method not explained |
| 3 | https://ifamagazine.com/regulated-firms-failing-to-adopt-open-banking-or-verify-source-of-funds-manually/ | 73% of 501 (01) | **Supports.** Four sectors, not only finance |
| 4 | https://www.gov.uk/government/publications/inclusion-monitoring-report-2026/inclusion-monitoring-report-2026 | 5 of 42; dates; version 0.4 (01, 02, 03) | **Supports.** |
| 5 | https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release | Strength score 3 (02) | **Supports.** Final version, despite "pre-release" in the link |
| 6 | https://www.jmlsg.org.uk/wp-content/uploads/2026/10/JMLSG-Guidance-Part-I_Oct-2026.pdf | Routes and exception (02) | **Supports.** |
| 7 | https://www.fca.org.uk/publication/market-studies/ms19-1-2-annex-2.pdf | Caution on statements (02) | **Supports.** |
| 8 | https://www.openbanking.org.uk/wp-content/uploads/Unlocking-the-everyday-value-growth-opportunity-open-banking-UK.pdf | £280m, £28m, shared 14% (02) | **Supports.** The model cites ClearScore for the 14% |
| 9 | https://www.fraudscape.co.uk/ | Loans up 33%; all false applications down 26% (02) | **Supports.** |
| 10 | https://www.fca.org.uk/publication/finalised-guidance/payment-services-electronic-money-approach.pdf | Paragraph 5.9; 90-day consent (03) | **Supports.** "To customers" omitted |
| 11 | https://www.fca.org.uk/publication/corporate/regulatory-initiatives-grid-november-2026.pdf | Two timetables (03) | **Supports.** |
| 12 | https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2024/customer-data-access-and-fintech-entry-early-evidence-from-open-banking.pdf | 12.6 and 10.8 points; proxy; reverse causality (03) | **Supports.** Robustness result omitted |
| 13 | https://assets.clearscore.com/m/6141d8f4f4805543/original/EY_ClearScore-Whitepaper-2026-updated.pdf | "One major lender", 25% (03) | **Supports.** |
| 14 | https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/a-guide-to-lawful-basis/recognised-legitimate-interest | Criminal offence data condition (03) | **Supports.** |

Two extra pages, not cited in the research, support new point 2:

- **Start date:** https://enablingdigitalidentity.blog.gov.uk/2026/09/03/commencing-transition-from-0-4-to-1-0/ (3 September 2026)
- **Earlier guidance:** https://www.gov.uk/government/publications/identity-proofing-and-verification-of-an-individual/how-to-prove-and-verify-someones-identity (updated 14 November 2024)

**Limits of this check.** Six pages on the ICO, UK Finance, JMLSG and IFA Magazine sites blocked direct download and were read through a web-reading tool. The full OBL Impact Report was not read, so the "one in five" method is still unconfirmed. I ran one search on the "laid instrument: not found" statement and found nothing to contradict it. The other "not found" statements were not independently searched.

## Do not carry into the brief unchanged

This list replaces the one in round 1.

- "One in five" or "one in three" as a share of people.
- 98% or 71% as the share of *applications* using open banking, or as a trend.
- 73% as a lender or identity-check figure.
- "5 of 42" as three findings, or as a response to the current identity guidance.
- Open banking statements as a like-for-like replacement for provider-issued statements.
- "Only for the service requested" without paragraph 5.9, or paragraph 5.9 as general permission for a bureau to reuse data.
- Q3 2027 as the end date for all payment services reform.
- ClearScore's 14% and EY's £280 million as two separate findings, or £280 million as delivered value.
- The Bank of England result as proof of cause, or as confirmed use of open banking.
- The 33% rise in loan filings without the 26% overall fall.
- Any suggestion that published evidence shows open banking data reduces identity fraud. None was found.
