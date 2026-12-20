VERDICT runs/002-account-takeover/research/01-prevalence-trends.md: REVISE
VERDICT runs/002-account-takeover/research/02-detection-analytics.md: REVISE
VERDICT runs/002-account-takeover/research/03-operational-response.md: REVISE

# Critic review: account takeover fraud, run 002

Independent source check of `runs/002-account-takeover/research/`. The research files were not edited.

Review date: 20 December 2026 (Europe/London).

This is a defensive editorial review for a fraud analytics team. It checks sourcing quality, unsupported claims, contradictions and gaps in published industry reporting. It does not add or expand technical detail about attack methods.

Audience: senior analytics leader, UK credit and identity data business. Topic and purpose are taken from `runs/002-account-takeover/RUN.md`. Evidence rules are taken from `SPEC.md`: every factual claim needs a source URL and the source’s publication date; prefer 2024 onwards and flag older material; tag HIGH / MEDIUM / LOW; write “not found” rather than invent a source; record disagreements in Conflicts; keep a UK focus and label other geographies.

`SPEC.md` still describes the earlier synthetic-identity brief. This review applies the spec’s evidence rules to the run 002 topic in `RUN.md`.

## Method

I read `SPEC.md`, `RUN.md` and all three research notes. I opened cited pages and PDFs and compared each claim with the wording on the source. PDFs were downloaded and read as text. The ONS reimbursement figures were checked in the cited appendix workbook, table C2.

Word counts below are whitespace-separated tokens on the whole file, including headings, tags and URLs. That is the same count used by `scripts/check_research.py`.

| File | Words | Distinct URLs | Formal spec bar (400–700 words, 6+ sources, Conflicts section) |
| --- | --- | --- | --- |
| `research/01-prevalence-trends.md` | 700 | 8 | Meets the bar, at the word-count ceiling |
| `research/02-detection-analytics.md` | 698 | 15 | Meets the bar |
| `research/03-operational-response.md` | 698 | 15 | Meets the bar |

The automated check passes all three files. Formal compliance is not the same as evidence quality. All three files still need revision before a brief treats them as settled.

---

## 1. Claims with missing, vague or unverifiable sources

### Across all three files

- `SPEC.md` asks for a URL and a publication date on every factual claim, and for a HIGH / MEDIUM / LOW tag. Several load-bearing sentences carry a tag and a URL, or a numbered source, and no date on that sentence.
- No file uses a LOW tag. File 01’s tag key defines only HIGH and MEDIUM. File 02 and file 03 do not define the tags they use.
- “Not found” is used correctly for a Cifas account-takeover loss total, an official cross-sector UK series, a half-year UK Finance takeover count, an independent UK accuracy study, and a published UK rate for restoring access after takeover. Those gaps remain real on the sources checked.

### `01-prevalence-trends.md`

- **Cifas definition.** The note cites the Fraudscape 2026 six-month newsroom, dated 4 August 2026. That page does define facility (account) takeover as stolen personal details used to hijack and control an existing account. The URL supports the claim.
- **Exact 2025 count.** The note says Cifas recorded 78,387 facility takeover cases, 18% of National Fraud Database filings, up 6%. The 12 March 2026 newsroom says “more than 78,000”, 18% and 6%. The exact 78,387 figure is on `https://www.fraudscape.co.uk/`, which the note also cites. A reader who opens only the newsroom URL cannot see 78,387.
- **Communications +38%.** The same paragraph says communications filings rose 38%. That sentence is on `fraudscape.co.uk` (“Communications sector (+38%)”). It is not on the 12 March 2026 newsroom page, which attributes the 6% rise in the body to mobile phone products without that 38% communications figure. The note attaches both URLs to the paragraph. The communications figure needs the companion site named on the claim.
- **Six-month exact count and sector shares.** The note says account takeover filings rose 5% to 39,878, telecoms filings fell 23% and were 51% of cases, online retail rose 84%, plastic cards rose 59%, and unauthorised SIM-swap cases rose 402%. The newsroom page supports “nearly 40,000”, 5%, retail +84%, cards +59% and SIM-swap +402%. The exact 39,878, the telecoms −23% and the 51% share are on `fraudscape.co.uk`. The note cites both URLs. The newsroom date is 4 August 2026; the body says the update was released on 5 August. The note records both dates.
- **Age split.** “People aged 61 and over were 31% of 2025 account takeover filings, up 10%” is on `fraudscape.co.uk`. The note correctly says that site has no separate date line. The figure sits in the 2025 account-takeover section of the Fraudscape 2026 site, whose companion newsroom is dated 12 March 2026. HIGH is fair for a Cifas filing statistic once the date is pinned to that report.
- **2024 volume.** The 3 April 2025 newsroom says facility takeover cases were up 76%, with over 74,000 cases. The note matches that wording.
- **UK Finance card account takeover.** The annual PDF defines account takeover as a criminal taking over another person’s genuine card account, and places it inside card ID theft with third-party application fraud. The 2025 table shows £37.8 million and 82,030 cases, both down 10%, with 121,650 cases in 2023 and 90,919 in 2024. Those figures support the note. The note cites the PDF. The landing page date 15 June 2026 and the PDF date 12/06/2026 are both real.
- **Remote banking and mobile banking.** The same PDF supports remote banking fraud of £104.4 million, down 27%, and 37,646 cases, up 11%. It supports mobile banking cases of 25,180, up 21%. The note is right that UK Finance does not publish remote banking as an account-takeover count. The remote-banking sentence itself has no date; the previous sentence says “Same annual report.”
- **Unauthorised totals.** The PDF and the 15 June 2026 press release support £703.4 million, down 5%, and 3.81 million cases, up 11%.
- **Half-year card ID theft.** The November 2026 half-year PDF supports 44,110 card ID theft cases, down 16%, and £29.6 million, up 7%. It defines card ID theft as third-party applications or account takeover, and it does not publish a separate half-year account-takeover line. The note is right on that limit. Remote banking in the same PDF is £56.2 million, up 15%, and 21,905 cases, up 38%. The PDF lists account takeover among remote-banking access methods. The note matches that.
- **Home Office framing.** The call-for-evidence page, updated 28 July 2026, says that for that exercise account takeover is treated as a fraud method or enabler across unauthorised card and remote-banking fraud, rather than a standalone category. The note matches that limited purpose. The page is marked as a closed call for evidence. The note does not say the call is closed.
- **Home Office repeat of UK Finance totals.** The same page repeats 3.81 million unauthorised transactions and £703.4 million in losses. Footnotes 3, 10 and 11 cite the UK Finance Annual Fraud Report 2026. The note’s MEDIUM tag for a repeated figure is the right weight.
- **ONS survey.** The bulletin dated 22 October 2026 supports 2.8 million bank and credit account fraud incidents in England and Wales in the year ending June 2026, up 13%. The bulletin definition covers false identity, deceitful credit applications, cards, cloned cards, cheques and online accounts. The note correctly says this is not an account-takeover count.
- **Conflicts section.** The direction, cards-in-2026, cases-and-losses, and survey conflicts restate figures from sources cited earlier in the file. The conflicts paragraphs themselves carry no URL and no date. The half-year unauthorised figures used there — cases down 17% and losses down 2% — are in the November 2026 half-year PDF, and that PDF is not cited in the conflicts section. A reader of the conflicts section alone cannot see the source.

### `02-detection-analytics.md`

- **Definition pinned to the wrong Cifas page.** The note says Cifas facility (account) takeover means stolen details used to hijack an existing account, and cites the 12 March 2026 newsroom `[1]`. That newsroom page, opened for this review, reports the 2025 volumes and does not carry the fraud-type definition. The definition is on the 4 August 2026 six-month newsroom, which this file also cites as `[6]`, and on the 3 April 2025 newsroom, which this file does not cite. The claim is true. The attached URL does not show it.
- **2025 volume on the newsroom.** “More than 78,000” cases, 18% of filings, up 6%, is on `[1]`. HIGH is fair for that newsroom statistic.
- **Leading filing reasons.** Source `[2]`, `fraudscape.co.uk`, says the leading filing reasons for account takeover in 2025 were unauthorised addition of facility and unauthorised security or personal-details change, predominantly on mobile phones, online retail and personal credit cards. The claim is on that page. The source list gives no date for `[2]`. The body says March 2026.
- **UK Finance card figures via the landing page.** The note cites `[3]` and `[4]` for £37.8 million and 82,030 cases. Those figures are in the PDF `[3]`. The landing page `[4]`, dated 15 June 2026, says criminals stole £1.28 billion through payment fraud and does not state the account-takeover totals. `[4]` does not support the claim attached to it.
- **Remote-banking methods.** The half-year PDF `[13]` lists account takeover attacks among the methods associated with unauthorised remote-banking access. The note’s narrower statement, that UK Finance lists takeover attacks and SIM-swap fraud among the methods, is on that PDF.
- **Published operational observations.** The March 2026 newsroom supports the statement that criminals have used tactics such as disabling alerts and altering account details to avoid detection, and the 38% SIM-swap rise. The six-month newsroom supports nearly 40,000 cases, up 5%, retail +84%, cards +59%, SIM swaps +402%, and the statement that swaps are used to intercept security codes. This review checks those published statements only.
- **Voice biometrics.** The annual PDF says voice biometric software continues to be an effective prevention tool in telephone banking, and that declines are also reflective of declining use of telephone banking. The note reports the effectiveness sentence, tags it HIGH, gives no date on that line, and leaves out the usage caveat. HIGH treats an industry judgement as a measured result.
- **CP26/38 signals.** The consultation landing page supports the open dates, 23 October 2026 to 24 December 2026. The device, IP, geolocation and biometric indicators, and the red flags for behavioural-biometric change, credential change, and new devices or contact details, are in the PDF. Those examples sit in the authorised push-payment and money-mule onboarding and monitoring sections. The draft text says firms should consider whether that guidance can also be applied to other fraud types. The PDF also says firms should consider whether data loss or cyber incidents could give rise to account takeover risk. The note’s MEDIUM tag, APP and mule framing, and “proposals only” caveat are the right weight. The landing page alone does not contain the signal list.
- **National Fraud Database.** The 18 November 2026 Cifas article supports about two million records, the statement that a match is not proof, and the statement that members cannot simply reject an application because a name appears. The undated product page `[10]` supports real-time search and search via a credit reference agency. The note correctly tags `[10]` MEDIUM and says the date was not found. The same product page still shows older marketing totals, including cases “every 90 seconds” and savings from 2023. The note does not use those stale totals.
- **FCA money-mule review.** The review published 23 January 2025 supports 13 firms, only one firm running real-time database checks after onboarding, markers missed for more than two years in one instance, flagged applicants not automatically declined, and some firms screening without filing. The note correctly limits the scope to money mules. The page was updated on 3 December 2025 with no content change. The note dates the finding to 23 January 2025, which is the publication date.
- **Intelligence Unit.** The annual PDF supports 2,774,022 compromised card numbers repatriated in 2025 and more than 929,000 intelligence records shared. These are card-compromise and intelligence-sharing totals. They are not account-takeover detection rates.
- **Telecoms charter.** The accessible charter is published 5 November 2025. It commits signatories to expand sharing through platforms such as Cifas, and to maintain and promote 12 existing banking-sector fraud-prevention APIs. On two-factor authentication, the charter says signatories will agree and document sector-wide best practice, including measures such as requiring two-factor authentication before account transfers, with publication of that best practice within 12 months. The note says the charter “commits networks to” two-factor authentication before account transfers. That over-reads a commitment to agree best practice. The note’s tag, HIGH as published commitments, is otherwise fair for a voluntary charter. The note does not say the charter is voluntary or that delivery evidence was not found.
- **Prevention rates.** The annual PDF supports £1.68 billion of unauthorised fraud prevented, 70p in every £1, and £240.2 million of remote-banking fraud prevented, also 70p, down 10%. The half-year PDF supports £151 million of attempted remote-banking fraud stopped, 73p in every £1. The half-year landing page `[5]` says more than £800 million of unauthorised fraud was prevented and around 70p in every £1 was stopped. It does not state the £151 million or 73p remote-banking figures. Those figures need `[13]`.
- **Card-fraud explanation.** The half-year PDF says the decline in card fraud is likely to reflect investment in authentication, behavioural analytics and fraud detection systems, alongside changes in criminal behaviour. The note says UK Finance links lower card fraud to those controls. That is a fair short reading of “likely to reflect”. The sentence cites `[13]` and `[5]`. The landing page `[5]` does not contain that explanation.
- **Partner foreword.** The BioCatch / Nasdaq Verafin foreword in the annual report says behavioural intelligence finds anomalies even with valid credentials, and that consortium datasets support earlier fraud detection. The note correctly labels this partner-authored and tags it MEDIUM. The claim line has no date. The foreword is about fraud detection in general, including authorised fraud. It is not an account-takeover performance study.
- **NCSC guidance.** The guidance dated 2 March 2022 supports customer and device profiles, the false-positive risk of simple rules, and the need for suitable training data for machine learning. The note flags it as older than 2024. HIGH is fair as a statement of what the NCSC guidance says. It is general online-service guidance, not a UK account-takeover control standard.
- **FCA 2023 review.** The page published 7 November 2023, updated 3 December 2025 with no content change, says behavioural biometrics can be a useful tool and expects device monitoring. The focus is APP fraud. The note records that focus and the older date. MEDIUM is the right weight for applying an APP finding to this topic.

### `03-operational-response.md`

- **UK Finance definition and 2025 card totals.** The annual PDF supports the card-account definition, £37.8 million and 82,030 cases, both down 10%. The note dates the PDF 15 June 2026. That is the landing-page date. The PDF download line is 12/06/2026. File 01 records both dates. File 03 uses one date for the PDF URL.
- **Remote banking.** The PDF supports £104.4 million, down 27%, and 37,646 cases, up 11%, and describes remote banking fraud as an unauthorised transfer after access through internet, telephone or mobile banking. The claim line has no date; it says “Same source.”
- **Cifas definition and volumes.** The note defines facility takeover from the 12 March 2026 newsroom. That page supports “more than 78,000”, 18% and up 6%. It does not, on the page opened for this review, carry the definition sentence. The six-month newsroom supports nearly 40,000 cases, up 5%. The note dates that update 4 August 2026 and does not mention the “released today (5 August)” line that file 01 records.
- **Case counting.** The 15 June 2026 press release says each incident refers to the number of cards or accounts defrauded, not one person. The note matches that.
- **Prevention and refunds.** The same press release supports £1.68 billion prevented, and the statement that victims of unauthorised fraud are legally protected and banks refund almost all cases. The annual PDF supports £240.2 million of remote-banking fraud prevented. The note dates the PDF 15 June 2026.
- **Protective Registration.** The Cifas page supports a £30 fee for two years, extra checks, and the statement that genuine applications can take slightly longer. The page shows no publication date. MEDIUM and “checked 20 December 2026” are appropriate for an undated live page.
- **Victim markers.** The DSAR page says a credit report will only show Cifas victim markers, and that Victim of Impersonation and Victim of Takeover markers remain in place for 13 months on the Cifas databases. The note says those markers stay on a credit report for 13 months. The 13-month period on the page is the Cifas database period. The page does not separately say the credit-report display lasts 13 months. The page shows no publication date. MEDIUM is fair.
- **FCA Financial Lives.** The May 2025 slide pack supports 1.5 million UK adults, 2.8%, who had money taken in some other way involving personal details used without permission, in the 12 months to May 2024. The recovery chart supports 73% who got back all the money for that fraud type, against 84% for card fraud. The survey definition is money taken other than card fraud involving personal details. It is not an account-takeover count. The note reports the survey accurately and does not say that limit.
- **ONS incidence.** The 22 October 2026 bulletin supports 2.8 million incidents, up 13%. Unlike file 01, this note does not say the survey is wider than account takeover.
- **ONS reimbursement.** Table C2 in the cited workbook supports, for bank and credit account fraud in England and Wales in the year ending June 2026, 86% refunded in full and 8% not refunded at all. The table also shows 3% partially refunded and 3% not yet resolved. The note’s 86% and 8% figures match the table. The measure is bank and credit account fraud, not account takeover.
- **Financial Ombudsman.** The annual report ordered to be printed on 9 July 2026 supports 30,428 fraud and scam complaints, down from 35,416. The note correctly says the report gives no takeover split.
- **Payment Services Regulations 2017, regulation 76.** The legislation page supports a refund of an unauthorised payment by the end of the next business day, and the exception where the provider suspects fraudulent behaviour and notifies a person mentioned in the Proceeds of Crime Act. The note flags the rule as older than 2024. The date on the claim is the review check date, 20 December 2026. The page says the text is up to date as of that day. The regulation’s own commencement is older than that check date.
- **FCA consumer page.** Updated 15 May 2026, the page supports the three refusal grounds the note lists, the 13-month claim window, and the next-business-day refund. The note matches the page.
- **FCA approach document.** Version 6, November 2024, paragraph 8.192, supports the statement that use of the payment instrument is not necessarily sufficient to prove authorisation. The note matches that.
- **PSR dashboard.** Updated 11 December 2026, the dashboard supports 89% of in-scope APP losses reimbursed from 7 October 2024 to 30 June 2026. The note correctly treats this as an authorised-payment measure.
- **Fraud Strategy.** The March 2026 strategy supports a Fraud Victims Charter timed for Q2 2027 and a 2026 call for evidence on unauthorised fraud. The note says “in 2027” and “a 2026 call for evidence”. The call-for-evidence page used by file 01 is now marked closed. File 03 does not say whether the call has closed or whether findings have been published.
- **Conflicts.** The volume conflict and the refund conflict restate claims sourced earlier. The conflicts paragraphs give dates and no URLs. The APP-versus-unauthorised conflict is supported by the sources cited in the regulatory section.

---

## 2. Sources that look weak

Weak here means undated, secondhand, voluntary, partner-authored, or a live product page used as if it were a dated statistic. Several of these sources are still the right UK sources if labelled as such.

### Undated or date-shifted

| Source | Used in | Why the date is weak |
| --- | --- | --- |
| `https://www.fraudscape.co.uk/` | 01, 02 | No publication date on the page. It currently mixes the 2025 annual findings with the first-half 2026 update. Exact counts live here. The dated newsrooms round several of those counts. |
| Cifas National Fraud Database product page | 02 | No date. The note records this. The page still carries older marketing totals. |
| Cifas Protective Registration page | 03 | No date. Fee and process are current page text only. |
| Cifas DSAR page | 03 | No date. |
| UK Finance annual PDF | 01, 02, 03 | PDF line 12/06/2026; landing page 15 June 2026. File 01 records both. Files 02 and 03 use 15 June 2026. |
| UK Finance half-year PDF | 01, 02 | PDF line 24/11/2026; landing page 25 November 2026. File 01 records both. |
| Cifas six-month update | 01, 02, 03 | Newsroom stamp 4 August 2026; body says released 5 August. File 01 records both. Files 02 and 03 use 4 August 2026, and file 02 also notes 5 August. |
| Payment Services Regulations 2017 | 03 | The claim date is the review check date. The rule is older than 2024, and the note flags that. |

### Secondhand, partner-authored or voluntary

- Home Office call for evidence, updated 28 July 2026: repeats UK Finance 2025 unauthorised totals. File 01 tags the repeat MEDIUM. The same page’s treatment of account takeover is the Home Office’s own framing for that call.
- UK Finance annual report partner foreword: BioCatch / Nasdaq Verafin. File 02 labels it partner-authored. The foreword is commercial commentary inside an industry statistical report.
- Telecoms fraud sector charter, 5 November 2025: voluntary signatory commitments, including a future best-practice document. Useful as a published undertaking. Not evidence that the controls are in place.
- UK Finance statements that voice biometrics remain effective, and that lower card fraud is likely to reflect authentication and analytics investment: industry judgements inside the statistical reports. File 02 tags the voice-biometric sentence HIGH.
- Cifas member filings: the best UK cross-sector volume series in this pack, and still a membership filing series. Coverage can change with membership. The notes do not say that.

### Older than 2024, correctly flagged

- NCSC transaction-monitoring guidance, 2 March 2022. File 02 flags it.
- FCA APP fraud controls review, published 7 November 2023, page update 3 December 2025 with no content change. File 02 flags it.
- Payment Services Regulations 2017. File 03 flags the rule as older than 2024.

### Stronger sources, with limits

- Cifas Fraudscape newsrooms and `fraudscape.co.uk`: best UK facility-takeover volume series in the pack. They count member filings, including telecoms, retail and cards.
- UK Finance 2026 annual and half-year reports: official-style payment-fraud statistics from reporting members. Card account takeover is a card series. Remote banking is a wider unauthorised-payment series.
- ONS Crime Survey, 22 October 2026: official survey estimate for England and Wales. Bank and credit account fraud is wider than account takeover.
- FCA CP26/38: current draft guidance. The consultation closes on 24 December 2026. The examples reviewed here sit in APP and money-mule sections.
- FCA Financial Lives fraud slides, May 2025: consumer survey, fieldwork to May 2024, published more than a year before this review.
- FCA consumer page on fraudulent payments, updated 15 May 2026, and the November 2024 approach document: current UK statements of the unauthorised-payment refund rules.
- PSR APP reimbursement dashboard, updated 11 December 2026: official, and limited to in-scope authorised push payments.
- Financial Ombudsman annual report, 9 July 2026: official complaint volumes, with no takeover split.
- Home Office Fraud Strategy, March 2026: official policy timetable.

No vendor marketing report is used as a primary statistic in this pack. That is a strength relative to a detection note built mainly from product pages. The remaining weakness is definition, date and scope, plus industry self-description of control effectiveness.

---

## 3. Contradictions between the three research files

Each file has its own Conflicts section. The clashes below are the ones a synthesiser would otherwise blend into one sentence.

### What counts as account takeover

- File 01 and file 03 both give the Cifas facility-takeover definition and the UK Finance card-account definition. File 02 gives a shortened Cifas definition and the UK Finance card definition.
- Cifas counts facility takeover across member sectors, including communications, online retail and cards. UK Finance counts takeover of a genuine card account. File 01 says the series cover different products and count different events. Files 02 and 03 record the opposite volume moves and do not restate that product difference in the same sentence.
- A reader can still place 78,387 Cifas filings next to 82,030 UK Finance card cases and treat them as two estimates of the same UK total. They are not. The pack never says that in one place.

### Direction of the published series

- All three files agree that Cifas facility takeover rose 6% in 2025, and that UK Finance card account takeover cases and losses both fell 10% in 2025.
- Files 01 and 02 also record the first-half 2026 split: Cifas filings up 5%, with plastic-card takeovers up 59%, while UK Finance card ID theft cases fell 16% and losses rose 7%. File 03 stops at the 2025 and early-2026 Cifas rise against the 2025 UK Finance fall. A brief that uses only file 03 misses the 2026 card comparison.
- File 01 records that first-half 2026 unauthorised cases fell 17% and losses fell 2%, while remote-banking cases rose 38%. Files 02 and 03 do not carry that unauthorised-total move. File 02 and file 03 do carry the remote-banking rise.

### Six-month Cifas date

- File 01: newsroom 4 August 2026; text says release on 5 August.
- File 02: 4 August 2026; released 5 August.
- File 03: 4 August 2026 only.

### UK Finance report date

- File 01: landing page 15 June 2026; PDF 12/06/2026. Half-year landing page 25 November 2026; PDF 24/11/2026.
- File 02: 15 June 2026 for the annual figures; PDF 24 November 2026 for the half-year figures.
- File 03: 15 June 2026 for the annual PDF.

### Wider fraud counts used as customer-impact evidence

- File 01 labels the ONS 2.8 million figure as a wider survey, not an account-takeover count.
- File 03 repeats the same 2.8 million figure under customer impact and does not repeat that limit.
- File 03 also uses the FCA Financial Lives figure of 1.5 million adults, and the ONS reimbursement rates, without saying those measures are personal-details fraud and bank-and-credit-account fraud.

### Refund completeness

- File 03 records the real clash: UK Finance says banks refund almost all unauthorised cases; the FCA survey found 73% of personal-details cases recovered all the money; ONS found 86% of bank and credit account fraud money refunded in full.
- Files 01 and 02 do not carry refund outcomes. That is acceptable for their sub-topics, as long as the brief does not treat “almost all” as a measured takeover refund rate.
- None of the three refund figures is an account-takeover refund rate. File 03 presents them as a conflict, which is right, and a synthesiser still needs the denominator on each figure.

### Detection performance

- File 02 records a real tension: UK Finance reports high prevention rates for unauthorised and remote-banking fraud; Cifas reports rising takeover filings; the FCA found most reviewed firms missed later database markers; an independent UK hit rate was not found.
- File 02 also uses UK Finance prevention rates of 70p and 73p in the £1. Those rates cover unauthorised fraud and remote-banking fraud. They are not account-takeover detection rates. The conflicts section says prevention totals cover wider fraud. The models section presents the rates as HIGH industry statistics before that caveat.
- Files 01 and 03 do not discuss detection performance. File 03’s prevention figures are operational response totals, which is the right use if the brief keeps them labelled as unauthorised-fraud prevention.

### Shared-data rules

- File 02 says a database match is not proof and members must not simply reject a name, and that the FCA found flagged applicants were not auto-declined.
- File 03 describes Protective Registration as a flag for extra checks that can slow genuine applications, and describes victim markers.
- The files do not contradict each other. They also do not say, together, what a credit or identity firm should do when a takeover marker, a protective registration and a new application meet.

### Authorised and unauthorised remedies

- File 03 correctly separates PSR authorised push-payment reimbursement from the 2017 unauthorised-payment rules.
- Files 01 and 02 do not discuss remedies. The Home Office page used by file 01 also separates unauthorised fraud from authorised push-payment fraud. The pack is consistent if the brief keeps that split.

### Home Office call for evidence

- File 01 uses the call-for-evidence page updated 28 July 2026.
- File 03 says the Fraud Strategy plans a 2026 call for evidence.
- The live page is marked closed. Neither file says the call is closed, and neither file reports findings from the call. Findings from that call: not checked as a cited source, because no research file cites a findings document.

---

## 4. Gaps a fraud analytics leader would expect

The brief is for someone who has to measure, score and explain account-takeover risk on UK credit and identity data. The pack assembles the main published UK series and the main refund rules. It does not yet give that leader a measurement design.

### Measurement

- No official UK series for account takeover across banking, cards, telecoms and retail. File 01 says this. The brief needs it in the first paragraph.
- No agreed UK definition that separates facility takeover of an existing account, card account takeover, remote-banking fraud, and identity fraud used to open a new account. The Home Office page treats takeover as a method across categories. The research notes record the Cifas and UK Finance definitions and do not give the leader one working definition for analytics.
- No Cifas or UK Finance loss total for account takeover across products. File 01 says a Cifas loss total was not found. UK Finance publishes a card account-takeover loss figure. The pack does not say whether telecoms and retail takeover losses are unpublished or simply uncollected in these sources.
- No bridge between Cifas filings and UK Finance cases. The counts are close in size for 2025 and still count different products. A leader needs a statement that the two series cannot be added or averaged.
- No customer count. UK Finance says a case is a card or account. Cifas counts filings. Neither series, as used here, is a count of people.
- First-half 2026 UK Finance figures have no separate card account-takeover line. File 01 says this. Any 2026 card direction statement has to stay on the combined card ID theft series.

### Data a UK credit and identity firm actually holds

- File 02 lists database checks, device and behavioural indicators from a draft FCA consultation, and telecoms data-sharing commitments. It does not say which of those inputs a credit reference or identity-data firm holds, as opposed to a bank or a mobile network.
- File 02 says National Fraud Database searches can run through a credit reference agency. It does not say what a bureau search returns, how a facility-takeover filing differs from a victim-of-takeover marker, or how long each record is used.
- Cifas victim markers and Protective Registration appear in file 03 as customer remedies. They are also identity signals. The pack does not connect those markers to detection or to credit-file interpretation.
- No treatment of false positives for genuine customers: a new device, a house move, a changed phone number, or a thin recent history. The NCSC guidance cited by file 02 warns that simple rules create false positives. The notes do not apply that warning to takeover monitoring.
- The FCA money-mule review is the clearest official finding on database use after onboarding. Its scope is money mules. A leader still needs to know that a comparable published review of takeover-marker use was not found. The notes do not say that second gap.

### Model and operations

- No independent UK hit rate, false-positive rate, referral rate or investigator yield for account-takeover controls. File 02 says the independent accuracy study was not found.
- UK Finance prevention rates are unaudited industry totals for wider fraud types. The notes report them as published statistics. They do not say how a prevented case is defined.
- No published UK timing for detection after a detail change, a new device, or a first unauthorised payment. File 03 says a published rate for restoring access was not found. The detection note does not give a restoration or customer-contact measure either.
- No split between takeover of a credit account, a current account, a telecoms account and a retail account, beyond the Cifas sector shares. Those products create different losses and different customer harm.
- CP26/38 is still a consultation, closing 24 December 2026. Any brief written after that date should say whether the text is still draft.

### Customer impact

- No published UK measure of time to restore access, time to refund a takeover loss, or non-financial harm.
- Refund evidence in file 03 comes from unauthorised fraud, a personal-details survey category, and bank and credit account fraud. None of those is a takeover refund series.
- Financial Ombudsman complaints are not split by takeover. File 03 says this.
- People aged 61 and over are 31% of 2025 Cifas account-takeover filings. File 01 reports that. Files 02 and 03 do not carry the age finding into detection or customer impact. A leader would expect vulnerability and support to follow that published concentration.
- The notes do not cover what happens to a victim’s credit file after a takeover, beyond the 13-month marker sentence in file 03, which needs the DSAR wording corrected.

### Regulatory expectations

- File 03 covers the unauthorised-payment refund duty, the FCA refusal grounds, and the separate APP regime. That is the core remedy set.
- Missing from the pack: whether the closed Home Office call for evidence has produced findings; Consumer Duty expectations for customers who lose access to an account; and how a firm should treat a disputed “unauthorised” claim when the customer says they did not consent. File 03 cites the FCA statement that use of the payment instrument is not proof of authorisation. It does not connect that statement to takeover cases in which the customer’s own credentials were used.
- The telecoms charter is relevant because Cifas says communications products dominate takeover filings. File 02 reports the commitments and does not report delivery against the charter’s 6-month and 12-month timeline. As of this review, 12 months from 5 November 2025 has passed. A delivery update was not cited.

### What “good” would have looked like

A usable pack for this reader would have included: one definition table; one statement that Cifas filings and UK Finance card cases are different series; one UK measurement gap; refund and restoration figures labelled with their actual denominators; draft regulatory examples kept inside their APP and mule scope; and a clear line between published control claims and evidence that those controls work.

---

## 5. Verdict per file

### `research/01-prevalence-trends.md` — REVISE

This is the strongest measurement note in the pack. It separates Cifas facility takeover, UK Finance card account takeover, remote-banking fraud, and the ONS survey. It records that an official cross-sector series and a Cifas loss total were not found. The main 2025 and first-half 2026 figures checked for this review are real. The conflicts section names the direction clash that a brief must keep.

It still needs revision because:

- Exact Cifas counts, the communications +38% figure, and the first-half telecoms share sit on `fraudscape.co.uk`, while the dated newsroom URLs give rounded totals and omit some of those splits.
- `fraudscape.co.uk` has no publication date on the page. Only the age figure is explicitly left undated.
- The conflicts section carries factual claims, including first-half unauthorised totals, with no URL and no date.
- The tag key omits LOW, and several HIGH tags are used for definitions and repeated official text as well as dated statistics.
- The note does not say that the Home Office call for evidence is closed.

Usable after those corrections as the scale section of the brief. The definition split should be kept.

### `research/02-detection-analytics.md` — REVISE

The file matches the defensive detection sub-topic. It uses regulator and industry sources, labels the partner foreword, scopes the FCA money-mule review, flags the pre-2024 NCSC and FCA pages, and says an independent UK accuracy study was not found. The CP26/38 signal list is in the consultation PDF, and the note keeps the APP and mule framing.

It still needs revision because:

- The Cifas definition is attached to the 12 March 2026 newsroom, which does not show that definition.
- Landing pages `[4]` and `[5]` are cited for figures and an explanation that sit in the PDFs, not on those pages.
- Several claims have a numbered source and no publication date on the claim. The source list itself has URLs and no dates.
- Voice biometrics is tagged HIGH, and the PDF caveat about declining telephone-banking use is omitted.
- The telecoms charter is described as committing networks to two-factor authentication before account transfers. The charter commits them to agree best practice, including that measure.
- Prevention rates for wider unauthorised and remote-banking fraud can be read as account-takeover detection performance.
- The note lists published controls. It does not tell an analytics leader which of those controls a credit or identity firm can actually observe, or how the controls fail on genuine customers.

Usable as a catalogue of published defender sources. Not usable as evidence that those controls work.

### `research/03-operational-response.md` — REVISE

This note covers the operational and customer-impact sub-topic with mostly official sources. The UK Finance, FCA, ONS, Ombudsman, PSR and legislation figures checked for this review are real. It records the volume conflict, the refund conflict, and the split between authorised and unauthorised remedies. It says a published UK rate for restoring access was not found, and that the Ombudsman report has no takeover split.

It still needs revision because:

- The Cifas definition is attached to the 12 March 2026 newsroom, which does not show that definition.
- The ONS 2.8 million figure, the FCA 1.5 million figure and the reimbursement rates are not labelled as wider than account takeover. File 01 is more careful with the ONS series.
- The victim-marker sentence says the markers stay on a credit report for 13 months. The DSAR page puts the 13-month period on the Cifas databases.
- The annual UK Finance PDF is dated 15 June 2026. That is the landing-page date.
- The six-month Cifas date omits the 5 August release line recorded by file 01.
- The Fraud Strategy call for evidence is described as planned. The call page is now closed, and no findings document is cited.
- Conflicts paragraphs have dates and no URLs.

Closest to a pass on source quality. Still short of the spec’s evidence rules, and not yet safe as the customer-impact section of the brief.

---

## Spot-check of cited URLs

I opened more than five cited URLs. The table records whether the page supports the claim the research file attached to it.

| # | URL | Claim attached in the research | Result |
| --- | --- | --- | --- |
| 1 | https://www.cifas.org.uk/newsroom/fraudscape2026 | File 01: more than 78,000 facility takeover cases in 2025, 18% of filings, up 6%; mobile phones, online retail and personal credit cards about 90%; SIM swaps up 38%. Newsroom, 12 March 2026. Files 02 and 03 also use this URL for the Cifas definition and the rounded 2025 volume. | **Partly supports.** Date, “more than 78,000”, 18%, 6%, the product share and SIM swaps up 38% are on the page. The page does not show 78,387, and it does not show the communications +38% figure. The page opened for this review does not carry the facility-takeover definition used by files 02 and 03. |
| 2 | https://www.fraudscape.co.uk/ | File 01: exact 78,387; communications +38%; first-half 39,878; telecoms −23% and 51%; age 61+ at 31%, up 10%. File 02: leading filing reasons. | **Supports the figures, with no date on the page.** The fact sheet shows 78,387, 18% and 6%, driven by the communications sector (+38%). The first-half section shows 39,878, telecoms −23% and 51%, retail +84% and cards +59%. The 2025 section shows ages 61+ at 31%, up 10%, and the leading filing reasons. The page mixes the annual report and the six-month update and prints no publication date. |
| 3 | https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update | Facility takeover definition; nearly 40,000 cases, up 5%; retail +84%; cards +59%; SIM swaps +402%. Files 01, 02 and 03. File 01 dates this 4 August 2026, released 5 August. File 03 dates it 4 August 2026. | **Supports the definition and the rounded figures.** The page defines facility (account) takeover. It says filings rose 5% to nearly 40,000, retail and plastic-card takeovers rose 84% and 59%, and SIM-swap cases rose 402%. It does not show 39,878 or the telecoms share. The newsroom date is 4 August 2026. The body says the update was released on 5 August. |
| 4 | https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Annual%20Fraud%20Report%202026.pdf | Card account takeover £37.8 million and 82,030 cases, both down 10%; definition as takeover of a genuine card account; remote banking £104.4 million and 37,646 cases; prevention £1.68 billion and £240.2 million. Files 01, 02 and 03. | **Supports.** The account-takeover table shows £37.8 million (−10%) and 82,030 cases (−10%), with 121,650 cases in 2023 and 90,919 in 2024. The definition is on the same page. Remote banking, mobile banking cases of 25,180, unauthorised totals, prevention rates, Intelligence Unit totals, and the voice-biometric sentence are in the PDF. The voice-biometric sentence includes a usage caveat the detection note omits. The partner foreword contains the behavioural and consortium lines. |
| 5 | https://www.ukfinance.org.uk/policy-and-guidance/reports/annual-fraud-report-2026 | File 02 cites this landing page with the PDF for the 2025 card account-takeover totals, dated 15 June 2026. | **Does not support the totals.** The page is dated 15 June 2026 and the PDF line is 12/06/2026. The page says criminals stole £1.28 billion through payment fraud in 2025. It does not state £37.8 million or 82,030 cases. |
| 6 | https://www.ukfinance.org.uk/system/files/2026-11/HalfYearFraudReport2026_November.pdf | No separate half-year card account-takeover line; card ID theft 44,110 cases, down 16%, and £29.6 million, up 7%; remote banking 21,905 cases, up 38%, and £56.2 million, up 15%; £151 million stopped, 73p in every £1. Files 01 and 02. | **Supports.** The card ID theft section gives the combined totals and says the category occurs through third-party applications or account takeover. No separate takeover table is in that section. Remote-banking totals, the £151 million prevention figure and 73p are in the PDF. The card-fraud decline is described as likely to reflect authentication, behavioural analytics and detection investment. |
| 7 | https://www.ukfinance.org.uk/policy-and-guidance/reports/half-year-fraud-report-2026 | File 02 cites this landing page with the half-year PDF for the £151 million and 73p figures, and for the card-fraud explanation. | **Does not support those claims.** The page is dated 25 November 2026 and the PDF line is 24/11/2026. The page says more than £800 million of unauthorised fraud was prevented and around 70p in every £1 was stopped. It does not state £151 million, 73p, or the card-fraud explanation. |
| 8 | https://www.ons.gov.uk/peoplepopulationandcommunity/crimeandjustice/bulletins/crimeinenglandandwales/yearendingjune2026 | 2.8 million bank and credit account fraud incidents, up 13%, year ending June 2026. Files 01 and 03. 22 October 2026. | **Supports the survey figure.** The bulletin says bank and credit account fraud rose 13% to 2.8 million incidents. The definition is wider than account takeover. File 01 says that. File 03 does not. |
| 9 | https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/crimeandjustice/datasets/crimeinenglandandwalesappendixtables/yearendingjune2026/appendixtablesyejun2026.xlsx | 86% refunded in full and 8% not refunded, for that fraud type. File 03. | **Supports.** Table C2, bank and credit account fraud, England and Wales, year ending June 2026: 86% refunded in full, 3% partially refunded, 8% not refunded at all, 3% not yet resolved. |
| 10 | https://www.fca.org.uk/publication/consultation/cp26-38.pdf | Device identifiers, IP addresses, geolocation and biometrics; red flags for behavioural-biometric change, credential change, and new devices or contact details; APP and money-mule scope; proposals only. File 02. | **Supports, inside the stated scope.** The draft onboarding examples list those digital profile indicators. APP monitoring examples include behavioural-biometric change. Money-mule indicators include online-banking credential change and new devices or contact details. The draft says firms should consider whether the guidance can also be applied to other fraud types. A separate risk-assessment passage mentions account takeover after data loss or cyber incidents. |
| 11 | https://www.fca.org.uk/publications/multi-firm-reviews/firms-use-national-fraud-database-money-mule-account-detection-tools | 13 firms; one real-time checker after onboarding; markers missed, once for more than two years; no automatic decline; money-mule scope. File 02. 23 January 2025. | **Supports.** Published 23 January 2025. The findings match the note. Scope is money mule account detection. |
| 12 | https://www.fca.org.uk/publication/financial-lives/fls-2024-fraud-scams-financial-promotions.pdf | 1.5 million UK adults, 2.8%; 73% recovered all the money, against 84% of card-fraud cases. File 03. May 2025. | **Supports the survey figures.** The pack is dated May 2025 and covers the 12 months to May 2024. The category is money taken in some other way involving personal details, other than card fraud. It is not an account-takeover series. |
| 13 | https://www.gov.uk/government/publications/fraud-sector-charter-telecommunications/fraud-sector-charter-telecommunications-accessible-version | Wider Cifas sharing, 12 banking fraud-prevention APIs, and two-factor authentication before account transfers. File 02. 5 November 2025. | **Partly supports.** Published 5 November 2025. Wider sharing, including through Cifas, and the 12 APIs are commitments on the page. Two-factor authentication appears as an example inside a commitment to agree and document best practice, with that best practice due within 12 months. |
| 14 | https://www.psr.org.uk/information-for-consumers/app-scams-reimbursement-dashboard/ | 89% of in-scope APP losses reimbursed from 7 October 2024 to 30 June 2026. File 03. Updated 11 December 2026. | **Supports.** The dashboard says 89% (£392.5 million) of money lost to in-scope APP scams was reimbursed over that period. This is an authorised-payment measure. |
| 15 | https://www.legislation.gov.uk/uksi/2017/752/regulation/76 | Unauthorised-payment refund by the end of the next business day, unless the provider suspects user fraud and notifies under the Proceeds of Crime Act. File 03. | **Supports.** Regulation 76(2) and 76(3) match the note. The page says the text is up to date as of 20 December 2026. The rule itself is older than 2024. |

### Other URLs opened while reviewing

These were not all needed for the five-URL minimum. They changed the verdicts above.

- https://www.cifas.org.uk/newsroom/fraudscape-2025-record-fraud-levels — supports over 74,000 facility takeover cases in 2024, up 76%. Dated 3 April 2025. The page also carries the facility-takeover definition.
- https://www.gov.uk/government/calls-for-evidence/unauthorised-fraud-in-the-uk/unauthorised-fraud-in-the-uk-call-for-evidence — supports the Home Office treatment of account takeover as a method, the repeated UK Finance unauthorised totals, and the update date 28 July 2026. The page is marked closed.
- https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release — supports £1.68 billion prevented, the “refund almost all cases” sentence, and the statement that a case is a card or account. Dated 15 June 2026.
- https://www.cifas.org.uk/insight/fraud-risk-focus-blog/rethinking-the-fight-against-fraud — supports about two million records, a match is not proof, and members cannot simply reject an application. Dated 18 November 2026.
- https://www.cifas.org.uk/fraud-prevention-community/external-threat-protect/national-fraud-database — supports about two million records, real-time sharing, and search via a credit reference agency. No publication date.
- https://www.ncsc.gov.uk/guidance/transaction-monitoring-for-online-services — supports customer and device profiles, false positives from simple rules, and training-data limits for machine learning. Published 2 March 2022.
- https://www.fca.org.uk/publications/multi-firm-reviews/anti-fraud-controls-complaint-handling-firms-focus-app-fraud — supports behavioural biometrics as a useful tool in some firms, and device monitoring. Published 7 November 2023; updated 3 December 2025, no content change.
- https://www.fca.org.uk/publications/consultation-papers/cp26-38-financial-crime-guide-updates — supports the consultation dates. The signal list is in the PDF.
- https://www.cifas.org.uk/pr — supports £30 for two years, extra checks, and possible delay to genuine applications. No publication date.
- https://www.cifas.org.uk/dsar — supports victim markers on credit reports, and a 13-month period on the Cifas databases. No publication date.
- https://www.fca.org.uk/consumers/fraudulent-payments — supports the refusal grounds, the 13-month claim window, and the next-business-day refund. Updated 15 May 2026.
- https://www.fca.org.uk/publication/finalised-guidance/fca-approach-payment-services-electronic-money-2017-november-2024.pdf — supports paragraph 8.192. November 2024, version 6.
- https://assets.publishing.service.gov.uk/media/6a4e55ae06e7256c331df7cb/FOS_Annual_Report_2025-26.pdf — supports 30,428 fraud and scam complaints, from 35,416. Ordered to be printed 9 July 2026.
- https://assets.publishing.service.gov.uk/media/69ae77ddc78869bf8eb8a509/fraud-strategy-web.pdf — supports a Fraud Victims Charter in Q2 2027 and a 2026 call for evidence on unauthorised fraud. March 2026.

---

## What the synthesiser should not carry forward unchanged

- Cifas facility-takeover filings and UK Finance card account-takeover cases as if they were one UK total.
- Rounded newsroom totals presented as the exact Cifas counts, unless the companion Fraudscape site is cited with the report date.
- UK Finance remote-banking or unauthorised-fraud totals as account-takeover counts.
- ONS bank and credit account fraud, or FCA Financial Lives personal-details fraud, as account-takeover prevalence or takeover refund rates.
- UK Finance “almost all” refunds as a measured takeover refund rate.
- Prevention rates of 70p or 73p in the £1 as account-takeover detection performance.
- The UK Finance voice-biometric sentence without the telephone-banking usage caveat.
- The partner foreword as a UK Finance statistical finding.
- CP26/38 examples as final guidance, or as takeover-specific rules.
- The telecoms charter as evidence that two-factor authentication before account transfers is already required.
- The DSAR page as saying victim markers stay on a credit report for 13 months, unless the wording is corrected to the Cifas database period.
- Any claim that an official UK account-takeover series, a Cifas takeover loss total, an independent detection hit rate, or a published access-restoration rate was found.

The research files stay as they are. This review is the critic record only.
