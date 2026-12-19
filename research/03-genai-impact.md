# Generative AI impact: deepfakes, document forgery, and ID verification

Researcher 3. UK credit and identity analytics. Sources checked 19 December 2026.

## Why this matters

Onboarding checks treat a matching document and face as proof that a real person is applying. Generative AI lowers the cost of faking both, so analytics need extra signals after a visual match.

## Findings

Identity fraud stayed the largest UK filing type. Cifas recorded more than 242,000 identity-fraud cases in 2025, 54% of National Fraud Database cases. [HIGH] UK. Cifas, 12 March 2026. https://www.cifas.org.uk/newsroom/fraudscape2026

Cifas states that AI and generative tools let criminals create convincing impersonations, fake documents and synthetic identities at speed and scale. [HIGH] UK. Same source and date.

In the first half of 2026, identity fraud rose 9% to nearly 130,000 cases. Cifas intelligence flags synthetic identities, AI-enabled impersonation and digitally manipulated documents. [HIGH] UK. Cifas, 4 August 2026. https://www.cifas.org.uk/newsroom/fraudscape-2026-6-month-update

The NCSC reports attackers using AI for deepfake video and audio impersonation, and for falsified identity documents that can pass weak checks. [HIGH] UK. NCSC, 14 October 2025. https://www.ncsc.gov.uk/collection/ncsc-annual-review-2025/chapter-03-keeping-pace-with-evolving-technology/the-future-of-digital-identity

UK Finance reports deepfakes used during account openings, and synthetic identities plus “selfie injections” used to bypass ID checks. [HIGH] UK. UK Finance, 15 June 2026. https://www.ukfinance.org.uk/policy-and-guidance/reports/annual-fraud-report-2026

The FCA states generative AI can help create synthetic identities, convincing images to match stolen documents, and automated credit applications that support synthetic accounts. [MEDIUM] UK. FCA, 10 June 2026. The FCA says this scan is not a prediction or guidance. https://www.fca.org.uk/publications/corporate-documents/emerging-technology-horizon-scan-2026

DSIT’s GPG 45 version 1.0 says synthetic identities can be fully fictional or partly genuine, and fake attributes can be made with artificial intelligence. A suspected synthetic identity may need a higher evidence score or more evidence. [HIGH] UK. GOV.UK, updated 9 June 2026. This version applies when trust-framework 1.0 comes into force. https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release

FCA consultation CP26/38 proposes warning firms that digital identification can be abused by deepfakes, synthetic identities and AI-enabled spoofing. [HIGH] that this is the proposal. UK. FCA, 23 October 2026. Consultation closes 24 December 2026. https://www.fca.org.uk/publications/consultation-papers/cp26-38-financial-crime-guide-updates

Global vendor telemetry, labelled global: Entrust linked deepfakes to about one in five biometric fraud attempts, with deepfaked selfies up 58% and injection attacks up 40%, for September 2024 to September 2025. Digital forgeries were 35% of document fraud; physical counterfeits were 47%. [MEDIUM] Entrust, 18 November 2025. Entrust says the data may not mirror the wider market. https://www.entrust.com/company/newsroom/deepfakes-social-engineering-and-injection-attacks-on-the-rise

iProov reported iOS injection attacks up 1,151% in the second half of 2025 versus the same period in 2024, and a 741% full-year rise. [MEDIUM] global vendor data. iProov, 8 April 2026. https://www.iproov.com/press/iproov-issues-annual-threat-intelligence-report

A dated UK count of deepfake or AI-forged documents inside Cifas identity-fraud filings: not found.

## Conflicts

**How far deepfakes drive mass fraud.** A guest post on the UK Finance site says deepfakes matter in high-value targeted attacks, while mass deepfake pipelines are costly, so scaled fraud relies more on malware and authentication bypass. [MEDIUM] UK host; author’s views, not UK Finance’s. 10 November 2025. https://www.ukfinance.org.uk/news-and-insight/blog/ai-and-future-fraud-evolution-not-revolution UK Finance’s 2026 report and Cifas describe deepfakes and AI impersonation as live onboarding threats. Vendor reports record large volumes of deepfake and injection attempts.

**Share of digital document fraud.** Entrust’s 2025 report said digital forgeries reached 57% of document fraud. [MEDIUM] global. Entrust, 19 November 2024. https://www.entrust.com/company/newsroom/deepfake-attacks-strike-every-five-minutes-amid-244-surge-in-digital-document-forgeries The 2026 report put digital forgeries at 35% and physical counterfeits at 47%. [MEDIUM] global. Entrust, 18 November 2025. Same Entrust caveat on market coverage.

**Direction of UK identity-fraud filings.** Cifas reported identity fraud down 3% in 2025 and linked the fall to a shift toward account takeover. [HIGH] UK. Cifas, 12 March 2026. Cifas later reported identity fraud up 9% in the first half of 2026. [HIGH] UK. Cifas, 4 August 2026.

## What this means for detection analytics

Visual quality of a document or selfie is a weaker proof of authenticity. Detection needs document, biometric, device and fraud-database signals together, plus extra evidence when a synthetic identity is suspected. This paragraph is a synthesis of the sources above.
