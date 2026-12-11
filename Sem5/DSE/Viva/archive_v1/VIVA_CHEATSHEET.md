# ONE-PAGE VIVA ARSENAL (print this / keep beside your notebook)

## 1. NUMBERS — cover the column, recite the other

| Topic | Numbers |
|---|---|
| GDPR | Regulation 2016/679 · force **25-5-2018** · repeals Directive **95/46/EC** · **99** articles · **11** chapters · **173** recitals · **7** principles · **6** lawful bases · **10** Art 9 conditions · **8** subject rights · **7** DPIA steps · breach notice **72 h** · child **16** · records exemption < **250** employees · max fine **€20 m / 4% turnover** |
| Crypto (Stallings) | AES **128/192/256** · SHA-2 & SHA-3 **224–512** · DSA **2048** · RSA **2048** · ECDSA **224** · FIPS 140-2 = **4 levels** · certificate format **X.509** |
| Anonymization | Sweeney: ZIP+DOB+gender re-identifies **87%** of US · ε ≈ **1** · δ ≤ **1/n or 2⁻³⁰** · Laplace scale = **sensitivity/ε** · Gaussian noise ∝ **√k** (Laplace ∝ k) · k-anon → l-div → t-closeness → **empty table** |
| DPDP 2023 | Act No. **22 of 2023** (11 Aug 2023) · Rules 13-1-2025 · force **13-11-2025** · phase 2 (Consent Managers) **13-11-2026** · fiduciary duties **13-5-2027** · child **< 18** · **4** rights · ₹**250 cr** security / ₹**200 cr** breach-notice / ₹**200 cr** children / ₹**150 cr** SDF / ₹**50 cr** other / ₹**10 k** principal duties |
| Puttaswamy | **2017** · **9 judges** · unanimous · Arts **14, 19, 21** · test = **legality – legitimate State aim – proportionality** |
| History | **HEW 1973** (5 FIPPs) · **OECD 1980** (8 principles) · **Warren & Brandeis 1890** · **Prosser 1960** (4 torts) · **Puttaswamy 2017** |
| Unit-3 evidence | melanoma apps **3/4 misclassify ≥30%** · Census reconstruction **38%** national / **72%** small blocks · breast screening **Cochrane 2013** = possible net harm |

## 2. TRAPS — one wrong line costs the answer

1. Privacy ≠ security — security protects data; privacy also governs **authorised** processing.
2. Encryption / hashing / pseudonymization ≠ anonymization.
3. k-anonymity protects identity, not attributes; DP protects individuals, not groups.
4. Consent is **one of six** GDPR bases; under DPDP it coexists with **legitimate uses**.
5. Recital ≠ article; Directive ≠ Regulation.
6. ISO **29100** framework · **29151** controls · **27701** certifiable PIMS · **20889** de-identification vocabulary.
7. NIST **Privacy** Framework = Identify–Protect–**Control–Inform–Respond** (NOT Detect/Recover).
8. The GDPR "right to explanation" **does not exist** (Wachter/Mittelstadt/Floridi).
9. DPDP: **no portability, no right to object, no compensation** to principals.
10. Sensitivity is contextual: a names list is SPII for police rosters, not for a public meeting.

## 3. THE 60-SECOND COURSE SUMMARY (rehearse last, say first)

*"Data privacy is an individual's control over information about them. Regulation — OECD FIPPs, GDPR, and now India's DPDP Act — governs lawful purpose, minimisation, and rights. Security and cryptography enforce confidentiality and integrity; but the deeper problem is that authorised processing can still harm people, either through insecurity or through imprecision. Anonymization tries to cut identifiers from sensitive data, but k-anonymity's ladder dead-ends, and differential privacy is now the only quantifiable standard — bounding each individual's influence with calibrated noise at the cost of utility. The frontier, ethically, is that consent cannot price what it cannot inspect: so the real asks are independent audit of algorithmic outcomes, consent that separates intervention from monitoring, and limits on monopoly control of population-scale data."*

## 4. FIVE HAND-DRAWN DIAGRAMS (draw once during study, redraw in your head before the viva)

1. **Passive | Active** attack table (2 | 4 types) + "prevent↔detect" mirror row.
2. **Symmetric cipher** 5-ingredient flow: Plaintext + E(K) → Ciphertext → D(K) → Plaintext; adversary below.
3. **Asymmetric two directions:** Alice→Bob with Bob's PUBLIC key (confidentiality); Bob signs with PRIVATE key, verified with PUBLIC key (authentication).
4. **Signature flow:** M → H → h; h + Kpriv → S; {M, S} → verify with Kpub → valid/invalid (origin, integrity, nonrepudiation).
5. **k-ladder:** k-anonymity (identity; fails: homogeneity) → l-diversity (attribute variety; fails: skew) → t-closeness (distribution match; fails: no data left).

## 5. THE FIVE LINES YOU MUST NOT MISS

- "ZIP + DOB + gender re-identifies 87% of the US population." (Sweeney)
- "A description of the purposes of breast screening could never reveal that it may be doing more harm than good — only false-positive and false-negative rates can."
- "Pseudonymization is not anonymization — the more data you can link, the easier re-identification becomes."
- "k-anonymity is a hatchet where you need a chisel: no quantifiable guarantee, dataset-specific, bias-injecting."
- "DPDP gives four rights where GDPR gives eight — no portability, no objection, no explanation — and the Board, not the citizen, is the enforcement channel."
