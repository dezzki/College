# CRAM SHEET (3 pages · print it · keep it in front of you)
# Simple English · numbers, traps, one-line answers

## 1. NUMBERS — cover the right side and recite

| Topic | Numbers |
|---|---|
| GDPR | Regulation 2016/679 · in force **25 May 2018** · replaces Directive 95/46/EC · **99 articles, 11 chapters, 173 recitals** · 7 principles · 6 lawful bases · 10 special-category conditions · 8 rights · 7 DPIA steps · breach notice **72 hours** · child **16** · records exemption **250 employees** · fine **€20m or 4%** |
| Crypto | AES **128/192/256** · SHA-2/SHA-3 **224–512** · RSA **2048** · DSA **2048** · ECDSA **224** · FIPS 140-2 **4 levels** · certificates **X.509** |
| Anonymization | Sweeney **83%** (book) · 87% (original paper) · ε about **1** · δ ≤ **1/n** or **2⁻³⁰** · noise scale = **sensitivity/ε** · Gaussian grows with **√k**, Laplace with **k** |
| DPDP 2023 | Act **22 of 2023** (11 Aug 2023) · Rules 13 Jan 2025 · in force **13 Nov 2025** · consent managers **13 Nov 2026** · main duties **13 May 2027** · child **18** · 4 rights · **₹250 / 200 / 200 / 150 / 50 crore** · principal ₹10,000 |
| Puttaswamy | **2017** · **9 judges** · Articles **14, 19, 21** · legality, legitimate aim, proportionality |
| History | HEW **1973** (5 principles) · OECD **1980** (8) · Warren & Brandeis **1890** · Prosser **1960** (4 torts) |
| Evidence to quote | 3 of 4 melanoma apps wrong by **30%+** · census re-identification **38%** (72% small areas) · Cochrane **2013** screening may harm |

## 2. TEN TRAPS — say one of these and you lose the point

1. Privacy is not security. Security protects data; privacy also judges **allowed** use.
2. Encryption, hashing and pseudonymization are **not** anonymization.
3. k-anonymity hides identity, not attributes. Differential privacy protects people, not groups.
4. Consent is **one of six** GDPR bases, not the only one.
5. A recital is not an article. A directive is not a regulation.
6. ISO **29100** = framework · **29151** = controls · **27701** = certifiable PIMS · **20889** = de-identification vocabulary.
7. NIST **Privacy** Framework = Identify, Protect, **Control, Inform, Respond**.
8. GDPR has **no real** right to explanation of an algorithm.
9. DPDP has **no** portability, no objection right, no compensation to individuals.
10. Sensitivity depends on context — a names list is sensitive for police staff but not for a public meeting.

## 3. ONE-LINE ANSWERS (the 30 most likely questions)

| Question | Answer |
|---|---|
| Define data privacy | A person's right to control what data about them is collected, by whom, why, and to whom it is shared |
| Privacy vs security | Privacy decides **whether and why**; security protects **how** |
| Privacy vs anonymity | Privacy: identity known, fact hidden. Anonymity: fact known, identity hidden |
| Privacy vs utility | Stronger privacy usually means less useful data; good design reduces the conflict |
| PII | Data that can distinguish or trace a person, or is linked/linkable to them |
| Sensitive PII | SSN, DOB, biometrics, medical, financial, passport, criminal record |
| EI / QI / SD | Direct identifiers / public indirect identifiers / confidential facts |
| Re-identification | Linking de-identified data back to a person |
| De-identification vs anonymization | De-identification may be reversible with a key; anonymization has no key |
| Aggregation risk | Combining data creates new facts; differencing two releases isolates one person |
| Passive attack | Eavesdropping: release of contents, traffic analysis. Prevent with encryption |
| Active attack | Masquerade, replay, modification, DoS. Detect and recover |
| Threat vs attack vs breach | Possible danger / actual attempt / confirmed data exposure |
| Cryptography goals | Confidentiality, integrity, authenticity, non-repudiation |
| Symmetric cipher ingredients | Plaintext, algorithm, secret key, ciphertext, decryption algorithm |
| Why is key distribution hard | n users need about n(n−1)/2 keys; the key must travel safely |
| Asymmetric key rule | Encrypt with the other person's **public** key for secrecy; sign with your **own private** key for proof |
| Why hybrid encryption | Asymmetric is slow, so it only carries a symmetric session key; AES does the bulk |
| Hashing properties | One-way, fixed length, preimage/second-preimage/collision resistant |
| Hashing vs encryption | One-way without a key vs reversible with a key |
| Why salt passwords | Defeats rainbow tables and hides identical passwords |
| Digital signature | Hash the message, sign with the private key, verify with the public key. Gives origin, integrity, non-repudiation — **not** confidentiality |
| Digital vs electronic signature | Cryptographic and verifiable vs any electronic mark |
| What is a certificate | A CA-signed block containing an identity and a public key |
| k-anonymity | Each record is indistinguishable from k−1 others on the quasi-identifiers |
| k → l → t | Identity → attribute variety → distribution match. Each fails: homogeneity, skew, empty table |
| Differential privacy | P[A(D1) ∈ S] ≤ e^ε × P[A(D2) ∈ S]. Bounds how much one person can change the output |
| Sensitivity | Maximum change one person can cause in a result; clamp values to bound it |
| Privacy budget | ε values add up, so you limit total ε across queries |
| Surveillance model | Define, identify, intervene, observe outcomes, test error rate |
| Why consent fails | Complexity, power imbalance, broad scope, hidden consequences, false assurance |
| Right to explanation | Does not really exist in GDPR; only a generic explanation of consequences |
| Bias sources | Historical, representation, measurement, proxy, deployment, feedback loop |
| Why bias stays legal | Law catches different treatment of protected groups, not general inaccuracy |
| Who is a Data Fiduciary | The person who decides the purpose and means of processing |
| DPDP rights | Access, correction/erasure, grievance redressal, nomination |
| DPDP penalty | Up to ₹250 crore for weak security safeguards |

## 4. FIVE DIAGRAMS TO DRAW IN THE MARGIN
1. Passive (2 types) | Active (4 types) — with "prevent" vs "detect".
2. Symmetric flow: Plaintext + key → encryption → ciphertext → decryption → plaintext.
3. Asymmetric two directions: public key = secrecy, private key = proof.
4. Signature flow: message → hash → sign with private key → verify with public key.
5. k-anonymity ladder: k (identity, fails by homogeneity) → l (attribute, fails by skew) → t (distribution, fails by no data).

## 5. FIVE LINES THAT SCORE
- "ZIP code, date of birth and gender re-identify 83% of the US population — 87% in Sweeney's original paper."
- "We can never know what an attacker already knows, so no release can be guaranteed anonymous — only a bound on privacy loss can be promised."
- "Pseudonymization is not anonymization; it is still linkable."
- "k-anonymity is a hatchet where you need a chisel: no measurable guarantee, dataset-specific, and it adds bias."
- "Privacy law asks whether the purpose was lawful. It does not ask whether the system was accurate."

## 6. EXAM-DAY OPENER (if they say "tell me about data privacy")
"Data privacy is a person's control over their personal data — what is collected, who collects it, why, and who receives it. Security protects that data, but privacy also decides whether the use is acceptable at all. Regulation such as GDPR and India's DPDP Act sets purpose, minimisation and rights. Technology — encryption, hashing, signatures, anonymization and differential privacy — enforces it. And the hardest part today is not theft, it is authorised processing that is inaccurate or biased."
