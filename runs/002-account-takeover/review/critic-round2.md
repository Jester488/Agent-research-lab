VERDICT runs/002-account-takeover/research/01-prevalence-trends.md: PASS
VERDICT runs/002-account-takeover/research/02-detection-analytics.md: PASS
VERDICT runs/002-account-takeover/research/03-operational-response.md: PASS

# Critic review, round 2: account takeover fraud, run 002

Independent source check of `runs/002-account-takeover/research/` after the Stage 3 fixes. The research files were not edited. Round 1 remains in `runs/002-account-takeover/review/critic.md`.

Review date: 21 December 2026 (Europe/London).

This is a defensive editorial review for a fraud analytics team. It checks sourcing quality, unsupported claims, contradictions and gaps in published industry reporting. It does not add or expand technical detail about attack methods.

Audience: senior analytics leader, UK credit and identity data business. Topic and purpose are taken from `runs/002-account-takeover/RUN.md`. Evidence rules are taken from `SPEC.md`: every factual claim needs a source URL and the source’s publication date; prefer 2024 onwards and flag older material; tag HIGH / MEDIUM / LOW; write “not found” rather than invent a source; record disagreements in Conflicts; keep a UK focus and label other geographies.

`SPEC.md` still describes the earlier synthetic-identity brief. The word-count bar in `SPEC.md` and `scripts/check_research.py` is now 400–900. This review applies the spec’s evidence rules to the run 002 topic in `RUN.md`.

PASS here means the round 1 revise items for that file are resolved well enough for a synthesiser to use the note, provided the remaining issues below travel with it. PASS is not a finding that the pack now answers every measurement question a fraud analytics leader would ask.

## Method

I read `SPEC.md`, `RUN.md`, the three revised research notes, and the round 1 critic. I opened cited pages and PDFs and compared each claim with the wording on the source. PDFs were downloaded and read as text. The ONS reimbursement figures were checked in the cited appendix workbook, table C2. The Home Office call page was checked for closed status and for a linked findings document.

Word counts below are whitespace-separated tokens on the whole file, including headings, tags, URLs and the “Changes made” note. That is the same count used by `scripts/check_research.py`.

| File | Words | Distinct URLs | Formal spec bar (400–900 words, 6+ sources, Conflicts section) |
| --- | --- | --- | --- |
| `research/01-prevalence-trends.md` | 889 | 8 | Meets the bar, close to the word-count ceiling |
| `research/02-detection-analytics.md` | 893 | 13 | Meets the bar, close to the word-count ceiling |
| `research/03-operational-response.md` | 899 | 15 | Meets the bar, one word under the ceiling |

The automated check passes all three files. Formal compliance is still not the same as evidence quality. The remaining issues are narrower than in round 1.

---

## Round 1 issues: resolved and remaining

Each item below is a round 1 revise reason or a round 1 cross-file defect. “Resolved” means the revised note now meets the point round 1 asked for. “Remains” means the point is still open, including where the fixer recorded the gap as not found.

### `01-prevalence-trends.md`

| Round 1 issue | Status |
| --- | --- |
| Exact Cifas counts, communications +38%, and the first-half telecoms share sat on undated `fraudscape.co.uk`, while the dated newsroom URLs gave rounded totals. | Resolved. The note now separates the newsroom wording from the Fraudscape figures, names `fraudscape.co.uk` on those claims, and says the site prints no publication date. |
| `fraudscape.co.uk` has no publication date. Only the age figure was left undated. | Resolved as a disclosure. Every Fraudscape figure now says the site prints no publication date, and the date is pinned to the matching newsroom. |
| The conflicts section carried factual claims, including first-half unauthorised totals, with no URL and no date. | Resolved. Each conflicts paragraph now has a tag, dates and URLs. The half-year PDF is cited for the unauthorised-total move. |
| The tag key omitted LOW, and HIGH was used for definitions and framing. | Partly resolved. The key now includes LOW and MEDIUM covers definitions and framing. Definitions and the Home Office framing are tagged MEDIUM. No claim in the file uses LOW. Fraudscape figures are still tagged HIGH, while the same key defines LOW as an undated page. |
| The note did not say the Home Office call for evidence is closed. | Resolved. The note says the call is closed. The live page is marked closed and says the call ran from 15 July 2026 to 7 October 2026. |

### `02-detection-analytics.md`

| Round 1 issue | Status |
| --- | --- |
| The Cifas definition was attached to the 12 March 2026 newsroom, which does not show that definition. | Resolved. The definition now cites the 4 August 2026 newsroom, which carries the facility-takeover definition. |
| Landing pages `[4]` and `[5]` were cited for figures and an explanation that sit in the PDFs. | Resolved. Those landing-page citations were removed. The annual and half-year figures now cite the PDFs. |
| Several claims had a numbered source and no publication date. The source list had URLs and no dates. | Mostly resolved. The source list now gives a date or “date not found”. Most claim lines now carry a date. The leading-reasons line still has no date on the claim itself; it says the page date was not found and points to the 12 March 2026 report. |
| Voice biometrics was tagged HIGH, and the telephone-banking usage caveat was omitted. | Resolved. The line now includes the usage caveat, labels the sentence as an industry judgement, and tags it MEDIUM. |
| The telecoms charter was described as committing networks to two-factor authentication before account transfers. | Resolved. The note now says the charter commits signatories to agree sector-wide best practice, including that measure, with best practice due within 12 months. It says the charter is voluntary and that delivery was not found. |
| Prevention rates for wider unauthorised and remote-banking fraud could be read as account-takeover detection performance. | Resolved. The prevention lines now say the scope is wider unauthorised and remote-banking prevention. The conflicts section repeats that scope. |
| The note listed published controls and did not say which a credit or identity firm can observe, or how the controls fail on genuine customers. | Partly resolved. The note now records two gaps as not found: which controls a UK credit or identity firm can observe, and a UK false-positive rate for genuine customers. The underlying gaps remain. |

### `03-operational-response.md`

| Round 1 issue | Status |
| --- | --- |
| The Cifas definition was attached to the 12 March 2026 newsroom, which does not show that definition. | Resolved. The definition now cites the 4 August 2026 newsroom. |
| The ONS 2.8 million figure, the FCA 1.5 million figure and the reimbursement rates were not labelled as wider than account takeover. | Resolved. Each of those lines now says the measure is wider than account takeover, or is not an account-takeover count or refund rate. The refund conflict repeats those limits. |
| The victim-marker sentence said the markers stay on a credit report for 13 months. | Resolved. The note now says the markers remain on the Cifas databases for 13 months. That matches the DSAR page. |
| The annual UK Finance PDF was dated 15 June 2026, the landing-page date. | Resolved. The note now gives PDF 12/06/2026 and landing page 15 June 2026. |
| The six-month Cifas date omitted the 5 August release line. | Resolved. The note now gives 4 August 2026 and the 5 August release. |
| The Fraud Strategy call for evidence was described as planned, while the call page was closed and no findings document was cited. | Partly resolved. The note now says later call status or findings are not cited here. It still describes the March 2026 plan and does not say the call is closed. File 01 now says the call is closed. |
| Conflicts paragraphs had dates and no URLs. The tag key was missing. | Resolved. Conflicts paragraphs now have URLs and dates. The tag key is present. |

### Cross-file points from round 1

| Round 1 point | Status |
| --- | --- |
| Cifas filings and UK Finance card cases can be read as two estimates of one UK total. | Partly resolved. File 01 says the series cover different products and count different events. File 02 says the series count different events. File 03 records the opposite volume moves and still does not say the two series are different products. The pack still has no single sentence that the counts cannot be added or averaged. |
| File 03 stopped at the 2025 comparison and missed the first-half 2026 card split. | Remains for file 03. Files 01 and 02 still carry the 2026 card comparison. |
| Six-month Cifas dates differed across files. | Resolved. All three files now record 4 August 2026 and the 5 August release, except that file 02’s definition line gives 4 August 2026 only. The later file 02 volume line gives both dates. |
| UK Finance report dates differed across files. | Resolved. Files 01 and 03 give both the landing-page date and the PDF date. File 02 uses the PDF dates. |
| File 03 used wider survey figures as customer-impact evidence without the scope limit. | Resolved. |
| None of the refund figures is an account-takeover refund rate. | Resolved as labelling in file 03. The missing takeover refund series remains a gap. |
| Prevention rates could be read as takeover detection rates. | Resolved in file 02’s scope labels. The rates remain unaudited industry totals for wider fraud. |
| Neither file said the Home Office call is closed, and neither reported findings. | Partly resolved. File 01 says the call is closed. File 03 says later status is not cited. This review found no outcome document linked from the closed call page. |
| Age concentration in file 01 was not carried into detection or customer impact. | Remains. Files 02 and 03 still do not use the age finding. |

---

## 1. Claims with missing, vague or unverifiable sources

### Across all three files

- The main 2025 and first-half 2026 figures checked for this review are real. The remaining source problems are date, tag weight, and one attached URL that does not show the figure.
- No file uses a LOW tag on a claim. Files 01 and 03 define LOW. File 02 defines LOW as weak support. The unused tag matters because each file still has undated or judgement material.
- “Not found” is still used correctly for a Cifas account-takeover loss total, an official cross-sector UK series, a half-year UK Finance takeover count, an independent UK accuracy study, and a published UK rate for restoring access after takeover. File 02 adds three further “not found” gaps: charter delivery, which controls a credit or identity firm can observe, and a UK false-positive rate for genuine customers.

### `01-prevalence-trends.md`

- **Cifas definition.** The 4 August 2026 newsroom defines facility (account) takeover as stolen personal details, often gained through fake emails or texts, used to hijack and control someone’s existing account. The URL supports the claim. MEDIUM matches the revised tag key.
- **2025 newsroom figures.** The 12 March 2026 newsroom supports more than 78,000 cases, 18% of filings, up 6%, mobile phones, online retail and personal credit cards at about 90%, and unauthorised SIM swaps up 38%. The page opened for this review uses the name “facility (account) takeover”. It still does not print the definition sentence, 78,387, or communications +38%.
- **Exact 2025 count and communications +38%.** `fraudscape.co.uk` shows 78,387, 18% and 6%, driven by the communications sector (+38%). The page prints no publication date. The note says that, and pins the date to the 12 March 2026 newsroom. The figure is checkable. HIGH sits against the file’s own LOW definition for an undated page.
- **2024 volume.** The 3 April 2025 newsroom supports over 74,000 facility takeover cases, up 76%.
- **First-half newsroom figures.** The 4 August 2026 newsroom supports nearly 40,000 cases, up 5%, retail +84%, cards +59% and SIM swaps +402%. It does not show 39,878 or the telecoms share.
- **Exact first-half count and telecoms share.** `fraudscape.co.uk` shows 39,878, telecoms filings down 23%, and telecoms at 51% of account-takeover cases. The note cites that site and says the page is undated.
- **Age split.** `fraudscape.co.uk` supports people aged 61 and over at 31% of 2025 account-takeover cases, up 10%. The same sentence also cites the 12 March 2026 newsroom. That newsroom page does not show the age figure. A reader who opens only the newsroom URL cannot verify 31% or the 10% rise.
- **UK Finance card account takeover.** The annual PDF supports the definition, £37.8 million and 82,030 cases, both down 10%, with 121,650 cases in 2023 and 90,919 in 2024. The landing page date 15 June 2026 and the PDF date 12/06/2026 are both real. The landing page does not state the account-takeover totals. The note cites the PDF.
- **Remote banking, mobile banking and unauthorised totals.** The annual PDF supports remote banking fraud of £104.4 million, down 27%, and 37,646 cases, up 11%; mobile banking cases of 25,180, up 21%; and unauthorised fraud of £703.4 million, down 5%, and 3.81 million cases, up 11%. The note says UK Finance does not publish remote banking as an account-takeover count.
- **Half-year card ID theft and remote banking.** The November 2026 half-year PDF supports 44,110 card ID theft cases, down 16%, and £29.6 million, up 7%. It defines card ID theft as third-party applications or account takeover, and it has no separate half-year account-takeover line. Remote banking is £56.2 million, up 15%, and 21,905 cases, up 38%. The PDF lists account takeover among remote-banking access methods. The half-year PDF also supports unauthorised cases down 17% and losses down 2%, which the conflicts section uses.
- **Home Office framing.** The call page, updated 28 July 2026, treats account takeover as a fraud method or enabler across unauthorised card and remote-banking fraud for that exercise. The page is marked closed. The note matches both points.
- **Home Office repeat of UK Finance totals.** The same page repeats 3.81 million unauthorised transactions and £703.4 million. MEDIUM remains the right weight for a repeated figure.
- **ONS survey.** The bulletin dated 22 October 2026 supports 2.8 million bank and credit account fraud incidents in England and Wales in the year ending June 2026, up 13%. The definition is wider than account takeover. The note says that.

### `02-detection-analytics.md`

- **Definition.** The 4 August 2026 newsroom supports the shortened definition. HIGH is used for a definition. File 01 tags the same definition MEDIUM.
- **2025 volume.** “More than 78,000”, 18% and up 6% are on the 12 March 2026 newsroom.
- **Leading filing reasons.** `fraudscape.co.uk` says the leading filing reasons for account takeover in 2025 were unauthorised addition of facility and unauthorised security or personal-details change, predominantly on mobile phones, online retail and personal credit cards. The claim is on that page. The page has no date. The note tags the claim HIGH and says the page date was not found. The file’s own key puts undated material at MEDIUM.
- **UK Finance card figures.** The annual PDF supports £37.8 million and 82,030 cases, both down 10%. The note cites the PDF and the PDF date 12/06/2026.
- **Remote-banking methods.** The half-year PDF lists account takeover attacks and SIM-swap fraud among the methods associated with unauthorised remote-banking access. The note labels this a wider remote-banking series.
- **Published operational observations.** The March 2026 newsroom supports the statement that criminals have used tactics such as disabling alerts and altering account details to avoid detection, and the 38% SIM-swap rise. The six-month newsroom supports nearly 40,000 cases, up 5%, retail +84%, cards +59%, SIM swaps +402%, and the statement that swaps are used to intercept security codes. This review checks those published statements only.
- **Voice biometrics.** The annual PDF says voice biometric software continues to be an effective prevention tool in telephone banking, and that declines are also reflective of declining use of telephone banking. The note now reports both sentences and tags the line MEDIUM.
- **CP26/38 signals.** The consultation landing page supports the open dates, 23 October 2026 to 24 December 2026. The device, IP, geolocation and biometric indicators, and the red flags for behavioural-biometric change, credential change, and new devices or contact details, are in the PDF. Those examples sit in the authorised push-payment and money-mule sections. The draft says firms should consider whether that guidance can also be applied to other fraud types. The PDF also says firms should consider whether data loss or cyber incidents could give rise to risks including account takeover. The note’s MEDIUM tag, APP and mule framing, and “proposals only” caveat remain the right weight. The PDF cover is dated October 2026.
- **National Fraud Database.** The 18 November 2026 Cifas article supports about two million records, the statement that a match is not proof, and the statement that members cannot simply reject an application because a name appears. The undated product page supports real-time search and search via a credit reference agency. The note tags that page MEDIUM and says the date was not found. The product page still shows older marketing totals. The note does not use those totals.
- **FCA money-mule review.** The review published 23 January 2025 supports 13 firms, only one firm running real-time database checks after onboarding, markers missed for more than two years in one instance, flagged applicants not automatically declined, and some firms screening without filing. The note limits the scope to money mules. The page was updated on 3 December 2025 with no content change.
- **Intelligence Unit.** The annual PDF supports 2,774,022 compromised card numbers repatriated in 2025 and more than 929,000 intelligence records shared. The note now says these are card-compromise and intelligence-sharing totals.
- **Telecoms charter.** The accessible charter is published 5 November 2025. The GOV.UK publication page describes it as a voluntary commitment. It commits signatories to expand sharing through platforms such as Cifas, and to maintain and promote 12 existing banking-sector fraud-prevention APIs. On two-factor authentication, the charter says signatories will agree and document sector-wide best practice, including measures such as requiring two-factor authentication before account transfers, with that best practice due within 12 months. The revised note matches that wording. Twelve months from 5 November 2025 has passed. This review did not find a published delivery update on the charter pages. The note records delivery as not found.
- **Prevention rates.** The annual PDF supports £1.68 billion of unauthorised fraud prevented, 70p in every £1, and £240.2 million of remote-banking fraud prevented, also 70p, down 10%. The half-year PDF supports £151 million of attempted remote-banking fraud stopped, 73p in every £1. The note now scopes these as wider prevention totals.
- **Card-fraud explanation.** The half-year PDF says the decline in card fraud is likely to reflect investment in authentication, behavioural analytics and fraud detection systems, alongside changes in criminal behaviour. The note cites the PDF. HIGH is used for an industry judgement. The PDF wording is “likely to reflect”.
- **Partner foreword.** The partner foreword in the annual report says behavioural intelligence finds anomalies even with valid credentials, and that consortium datasets support earlier fraud detection. The note labels this partner-authored, tags it MEDIUM, gives the PDF date, and says the scope is general fraud detection.
- **NCSC guidance.** The guidance dated 2 March 2022 supports customer and device profiles, the false-positive risk of simple rules, and the need for suitable training data for machine learning. The note flags it as older than 2024 and says it is general online-service guidance.
- **FCA 2023 review.** The page published 7 November 2023, updated 3 December 2025 with no content change, says behavioural biometrics can be a useful tool and expects device monitoring. The focus is APP fraud. The note records that focus and the older date.

### `03-operational-response.md`

- **UK Finance definition and 2025 card totals.** The annual PDF supports the card-account definition, £37.8 million and 82,030 cases, both down 10%. The note now gives both dates.
- **Remote banking.** The PDF supports £104.4 million, down 27%, and 37,646 cases, up 11%, and describes remote banking fraud as an unauthorised transfer after access through internet, telephone or mobile banking. The line is dated. Unlike file 01, this note does not say UK Finance publishes this as a wider series rather than an account-takeover count. The definition sentence does describe unauthorised remote access.
- **Cifas definition and volumes.** The 4 August 2026 newsroom supports the definition. The 12 March 2026 newsroom supports more than 78,000 cases, 18% and up 6%. The six-month newsroom supports nearly 40,000 cases, up 5%. The note now records both six-month dates.
- **Case counting.** The 15 June 2026 press release says each incident refers to the number of cards or accounts defrauded.
- **Prevention and refunds.** The same press release supports £1.68 billion prevented, and the statement that victims of unauthorised fraud are legally protected and banks refund almost all cases. The annual PDF supports £240.2 million of remote-banking fraud prevented.
- **Protective Registration.** The Cifas page supports a £30 fee for two years, extra checks, and the statement that genuine applications can take slightly longer. The page shows no publication date. MEDIUM is appropriate.
- **Victim markers.** The DSAR page says a credit report will only show Cifas victim markers, and that Victim of Impersonation and Victim of Takeover markers remain in place for 13 months on the Cifas databases. The revised sentence matches the database period. The page shows no publication date.
- **FCA Financial Lives.** The May 2025 slide pack supports 1.5 million UK adults, 2.8%, who had money taken in some other way involving personal details used without permission, in the 12 months to May 2024. The survey definition is money taken other than card fraud. The recovery chart supports 73% who got back all the money for that fraud type, against 84% for card fraud. The note now says this is not an account-takeover count.
- **ONS incidence and reimbursement.** The bulletin supports 2.8 million incidents, up 13%. Table C2 supports, for bank and credit account fraud in England and Wales in the year ending June 2026, 86% refunded in full and 8% not refunded at all. The table also shows 3% partially refunded and 3% not yet resolved. The note’s 86% and 8% figures match the table, and the note now says these are not account-takeover measures.
- **Financial Ombudsman.** The annual report ordered to be printed on 9 July 2026 supports 30,428 fraud and scam complaints, down from 35,416. The note says the report gives no takeover split.
- **Payment Services Regulations 2017, regulation 76.** The legislation page supports a refund of an unauthorised payment by the end of the next business day, and the exception where the provider suspects fraudulent behaviour and notifies a person mentioned in the Proceeds of Crime Act. The note dates the rule 2017, flags it as older than 2024, and keeps the check date separate. The page opened for this review says the text is up to date as of 20 December 2026.
- **FCA consumer page.** Updated 15 May 2026, the page supports the three refusal grounds, the 13-month claim window, and the next-business-day refund.
- **FCA approach document.** Version 6, November 2024, paragraph 8.192, supports the statement that use of the payment instrument is not necessarily sufficient to prove authorisation.
- **PSR dashboard.** Updated 11 December 2026, the dashboard supports 89% of money lost to APP scams reimbursed from 7 October 2024 to 30 June 2026. The dashboard’s method measures reimbursable claims. The note treats this as an authorised-payment measure.
- **Fraud Strategy.** The publication page is dated 9 March 2026. The PDF cover says March 2026. The strategy supports a Fraud Victims Charter timed for Q2 2027 and a 2026 call for evidence on unauthorised fraud. The note matches those plan statements. The call is now closed. The note says later status or findings are not cited here.

---

## 2. Sources that look weak

Weak here means undated, secondhand, voluntary, partner-authored, or a live product page used as if it were a dated statistic. Several of these sources are still the right UK sources if labelled as such.

### Undated or date-shifted

| Source | Used in | Why the date is weak | Round 2 status |
| --- | --- | --- | --- |
| `https://www.fraudscape.co.uk/` | 01, 02 | No publication date. Exact counts and some splits live here. | Files 01 and 02 now say the page date was not found. File 01 pins the date to the newsroom and still tags the figures HIGH. File 02 tags the leading-reasons claim HIGH. |
| Cifas National Fraud Database product page | 02 | No date. Older marketing totals remain on the page. | Unchanged, and already labelled. |
| Cifas Protective Registration page | 03 | No date. | Unchanged, and already labelled. |
| Cifas DSAR page | 03 | No date. | Unchanged, and already labelled. |
| UK Finance annual PDF | 01, 02, 03 | PDF line 12/06/2026; landing page 15 June 2026. | Files 01 and 03 record both. File 02 uses the PDF date. |
| UK Finance half-year PDF | 01, 02 | PDF line 24/11/2026; landing page 25 November 2026. | File 01 records both. File 02 uses the PDF date. |
| Cifas six-month update | 01, 02, 03 | Newsroom stamp 4 August 2026; body says released 5 August. | All three files now have a line that records both dates. |
| Fraud Strategy PDF | 03 | PDF cover says March 2026. The publication page says 9 March 2026 and was last updated 30 April 2026. | File 03 cites the PDF and dates the claim 9 March 2026. The cited PDF does not print 9 March. |
| Payment Services Regulations 2017 | 03 | The rule is older than 2024. | The note now separates the 2017 date from the check date. |

### Secondhand, partner-authored or voluntary

- Home Office call for evidence: repeats UK Finance 2025 unauthorised totals. File 01 tags the repeat MEDIUM and now says the call is closed.
- UK Finance annual report partner foreword: file 02 labels it partner-authored and scopes it as general fraud detection.
- Telecoms fraud sector charter: voluntary signatory commitments. File 02 now says the charter is voluntary, describes the best-practice commitment accurately, and records delivery as not found.
- UK Finance statements that voice biometrics remain effective, and that lower card fraud is likely to reflect authentication and analytics investment: industry judgements. File 02 now treats voice biometrics as a judgement. The card-fraud sentence is still tagged HIGH.
- Cifas member filings: the best UK cross-sector volume series in this pack, and still a membership filing series. The notes still do not say that coverage can change with membership.

### Older than 2024, correctly flagged

- NCSC transaction-monitoring guidance, 2 March 2022. File 02 flags it.
- FCA APP fraud controls review, published 7 November 2023. File 02 flags it.
- Payment Services Regulations 2017. File 03 flags the rule as older than 2024.

### Stronger sources, with limits

- Cifas Fraudscape newsrooms and `fraudscape.co.uk`: best UK facility-takeover volume series in the pack. They count member filings, including telecoms, retail and cards.
- UK Finance 2026 annual and half-year reports: payment-fraud statistics from reporting members. Card account takeover is a card series. Remote banking is a wider unauthorised-payment series.
- ONS Crime Survey, 22 October 2026: official survey estimate for England and Wales. Bank and credit account fraud is wider than account takeover.
- FCA CP26/38: current draft guidance. The consultation closes on 24 December 2026. The signal examples reviewed here sit in APP and money-mule sections.
- FCA Financial Lives fraud slides, May 2025: consumer survey, fieldwork to May 2024.
- FCA consumer page on fraudulent payments, updated 15 May 2026, and the November 2024 approach document: current UK statements of the unauthorised-payment refund rules.
- PSR APP reimbursement dashboard, updated 11 December 2026: official, and limited to authorised push payments.
- Financial Ombudsman annual report, 9 July 2026: official complaint volumes, with no takeover split.
- Home Office Fraud Strategy, published 9 March 2026: official policy timetable.

No vendor marketing report is used as a primary statistic in this pack.

---

## 3. Contradictions between the three research files

### What counts as account takeover

- All three files now give a Cifas facility-takeover definition from a page that shows it, and the UK Finance card-account definition.
- File 01 says the Cifas and UK Finance series cover different products and count different events. File 02 says the series count different events. File 03 records the opposite volume moves and stops there.
- File 01 says UK Finance does not publish remote banking as an account-takeover count. File 02 labels remote banking as a wider series. File 03 reports the remote-banking totals beside the takeover totals and does not add that scope sentence.

### Direction of the published series

- All three files agree that Cifas facility takeover rose 6% in 2025, and that UK Finance card account takeover cases and losses both fell 10% in 2025.
- Files 01 and 02 record the first-half 2026 split: Cifas filings up 5%, with plastic-card takeovers up 59%, while UK Finance card ID theft cases fell 16% and losses rose 7%. File 03 still stops at the Cifas rise against the 2025 UK Finance fall.
- File 01 records that first-half 2026 unauthorised cases fell 17% and losses fell 2%, while remote-banking cases rose 38%. Files 02 and 03 carry the remote-banking rise. They do not carry the unauthorised-total move. That remains acceptable for their sub-topics if the brief uses file 01 for the unauthorised totals.

### Dates

- The six-month Cifas dates now agree across the pack, with the small exception that file 02’s definition line gives 4 August 2026 only.
- UK Finance dates now agree on the PDF dates. Files 01 and 03 also keep the landing-page dates.

### Wider fraud counts used as customer-impact evidence

- Files 01 and 03 now both label the ONS 2.8 million figure as wider than account takeover.
- File 03 now labels the FCA Financial Lives figure and the ONS reimbursement rates with their actual denominators.

### Refund completeness

- File 03 still records the real clash: UK Finance says banks refund almost all unauthorised cases; the FCA survey found 73% of personal-details cases recovered all the money; ONS found 86% of bank and credit account fraud money refunded in full.
- File 03 now puts the denominator on the FCA and ONS figures. “Almost all” remains a UK Finance statement about unauthorised cases, labelled as such by the press-release wording the note quotes.

### Detection performance

- File 02 still records the real tension: UK Finance reports high prevention rates; Cifas reports rising takeover filings; the FCA found most reviewed firms missed later database markers; an independent UK hit rate was not found.
- File 02 now says the prevention rates cover wider fraud. That closes the round 1 reading risk inside the detection note.

### Home Office call for evidence

- File 01 says the call is closed.
- File 03 says the Fraud Strategy plans a 2026 call, and that later status or findings are not cited here.
- The live GOV.UK page is marked closed. The publication page lists the call document and a Welsh translation. It does not link a government findings document. A findings document: not found on that page.

### Confidence tags on the same definition

- File 01 tags the Cifas definition MEDIUM.
- Files 02 and 03 tag the Cifas definition HIGH.
- The definition is the same published sentence. The tags differ.

---

## 4. Gaps a fraud analytics leader would expect

The brief is for someone who has to measure, score and explain account-takeover risk on UK credit and identity data. The revised pack is safer to quote. It still does not give that leader a measurement design.

### Measurement

- No official UK series for account takeover across banking, cards, telecoms and retail. File 01 says this.
- No agreed UK definition that separates facility takeover of an existing account, card account takeover, remote-banking fraud, and identity fraud used to open a new account. The notes record the Cifas, UK Finance and Home Office treatments. They still do not give one working definition for analytics.
- No Cifas loss total for account takeover. File 01 says this. UK Finance publishes a card account-takeover loss figure. The pack still does not say whether telecoms and retail takeover losses are unpublished or uncollected in these sources.
- No bridge between Cifas filings and UK Finance cases. File 01 says the series count different events. The pack still does not say, in one place, that the two series cannot be added or averaged.
- No customer count. File 03 says a UK Finance case is a card or account. Cifas counts filings.
- First-half 2026 UK Finance figures have no separate card account-takeover line. File 01 says this.

### Data a UK credit and identity firm actually holds

- File 02 now says it was not found which published controls a UK credit or identity firm can observe.
- File 02 says National Fraud Database searches can run through a credit reference agency. It still does not say what a bureau search returns, how a facility-takeover filing differs from a victim-of-takeover marker, or how long each record is used.
- Cifas victim markers and Protective Registration remain in file 03 as customer remedies. The pack still does not connect those markers to detection or to credit-file interpretation.
- File 02 now records that a UK false-positive rate for genuine customers was not found. The NCSC warning about simple rules is still not applied to a takeover monitoring design.
- The FCA money-mule review remains scoped to money mules. A comparable published review of takeover-marker use was still not found. The notes still do not say that second gap.

### Model and operations

- No independent UK hit rate, false-positive rate, referral rate or investigator yield for account-takeover controls. File 02 says the independent accuracy study was not found.
- UK Finance prevention rates are unaudited industry totals for wider fraud. File 02 now labels that scope. The notes still do not say how a prevented case is defined.
- No published UK timing for detection after a detail change, a new device, or a first unauthorised payment. File 03 says a published rate for restoring access was not found.
- No split between takeover of a credit account, a current account, a telecoms account and a retail account, beyond the Cifas sector shares.
- CP26/38 is still a consultation, closing 24 December 2026. Any brief written after that date should say whether the text is still draft.

### Customer impact

- No published UK measure of time to restore access, time to refund a takeover loss, or non-financial harm.
- Refund evidence in file 03 is now labelled with its denominators. None of those series is a takeover refund series.
- Financial Ombudsman complaints are not split by takeover. File 03 says this.
- People aged 61 and over are 31% of 2025 Cifas account-takeover filings. File 01 reports that. Files 02 and 03 still do not carry the age finding into detection or customer impact.
- The notes still do not cover what happens to a victim’s credit file after a takeover, beyond the corrected 13-month marker sentence.

### Regulatory expectations

- File 03 covers the unauthorised-payment refund duty, the FCA refusal grounds, and the separate APP regime.
- Still missing from the pack: a government findings document from the closed Home Office call; Consumer Duty expectations for customers who lose access to an account; and how a firm should treat a disputed unauthorised claim when the customer says they did not consent. File 03 cites the FCA statement that use of the payment instrument is not proof of authorisation. It still does not connect that statement to takeover cases.
- File 02 now records that delivery against the telecoms charter was not found. Twelve months from 5 November 2025 has passed.

### What “good” would still look like

A usable pack for this reader would still include: one definition table; one statement that Cifas filings and UK Finance card cases cannot be added; refund and restoration figures labelled with their denominators, which file 03 now does; draft regulatory examples kept inside their APP and mule scope, which file 02 does; and a clear line between published control claims and evidence that those controls work, which file 02 now draws more carefully.

---

## 5. Verdict per file

### `research/01-prevalence-trends.md` — PASS

The revised note keeps the definition split, the source split between rounded newsroom totals and exact Fraudscape counts, and the statement that an official cross-sector series and a Cifas loss total were not found. The conflicts section is now sourced and dated. The closed call is recorded. The main figures checked for this review are real.

Remaining points for the synthesiser, short of a further revise:

- Fraudscape figures are tagged HIGH even though the page is undated and the file’s own LOW key covers an undated page.
- The age sentence cites the 12 March 2026 newsroom, which does not show 31% or the 10% rise. The Fraudscape URL does show those figures.
- The note still does not say that Cifas counts are membership filings.

Usable as the scale section of the brief, with those limits kept visible.

### `research/02-detection-analytics.md` — PASS

The revised note cites the definition page that shows the definition, cites the PDFs for the UK Finance figures, restores the voice-biometric caveat, corrects the charter wording, scopes the prevention rates, and records three operational gaps as not found. The CP26/38 signal list is in the consultation PDF, and the note keeps the APP and mule framing.

Remaining points for the synthesiser, short of a further revise:

- The leading-reasons claim is tagged HIGH on an undated page. The file’s own key puts undated material at MEDIUM.
- The Cifas definition is tagged HIGH. File 01 tags the same definition MEDIUM.
- The card-fraud explanation is an industry judgement tagged HIGH.
- The note records that observable controls for a credit or identity firm, and a UK false-positive rate, were not found. Those gaps remain open for the brief.

Usable as a catalogue of published defender sources, with the scope labels kept. The prevention rates are still not evidence that account-takeover controls work.

### `research/03-operational-response.md` — PASS

The revised note cites the definition page that shows the definition, dates the UK Finance PDF correctly, records both six-month Cifas dates, corrects the victim-marker wording, labels the FCA and ONS figures with their denominators, and adds URLs to the conflicts section. The UK Finance, FCA, ONS, Ombudsman, PSR and legislation figures checked for this review are real.

Remaining points for the synthesiser, short of a further revise:

- The note still describes the March 2026 plan for a call for evidence and does not say the call is closed. File 01 says the call is closed.
- The volume conflict does not say that Cifas filings and UK Finance card cases count different products.
- The remote-banking paragraph does not repeat file 01’s limit that this is not an account-takeover count.
- The note still omits the first-half 2026 UK Finance card comparison carried by files 01 and 02.
- The Cifas definition is tagged HIGH, while file 01 tags it MEDIUM.

Usable as the customer-impact and remedy section, with those limits kept visible. The file is one word under the 900-word ceiling.

---

## Spot-check of cited URLs

I opened more than five cited URLs. The table records whether the page supports the claim the revised research file attached to it.

| # | URL | Claim attached in the research | Result |
| --- | --- | --- | --- |
| 1 | https://www.cifas.org.uk/newsroom/fraudscape2026 | File 01: more than 78,000 facility takeover cases in 2025, 18% of filings, up 6%; mobile phones, online retail and personal credit cards about 90%; SIM swaps up 38%. Newsroom, 12 March 2026. File 01 also cites this URL on the age sentence. Files 02 and 03 use it for the rounded 2025 volume. | **Supports the volume claims. Does not support the age figure.** Date, “more than 78,000”, 18%, 6%, the product share and SIM swaps up 38% are on the page. The page does not show 78,387, communications +38%, or ages 61 and over at 31%. |
| 2 | https://www.fraudscape.co.uk/ | File 01: exact 78,387; communications +38%; first-half 39,878; telecoms −23% and 51%; age 61+ at 31%, up 10%. File 02: leading filing reasons. | **Supports the figures, with no date on the page.** The fact sheet shows 78,387, 18% and 6%, driven by the communications sector (+38%). The first-half section shows 39,878, telecoms −23% and 51%, retail +84% and cards +59%. The 2025 section shows ages 61+ at 31%, up 10%, and the leading filing reasons. The page mixes the annual report and the six-month update and prints no publication date. |
| 3 | https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update | Facility takeover definition; nearly 40,000 cases, up 5%; retail +84%; cards +59%; SIM swaps +402%. Files 01, 02 and 03. | **Supports the definition and the rounded figures.** The page defines facility (account) takeover. It says filings rose 5% to nearly 40,000, retail and plastic-card takeovers rose 84% and 59%, and SIM-swap cases rose 402%. It does not show 39,878 or the telecoms share. The newsroom date is 4 August 2026. The body says the update was released on 5 August. |
| 4 | https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Annual%20Fraud%20Report%202026.pdf | Card account takeover £37.8 million and 82,030 cases, both down 10%; definition as takeover of a genuine card account; remote banking £104.4 million and 37,646 cases; prevention £1.68 billion and £240.2 million. Files 01, 02 and 03. | **Supports.** The account-takeover table shows £37.8 million (−10%) and 82,030 cases (−10%), with 121,650 cases in 2023 and 90,919 in 2024. The definition is on the same page. Remote banking, mobile banking cases of 25,180, unauthorised totals, prevention rates, Intelligence Unit totals, and both voice-biometric sentences are in the PDF. The partner foreword contains the behavioural and consortium lines. |
| 5 | https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf | No separate half-year card account-takeover line; card ID theft 44,110 cases, down 16%, and £29.6 million, up 7%; remote banking 21,905 cases, up 38%, and £56.2 million, up 15%; £151 million stopped, 73p in every £1; unauthorised cases down 17% and losses down 2%. Files 01 and 02. | **Supports.** The card ID theft section gives the combined totals and says the category occurs through third-party applications or account takeover. No separate takeover table is in that section. Remote-banking totals, the £151 million prevention figure and 73p are in the PDF. Unauthorised cases fell 17% and losses fell 2%. The card-fraud decline is described as likely to reflect authentication, behavioural analytics and detection investment. |
| 6 | https://www.ons.gov.uk/peoplepopulationandcommunity/crimeandjustice/bulletins/crimeinenglandandwales/yearendingjune2026 | 2.8 million bank and credit account fraud incidents, up 13%, year ending June 2026. Files 01 and 03. 22 October 2026. | **Supports the survey figure.** The bulletin says bank and credit account fraud rose 13% to 2.8 million incidents. The definition is wider than account takeover. Both files now say that. |
| 7 | https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/crimeandjustice/datasets/crimeinenglandandwalesappendixtables/yearendingjune2026/appendixtablesyejun2026.xlsx | 86% refunded in full and 8% not refunded, for that fraud type. File 03. | **Supports.** Table C2, bank and credit account fraud, England and Wales, year ending June 2026: 86% refunded in full, 3% partially refunded, 8% not refunded at all, 3% not yet resolved. |
| 8 | https://www.fca.org.uk/publication/consultation/cp26-38.pdf | Device identifiers, IP addresses, geolocation and biometrics; red flags for behavioural-biometric change, credential change, and new devices or contact details; APP and money-mule scope; data-loss or cyber takeover risk; proposals only. File 02. | **Supports, inside the stated scope.** The draft onboarding examples list those digital profile indicators. APP monitoring examples include behavioural-biometric change. Money-mule indicators include online-banking credential change and new devices or contact details. The draft says firms should consider whether the guidance can also be applied to other fraud types. A risk-assessment passage says firms should consider whether data loss or cyber incidents could give rise to risks including account takeover. |
| 9 | https://www.gov.uk/government/publications/fraud-sector-charter-telecommunications/fraud-sector-charter-telecommunications-accessible-version | Wider Cifas sharing, 12 banking fraud-prevention APIs, and a commitment to agree best practice including two-factor authentication before account transfers. File 02. 5 November 2025. | **Supports the revised wording.** Published 5 November 2025. Wider sharing, including through Cifas, and the 12 APIs are commitments on the page. Two-factor authentication appears as an example inside a commitment to agree and document best practice, with that best practice due within 12 months. The GOV.UK publication page calls the charter voluntary. |
| 10 | https://www.gov.uk/government/calls-for-evidence/unauthorised-fraud-in-the-uk/unauthorised-fraud-in-the-uk-call-for-evidence | Home Office treatment of account takeover as a method; repeated UK Finance unauthorised totals; call closed. File 01. Updated 28 July 2026. | **Supports.** The page is marked closed, updated 28 July 2026, and treats account takeover as a method or enabler for that exercise. It repeats 3.81 million transactions and £703.4 million. The publication page lists no outcome document. |
| 11 | https://www.cifas.org.uk/dsar | Victim of Impersonation and Victim of Takeover markers remain on the Cifas databases for 13 months. File 03. | **Supports the revised wording.** The page says those victim markers remain in place for 13 months on the Cifas databases. It also says a credit report will only show victim markers. It does not separately say the credit-report display lasts 13 months. No publication date. |
| 12 | https://www.fca.org.uk/publication/financial-lives/fls-2024-fraud-scams-financial-promotions.pdf | 1.5 million UK adults, 2.8%; 73% recovered all the money, against 84% of card-fraud cases; money taken other than card fraud. File 03. May 2025. | **Supports the survey figures.** The pack is dated May 2025 and covers the 12 months to May 2024. The category is money taken in some other way involving personal details, other than card fraud. |
| 13 | https://www.psr.org.uk/information-for-consumers/app-scams-reimbursement-dashboard/ | 89% of in-scope APP losses reimbursed from 7 October 2024 to 30 June 2026. File 03. Updated 11 December 2026. | **Supports.** The dashboard says 89% (£392.5 million) of money lost to APP scams was reimbursed over that period. The method note measures reimbursable claims. This is an authorised-payment measure. |
| 14 | https://www.legislation.gov.uk/uksi/2017/752/regulation/76 | Unauthorised-payment refund by the end of the next business day, unless the provider suspects user fraud and notifies under the Proceeds of Crime Act. File 03. | **Supports.** Regulation 76(2) and 76(3) match the note. The page says the text is up to date as of 20 December 2026. The rule itself is older than 2024. |
| 15 | https://www.fca.org.uk/publications/multi-firm-reviews/firms-use-national-fraud-database-money-mule-account-detection-tools | 13 firms; one real-time checker after onboarding; markers missed, once for more than two years; no automatic decline; money-mule scope. File 02. 23 January 2025. | **Supports.** Published 23 January 2025. The findings match the note. Scope is money mule account detection. |

### Other URLs opened while reviewing

These were not all needed for the five-URL minimum. They confirmed the revised notes.

- https://www.cifas.org.uk/newsroom/fraudscape-2025-record-fraud-levels — supports over 74,000 facility takeover cases in 2024, up 76%. Dated 3 April 2025.
- https://www.ukfinance.org.uk/policy-and-guidance/reports/annual-fraud-report-2026 — dated 15 June 2026. The PDF line is 12/06/2026. The page does not state the account-takeover totals. File 02 no longer cites this page for those totals.
- https://www.ukfinance.org.uk/policy-and-guidance/reports/half-year-fraud-report-2026 — dated 25 November 2026. The PDF line is 24/11/2026. File 02 no longer cites this page for the £151 million and 73p figures.
- https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release — supports £1.68 billion prevented, the “refund almost all cases” sentence, and the statement that a case is a card or account. Dated 15 June 2026.
- https://www.cifas.org.uk/insight/fraud-risk-focus-blog/rethinking-the-fight-against-fraud — supports about two million records, a match is not proof, and members cannot simply reject an application. Dated 18 November 2026.
- https://www.cifas.org.uk/fraud-prevention-community/external-threat-protect/national-fraud-database — supports about two million records, real-time sharing, and search via a credit reference agency. No publication date.
- https://www.ncsc.gov.uk/guidance/transaction-monitoring-for-online-services — supports customer and device profiles, false positives from simple rules, and training-data limits for machine learning. Published 2 March 2022.
- https://www.fca.org.uk/publications/multi-firm-reviews/anti-fraud-controls-complaint-handling-firms-focus-app-fraud — supports behavioural biometrics as a useful tool in some firms, and device monitoring. Published 7 November 2023; updated 3 December 2025, no content change.
- https://www.fca.org.uk/publications/consultation-papers/cp26-38-financial-crime-guide-updates — supports the consultation dates. The signal list is in the PDF.
- https://www.cifas.org.uk/pr — supports £30 for two years, extra checks, and possible delay to genuine applications. No publication date.
- https://www.fca.org.uk/consumers/fraudulent-payments — supports the refusal grounds, the 13-month claim window, and the next-business-day refund. Updated 15 May 2026.
- https://www.fca.org.uk/publication/finalised-guidance/fca-approach-payment-services-electronic-money-2017-november-2024.pdf — supports paragraph 8.192. November 2024, version 6.
- https://assets.publishing.service.gov.uk/media/6a4e55ae06e7256c331df7cb/FOS_Annual_Report_2025-26.pdf — supports 30,428 fraud and scam complaints, from 35,416. Ordered to be printed 9 July 2026.
- https://assets.publishing.service.gov.uk/media/69ae77ddc78869bf8eb8a509/fraud-strategy-web.pdf — supports a Fraud Victims Charter in Q2 2027 and a 2026 call for evidence on unauthorised fraud. Cover date March 2026.
- https://www.gov.uk/government/publications/fraud-strategy-2026-to-2029 — publication page dated 9 March 2026, last updated 30 April 2026.
- https://www.gov.uk/government/calls-for-evidence/unauthorised-fraud-in-the-uk — closed call, ran from 15 July 2026 to 7 October 2026. No outcome document is listed.

---

## What the synthesiser should not carry forward unchanged

- Cifas facility-takeover filings and UK Finance card account-takeover cases as if they were one UK total, or as figures that can be added.
- Rounded newsroom totals presented as the exact Cifas counts, unless `fraudscape.co.uk` is cited and the missing page date is stated.
- The age figure of 31% pinned only to the 12 March 2026 newsroom. That newsroom page does not show it.
- UK Finance remote-banking or unauthorised-fraud totals as account-takeover counts.
- ONS bank and credit account fraud, or FCA Financial Lives personal-details fraud, as account-takeover prevalence or takeover refund rates.
- UK Finance “almost all” refunds as a measured takeover refund rate.
- Prevention rates of 70p or 73p in the £1 as account-takeover detection performance.
- The UK Finance voice-biometric sentence without the telephone-banking usage caveat.
- The partner foreword as a UK Finance statistical finding.
- CP26/38 examples as final guidance, or as takeover-specific rules. The consultation is still open until 24 December 2026.
- The telecoms charter as evidence that two-factor authentication before account transfers is already required, or that the 12-month best-practice commitment has been delivered.
- The March 2026 Fraud Strategy line as if the 2026 call for evidence were still open. File 01 records that the call is closed. No government findings document was found on the call page.
- Any claim that an official UK account-takeover series, a Cifas takeover loss total, an independent detection hit rate, a published access-restoration rate, or a government outcome from the closed call was found.

The research files stay as they are. This review is the round 2 critic record only. Round 1 remains the earlier record in `critic.md`.
