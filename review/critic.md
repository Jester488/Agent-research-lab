# Critic review: synthetic identity fraud research

Independent source check of `/research`, read against `SPEC.md`. The research files were not edited.

Review date: 19 December 2026 (Europe/London).

Audience assumed by the spec: a senior analytics leader in a UK credit and identity data business.

## Method

I read `SPEC.md` and all three research notes. I opened cited pages and PDFs and compared each claim with the wording on the source. Where a site blocked a direct fetch, I used a second retrieval path (search extract of the same URL, or an official mirror of the same document) and say so below.

Word counts below are `wc -w` on the whole file, including headings, tags and URLs.

| File | Words | Formal spec bar (400–700 words, 6+ sources, Conflicts section) |
| --- | --- | --- |
| `research/01-threat-landscape.md` | 687 | Meets the bar |
| `research/02-detection.md` | 685 | Meets the bar |
| `research/03-genai-impact.md` | 664 | Meets the bar |

Formal compliance is not the same as evidence quality. All three files still need revision before a brief treats them as settled.

---

## 1. Claims with missing, vague or unverifiable sources

### Across all three files

- Several load-bearing numbers sit on a different page from the URL attached to the sentence. The claim can still be true, but a reader who opens only the cited URL cannot verify it.
- Confidence tags often overstate the source. Vendor marketing, partner forewords and guest blogs are sometimes tagged HIGH, or tagged MEDIUM while the same document is treated as firm UK fact.
- “Not found” is used for figures that appear on sources the same file already cites.

### `01-threat-landscape.md`

- **Exact Cifas totals.** The note cites the Fraudscape 2026 newsroom for “242,003” identity-fraud filings and “444,993” National Fraud Database cases. That newsroom page says “over 242,000” and “more than 444,000”. The exact figures are on `https://www.fraudscape.co.uk/`, which the file uses only for a later trend sentence. The numbers check out on the companion site. The attached URL does not show them.
- **“Shared UK addresses age many credit files.”** Tagged MEDIUM and tied to the LexisNexis 12 June 2024 press release. That release describes “synthetic farms” and “synthetic factories” at shared addresses. It does not say those addresses “age many credit files”. The nurture story is there. This specific mechanism is not.
- **UK Finance card figures as a synthetic-identity trend.** The note reports third-party card application fraud down 17% to £16.1 million and 21,141 cases. Those figures are on the UK Finance 2026 report. The same report defines third-party application fraud as stolen or fake documents used to open a card account **in someone else’s name**. That is closer to impersonation than to a fabricated identity. Using the series as evidence of synthetic-identity direction needs that definition on the page.
- **Experian 42%.** The Experian–Cifas festive PDF does say synthetic fraud / AI-generated identities make up 42% of identity-fraud cases. The PDF does not give the sample, the case definition, or whether this is Experian application data rather than Cifas National Fraud Database filings. The note reports the share and tags it MEDIUM / commercial. It does not warn that the denominator is unspecified.
- **“The 60% figure: not found.”** This is wrong. The Payments Association article the file cites, dated 23 September 2025, says “synthetic fraud increasing 60% year-over-year to nearly a third of cases.” Experian’s Finextra post of 15 April 2025, used in the detection file, says a “60% increase in synthetic identity fraud cases in 2024” and “nearly a third (29%) of all identity fraud.” The primary Experian release behind those figures was not located in this review either, but the 60% claim is not absent from the cited material.
- **FiVerity $35 billion.** The Federal Reserve genAI PDF footnotes “2024 Synthetic Identity Fraud Report, FiVerity”. The blog post cited in the Conflicts section states the $35 billion estimate and does not name FiVerity. A reader of the cited blog cannot see the attribution. The PDF can.
- **Fed toolkit date.** The creation PDF does not carry “8 February 2022” on its face. That date is the toolkit press-release date, which the file also cites. Acceptable if read as the release date of the toolkit pack. It is not a date printed on the PDF.
- **ID-Pal “up to 80%” and “$23 billion by 2030”.** The Cifas-hosted guest post does use those figures and does say “According to reports”. The file correctly marks the primary source as not found. The post itself is a product pitch (ID-Pal ID-Detect and injection-attack detection).

### `02-detection.md`

- **LexisNexis “85% missed” and “over half … above 650”.** The hallmarks page does contain both figures. It shows no publication date. The file correctly tags this LOW / date not found. The underlying study design, sample and year are not on the page, so the figures cannot be checked beyond “LexisNexis says so”.
- **Equifax XGBoost.** The UK PDF describes known fraud outcomes, Equifax data and XGBoost via Ignite, for onboarding and existing books. The PDF shows no date. The file records that. The linked case-study page, dated 25 March 2026, is a thin product page. It does not restate the XGBoost method.
- **FCA CP26/38 good practice.** The consultation PDF does list a holistic customer view, behavioural profiling, fraud databases, and checks for synthetic or counterfeit documents. Those examples sit in the APP-fraud and money-mule onboarding section. The same chapter says firms should consider whether that guidance can also apply to other fraud types. The note presents the list as onboarding practice for this topic without that APP framing.
- **“Draft examples treat decline based only on historic markers as poor practice.”** The PDF does list, as poor practice, a blanket decline based only on historic markers in industry fraud databases. That example sits in the money-mule onboarding table. The note is directionally right and omits the mule framing.
- **TransUnion UK ebook tagged HIGH, then the same URL tagged MEDIUM.** The opening detection claim is tagged HIGH. Later recommendations from the same vendor ebook are tagged MEDIUM. The file’s own tag key says HIGH means a dated primary or official source. TransUnion is a vendor.
- **Experian identity-and-fraud notice tagged HIGH.** The notice, version 5, adopted 11 July 2024, does list application data, Cifas, National Hunter, credit-bureau data including the electoral register and search footprints, device data, leaked data and scores. It is a privacy notice about data use. It is not evidence that those inputs detect synthetic identities.

### `03-genai-impact.md`

- **UK Finance tagged HIGH.** The note says “UK Finance reports deepfakes … and synthetic identities plus selfie injections”. The wording is in the report. It sits in the BioCatch / Nasdaq Verafin foreword, not in UK Finance’s own fraud tables. File 01 tags the same foreword MEDIUM. File 02 calls it a partner foreword. File 03’s HIGH tag treats a vendor guest section as a UK Finance finding.
- **Opening paragraph is unsourced.** “Onboarding checks treat a matching document and face as proof that a real person is applying. Generative AI lowers the cost of faking both…” No URL, date or confidence tag.
- **Closing paragraph is labelled synthesis.** It recommends document, biometric, device and fraud-database signals together, plus extra evidence when a synthetic identity is suspected. GPG 45 supports extra evidence for a suspected synthetic identity. The rest is the author’s combination of earlier sources. Under the spec, each factual claim needs its own source.
- **FCA horizon scan.** The cited landing page does not contain the synthetic-identity sentence. That sentence is in the linked PDF, which the note does not cite. The claim and the “not a prediction or guidance” caveat are in the PDF. The URL on the claim is incomplete for verification.
- **NCSC Annual Review 2025.** The page supports AI deepfake video and audio, and falsified identity documents that can pass weak checks. It is about digital identity in general. It is not a synthetic-identity fraud study. HIGH is fair for “NCSC says this about identity checks”. It is weaker as evidence of UK synthetic-identity scale.
- **No UK count of deepfakes or AI-forged documents in Cifas filings.** The file correctly says this was not found. That leaves the core UK measurement question open.

---

## 2. Sources that look weak

Weak here means vendor marketing, undated pages, secondhand repetition, guest opinion, or a commercial campaign piece. Several of these sources are still useful if labelled as such. The problem is weight.

### Vendor or commercial

| Source | Used in | Why it is weak |
| --- | --- | --- |
| LexisNexis press release, 12 June 2024, and undated hallmarks page | 01, 02 | Sells screening. Loss and miss-rate figures have no public method. |
| Experian Finextra post, 15 April 2025 | 02 | Named vendor author. Finextra says the content is unedited external opinion. |
| Experian deepfake blog, July 2024 | 02 | Vendor recommendations (behavioural biometrics, device and email intelligence, machine learning). |
| Experian–Cifas festive PDF, November 2025 | 01 | Joint marketing report. The 42% figure has no method note. |
| TransUnion UK ebook, 25 September 2025 | 02 | Product guide. Its own “5 million UK synthetics” estimate is a model from one bank’s exposure rate. File 02 does not use that estimate, which is the right call. |
| TransUnion US newsroom, 17 September 2025 | 01, 02 | Vendor research used to sell a synthetic-fraud model. US public-record traits do not transfer cleanly to UK electoral-roll and bureau data. |
| Equifax UK PDF, undated, plus thin case study | 02 | Product one-pager. |
| Entrust 2025 and 2026 identity-fraud reports | 03 | Global vendor telemetry. Entrust says the data may not mirror the wider market. |
| iProov, 8 April 2026 | 03 | Vendor threat report from its own security operations data. |
| ID-Pal guest post on the Cifas site, 24 August 2026 | 01 | Product promotion. The 80% and $23 billion lines are attributed only to unnamed “reports”. |
| Jaywing guest blog on the UK Finance site, 23 May 2025 | 01, 02 | The page says the opinions are the author’s, not UK Finance’s. It also sells Jaywing’s Archetype product. |
| Cleafy guest blog on the UK Finance site, 10 November 2025 | 03 | Same guest-opinion disclaimer. Useful as a dissenting view. Not a UK Finance position. |
| BioCatch / Nasdaq Verafin foreword in the UK Finance 2026 report | 01, 02, 03 | Partner-authored. Files 01 and 02 label this better than file 03. |

### Undated or date-shifted

- Equifax synthetic-ID PDF: no date on the document.
- LexisNexis hallmarks page: no date on the page. A 2024 path and later promotion exist, but the page a reader opens is undated.
- Federal Reserve “How is a synthetic identity created?” PDF: no date on the PDF. The file uses the 8 February 2022 toolkit release date.
- Cifas six-month update: the newsroom stamp is 4 August 2026. The body says the update was “released today (5 August)”. Files 01 and 03 pick different dates. Both dates appear on the same page.
- UK Finance report landing page used by file 03: the page is dated 15 June 2026. The PDF download line says 12/06/2026. File 01 cites a PDF filename with `+` signs. That URL does resolve to the same report, but the public filename uses spaces and the word “Annual”.

### Secondhand

- Financial IT write-up of the Experian–Cifas report, 18 November 2025: trade-press repeat of the joint PDF. File 01 cites both. The PDF is the better source.
- Payments Association article, 23 September 2025: repeats £300 million and the 60% rise without a primary table. File 01 treats the loss figure as LOW, which is right, then says the 60% figure was not found.
- Federal Reserve $35 billion line: the Fed is repeating FiVerity. Boston Fed, 17 April 2025, also attributes the $35 billion figure to FiVerity. This is a US vendor estimate carried by official pages.
- Dark Reading, 19 September 2025: journalism about the TransUnion US release. Fine as a second view. Not independent measurement.

### Older than 2024, correctly flagged

- Cifas parliamentary written evidence, October 2023.
- Federal Reserve toolkit material, 8 February 2022.

These are still the clearest public descriptions of how synthetics are built. They should stay flagged.

### Stronger sources, with limits

- Cifas Fraudscape newsroom pages and `fraudscape.co.uk`: best UK volume series in the pack. They count identity fraud, not synthetics.
- UK Finance 2026 tables: official-style industry payment-fraud statistics. They are not a synthetic-identity series.
- FCA CP26/38 and the 2026 horizon scan: current UK regulatory text. The consultation is still open (closes 24 December 2026). The horizon scan says it is not guidance.
- DSIT GPG 45 version 1.0, updated 9 June 2026: official identity-checking method. It applies when trust-framework 1.0 comes into force.
- NCSC Annual Review 2025, 14 October 2025: official, and general.
- Fair4All Finance RM06, May 2024: practical UK lending guide, written for community lenders.
- Boston Fed, 17 April 2025, and the FedPayments genAI supplement, 18 November 2024: serious US public-sector explainers. Labelled US in the files.

---

## 3. Contradictions between the three research files

Each file has its own Conflicts section. The cross-file clashes below are the ones a synthesiser would otherwise blend into one sentence.

### What counts as the threat

- File 01 uses UK Finance third-party card application fraud (£16.1 million, 21,141 cases, down in 2025) inside a “Direction” conflict about synthetic identity. The UK Finance definition is a criminal opening a card account in someone else’s name, using stolen or fake documents.
- File 03 uses the same UK Finance report for deepfakes and selfie injections at account opening. That wording is real. It is in a partner foreword, and it is about bypassing ID checks, not about the card application-fraud table.
- File 01 says Cifas identity fraud is “stealing and using a person’s details”, so the 242,003 total includes stolen-identity cases. Files 01 and 03 both lean on that total as the UK backdrop. Neither file can turn it into a synthetic-identity count. File 01 says a separate Cifas synthetic total was not found. That remains the right limit.

### Direction of UK identity fraud

- Files 01 and 03 agree on the Cifas facts: identity fraud down 3% in 2025, then up 9% to nearly 130,000 cases in the first half of 2026.
- File 01 also sets those moves beside the UK Finance card application-fraud fall and the Experian 42% synthetic share, and says the series count different events. File 03 records the Cifas down-then-up move and stops there. A brief that uses only file 03 will miss the “different events” warning.

### Scale of synthetics inside UK identity fraud

These commercial figures are not reconciled across the pack:

| Figure | Where it appears | In the research files? |
| --- | --- | --- |
| Synthetic / AI-generated identities = 42% of identity-fraud cases | Experian–Cifas PDF, 18 November 2025 | File 01, MEDIUM |
| 60% rise in 2024, and nearly a third (29%) of identity fraud | Experian via Finextra, 15 April 2025 | The Finextra URL is in file 02. The 60% and 29% figures are not used. File 01 says 60% was not found. |
| Synthetic fraud up 60% year-on-year to nearly a third of cases | Payments Association, 23 September 2025 | File 01 mentions that the Association repeated a 60% rise, then says the figure was not found. |
| Up to 80% of new-account fraud; losses above $23 billion by 2030 | ID-Pal post on the Cifas site, 24 August 2026, citing unnamed reports | File 01, LOW, primary not found |
| About 3 million UK “Frankenstein” identities; about £4.2 billion by 2027 | LexisNexis, 12 June 2024 | File 01 uses the £4.2 billion estimate in Conflicts. The 3 million stock figure is not used. |
| As many as 5 million UK consumers may be synthetic creations | TransUnion UK ebook, 25 September 2025 | File 02 cites the ebook and does not use the 5 million figure. |

A reader cannot tell whether synthetics are about 29%, 42%, nearly a third, or most new-account fraud. The files never put 29% next to 42%.

### UK loss figures

- File 01 records the clash: Jaywing / UK Finance guest blog, “topped £300 million” in 2024; LexisNexis, about £4.2 billion by 2027; Payments Association repeats £300 million; official total not found.
- Files 02 and 03 do not carry a UK loss figure. That is consistent with “official total not found”, as long as the brief does not import £300 million or £4.2 billion as fact.
- File 01 tags the LexisNexis £4.2 billion figure LOW in Conflicts and uses the same LexisNexis page at MEDIUM for the nurture-and-cash-out story. The usage claims and the loss claim do not have the same evidential weight.

### Date of the Cifas six-month update

- File 01: 5 August 2026.
- File 03: 4 August 2026.
- The page shows both. The files should pick one rule and say which date they mean.

### Confidence on the same UK Finance foreword

- File 01: MEDIUM, guest foreword.
- File 02: MEDIUM, partner-authored.
- File 03: HIGH, “UK Finance reports”.

### Detection performance

- File 02 records a real conflict: LexisNexis says most synthetics in its study were missed by third-party models; Equifax, TransUnion UK and Experian describe dedicated scores and layered checks as usable. Independent UK accuracy study: not found.
- File 03 then says visual match is weaker proof and detection needs several signals together. That recommendation is plausible. File 02 shows there is no independent UK evidence on how well those layers work.

### When detection should happen

- File 02 says LexisNexis and TransUnion UK want application checks and later portfolio review, and that a UK Finance guest article says detection must continue after onboarding. It concludes the sources agree detection continues after application.
- File 01 uses LexisNexis for nurture-then-cash-out and does not discuss portfolio review.
- File 03 focuses on extra signals after a visual match at onboarding. It says little about sleeper accounts after the account is open.
- The Jaywing guest blog is the source file 02 uses for “beyond onboarding”. File 01 uses the same blog only for the £300 million loss line.

### Deepfakes as the main scaled threat

- File 03 records the clash: Cleafy guest post says mass deepfake pipelines are costly and scaled fraud relies more on malware and authentication bypass; UK Finance’s partner foreword, Cifas and vendor reports treat deepfakes and injection as live onboarding threats.
- Files 01 and 02 do not carry that clash. File 01 mentions selfie injections only in the UK Finance foreword sentence.

### Digital versus physical document fraud

- File 03 records Entrust’s move from 57% digital forgeries (2025 report, data to August 2024) to 35% digital and 47% physical (2026 report, September 2024 to September 2025). Both are global vendor figures.
- No other file uses a UK document-fraud split. File 03 correctly says a UK Cifas count of AI-forged documents was not found.

---

## 4. Gaps a fraud analytics leader would expect

The brief is for someone who has to measure, score and explain this risk on UK credit and identity data. The pack describes the threat and lists vendor techniques. It does not yet give that leader a measurement design.

### Measurement

- No official UK series for synthetic-identity cases or losses. File 01 says this. The brief needs it in the first paragraph, not only as a research aside.
- No agreed UK definition that separates fabricated identities, manipulated real identities, and impersonation of a living victim. Cifas “identity fraud” and UK Finance “third-party application fraud” both mix these.
- No explanation of how a credit-reference or identity-data firm would label a synthetic after the fact, given that many losses are booked as credit defaults. LexisNexis and TransUnion say misclassification happens. None of the files say how an analytics team would recode a book.
- No base rate a UK lender or bureau can use. The pack has 29%, 42%, “nearly a third”, 3 million, 5 million, $3.3 billion US exposure, and £300 million / £4.2 billion UK loss claims, with no preferred estimate and no statement that none of these is official.

### Data a UK shop actually holds

- File 02 lists Cifas, National Hunter, internal lists, velocity, bureau scores, electoral roll, search footprints, device, email and leaked data. It does not say which of those inputs are usable under UK bureau and fraud-prevention rules, or which need a permissible purpose.
- National Hunter is described only as part of a screening list. Fair4All’s own guide says Hunter flags discrepancies between a current application and earlier applications, such as address history or income. That discrepancy signal is central to synthetic “credit building” and is barely used.
- Cifas Protective Registration, deceased flags, and mortality data appear in source notices and barely appear in the notes.
- No treatment of thin-file genuine applicants: recent arrivals, young adults, people absent from the electoral roll. Fair4All RM06 discusses these false-positive risks. File 02 cites RM06 for screening limits and leaves the customer-harm side out.
- US signals (no relatives, no vehicle record, no voter registration) are reported from TransUnion. The files do not say which UK equivalents exist, or how missing UK bureau history differs from a synthetic.

### Model and operations

- No independent UK hit rate, false-positive rate, or review-capacity figure. File 02 says the independent study was not found. A leader still needs the operating questions: referral rate, investigator yield, and the cost of challenging a thin file.
- No label delay. Synthetics can sit for months. Training on “known fraud outcomes”, as the Equifax PDF describes, needs a note on how late and how incomplete those labels are.
- No split between acquisition scores and back-book or collections surveillance, beyond vendor slogans. Bust-out timing, limit increases and sudden multi-lender demand are the analytic events. They are not specified.
- Graph and linkage analytics are only hinted at (shared address, shared email or phone). There is no method, and no warning about household false positives.
- No model-risk treatment: vendor score opacity, override policy, and the FCA consultation’s own warning against relying on machine-learning tools that staff do not understand.

### Products and channels

- Little on where UK synthetics cash out by product: personal loans, credit cards, motor finance, BNPL, telecom handsets, savings accounts used to hold funds. Cifas and Experian both point at bank accounts and savings. The notes stay general.
- First-party fraud and money-mule accounts are adjacent and rising in the Cifas data. The files mention mule use of synthetic accounts (Fed supplement) and do not say how analytics should separate a mule, a synthetic, and a false application.
- Telecom and SIM-swap growth is in the Cifas updates. It is not connected to identity analytics, even though phone numbers are an identity attribute.

### Identity verification after generative AI

- File 03 covers deepfakes, injection and document forgery at a high level. It does not say what an analytics team should log from an IDV vendor: injection result, document-forensics result, device, retry count, and mismatch with bureau identity.
- No UK operational standard for injection-attack detection is cited. iProov mentions NIST and CEN documents. Those are unused, and they are not UK bureau standards anyway.
- GPG 45 is cited for extra evidence when a synthetic is suspected. The note does not say that GPG 45 version 1.0 is not yet the in-force method for every firm.

### Governance

- Missing: UK GDPR and automated-decision constraints, fair treatment of customers declined on a synthetic score, and the difference between a Cifas match and a proven fraud. Files 02 and the Cifas source both say a match is not proof. The operating rule is not drawn out.
- Missing: Failure to Prevent Fraud, JMLSG identity guidance, and how synthetic identity sits beside APP reimbursement. The Payments Association article mentions the failure-to-prevent offence. The research notes do not use it.
- FCA CP26/38 is still a consultation. Any brief written after 24 December 2026 should say whether the text is still draft.

### What “good” would have looked like

A usable pack for this reader would have included: one definition table; one UK measurement gap statement; a short list of candidate features with known false-positive risks; a statement that vendor miss-rates are unaudited; and a clear split between onboarding IDV failure and later credit bust-out.

---

## 5. Verdict per file

### `research/01-threat-landscape.md` — REVISE

The file does the hard part of the spec in several places. It flags pre-2024 sources. It says a Cifas synthetic-identity total and an official UK loss total were not found. It records the clash between £300 million, £4.2 billion and the missing official figure. It warns that Cifas identity fraud includes stolen identities. The Cifas volume figures are real.

It still needs revision because:

- It says the 60% figure was not found, while a source it cites contains that figure, and a source used by file 02 contains it too.
- Exact Cifas counts are pinned to a newsroom URL that only gives rounded totals.
- UK Finance third-party application fraud is used as a direction signal for synthetic identity without the report’s “someone else’s name” definition.
- The Experian 42% share is reported without the missing method and without the competing 29% / “nearly a third” figures.
- “Shared UK addresses age many credit files” over-reads the LexisNexis release.
- Commercial scale claims (29%, 42%, 80%, 3 million, 5 million) are not collected in one conflict note.

Usable after those corrections. Not usable as the sole scale section of the brief.

### `research/02-detection.md` — REVISE

The file matches the sub-topic. It covers UK screening practice, bureau and device data, vendor models, and the FCA consultation. It records that an independent UK accuracy study was not found, and that a Cifas match is not proof. Fair4All RM06, the Experian data-use notice, Cifas, and CP26/38 are the right kind of UK sources.

It still needs revision because:

- Most technique claims come from vendors selling the technique.
- Two important performance claims (Equifax method date, LexisNexis 85% miss rate) are undated.
- The same TransUnion ebook is tagged HIGH and MEDIUM.
- FCA good-practice examples are lifted from an APP and money-mule section without that scope note.
- The Finextra Experian source is used for the “no victim watching the file” point, while the same page’s 60% and 29% figures are ignored.
- The note describes tools in use. It does not tell an analytics leader how those tools fail on thin files, how labels arrive late, or what a review queue would look like.

Usable as a catalogue of claimed controls. Not usable as evidence that those controls work.

### `research/03-genai-impact.md` — REVISE

This is the strongest of the three on official UK sources. Cifas, NCSC, the FCA horizon scan, GPG 45 and CP26/38 are relevant and mostly accurately quoted. The file flags that a UK count of deepfake or AI-forged documents inside Cifas filings was not found. It records three real conflicts: deepfakes versus scaled fraud, Entrust’s changing digital-forgery share, and the Cifas down-then-up identity-fraud move. It labels Entrust and iProov as vendor data and repeats Entrust’s market-coverage caveat.

It still needs revision because:

- The UK Finance deepfake and selfie-injection lines are tagged HIGH even though they come from a partner foreword. Files 01 and 02 are more careful with the same report.
- The opening and the closing “what this means” paragraph carry claims without a source URL on each claim.
- The FCA horizon-scan claim is attached to a landing page that does not contain the quoted finding.
- The six-month Cifas date does not match file 01.
- Global vendor telemetry is clearly labelled, but it still dominates the quantitative picture, because the UK quantitative picture is missing. The note says that. A leader can over-read the Entrust and iProov percentages unless the brief keeps them in a “global vendor” box.
- Detection implications stop at “use more signals”. They do not connect to file 02’s finding that independent UK detection performance was not found.

Closest to a pass. Still short of the spec’s evidence rules.

---

## Spot-check of cited URLs

I opened more than five cited URLs. The table records whether the page supports the claim the research file attached to it.

| # | URL | Claim attached in the research | Result |
| --- | --- | --- | --- |
| 1 | https://www.cifas.org.uk/newsroom/fraudscape2026 | Cifas, 12 March 2026: AI helps create synthetic identities quickly; 242,003 identity-fraud cases; 54% of 444,993 NFD cases; identity fraud down 3% in 2025 because of a shift toward account takeover. Files 01 and 03. | **Partly supports.** Date, 54%, the 3% fall, the account-takeover explanation, and AI-enabled synthetic identities “at speed and scale” are on the page. The page says “over 242,000” and “more than 444,000”. The exact 242,003 and 444,993 figures are on https://www.fraudscape.co.uk/, not on this newsroom URL. |
| 2 | https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update | Identity fraud up 9% to nearly 130,000 in the first half of 2026; growing concern about synthetic identities and manipulated documents. File 01 dates this 5 August 2026. File 03 dates it 4 August 2026. | **Supports the figures.** The page says identity fraud rose 9% to nearly 130,000 cases, and that intelligence shows growing concern about synthetic identities, AI-enabled impersonation and digitally manipulated documentation. The newsroom date is 4 August 2026. The body says the update was released on 5 August. Both research dates have a basis. They do not match each other. |
| 3 | https://lexisnexisrisk.com/en-gb/business-services/press-room/2024/synthetics | Nurture, then loans, cards, vehicle finance or BNPL with no intent to repay; losses can look like credit defaults; about £4.2 billion by 2027; shared UK addresses age many credit files. File 01, 12 June 2024. | **Mostly supports.** Date, nurture, product cash-out, and the £4.2 billion estimate are on the page. The page describes shared-address “farms” and “factories”. It does not say those addresses “age many credit files”. This is vendor research. |
| 4 | https://newsroom.transunion.com/transunion-research-highlights-power-of-public-data-in-uncovering-33b-synthetic-identity-threat/ | US lenders faced more than $3.3 billion of synthetic-identity exposure in the year ending 2024. Missing relatives or vehicle records in 30–50% of synthetics; those traits alone cannot confirm authenticity. Files 01 and 02, 17 September 2025. | **Supports.** The page states the $3.3 billion US exposure, the 30–50% trait rates, and that living characteristics alone cannot confirm authenticity. US vendor source, as labelled. |
| 5 | https://www.experian.co.uk/content/dam/marketing/uki/uk/en/pdf/Experian-CIFAS-joint-report-Christmas-campaign-V3.pdf | Experian analysis published with Cifas: synthetic fraud and AI-generated identities were 42% of identity-fraud cases. File 01, 18 November 2025, MEDIUM, commercial. | **Supports the quoted share, with a weak method.** The PDF says identity fraud “has risen by 9.2% in the last three years” and “synthetic fraud/AI generated identities now making up 42% of all cases.” A later page says this “now accounts for 42% of all identity fraud cases.” No sample, period definition beyond “Experian analysis”, or audit trail is given. The PDF is a festive campaign report. The 18 November 2025 date is on the Financial IT write-up, not printed as a clear date line in the PDF extract I read. |
| 6 | https://thepaymentsassociation.org/article/synthetic-id-fraud-payments-invisible-enemy/ | The Association repeated £300 million and a 60% rise. File 01 then says “The 60% figure: not found.” Dated 23 September 2025. | **Supports the repetition, and contradicts the “not found” line.** The article says UK losses exceeded £300 million in 2024, and that synthetic fraud increased 60% year-over-year to nearly a third of cases. No primary table is given. File 01 is right to treat this as a weak secondary source. It is wrong to say the 60% figure was not found. |
| 7 | https://www.ukfinance.org.uk/system/files/2026-06/UK+Finance+Fraud+Report+2026.pdf | Card third-party application fraud down 17% to £16.1 million and down 13% to 21,141 cases in 2025. Guest or partner foreword: synthetic identities and selfie injections bypass ID checks; behavioural and consortium data support earlier detection. Files 01 and 02. | **Supports the numbers and the foreword quotes.** The third-party application table shows £16.1 million (−17%) and 21,141 cases (−13%). The same section defines that fraud as stolen or fake documents used to open a card account in someone else’s name. The deepfake, synthetic-identity, selfie-injection, behavioural and consortium lines are in the BioCatch / Nasdaq Verafin foreword. File 03 cites the report landing page, which does not itself contain these lines. |
| 8 | https://www.entrust.com/company/newsroom/deepfakes-social-engineering-and-injection-attacks-on-the-rise | Deepfakes about one in five biometric fraud attempts; deepfaked selfies up 58%; injection attacks up 40%; digital forgeries 35% of document fraud; physical counterfeits 47%; September 2024 to September 2025. File 03, 18 November 2025. | **Supports.** The release is dated 18 November 2025 and contains those figures. The methodology note says the data covers September 2024 to September 2025 and might not mirror wider market trends. Global vendor telemetry, as labelled. |
| 9 | https://www.fca.org.uk/publications/consultation-papers/cp26-38-financial-crime-guide-updates | CP26/38, opened 23 October 2026, closes 24 December 2026, proposes a warning that digital identification can be abused by deepfakes, synthetic identities and AI-enabled spoofing. File 03. File 02 cites the PDF for onboarding good practice. | **Landing page supports dates and the fact of a consultation. The warning and the good-practice list are in the PDF**, https://www.fca.org.uk/publication/consultation/cp26-38.pdf. The draft fallacy reads: digital identification is not foolproof, and firms should consider deepfakes, synthetic identities and AI-enabled spoofing. This is still a proposal. |
| 10 | https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release | GPG 45 version 1.0: synthetics can be fully fictional or partly genuine; fake attributes can be made with AI; a suspected synthetic may need a higher evidence score or more evidence. Updated 9 June 2026. Applies when trust-framework 1.0 comes into force. File 03. | **Supports.** The page states the fictional / partly genuine definition, AI as one way to make fake attributes, and that a suspected synthetic identity might need a higher validity score or more evidence. It also states that version 1.0 is valid from the date trust-framework 1.0 comes into force. |

### Other URLs opened while reviewing

These were not all needed for the five-URL minimum. They changed the verdicts above.

- https://www.fraudscape.co.uk/ — contains 242,003 identity-fraud cases, 444,993 NFD cases, and the line that synthetic-identity use is becoming industrialised.
- https://www.finextra.com/blogposting/28289/ai-driven-synthetic-fraud-a-growing-threat-to-uk-financial-institutions — supports file 02’s “no real victim watches the credit file” claim. Also states the 60% rise and 29% share that file 01 says were not found.
- https://fedpaymentsimprovement.org/wp-content/uploads/how-is-a-synthetic-identity-created.pdf — supports the three US creation methods and the point that a declined application can still create a credit file.
- https://fedpaymentsimprovement.org/wp-content/uploads/sif-toolkit-genai.pdf — supports stolen-data creation, GenAI recombination, retry after rejection, limit-raising, and use of accounts for fraud, scams and money laundering. Footnotes FiVerity for the $35 billion 2023 estimate.
- https://www.bostonfed.org/news-and-events/news/2025/04/synthetic-identity-fraud-financial-fraud-expanding-because-of-generative-artificial-intelligence.aspx — supports the US pattern of opening accounts, behaving normally, then taking loans that will not be repaid. Dated 17 April 2025.
- https://www.cifas.org.uk/insight/fraud-risk-focus-blog/synthetic-id-rewritten-rules-of-fraud-financial-crime — supports file 01’s statement that the post cites “reports” for up to 80% of new-account fraud and more than $23 billion by 2030, with no primary source named. Dated 24 August 2026.
- https://www.ukfinance.org.uk/news-and-insight/blog/why-synthetic-identity-fraud-detection-must-go-beyond-onboarding — supports the £300 million 2024 line and the “beyond onboarding” argument. Guest opinion, 23 May 2025.
- https://www.transunion.co.uk/content/dam/transunion/gb/business/collateral/ebook/transunion-synthethic-identity-fraud-guide.pdf — supports file 02’s definition and recommended checks. TransUnion insights listing dates the ebook 25 September 2025.
- https://fair4allfinance.org.uk/wp-content/uploads/2024/10/RM06-Customer-Verification-and-Fraud-Prevention.pdf — supports Cifas, National Hunter, internal lists, velocity checks, bureau fraud scores, and the point that screening misses first-time fraud. May 2024.
- https://www.experian.co.uk/crain/idf-information-notice — supports the data-input list. Adopted 11 July 2024.
- https://www.cifas.org.uk/insight/fraud-risk-focus-blog/rethinking-the-fight-against-fraud — supports “about two million records”, “a match is not proof”, and “members cannot simply reject”. Dated 18 November 2026.
- https://assets.equifax.com/assets/unitedkingdom/reduce_fraud_synthetic_id.pdf — supports the XGBoost / known-outcomes description. No date on the PDF.
- https://lexisnexisrisk.com/en-gb/business-services/insights-resources/seven-signs-for-spotting-synthetic-identities — supports 85% missed by third-party models and over half with scores above 650. No date on the page.
- https://www.ncsc.gov.uk/collection/ncsc-annual-review-2025/chapter-03-keeping-pace-with-evolving-technology/the-future-of-digital-identity — supports the deepfake and falsified-document sentences. Published 14 October 2025.
- https://www.iproov.com/press/iproov-issues-annual-threat-intelligence-report — supports the 1,151% and 741% iOS injection figures. Dated 8 April 2026.
- https://www.fca.org.uk/publication/corporate/emerging-technology-horizon-scan-2026.pdf — contains the GenAI / synthetic-identity sentence and the statement that the scan is not predictions or guidance. The landing page cited by file 03 does not contain that sentence.
- https://committees.parliament.uk/writtenevidence/125691/html/ — direct fetch returned 403. A search extract of the same URL supports the Cifas definition (real and fake credentials, including a real National Insurance number with fake details) and an October 2023 date. I could not re-read the live page in the browser during this review.

---

## What the synthesiser should not carry forward unchanged

- Any single UK synthetic-identity percentage or loss total.
- Cifas identity-fraud counts as if they were synthetic-identity counts.
- UK Finance third-party card application fraud as if it were a synthetic-identity series.
- Vendor miss rates, “farms”, and stock estimates (3 million, 5 million) as measured UK facts.
- The UK Finance partner-foreword lines as if they were UK Finance statistical findings.
- Entrust or iProov percentages as UK market rates.
- File 01’s statement that the 60% figure was not found.

The research files stay as they are. This review is the critic record only.
