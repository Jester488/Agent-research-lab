# Detection approaches: synthetic identity fraud

Researcher [2: Detection]. Data, analytics and models for synthetic-identity detection. UK focus.

**Tags.** HIGH: dated primary or official source. MEDIUM: vendor, industry guide, partner section, or unfinished consultation. LOW: publication date not found. US sources labelled.

## Why detection is hard

Synthetic identities mix real and fabricated details. Once a credit profile exists, ordinary checks can treat the identity as legitimate. [HIGH] TransUnion UK, 25 September 2025. https://www.transunion.co.uk/content/dam/transunion/gb/business/collateral/ebook/transunion-synthethic-identity-fraud-guide.pdf (UK)

Usually no real victim watches the credit file, so the account can stay unnoticed. [MEDIUM] Experian UKI via Finextra, 15 April 2025. https://www.finextra.com/blogposting/28289/ai-driven-synthetic-fraud-a-growing-threat-to-uk-financial-institutions (UK; vendor author)

## Data used in the UK

UK lending uses Cifas screening, National Hunter matching, internal fraud lists, velocity checks, and credit-reference fraud scores. Screening misses first-time fraud, so good practice pairs it with predictive scores and investigation. [MEDIUM] Fair4All Finance RM06, May 2024. https://fair4allfinance.org.uk/wp-content/uploads/2024/10/RM06-Customer-Verification-and-Fraud-Prevention.pdf (UK)

Experian identity and fraud services use application data, Cifas and National Hunter, credit-bureau data including the electoral register and search footprints, device data, leaked data, and scores. [HIGH] Experian, 11 July 2024. https://www.experian.co.uk/crain/idf-information-notice (UK)

Cifas says its National Fraud Database holds about two million records. A match is not proof, and members must not simply reject because a name appears. [HIGH] Cifas, 18 November 2026. https://www.cifas.org.uk/insight/fraud-risk-focus-blog/rethinking-the-fight-against-fraud (UK)

UK screening also looks for missing electoral-roll records, missing family links, and clusters of similar identities at one address. [MEDIUM] LexisNexis, 12 June 2024. https://lexisnexisrisk.com/en-gb/business-services/press-room/2024/synthetics (UK; vendor)

## Models and analytics

Equifax UK describes XGBoost models on known fraud outcomes and Equifax data, for onboarding and existing books. [LOW] PDF date not found. https://assets.equifax.com/assets/unitedkingdom/reduce_fraud_synthetic_id.pdf (UK; vendor). Matching case study dated 25 March 2026: https://www.equifax.co.uk/business/resources/-/asset/case-study/ignite-reduce-fraud/

Experian UK recommends behavioural biometrics, device and email intelligence, and machine learning. New applicant-data combinations are described as a synthetic-identity signal. [MEDIUM] Experian UK, July 2024. https://www.experian.co.uk/blogs/latest-thinking/fraud-prevention/restore-customer-trust-in-the-deepfake-era/ (UK; vendor)

TransUnion UK recommends confirming identity existence and sources, back-book screening, device intelligence, email and mobile links, and credit-line activity. [MEDIUM] TransUnion UK, 25 September 2025, URL above (UK; vendor)

FCA CP26/38, opened 23 October 2026, lists holistic view, behavioural profiling, fraud databases, and synthetic-document checks as good onboarding practice. These are proposals. [MEDIUM] https://www.fca.org.uk/publication/consultation/cp26-38.pdf (UK)

A partner foreword in UK Finance’s 2026 report says behavioural and consortium data support earlier detection, and that technology alone is not enough. [MEDIUM] UK Finance, 15 June 2026. https://www.ukfinance.org.uk/system/files/2026-06/UK+Finance+Fraud+Report+2026.pdf (UK; partner-authored)

The US Federal Reserve says AI can help check that a person is real and generate fraud scenarios to improve model scores. [HIGH] FedPayments Improvement, 18 November 2024. https://fedpaymentsimprovement.org/news/blog/artificial-intelligence-insights-added-to-synthetic-identity-fraud-mitigation-toolkit/ (US)

US TransUnion research finds missing relatives or vehicle records in 30–50% of synthetics in its analysis, and says those traits alone cannot confirm authenticity. [MEDIUM] TransUnion, 17 September 2025. https://newsroom.transunion.com/transunion-research-highlights-power-of-public-data-in-uncovering-33b-synthetic-identity-threat/ (US; vendor)

LexisNexis reports that 85% of synthetics in its study were missed by third-party models, and that over half had credit scores above 650. [LOW] Date not found. https://lexisnexisrisk.com/en-gb/business-services/insights-resources/seven-signs-for-spotting-synthetic-identities (UK; vendor)

## Conflicts

**Model performance.** LexisNexis reports that most synthetics in its study were missed by third-party models (date not found). Equifax UK (PDF date not found; case study 25 March 2026), TransUnion UK (25 September 2025) and Experian UK (July 2024) describe dedicated scores and layered checks as usable. Both views are recorded. Independent UK accuracy study: not found.

**When to detect.** LexisNexis (12 June 2024) and TransUnion UK (25 September 2025) recommend application checks and later portfolio review. A guest article on the UK Finance site says detection must continue after onboarding. https://www.ukfinance.org.uk/news-and-insight/blog/why-synthetic-identity-fraud-detection-must-go-beyond-onboarding (UK; 23 May 2025; guest opinion). Emphasis differs. Sources agree detection continues after application.

**Extra data.** TransUnion US (17 September 2025) treats missing life records as useful signals. Dark Reading quotes TransUnion’s Brad Daughdrill: more data helps and is still not entirely sufficient, because criminals also collect more data. [MEDIUM] Dark Reading, 19 September 2025. https://www.darkreading.com/cybersecurity-operations/synthetic-identities-finance-lending-sector (US)

**Shared databases.** Fair4All Finance (May 2024) treats Cifas screening as useful and still needing investigation. Cifas (18 November 2026) says a match is not proof. FCA CP26/38 (23 October 2026) lists fraud-database use as good practice, and draft examples treat decline based only on historic markers as poor practice.
