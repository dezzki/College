# Data Privacy (DSE/GE6d) — PYQ Question Bank & Analysis

**Course:** Data Privacy — B.Sc. (H) Computer Science Semester V / Generic Elective Semester VI (NEP UGCF 2022), DSE/GE6d
**Syllabus authority:** *Theory Guidelines — Data Privacy* (Effective from Academic Year 2024-25). The same 4-unit guidelines were applied **strictly to both papers**, as confirmed.

**Papers analysed:**

| Year | Paper No. | Unique Code | Duration | Max Marks | Structure |
|---|---|---|---|---|---|
| Dec 2024 | 2427 | 2343010010 | 3 Hours | 90 | Section A: Q1 (a)–(j), 10 × 3 marks; Section B: Q2–Q6, each (a)+(b), attempt any 4 (15 marks each) |
| Dec 2025 | 6602 | 2343010010 | 2 Hours | 60 † | Section A: Q1 (a)–(j), 10 × 3 marks; Section B: Q2–Q7, attempt any 4 (15 marks each) |

† *Header prints 60, but printed sub-marks sum to 90 for the full attempt — see source note 3.*

**Syllabus units (final authority):**

- **Unit 1 — Introduction to Data Privacy and Privacy Regulations (20 hrs):** Notion of data privacy • Historical context of data privacy • Types of sensitive data • Privacy laws and regulations.
- **Unit 2 — Data Privacy Attacks, Cryptography and Data Protection (12 hrs):** Type of Attacks/Data Breaches on Data Privacy • Impact of Data Breaches/Attacks • Introduction to cryptography • Symmetric and asymmetric encryption • Hashing and digital signatures.
- **Unit 3 — Data Collection, Use and Reuse (8 hrs):** Harms associated with data collections, use and reuse • Introduction to data anonymization • Data Anonymization Techniques for anonymizing data • Challenges in anonymizing data.
- **Unit 4 — Ethical considerations in Data Privacy (5 hrs):** Privacy and Surveillance • Ethics of Data Collection and Use • Bias and discrimination in data analysis.

**Source notes (read before using this bank):**

1. Both papers are scans; OCR artefacts have been corrected to restore the original printed wording (e.g., "Explaiii" → "Explain", "Rcgulatitm" → "Regulation"). No question was rewritten, shortened, or reworded beyond restoring OCR-damaged characters.
2. **Printing irregularities preserved & flagged:**
   - **2025 Q3:** the second sub-question is printed as "Q3. a)" but is structurally **Q3(b)** (marks 2+2+3). Treated as Q3(b) throughout.
   - **2025 Q1:** the tenth part is printed as "a)" (after "i)") but is structurally **Q1(j)**. Treated as Q1(j) throughout.
   - **2025 Q7:** printed as "7. (a)/(b)" without the "Q" — it is question Q7.
3. Marks shown in brackets are as printed; where OCR cut a marks label off, the value was reconstructed from the paper's arithmetic and is marked *(reconstructed)*. The 2025 scan's text layer prints **no per-part marks for Section A** — the "3 marks" shown for 2025 Q1(a)–(j) is a reconstruction from the Section-A block structure. **⚠ Known inconsistency in the original 2025 paper:** the header states *Maximum Marks: 60*, yet the printed sub-marks sum to 30 (Section A, if 3 marks each) + 15 marks × any four Section-B questions = 90. Either the header total or the "attempt any four" instruction is inconsistent with the printed sub-marks; per-question marks in this bank follow the printed sub-marks.
4. No question was invented, and no syllabus topic was expanded. Classification totals cross-check: **42 questions/sub-parts total = 34 In-Syllabus + 0 Out-of-Syllabus + 8 Ambiguous/Partial.**

---

# PART 1: SYLLABUS-BASED QUESTION BANK

*(Primary topic shown; cross-references in italics. Repetition counts are across the two papers.)*

## Unit 1 — Introduction to Data Privacy and Privacy Regulations

### Topic 1.1 — Notion of data privacy

**Q1.** Differentiate between Privacy and Anonymity.
— *2024, Q1(a), 3 marks. In-syllabus. Cross-ref: Unit 3, Topic 3.2 (Introduction to data anonymization). Repetition: 1 (asked once; no 2025 counterpart).*

**Q2.** Explain the concept of the "Right to Privacy" and its relevance in the digital age.
— *2024, Q1(c), 3 marks. In-syllabus. Cross-ref: Topic 1.2 (Historical context of data privacy). Repetition: 1.*

### Topic 1.2 — Historical context of data privacy

*No direct question in either paper. The only question touching this area is 2024 Q1(c) (above), which is filed under Notion of data privacy with a cross-reference here. See Part 4.*

### Topic 1.3 — Types of sensitive data

**Q3.** What is personally identifiable information (PII), and why is it important to protect it in the context of data privacy and security? Which of the following examples would be considered personally identifiable information (PII)? Explain why or why not: • Name and address • IP address • Social media account information • Anonymous survey data.
— *2024, Q4(a), 7 marks. In-syllabus. Repetition: 1. (Related: 2025 Q1(d) & Q6(a) cover identifier classification — filed under Unit 3 Topic 3.2, cross-referenced here.)*

### Topic 1.4 — Privacy laws and regulations

**Q4.** What are the duties of Data Principal with respect to DPDPA?
— *2024, Q1(g), 3 marks. In-syllabus. Repetition: 1.*

**Q5.** List and briefly describe the main objectives of the GDPR. Also, explain the key responsibilities of a Data Protection Officer (DPO) in an organization.
— *2024, Q4(b), 8 marks. In-syllabus. Repetition: 1.*

**Q6.** Discuss the Principle of Data Minimization under the General Data Protection Regulation (GDPR) or the Digital Personal Data Protection (DPDP) Act. Why is this principle considered foundational for privacy-by-design?
— *2025, Q1(f), 3 marks. In-syllabus. Repetition: 1. Note: the second half touches privacy-by-design (see Part 3, A-8) but the question's core — a GDPR/DPDP processing principle — is squarely Topic 1.4.*

**Q7.** Define a Personal Data Breach as per the DPDP Act. Briefly explain the timeline for reporting such a breach.
— *2025, Q1(g), 3 marks. In-syllabus. Repetition: 1. Cross-ref: Unit 2, Topic 2.1 (attacks/data breaches) — but as a statutory definition it belongs here.*

**Q8.** Define a Data Processor as per the DPDP Act. Briefly explain how its responsibilities differ from those of a Data Fiduciary.
— *2025, Q1(h), 3 marks. In-syllabus. Repetition: 1.*

**Q9.** Discuss the different lawful bases for processing personal data under General Data Protection Regulation (GDPR), focusing on Legitimate Interests and Contractual Necessity. Provide a relevant example for each.
— *2025, Q2(b), 4+4 marks. In-syllabus. Repetition: 1.*

**Q10.** Based on the case studies below, identify the relevant section(s) or key provision(s) of the DPDP Act that are violated or applicable. For each case, briefly describe the section(s) and explain why they apply. (4 × 2 marks)
1. A health insurance company discovers that a third-party vendor it hired to process claims experienced a significant security incident exposing the health records of thousands of policyholders. The insurance company refuses to take responsibility, claiming the vendor is solely liable for the breach.
2. A local e-governance portal automatically sets the language preference of a new user based on their IP address and stores this preference without informing the user or providing an easy opt-out mechanism for language tracking.
3. A social media platform continues to store and process the chat history and personal details of users after the users explicitly withdrew their consent for data processing and requested their data be erased.
4. A children's gaming app collects and tracks the precise location data of its young users, then uses this information to show them targeted ads for nearby stores.
— *2025, Q3(a), 8 marks. In-syllabus. Repetition: 1.*

**Q11.** What is the composition and appointment process of the members of the Data Protection Board of India?
— *2025, Q7(a), 7 marks *(reconstructed)*. In-syllabus. Repetition: 1.*

## Unit 2 — Data Privacy Attacks, Cryptography and Data Protection

### Topic 2.1 — Type of Attacks / Data Breaches on Data Privacy

**Q12.** Define a replay attack. Is it an active or a passive attack? Justify your answer.
— *2024, Q1(f), 3 marks. In-syllabus. Repetition: 1. Related (same paper, different angle): 2024 Q2(b) below.*

**Q13.** Describe the active and passive attacks and their types.
— *2024, Q2(b), 8 marks. In-syllabus. Repetition: 1.*

**Q14.** Define a Trojan horse attack. Is this classified as a threat, vulnerability, or a risk? Justify your answer.
— *2025, Q1(b), 3 marks. In-syllabus. Repetition: 1. (Threat/vulnerability/risk taxonomy read as a reasonable extension of attack classification under this topic.)*

### Topic 2.2 — Impact of Data Breaches / Attacks

*No direct question in either paper. (2025 Q1(g) — the DPDP definition of a personal data breach — is filed under Topic 1.4 as a statutory definition; the "impact of breaches" topic itself was never asked directly. See Part 4.)*

### Topic 2.3 — Introduction to cryptography (incl. data-protection methods)

**Q15.** What is the importance of public key certificates and certificate authorities?
— *2024, Q1(b), 3 marks. In-syllabus. Repetition: 1. Cross-ref: Topic 2.4 (asymmetric encryption). Reasonably mapped to the cryptography topic; note it extends into PKI, which is not named verbatim in the syllabus bullets (see Part 3, note on 2025 Q1(i)).*

**Q16.** What are the different methods of protecting data? Explain each with the help of an example.
— *2024, Q6(b), 8 marks. In-syllabus. Primary: Unit 2 umbrella topic ("…and Data Protection"); mapped to Introduction to cryptography / data-protection methods. Repetition: 1.*

**Q17.** Encrypt the plaintext message "PRIVATE DATA" using the following: (i) Caesar Cipher with a key shift of k = 7. (ii) Rail Fence cipher with a key of 3 rails. Show the resulting ciphertexts for both methods.
— *2025, Q5(a), 3+4 marks. In-syllabus. Primary: Topic 2.3 (classical ciphers under introduction to cryptography). Repetition: 1 (numerical — unique to 2025).*

### Topic 2.4 — Symmetric and asymmetric encryption

**Q18.** Compare and contrast Symmetric and Asymmetric encryption.
— *2024, Q1(h), 3 marks. In-syllabus. Repetition across papers: **2 (rephrased pair with 2025 Q6(b))**.*

**Q19.** Differentiate between Symmetric-Key and Asymmetric-Key encryption based on key management and speed. Explain why brute-force attacks against the key are generally more feasible for shorter symmetric keys compared to equivalent length asymmetric keys.
— *2025, Q6(b), 8 marks *(reconstructed)*. In-syllabus. Repetition across papers: **2 (rephrased pair with 2024 Q1(h))** — 2025 adds the brute-force/key-length angle.*

**Q20.** Explain how Public Key Infrastructure (PKI) is used to establish trust in the identity of a communicating party.
— *2025, Q1(i), 3 marks. In-syllabus. Primary: Topic 2.4 (asymmetric encryption); partner question to 2024 Q1(b). Repetition across papers: **2 (rephrased pair with 2024 Q1(b))**. Note: PKI is not verbatim in the syllabus bullets — it is mapped as the natural infrastructure of asymmetric encryption; a stricter reading would move it to Part 3.*

### Topic 2.5 — Hashing and digital signatures

**Q21.** Define Digital signatures. How are digital signatures created and verified?
— *2024, Q5(a), 7 marks. In-syllabus. Repetition: 1. Cross-ref: 2025 Q4(b) (collision resistance vs signature integrity).*

**Q22.** Explain the concept of Collision Resistance in a cryptographic hash function. What is the minimum required output size (in bits) for a hash function to be practically collision-resistant?
— *2025, Q1(c), 3 marks. In-syllabus. Repetition across papers: 2 questions on hash properties — same paper (2025) as Q23 below; different aspects of the same concept.*

**Q23.** For any robust hash function, define Pre-image Resistance, Second Pre-image Resistance, and Collision Resistance. Also, explain why a weakness in Collision Resistance is particularly devastating for the integrity of a system that uses digital signatures.
— *2025, Q4(b), 3+3+1 marks. In-syllabus. Repetition: 1 (superset of Q22 within the same paper; complements 2024 Q5(a)).*

## Unit 3 — Data Collection, Use and Reuse

### Topic 3.1 — Harms associated with data collections, use and reuse

**Q24.** Differentiate between Insecure and Imprecise Use of Data.
— *2024, Q1(d), 3 marks. In-syllabus. Repetition: 1. Related (same paper): 2024 Q2(a) below.*

**Q25.** Explain the problems encountered by the user with the use of their personal data with the help of an example.
— *2024, Q2(a), 7 marks. In-syllabus. Repetition: 1.*

**Q26.** Give three examples of societal harms that can arise from the aggregation and analysis of anonymized datasets. *(printed as "a)" after Q1(i) — treated as Q1(j))*
— *2025, Q1(j), 3 marks. In-syllabus. Primary: harms of data use/reuse. Cross-ref: Topic 3.2 (anonymized datasets). Repetition: 1.*

### Topic 3.2 — Introduction to data anonymization

**Q27.** Differentiate between Explicit Identifiers (EI) and Quasi-Identifiers (QI). Provide one example of each type of identifier from a typical customer database.
— *2025, Q1(d), 3 marks. In-syllabus. Cross-ref: Unit 1, Topic 1.3 (types of sensitive data). Repetition within 2025: 2 (same paper, rephrased pair with Q6(a) below).*

**Q28.** Classify the following attributes into Explicit Identifiers (EI), Quasi-Identifiers (QI), or Sensitive Data (SD), and justify your classification: (i) Religious Affiliation (ii) First Name (iii) Age (in years) (iv) Vehicle Registration Number. Additionally, explain the concept of discrimination harm arising from poor data privacy practices.
— *2025, Q6(a), 4+3 marks. In-syllabus. Primary: Topic 3.2; the discrimination-harm half cross-refs Unit 4, Topic 4.3 (counted once, here). Repetition within 2025: 2 (rephrased pair with Q1(d)).*

*(Cross-reference from Unit 1: 2024 Q1(a) "Privacy vs Anonymity" is filed under Topic 1.1 with a cross-reference here.)*

### Topic 3.3 — Data Anonymization Techniques for anonymizing data

**Q29.** Briefly explain the Homogeneity Attack and which specific privacy model (K-anonymity, L-diversity, or t-closeness) was designed to counter it.
— *2025, Q1(e), 3 marks. In-syllabus. Primary: anonymization models/techniques. Repetition: 1. Related (same paper): Q30 below (2025 Q5(b) discusses the same attack as the known limitation of k-anonymity).*

**Q30.** Define the concept of k-Anonymity in the context of data privacy. Specifically, explain how it relates to Quasi-Identifiers (QIs) in a dataset. Using the table provided below, demonstrate how a dataset is transformed to satisfy a k-anonymity requirement (e.g., k = 3) through the two primary techniques: Generalization and Suppression. What is the specific privacy vulnerability (or type of attack) that k-anonymity fails to fully address, and which therefore necessitates the use of more advanced techniques like L-Diversity?
— *2025, Q5(b), 2+6 marks. In-syllabus. Repetition: 1. (The referenced table is an in-paper data table not reproduced by OCR.)*

### Topic 3.4 — Challenges in anonymizing data

**Q31.** What are the challenges associated with privacy preservation of Time series Data?
— *2024, Q1(e), 3 marks. In-syllabus. Repetition: 1. (Data-type-specific anonymization challenge from the prescribed text.)*

**Q32.** How is de-anonymization prevented with respect to the following data types? (2+2+3) — I. Location/spatial Data II. Text/Free-form Data III. Relational Data (Tables) *(printed as "Q3. a)" — treated as Q3(b))*
— *2025, Q3(b), 7 marks. In-syllabus. Repetition: 1.*

## Unit 4 — Ethical considerations in Data Privacy

### Topic 4.1 — Privacy and Surveillance

*No direct in-syllabus question. Both "Model Surveillance System" questions (2024 Q6(a), 2025 Q2(a)) gravitate here but are classified Ambiguous — see Part 3, A-3 and A-4.*

### Topic 4.2 — Ethics of Data Collection and Use

**Q33.** How can we differentiate between Law and ethics in cybersecurity?
— *2024, Q1(i), 3 marks. In-syllabus. Primary: Topic 4.2 (law-vs-ethics framing within ethics of data use). Repetition: 1.*

**Q34.** Explain four Ethical considerations in Data collection. Describe how these ethical considerations can be addressed in practice.
— *2025, Q7(b), 8 marks *(reconstructed)*. In-syllabus. Repetition: 1.*

### Topic 4.3 — Bias and discrimination in data analysis

*No standalone question. The only coverage is the second half of 2025 Q6(a) ("discrimination harm arising from poor data privacy practices"), filed under Unit 3, Topic 3.2 with a cross-reference here (counted once). See Part 4.*

---

# PART 2: OUT-OF-SYLLABUS QUESTIONS

**None found.** After filtering all 42 questions/sub-parts from both papers against the four units, **no question fell entirely outside the prescribed units**. Both papers were demonstrably set against this same syllabus, so every question either maps to a prescribed topic (Part 1, 34 questions) or is a borderline/partially-covered question from within the prescribed reference chapter ranges (Part 3, 8 questions). No question was force-fitted: the borderline ones are recorded transparently in Part 3 rather than being pushed into Part 1.

---

# PART 3: AMBIGUOUS / PARTIALLY COVERED QUESTIONS

*These questions come from within the prescribed reference material (notably Stallings, Ch-1 up to Sec 1.11, which Unit 2 maps) but test concepts **not named in the syllabus topic bullets**. Per the rules they were not force-fitted into Part 1.*

**A-1. CIA triad + authenticity/accountability — 2024, Q3(a), 7 marks.**
*Wording:* Explain the CIA triad with respect to Information Security. Additionally, discuss how the concepts of authenticity and accountability complement these objectives.
*Why ambiguous:* The CIA triad is not named in any syllabus bullet. It is foundational information-security material from the prescribed Stallings Ch-1 range (Unit 2's chapter mapping), but no unit/topic bullet covers it directly.
*Superficially related to:* Unit 2 — Introduction to cryptography / data protection (mechanisms enforcing CIA).

**A-2. Stakeholders in a data privacy organization — 2024, Q3(b), 8 marks.**
*Wording:* Explain the role of the following stakeholders in data privacy organization: (i) Customer (ii) Data Analyst (iii) Business operation Employee (iv) Data Anonymizer.
*Why ambiguous:* Stakeholder roles are not a syllabus topic. "Data Anonymizer" loosely evokes Unit 3 (anonymization) and the rest evokes general data-privacy practice, but no prescribed unit or topic covers organizational roles.
*Superficially related to:* Unit 3 (anonymization, via "Data Anonymizer") — weak.

**A-3. Model Surveillance System (five steps) — 2024, Q6(a), 7 marks.**
*Wording:* Briefly explain the five steps of the Model Surveillance System.
*Why ambiguous:* The "Model Surveillance System" framework is not named in any syllabus bullet. It appears drawn from the prescribed reference material (privacy engineering context), but no unit/topic bullet covers it.
*Superficially related to:* Unit 4 — Privacy and Surveillance (by name only; the bullet targets surveillance ethics, not a system model).

**A-4. Model Surveillance System (function, goal, monitoring stages) — 2025, Q2(a), 2+5 marks.**
*Wording:* Describe the function and primary goal of the Model Surveillance System in the context of data management and privacy engineering. Explain the various monitoring stages involved in this system with the help of a conceptual diagram.
*Why ambiguous:* Same framework as A-3 — a **rephrased pair across the two papers** (2024 asked "five steps", 2025 asks "function, primary goal, monitoring stages + diagram"). Not in any syllabus bullet.
*Superficially related to:* Unit 4 — Privacy and Surveillance.

**A-5. Security vs Privacy + objectives of cybersecurity — 2024, Q5(b), 8 marks.**
*Wording:* What is the difference between Security and Privacy. What are the objectives of cybersecurity with the help of a diagram?
*Why ambiguous:* *Partially covered.* The Security-vs-Privacy distinction reasonably maps to Unit 1 — Notion of data privacy; but the "objectives of cybersecurity (with diagram)" half is CIA-style information-security material not present in the syllabus bullets. Mixed question → filed here, not in Part 1.
*Superficially related to:* Unit 1 — Notion of data privacy (first half).

**A-6. CIA components + enforcement mechanisms — 2025, Q1(a), 3 marks.**
*Wording:* Explain the difference between confidentiality and Integrity as components of the Confidentiality, Integrity and Availability (CIA) triad. Give one mechanism used to enforce each.
*Why ambiguous:* *Partially covered.* Same CIA-triad issue as A-1. The "mechanism to enforce each" half maps naturally to Unit 2 — Introduction to cryptography (encryption for confidentiality, hashing for integrity), but the triad itself is not a syllabus bullet. Rephrased partner of 2024 Q3(a).
*Superficially related to:* Unit 2 — Introduction to cryptography.

**A-7. Privacy-by-Design vs Security-by-Design — 2025, Q4(a), 4+4 marks.**
*Wording:* Compare and contrast Privacy-by-Design (PbD) and Security-by-Design (SbD). Highlight at least four key differences in their scope, objectives, and implementation approaches within an organization. Give an example of a practice that satisfies both PbD and SbD simultaneously.
*Why ambiguous:* Privacy-by-Design is not a named syllabus topic (it appears only implicitly via the reference book's title, Stallings' *Information Privacy Engineering and Privacy by Design*). No unit/topic bullet covers PbD/SbD.
*Superficially related to:* Unit 1 — Privacy laws and regulations (GDPR Art. 25 framing); Unit 2 — data protection.

**A-8. Goal of privacy by design in PII — 2024, Q1(j), 3 marks.**
*Wording:* What is the goal of privacy by design in PII?
*Why ambiguous:* Same PbD issue as A-7 — not a syllabus bullet. Cross-ref: Unit 1 — Types of sensitive data (the PII half).
*Superficially related to:* Unit 1 — Types of sensitive data / privacy regulations.

*Note on PKI (2024 Q1(b), 2025 Q1(i)):* these were **retained in Part 1** (Topic 2.4) because public-key certificates are a reasonable, direct extension of the prescribed "asymmetric encryption" bullet. If you prefer the strictest possible reading, move those two questions from Part 1 into Part 3 — they are the only remaining judgment calls of that kind.

---

# PART 4: PYQ FREQUENCY ANALYSIS

## 4.1 Topics appearing in BOTH papers

| Syllabus topic | 2024 evidence | 2025 evidence |
|---|---|---|
| 1.1 Notion of data privacy | Q1(a) Privacy vs Anonymity; Q1(c) Right to Privacy | — (only via Q1(f) privacy-by-design mention) |
| 1.3 Types of sensitive data | Q4(a) PII + examples | Q1(d)/Q6(a) identifier classification (cross-ref) |
| 1.4 Privacy laws & regulations | Q1(g) DPDP duties; Q4(b) GDPR + DPO | Q1(f)(g)(h), Q2(b), Q3(a), Q7(a) — heaviest 2025 area |
| 2.1 Attacks / data breaches | Q1(f) replay; Q2(b) active/passive | Q1(b) Trojan horse |
| 2.3 Intro to cryptography | Q1(b) certificates/CA; Q6(b) data-protection methods | Q1(i) PKI; Q5(a) Caesar/Rail Fence |
| 2.4 Symmetric vs asymmetric encryption | Q1(h) | Q6(b) |
| 2.5 Hashing & digital signatures | Q5(a) digital signatures | Q1(c) + Q4(b) hash properties |
| 3.1 Harms of data collection/use/reuse | Q1(d); Q2(a) | Q1(j) |
| 3.2 Intro to data anonymization | Q1(a) (cross-ref) | Q1(d), Q6(a) |
| 3.3 Anonymization techniques | — | Q1(e), Q5(b) |
| 3.4 Challenges in anonymizing data | Q1(e) time-series | Q3(b) de-anonymization by data type |
| 4.2 Ethics of data collection and use | Q1(i) law vs ethics | Q7(b) |

## 4.2 Exactly repeated questions

**None.** No question is repeated word-for-word across the two papers. All overlap is rephrased (below).

## 4.3 Rephrased questions testing the same concepts (cross-paper pairs)

| Pair | Concept | 2024 | 2025 | Nature |
|---|---|---|---|---|
| P1 | Symmetric vs asymmetric encryption | Q1(h) (3m) | Q6(b) (8m) | Rephrased + expanded (2025 adds key management, speed, brute-force asymmetry) |
| P2 | PKI / public-key certificates | Q1(b) (3m) | Q1(i) (3m) | Rephrased (certificates/CA ↔ PKI trust establishment) |
| P3 | Model Surveillance System *(both classified Ambiguous)* | Q6(a) "five steps" (7m) | Q2(a) "function, goal, monitoring stages, diagram" (7m) | Rephrased + expanded |
| P4 | CIA triad *(both classified Ambiguous)* | Q3(a) CIA + authenticity/accountability (7m) | Q1(a) confidentiality vs integrity + mechanisms (3m) | Rephrased (2025 narrows to C vs I) |
| P5 | Digital signatures ↔ hash weaknesses | Q5(a) signatures create/verify (7m) | Q4(b) why collision-resistance weakness devastates signatures (7m) | Complementary halves of the same concept |
| P6 | Identifier classification | — | Q1(d) ↔ Q6(a) | Same paper (2025), rephrased pair |

**Within-paper concept overlaps (2025):** Q1(c) ↔ Q4(b) (hash property definitions); Q1(e) ↔ Q5(b) (homogeneity attack as the k-anonymity limitation). **Within-paper (2024):** Q1(f) ↔ Q2(b) (attack taxonomy); Q1(d) ↔ Q2(a) (harms of data use).

## 4.4 Topics appearing in only ONE paper

- **Only 2024:** Right to Privacy (Q1c); Privacy vs Anonymity (Q1a); Insecure vs Imprecise use (Q1d); User problems from data use (Q2a); Time-series anonymization challenges (Q1e); Replay attack (Q1f); Active/passive attacks (Q2b); Data-protection methods (Q6b); Digital signatures mechanics (Q5a); GDPR objectives + DPO (Q4b); Data Principal duties (Q1g); Stakeholder roles *(ambiguous, Q3b)*; PbD in PII *(ambiguous, Q1j)*; Security vs Privacy *(ambiguous, Q5b)*.
- **Only 2025:** GDPR lawful bases (Q2b); DPDP case studies (Q3a); Data Processor vs Fiduciary (Q1h); Data minimization (Q1f); Personal data breach + reporting timeline (Q1g); Data Protection Board (Q7a); EI/QI classification (Q1d, Q6a); Homogeneity attack (Q1e); k-Anonymity numerical (Q5b); De-anonymization by data type (Q3b); Societal harms from aggregation (Q1j); Trojan horse (Q1b); Collision resistance (Q1c, Q4b); Caesar/Rail Fence numerical (Q5a); PbD vs SbD *(ambiguous, Q4a)*; Ethical considerations in collection (Q7b).
- ⚠️ Do not assume one-paper topics are unimportant — the 2025 paper is 60 marks vs 90, and Section-A style short questions simply rotate.

## 4.5 Units with the highest number of questions

| Unit | 2024 (in-syllabus) | 2025 (in-syllabus) | Total | Share of 42 questions |
|---|---|---|---|---|
| **Unit 1 — Introduction & Regulations** | 5 | 6 | **11** | 26.2% |
| **Unit 2 — Attacks, Cryptography & Data Protection** | 6 | 6 | **12** | 28.6% |
| **Unit 3 — Collection, Use & Reuse** | 3 | 6 | **9** | 21.4% |
| Unit 4 — Ethics | 1 | 1 | 2 | 4.8% |
| Ambiguous/Partial (Part 3) | 5 | 3 | 8 | 19.0% |
| Out-of-syllabus | 0 | 0 | 0 | 0% |

(Counted strictly by primary topic: 2024 Unit 1 includes Q1(a) *Privacy vs Anonymity* [primary 1.1], and Unit 3 therefore has 3 primary-topic questions in 2024. Unit 2 leads overall; Units 1 and 3 follow closely. Unit 4 is lightly examined directly, though its themes surface inside ambiguous questions.)

## 4.6 Topics with NO questions in either paper

- **Unit 1 — Historical context of data privacy** (no standalone question; only touched by 2024 Q1(c), filed under 1.1)
- **Unit 2 — Impact of Data Breaches/Attacks** (no direct question; 2025 Q1(g) covers the *statutory definition* of a breach, filed under 1.4)
- **Unit 4 — Privacy and Surveillance** (direct coverage absent; both "Model Surveillance System" questions sit in Part 3)
- **Unit 4 — Bias and discrimination** (no standalone question; only the second half of 2025 Q6(a), filed under 3.2 with a cross-ref)
- **Unit 3 — no gaps**: all four sub-topics were asked.

## 4.7 Overall distribution summary

- **Total questions/sub-parts extracted:** 42 (2024: 20 — Q1 has 10 parts; Section B has 10 sub-parts. 2025: 22 — Q1 has 10 parts; Section B has 12 sub-parts.)
- **In-syllabus:** 34 (2024: 15; 2025: 19) → Part 1
- **Ambiguous/Partial:** 8 (2024: 5 — Q1j, Q3a, Q3b, Q5b, Q6a; 2025: 3 — Q1a, Q2a, Q4a) → Part 3
- **Out-of-syllabus:** 0 → Part 2
- **Weighting note:** 2024 emphasizes Unit 2's cryptography/attacks block more heavily relative to its paper size; 2025 shifts weight toward Unit 1 (regulations, especially DPDP Act 2023) and Unit 3 (anonymization), while keeping Unit 2 fully represented. Unit 4 remains lightly examined in both years.

## 4.8 Classification verification (every question accounted for)

| Question | Category | Topic |
|---|---|---|
| 2024 Q1(a) | In-syllabus | 1.1 (x-ref 3.2) |
| 2024 Q1(b) | In-syllabus | 2.3/2.4 |
| 2024 Q1(c) | In-syllabus | 1.1 (x-ref 1.2) |
| 2024 Q1(d) | In-syllabus | 3.1 |
| 2024 Q1(e) | In-syllabus | 3.4 |
| 2024 Q1(f) | In-syllabus | 2.1 |
| 2024 Q1(g) | In-syllabus | 1.4 |
| 2024 Q1(h) | In-syllabus | 2.4 |
| 2024 Q1(i) | In-syllabus | 4.2 |
| 2024 Q1(j) | Ambiguous | (A-8) |
| 2024 Q2(a) | In-syllabus | 3.1 |
| 2024 Q2(b) | In-syllabus | 2.1 |
| 2024 Q3(a) | Ambiguous | (A-1) |
| 2024 Q3(b) | Ambiguous | (A-2) |
| 2024 Q4(a) | In-syllabus | 1.3 |
| 2024 Q4(b) | In-syllabus | 1.4 |
| 2024 Q5(a) | In-syllabus | 2.5 |
| 2024 Q5(b) | Ambiguous | (A-5) |
| 2024 Q6(a) | Ambiguous | (A-3) |
| 2024 Q6(b) | In-syllabus | 2.3 |
| 2025 Q1(a) | Ambiguous | (A-6) |
| 2025 Q1(b) | In-syllabus | 2.1 |
| 2025 Q1(c) | In-syllabus | 2.5 |
| 2025 Q1(d) | In-syllabus | 3.2 (x-ref 1.3) |
| 2025 Q1(e) | In-syllabus | 3.3 |
| 2025 Q1(f) | In-syllabus | 1.4 |
| 2025 Q1(g) | In-syllabus | 1.4 |
| 2025 Q1(h) | In-syllabus | 1.4 |
| 2025 Q1(i) | In-syllabus | 2.4 |
| 2025 Q1(j) | In-syllabus | 3.1 |
| 2025 Q2(a) | Ambiguous | (A-4) |
| 2025 Q2(b) | In-syllabus | 1.4 |
| 2025 Q3(a) | In-syllabus | 1.4 |
| 2025 Q3(b) | In-syllabus | 3.4 |
| 2025 Q4(a) | Ambiguous | (A-7) |
| 2025 Q4(b) | In-syllabus | 2.5 |
| 2025 Q5(a) | In-syllabus | 2.3 |
| 2025 Q5(b) | In-syllabus | 3.3 |
| 2025 Q6(a) | In-syllabus | 3.2 (x-ref 4.3) |
| 2025 Q6(b) | In-syllabus | 2.4 |
| 2025 Q7(a) | In-syllabus | 1.4 |
| 2025 Q7(b) | In-syllabus | 4.2 |

**Cross-check:** 34 In-syllabus + 8 Ambiguous + 0 Out-of-syllabus = **42 = total extracted**. Every extracted question from both papers is classified exactly once. ✔
