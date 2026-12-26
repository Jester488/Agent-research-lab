# Open banking data in UK identity and fraud checks: brief

For a senior analytics leader in a UK credit and identity data business. Prepared 26 December 2026, using only claims that passed the round 2 critic review. All figures are UK. HIGH: official or primary source, for what it states. MEDIUM: calculated, modelled, one survey or case study, or unclear method. LOW: vendor, old or secondhand. † marks a detail the critic added from the same cited source.

## Main points

- **No published evidence was found that open banking data reduces identity fraud.** The number of UK identity or fraud checks using it was not found either.
- **Lenders mainly use it for affordability. Few identity providers accept it.** Overall open banking growth says nothing about use in checks.
- **Government guidance scores it as strong evidence, but that does not show the account belongs to the applicant.**
- **Customer-agreed reuse is allowed, but the rules reviewed do not settle whether a bureau can keep or pool the data.**

## What the numbers measure

These rows count different things. Do not combine or rank them.

| Measure | What it counts | Figure | Source |
| --- | --- | --- | --- |
| Open banking connections | Active connections per bank brand, including small businesses. Not people | Nov 2026: 19.86m, up 20% in a year. Account information (data sharing) only: 10.76m, up 30%. Bank coverage may have changed† | [Open Banking Limited (OBL)](https://www.openbanking.org.uk/api-performance/), undated page. HIGH for counts, MEDIUM for growth |
| Identity providers accepting it | Certified providers, not checks. Surveyed Apr to mid-May 2026 | 5 of 42. Passports: 38. Credit data: 8 | [GOV.UK, 13 Oct 2026](https://www.gov.uk/government/publications/inclusion-monitoring-report-2026/inclusion-monitoring-report-2026). HIGH |
| Lenders using it | Surveyed lenders using both bureau and open banking data for affordability. Not applications or identity checks | 98% of 100 | [LexisNexis Risk Solutions with Chartis, 1 Oct 2026](https://lexisnexisrisk.com/en-gb/business-services/press-room/2026/uk-lending-gap-study), vendor. LOW |
| Consumer comfort | Stated attitudes of 2,000 consumers to sharing account information, June 2026 | One-off access: 31% comfortable. Ongoing: 22% comfortable, 53% uncomfortable | [Opinium, 12 Aug 2026](https://www.opinium.com/account-2-account-payments/). MEDIUM |
| Consent in one mortgage pilot | Sole applicants at one broker who clicked through to consent | About 50%; 95% of those finished | [Experian on Leeds Building Society, 15 Jul 2025](https://www.experian.co.uk/blogs/latest-thinking/automated-credit-decisions/open-banking-customer-journey-leeds-building-society/), vendor. MEDIUM |
| False-application filings | Cifas filings, Jan to Jun 2026. Not linked to open banking | Loans: up 33%. All false applications: down 26% | [Cifas](https://www.fraudscape.co.uk/), undated page. HIGH |

## How the data is used in checks

- **Lending.** The FCA said use was "mainly for affordability assessments", and that replacing bureau data "remains an open question" ([FCA, Dec 2023](https://www.fca.org.uk/publication/market-studies/ms-19-1-3.pdf), older than 2024). HIGH. At one small lender, adding the data raised a new bureau-only scorecard's gain over the old one from 7.0 to 12.6 Gini points. That measures credit risk, not fraud ([vendor co-authored slides, Aug 2023](https://www.crc.business-school.ed.ac.uk/sites/crc/files/2024-01/Combining%20Open-Banking-and-Credit-Bureau-Data-in-Credit-Scoring-Enables-a-Marked-Improvement-to-Assess-Credit-Risk-for-an-Underserved-Population-in-the-UK-slides.pdf), older than 2024). LOW
- **Identity.** Government guidance (GPG 45) scores a current account shown through open banking 3 out of 4 for strength. Strength does not show that evidence is genuine or belongs to the applicant ([GOV.UK, final 9 Jun 2026](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release)). The "5 of 42" survey predates that final version, so treat it as a baseline. Anti-money-laundering guidance says a single-source check is "not normally enough on its own", with exceptions; it does not name open banking ([JMLSG, Oct 2026](https://www.jmlsg.org.uk/wp-content/uploads/2026/10/JMLSG-Guidance-Part-I_Oct-2026.pdf)). HIGH
- **Fraud.** Bank-sourced data could reduce reliance on altered documents, but that is our researcher's inference. The FCA says an open banking statement is not equivalent to a provider-issued one unless it contains full identity information ([FCA, Nov 2022](https://www.fca.org.uk/publication/market-studies/ms19-1-2-annex-2.pdf), older than 2024). HIGH. A 2024 pilot found that sharing risk indicators helps identify fraudulent open banking *payments*. It gave no rates and did not test identity checks ([OBL, Dec 2026](https://www.openbanking.org.uk/wp-content/uploads/Open-Banking-Payments-Fraud-Monitor-December-2026.pdf)). MEDIUM

## Regulation and consumer impact

- **Consent and reuse.** Account information providers need explicit consent and may use data only for the service requested ([Regulation 70, 2017](https://www.legislation.gov.uk/uksi/2017/752/regulation/70)). If the customer agrees, they may pass it to a third party for a different service, "such as credit scoring or loan application" ([FCA, May 2026](https://www.fca.org.uk/publication/finalised-guidance/payment-services-electronic-money-approach.pdf), paragraph 5.9). That means a service to the customer; identity checks, retention and pooling are not mentioned.† Data protection law applies separately. HIGH
- **Fraud prevention.** "Recognised legitimate interest", in force since [5 February 2026](https://www.legislation.gov.uk/uksi/2026/82/made), covers necessary fraud prevention without a balancing test. It cannot support significant, solely automated decisions. Data on suspected crime generally needs a further legal condition ([ICO, 23 Mar 2026](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/a-guide-to-lawful-basis/recognised-legitimate-interest)). HIGH
- **Reform runs on two timetables.** Open banking interface rules: FCA consultation Q1 2027, subject to legislation, and policy statement Q3 2027. Wider payment services reform: Treasury response Q1 2027, then FCA work through 2027–2028 ([FCA, Nov 2026](https://www.fca.org.uk/publication/corporate/regulatory-initiatives-grid-november-2026.pdf)). HIGH
- **Fairness.** In a study of about 100,000 applicants to one lender, protected characteristics could be inferred from transactions even after removal from the data ([preprint, 25 Jul 2023](https://arxiv.org/abs/2307.13408), older than 2024). MEDIUM

## Where sources disagree

- **People or connections?** The FCA cites "nearly 1 in 3 adults" ([Apr 2026](https://www.fca.org.uk/publication/corporate/open-finance-roadmap.pdf)); OBL cited one in five consumers and small businesses in March 2025 ([16 May 2025](https://www.openbanking.org.uk/insights/obl-impact-report-7-open-banking-delivers-real-world-impact-as-adoption-accelerates-year-on-year/)). Both appear to rest on connections, so neither is a reliable share of people. MEDIUM
- **Strong evidence, weak matching?** GPG 45 scores the account highly, but the FCA found identity matching "challenging" because account providers must share a name, not full details ([Nov 2022](https://www.fca.org.uk/publication/market-studies/ms19-1-2-annex-2.pdf), older than 2024). HIGH
- **Benefit or harm?** ClearScore and EY say "one major lender" reported near-prime approval rates improving 25% without higher arrears ([17 Feb 2026](https://assets.clearscore.com/m/6141d8f4f4805543/original/EY_ClearScore-Whitepaper-2026-updated.pdf)); ClearScore sells open banking services. LOW. A Bank of England staff paper models gains partly offset by higher prices for costlier or privacy-conscious consumers ([Feb 2024](https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2024/customer-data-access-and-fintech-entry-early-evidence-from-open-banking.pdf)). MEDIUM
- **How long should consent last?** ClearScore and EY suggest considering perpetual consent (same paper). FCA guidance requires reconfirmation every 90 days where the customer is not actively requesting access (May 2026, above). HIGH that these are the positions.

## Where the evidence is weak

- **Performance.** Not found: match rates, independent false-positive rates, fraud caught, or customers wrongly refused.
- **Use.** Not found: the share of UK credit applications using the data. Lender adoption rests on a vendor survey.
- **Bureau role.** Not covered: how credit reference agencies receive, combine and keep the data, and under which permissions.
- **Related checks and exclusion.** Not covered: account-name checking, or the effect on people who refuse consent or lack a suitable account.
- **Scale and age.** The Cifas loan rise has no case count, so its base may be small. Key FCA evidence on matching and lending dates from 2022 and 2023.
- **Automated declines.** The ICO says people must be able to understand and challenge automated decisions ([9 Dec 2026](https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/organisations-urged-to-check-whether-they-are-making-automated-decisions)). What that means for declines based on this data is not covered.

## Suggested next steps for analytics

Proposals drawn from the gaps above, not published findings.

1. **Settle permissions first.** Ask legal and data protection colleagues whether we may receive, combine and keep this data for identity and fraud checks.
2. **Run a controlled test.** On consented applications, compare checks with and without the data: match rate, confirmed fraud, false positives and referrals.
3. **Test ownership separately.** Record "account exists" and "account belongs to applicant" as two results, and use the data alongside other sources.
4. **Track who is left out.** Compare outcomes for people who consent, refuse or cannot connect, and test for bias.
5. **Keep a human route** to explain and challenge adverse decisions.
6. **Watch** the FCA's Q1 2027 consultation and the next government provider survey.
