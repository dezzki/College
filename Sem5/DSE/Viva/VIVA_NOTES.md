# DATA PRIVACY — VIVA NOTES (SIMPLE ENGLISH, TOPIC-WISE)
# 22 syllabus topics · complete book coverage · 4-hour plan · practicals included

**For:** Dezzki · **Source:** consolidated PDF (page numbers = PDF pages) · **Style:** short sentences, plain words

**How to read:** every topic has the same shape → Definition → simple explanation → points/sub-types → example → difference table → viva Q&A → "Remember".
Anything marked **⊕ EXTRA** is not inside your PDF (DPDP Act, Indian cases, code). Everything else is from the PDF.

**Time plan (240 min):** Topic 1–6 = 60 min · Topic 7–14 = 75 min · Topic 15–19 = 45 min · Topic 20–22 = 30 min · Practicals = 20 min · Final sheet = 10 min.
**High-priority topics (from your context file):** 1, 2, 5, 6, 7, 9, 11, 12, 13, 14, 17, 18, 21, 22.

---

# ═══════════════════════════════════════════
# TOPIC 1 — INTRODUCTION TO DATA PRIVACY
# ═══════════════════════════════════════════
# PDF p154–162 (Venkataramanan 1.1) · p60–61 (Stallings 2.1)

### Definition
Data privacy means **a person's right to control their personal data** — what is collected, who collects it, why it is used, and who it is shared with.

**In simple words:** it is not "keeping data secret". It is "keeping control over data".

### Why it matters (5 short reasons)
1. **Companies hold a lot of data.** Banks, hospitals, insurers, retail, e-commerce all store customer data. This data is valuable — it can be mined for insight.
2. **The same data is dangerous.** It contains personal identifiers. In the wrong hands it is exploited.
3. **Data leakage is a top threat.** An IDC survey quoted in the book ranks data leakage **above viruses, Trojans and worms**.
4. **Law forces protection.** HIPAA (US health), FIPPA (Canada), Sarbanes–Oxley, EU Data Protection Directive, and now India's **DPDP Act 2023**.
5. **Loss is not only legal.** Companies face law suits, fines, loss of image, and loss of customers.

### Who is involved — the 8 stakeholders (PDF p157–158)
| Stakeholder | Role in one line |
|---|---|
| **Company** | Holds customer data. Is the **custodian**. Must protect it. |
| **Customer / record owner** | Person (or firm) whose data is stored. Data is called **PII**. |
| **Government** | Writes the rules (HIPAA, GDPR, DPDP). Companies must follow them. |
| **Data anonymizer** | Person who anonymizes data before giving it to others. |
| **Data analyst** | Uses anonymized data for mining, prediction, knowledge discovery. |
| **Tester** | Needs realistic test data — but production data is sensitive, so it must be anonymized first. |
| **Business operations employee** | Works on live production data (often in a BPO). Needs **run-time** protection. |
| **Adversary / data snooper** | Internal or external attacker. The design must stop re-identification. |

### The central problem (say this in viva)
Companies **need** to share data (for analysis, testing, outsourcing) but **cannot** share personal data (legal + ethical + financial risk). So they must **remove the link between identity and sensitive facts**. That is the whole subject.

**Example:** a hospital wants a pharma company to study drug response. It cannot send patient names. It sends the same records with names removed and quasi-identifiers changed — but the medical facts intact.

### Data privacy vs data security (most asked viva question)
| Point | Data privacy | Data security |
|---|---|---|
| Question it answers | **Should** we use this data, and for what? | **How** do we protect it? |
| Focus | The person and their rights | The data and the system |
| Covers | Purpose, consent, collection limits, use limits, sharing | Confidentiality, integrity, availability, access control |
| Applies to | Even **authorised** processing | Mainly **unauthorised** access |
| Example | Asking: "may I use this for marketing?" | Locking the database, encrypting it |

**One line:** security protects the data; privacy protects the person.

### Viva Q&A
**Q. Define data privacy.** A person's right to control what data about them is collected, by whom, for what purpose, and to whom it is disclosed.
**Q. Why is data privacy important for companies?** Customer trust, legal compliance, avoiding fines and law suits, and avoiding loss of reputation and customers.
**Q. Is privacy the same as security?** No. Security protects data from unauthorised access. Privacy also decides whether authorised use is acceptable at all.
**Q. What is data leakage?** Intentional or accidental exposure of sensitive data. It is ranked the number-one threat above viruses and worms.
**Q. Name the stakeholders of data privacy in an organisation.** Company, customer/record owner, government, data anonymizer, data analyst, tester, business operations employee, adversary.

### Remember
Privacy = **control**, not secrecy · leakage ranked **#1** · 8 stakeholders · security ≠ privacy.

---

# ═══════════════════════════════════════════
# TOPIC 2 — CONCEPT AND NOTION OF DATA PRIVACY
# ═══════════════════════════════════════════
# PDF p60–62, p74–78 (Stallings 2.1, 2.4–2.6) · p161–162 (Venk 1.2.2)

### Definition (three layers)
1. **Right to be left alone** — free from being observed or disturbed.
2. **Control over information** — the ability to control what is released about you.
3. **Information privacy** (the technical definition, ITU-T X.800): *the right of individuals to control or influence what information related to them may be collected and stored, and by whom and to whom it may be disclosed.*

**In simple words:** privacy here is about **personal data**, not about curtains on your window.

### The four words you must not mix
- **Privacy** — you know **who** the person is, but not the **fact** about them. (Example: you know Alice, but not that she has diabetes.)
- **Anonymity** — you know the **fact**, but not **who** it belongs to. (Example: someone in this list has diabetes, but you don't know who.)
- **Pseudonymity** — you know the fact and a **fake name** (pseudonym), which can be linked back by the holder of a key.
- **De-identification** — removing or obscuring identifiers. It may still be reversible.

**Skopek's line (book):** privacy and anonymity are **two sides of the same coin**.

### Privacy vs security — the overlap picture (PDF p74–75)
The book shows two circles.
- **Security concerns** arise from **unauthorised system behaviour**.
- **Privacy concerns** arise from **unauthorised behaviour AND from the by-product of authorised processing**.

So security is a **subset** of the privacy problem. Five objectives are shared, but with different emphasis:

| Objective | In security it means | In privacy it means |
|---|---|---|
| **Accountability** | Track a person's actions on data | Track the **trail of PII disclosure** |
| **Integrity** | Stop data corruption | Stop **wrong PII being used to judge a person** |
| **Aggregation** | Decide sensitivity of combined data | **Do not create new PII** unless law allows or purpose needs it |
| **Confidentiality** | Stop unauthorised access | Disclose PII **only for the purpose it was collected** |
| **Destruction** | Deleted data cannot be recovered | **Fully eliminate** data once its purpose is over |

**Why security is not enough:** security guidance says nothing about bad consent design, why transparency exists, what PII is collected, correction of PII, or which new uses are allowed. So "we are secure" does not mean "we are private".

### Privacy vs utility (PDF p76–77)
- **Utility** = the benefit that data gives to legitimate users (researchers, analysts).
- More privacy usually means **less utility**. More utility usually means **less privacy**.
- This is a **trade-off**, not a fixed rule. Good design (Privacy by Design + privacy engineering) moves the curve up: high privacy **and** high utility.

**Example:** remove names and ZIP codes and the data is safe, but you can no longer study income by region. Keep them and the study works, but people can be identified.

### Usability vs utility (do not mix these)
- **Utility** = how much useful information remains **in the data**.
- **Usability** = how **easy** the privacy features are to use (for end users, admins, developers).
ISO 9241-11 defines usability as effectiveness, efficiency and satisfaction in a context of use.

### Privacy by Design (PbD) — the engineering answer (PDF p63–65)
PbD means **privacy is designed in from the start**, not added later. ISO 29100 definition: consider privacy safeguards **at the time of design**.

**Cavoukian's 7 foundational principles (memorise all 7):**
1. **Proactive, not reactive; preventive, not remedial** — anticipate problems.
2. **Privacy as the default** — no action needed by the user to be protected.
3. **Privacy embedded into design** — core function, not an add-on.
4. **Full functionality (positive-sum, not zero-sum)** — do not trade privacy against functionality or security.
5. **End-to-end security, full life-cycle protection** — protect from collection to destruction, with no gaps.
6. **Visibility and transparency** — accountability, openness, compliance.
7. **Respect for user privacy** — consent, accuracy, access, compliance.

### Privacy engineering (do not mix with PbD)
| Point | Privacy by Design | Privacy engineering |
|---|---|---|
| Nature | A **design philosophy** / set of principles | An **engineering discipline** across the whole life cycle |
| When | Design phase | Design + build + test + operate |
| Book source | Cavoukian, ISO 29100 | NISTIR 8062 |
| One line | "Think privacy before you build" | "Make privacy work, and keep working" |

**EDPS link (book):** PbD principles must be **translated into privacy engineering methodologies**.

**NISTIR 8062's three privacy engineering objectives:**
- **Predictability** — reliable assumptions about how PII is processed.
- **Manageability** — granular control: alter, delete, selectively disclose.
- **Disassociability** — process data without linking it to individuals beyond need.

### The privacy risk assessment (4 elements + 3 steps) (PDF p65–66)
**Elements:** privacy asset (PII, reputation, goodwill) · privacy threat · privacy vulnerability · privacy control.
**Steps:** (1) find the harm/impact · (2) find the likelihood (threat × vulnerability × existing controls) · (3) risk = impact × likelihood.
**Risk assessment + control selection = PIA (privacy impact assessment).** A DPIA is the GDPR name for the same idea.

### Viva Q&A
**Q. Difference between privacy and anonymity?** Privacy: identity known, fact hidden. Anonymity: fact known, identity hidden.
**Q. Are privacy and security the same?** No. Security handles unauthorised behaviour. Privacy also handles the harm caused by authorised processing. Security is a subset.
**Q. What is the privacy–utility trade-off?** Stronger privacy protection usually reduces the usefulness of data, and vice versa. Good design reduces this conflict.
**Q. State the 7 Privacy by Design principles.** (List them.)
**Q. PbD vs privacy engineering?** PbD is the design principle; privacy engineering is the discipline that implements it over the entire life cycle.
**Q. What are NIST's three privacy engineering objectives?** Predictability, manageability, disassociability.
**Q. What are the four elements of privacy risk assessment?** Asset, threat, vulnerability, control.

### Remember
Privacy = control · privacy vs anonymity (coin) · security ⊂ privacy problem · 7 PbD principles · 3 NIST objectives · risk = impact × likelihood.

---

# ═══════════════════════════════════════════
# TOPIC 3 — HISTORICAL CONTEXT AND EVOLUTION
# ═══════════════════════════════════════════
# PDF p5–9 (Leenes Ch. 3 §II) · ⊕ EXTRA: Indian cases

### Why history matters
The **meaning of privacy changed with technology**. Each new technology created a new harm, and a new remedy. So when a viva asks "why do we need a new law?", the answer is: the old remedies do not fit the new harm.

### Timeline (learn these 7 stops)
| Year / period | Thinker / event | Idea added |
|---|---|---|
| Ancient Greece | **Aristotle, *Politics*** | Private = the household; public = the state. First public/private split. |
| 1869 | **J.S. Mill, *On Liberty*** | Some areas of life should be free from law and public censure. Autonomy. |
| 1890 | **Warren & Brandeis, "The Right to Privacy"** (Harvard Law Review) | First legal right to privacy. Reason: **instant photography and the press** made "gossip a trade". |
| 1960 | **Prosser, "Privacy"** (California Law Review) | Collected the US privacy torts: **intrusion, public disclosure of private facts, false light, appropriation** (using a name/likeness without permission). |
| 1965 / 1973 | *Griswold v. Connecticut*; *Roe v. Wade* | Privacy used to limit government interference in family and sexual matters. |
| 1970s–1980s | HEW report **1973**, OECD **1980** | Privacy becomes a **data-handling rulebook** (see Topic 5). |
| 2010s–now | Facebook's FTC filing; **Zuboff's surveillance capitalism**; AI | Privacy is about **context and expectations**, and about **prediction**, not just publication. |

### The key argument of the chapter (Taylor)
- Old harms: state intrusion, press intrusion, stolen card details. They look unrelated, and so do their remedies (constitutional limits, press regulation, data protection law).
- New harms from **AI and data processing** may need **a completely different remedy** — even though we still call them "privacy" problems.
- Facebook told the FTC (2010): privacy cannot be one static idea; it must focus on **users' expectations in context**.

### The privacy paradox
People say they care about privacy, then happily share data.
**Taylor's answer:** this is **not** irrational. People are offered a deal they cannot price. They are not told how they benefit, or how accurate the system is. So they accept a bad deal while believing it is unfair.
**Quote to use:** a research participant said *"none of them have ever told me how I benefit."*

### ⊕ EXTRA — Indian evolution (not in the PDF)
- **M.P. Sharma v. Satish Chandra (1954)** — 8-judge bench: no privacy right in search and seizure.
- **Kharak Singh v. State of UP (1962)** — majority denied a constitutional privacy right, but the **dissent** warned about "being watched".
- **K.S. Puttaswamy v. Union of India (2017)** — **9-judge bench, unanimous**. Privacy is a fundamental right, part of **Article 14 (equality), 19 (freedoms) and 21 (life and liberty)**. Informational privacy is included.
- **Three-fold test for any state invasion:** (1) **legality** — there must be a law; (2) **legitimate state aim**; (3) **proportionality**.
- *Puttaswamy (Aadhaar)* 2018 applied this test to Aadhaar.
- **DPDP Act 2023** is the first general data protection statute built on this base.

### Viva Q&A
**Q. Who wrote "The Right to Privacy" and when?** Warren and Brandeis, 1890, Harvard Law Review.
**Q. Why did they write it?** New technology (photography) and the press turned private gossip into a business.
**Q. What did Prosser contribute?** He grouped US privacy law into four torts: intrusion, disclosure, false light, appropriation.
**Q. What is the privacy paradox?** People say they value privacy but still share data. Taylor says it is rational, because they are not given the information to judge the deal.
**Q. Which case made privacy a fundamental right in India?** K.S. Puttaswamy (2017), 9 judges, Articles 14, 19 and 21.
**Q. State the three-fold test.** Legality, legitimate state aim, proportionality.

### Remember
1890 Warren & Brandeis · 1960 Prosser (4 torts) · 1973 HEW · 1980 OECD · 2017 Puttaswamy · privacy paradox.

---

# ═══════════════════════════════════════════
# TOPIC 4 — TYPES OF SENSITIVE DATA
# ═══════════════════════════════════════════
# PDF p83–91 (Stallings 3.1–3.2) · p190–192 (Jarmul) · p134 (GDPR Art 9)

### Definition: PII
**PII (personally identifiable information)** — NIST SP 800-122: *any information about an individual that (1) can be used to **distinguish or trace** the person's identity, or (2) is **linked or linkable** to that person.*

Four words inside the definition:
- **Distinguish** — identify one specific person (name, passport number, biometrics).
- **Trace** — find out an aspect of a person's activity or status (audit logs).
- **Linked** — actually connected (same or nearby system).
- **Linkable** — *could* be connected (public records, another company's data).

**In simple words:** if the data can point to you — alone or with other data — it is PII.

### Not all PII is equally sensitive
**Sensitive PII** = PII that, if lost or disclosed, can cause **harm, embarrassment, inconvenience or unfairness**.

US Commerce Department's list of sensitive PII:
- Social Security Number (even truncated)
- Place of birth, date of birth
- Mother's maiden name
- Biometric information
- Medical information
- Personal financial information
- Credit / purchase card numbers
- Passport numbers
- Sensitive employment information (performance ratings, disciplinary actions, background checks)
- Criminal history
- Anything that may **stigmatise** a person

**Non-sensitive PII examples:** name, work email, work address, work phone.

**Sensitivity depends on context (important example):**
- A list of **attendees at a public meeting** → not sensitive.
- A list of **law-enforcement officers** → sensitive.
- A list of **employees with overdue mandatory training** → sensitive.

### The four categories of information about persons (PDF p88)
From most identifying to least:

| Category | Meaning |
|---|---|
| **PII** | Identifies a unique individual. |
| **De-identified personal information** | PII removed/obscured so it does not identify a person, and there is no reasonable basis to believe it can. |
| **Anonymous personal information** | Not related to an identifiable person and cannot be combined to re-identify. |
| **Aggregated (group) information** | Summary information about groups (trends, comparisons, counts). |

**Order of privacy risk (book figure):** PII > de-identified > anonymous > aggregated. But **even aggregation can leak** — see the school example below.

### Jarmul's three buckets (PDF p190–192)
1. **PII** — unique or near-unique: name, email, gender, address, **IP address**, social profile, phone, national ID, card number, birthday, health records, biometrics (fingerprint, iris, even **gait**).
2. **Person-related data** — relates to a person but is not directly identifying: interests, beliefs, location, behaviour, online activity. **Inferences can make it identifying.** Example: a series of Facebook likes can predict gender, sexual orientation, political belief, even parents' marital status.
3. **Proprietary and confidential data** — sensitive for business reasons: trade secrets, internal data, contract-bound data.

**Key line:** *any person-generated data is potentially identifiable.*

### The EI / QI / SD / NSD model (the most important classification in the course)
| Type | Full name | Meaning | Example |
|---|---|---|---|
| **EI** | Explicit identifiers | Identify a person **directly** | Name, SSN, insurance ID |
| **QI** | Quasi-identifiers | Identify **indirectly**, and are **publicly available** | ZIP code, date of birth, gender, phone, email |
| **SD** | Sensitive data | The confidential fact | Disease, salary, financial status |
| **NSD** | Non-sensitive data | Harmless in this context | Blood group in a gym list |

**The main idea:** EI and QI look harmless alone (they are in voter lists). SD is just a fact. **But QI + SD together re-identify a person.**
**The famous number:** ZIP code + date of birth + gender re-identify **83% of the US population** — that is the figure quoted in your book (Sweeney). Sweeney's original 2002 paper says **87%**. Quote 83% and add "the original paper says 87%" if the examiner pushes.

### GDPR's "special categories" — Article 9 (⊕ legal layer, in PDF p134)
Data that is **especially sensitive** and needs extra protection:
racial or ethnic origin · political opinions · religious or philosophical beliefs · trade-union membership · genetic data · biometric data used for unique identification · health data · sex life or sexual orientation.

Rule: to process these you need **an Article 6 lawful basis AND one of 10 Article 9 conditions** (explicit consent, employment law, vital interests, not-for-profit bodies, data made public by the person, legal claims, substantial public interest, medicine/health care, public health, research/statistics).

### Aggregation can still leak — the school example (PDF p90)
A school reports students as ranges: "above grade level: 20–29". After one new student joins, the range becomes "30–39". Comparing the two tables tells you **exactly which level the new student is at**.

### Viva Q&A
**Q. Define PII.** Information that can distinguish or trace a person, or that is linked or linkable to a person.
**Q. What is sensitive PII? Give examples.** PII whose loss causes harm: SSN, DOB, biometrics, medical, financial, passport, criminal history.
**Q. Is a name always sensitive?** No. Sensitivity depends on context and on what it is linked to.
**Q. What are EI, QI, SD and NSD?** Direct identifiers, indirect/public identifiers, confidential facts, harmless data.
**Q. Why is QI dangerous?** Because QIs are publicly available, so an attacker can join them with other datasets and re-identify people.
**Q. What are GDPR special categories?** (List the eight.)
**Q. Can aggregated data leak?** Yes — differencing two published aggregates can isolate one person.

### Remember
PII = distinguish/trace/linked/linkable · 4 categories (PII > de-identified > anonymous > aggregated) · EI/QI/SD/NSD · 87% (ZIP+DOB+gender) · 8 special categories.

---

# ═══════════════════════════════════════════
# TOPIC 5 — PRIVACY LAWS AND REGULATIONS
# ═══════════════════════════════════════════
# PDF p91–96 (FIPPs, standards) · p122–152 (GDPR) · p99–115 (ISO/NIST)

### The three sources of privacy requirements
1. **Regulations** — laws that **must** be followed (GDPR, DPDP, HIPAA).
2. **Standards** — guidelines, but often contractual (ISO 27701, ISO 29100, NIST).
3. **Best practices** — industry recommendations (ISF, Cloud Security Alliance).

**Why companies follow standards even when not legally forced:** customers require it, it limits liability in a breach, and it represents expert consensus.

### 5.1 Fair Information Practice Principles (FIPPs) — the ancestor of every law
**HEW report, USA, 1973 — "Records, Computers, and the Rights of Citizens"** — 5 principles. Core idea: **mutuality**. A record about you must be governed by procedures that let you **participate** in deciding its content and its use. Anything else is an "unfair information practice" unless the law allows it.

**OECD Guidelines, 1980 — 8 principles (the exam version):**
| # | Principle | Simple meaning |
|---|---|---|
| 1 | **Collection limitation** | Collect only what is needed; by lawful and fair means; with knowledge or consent. |
| 2 | **Data quality** | Relevant, accurate, complete, up to date. |
| 3 | **Purpose specification** | State the purpose at collection time. |
| 4 | **Use limitation** | Do not use for other purposes without consent or legal authority. |
| 5 | **Security safeguards** | Protect against loss, unauthorised access, destruction, modification, disclosure. |
| 6 | **Openness** | Publish your privacy policy; be contactable. |
| 7 | **Individual participation** | Person can confirm, see, challenge and correct their data. |
| 8 | **Accountability** | The controller is answerable for compliance. |

**Remember the flow:** HEW 1973 (5) → OECD 1980 (8) → GDPR principles → DPDP obligations.

### 5.2 GDPR — the full picture (PDF p122–152)
**Basic facts**
| Item | Value |
|---|---|
| Official name | **Regulation (EU) 2016/679** |
| Adopted / in force | 27 April 2016 / **25 May 2018** |
| Replaces | **Directive 95/46/EC** |
| Type | A **regulation** — applies directly, no national re-writing needed (a directive needed national laws) |
| Applies to | EU + EEA; and to any company in the world that offers goods/services to people in the EU or monitors their behaviour |
| Structure | **99 articles, 11 chapters, 173 recitals** |

**Article vs recital (asked often):**
- **Article** = the actual rule. Legally binding.
- **Recital** = explanation and background. Helps interpretation, but is not the rule.

**Key roles**
- **Data subject** — the person.
- **Controller** — decides the **purposes and means** of processing.
- **Processor** — processes **on the controller's instructions**.
- **Third party** — anyone outside the controller/processor.
- **DPO (Data Protection Officer)** — independent person who monitors compliance and advises on DPIAs.
- **Supervisory authority** — the national regulator (some countries call it DPA, but "DPA" is not a GDPR word).

**Scope**
- **Material scope:** processing wholly or partly by automated means, and manual processing of data in a **filing system**.
- **Territorial scope:** (a) an establishment in the EU processing data in the context of its activities; (b) an establishment outside the EU that offers goods/services to people **in the EU** or **monitors their behaviour**; (c) cases covered by public international law (embassies).
- **Not covered:** national security, foreign policy, some law-enforcement work, and purely personal/household activity.

**The 7 principles (Article 5)**
1. **Fair, lawful, transparent**
2. **Purpose limitation** — no new incompatible purpose
3. **Data minimisation** — only what is needed
4. **Accuracy** — correct or erase inaccurate data without delay
5. **Storage limitation** — keep only as long as needed
6. **Integrity and confidentiality** — security
7. **Accountability** — you must be able to **prove** compliance

**The 6 lawful bases (Article 6) — at least one is needed**
1. **Consent** (freely given, specific, informed, unambiguous)
2. **Contract** (needed to perform a contract with the person)
3. **Legal obligation**
4. **Vital interests** (protect someone's life)
5. **Public interest / official authority**
6. **Legitimate interests** (unless the person's rights override, especially for children)

**Important:** consent is only **one** of six. Companies often wrongly treat it as the only option.

**The 8 rights of the data subject**
1. Right to be **informed**
2. Right of **access** (reply within one month, usually free)
3. Right to **rectification**
4. Right to **erasure** ("right to be forgotten")
5. Right to **restrict** processing
6. Right to **data portability** (take your data to another service)
7. Right to **object**
8. Rights about **automated decision-making and profiling**

**Children (Article 8):** under **16**, processing based on consent for information-society services needs **parental consent**. Member states may lower the age to 13.

**Controller duties**
- **Data protection by design** — technical and organisational measures at design stage (e.g., de-identification).
- **Data protection by default** — by default, process only the data needed for each purpose.
- **Records of processing (Article 30)** — what data, why, who receives it, retention period, security measures. Exemption: fewer than **250 employees**, unless risky, not occasional, or special categories.
- **Security of processing (Article 32)** — pseudonymisation and encryption, resilience, ability to restore after an incident, regular testing.
- **Breach notification** — tell the supervisory authority within **72 hours**.
- **DPO (Article 37)** mandatory if: (a) public authority; (b) core activity is **regular and systematic monitoring on a large scale**; (c) core activity is **large-scale special-category or criminal data**.
- **DPIA (Article 35)** — required when processing is likely to be **high risk**.

**DPIA — the 7 steps**
1. Describe the processing (flow diagram, data, volume, duration, number of people).
2. Assess **necessity and proportionality**.
3. List the measures already planned.
4. Assess **risks to rights and freedoms** (impact × likelihood).
5. Decide **measures to reduce the risk**.
6. **Document** everything, including DPO advice and leftover risk.
7. **Monitor and review**, especially when risk changes.

**If high risk remains after mitigation:** you must consult the supervisory authority **before** processing (Article 36).

**Penalties:** up to **€20 million or 4% of global annual turnover**, whichever is higher, for the most serious breaches.

### 5.3 US privacy laws (know the names)
| Law | Covers |
|---|---|
| **Privacy Act 1974** | How federal agencies collect, use and disclose PII |
| **HIPAA 1996** | Health records |
| **FERPA 1974** | Student education records |
| **GLBA 1999** | Financial institutions |
| **FACTA 2003** | Credit transactions and identity theft |
| **CCPA** (California) | Broad "personal information" definition, consumer rights |

There is **no single US privacy law** — it is a collection of sector laws.

### 5.4 Standards map (know which number is which)
| Standard | What it is |
|---|---|
| **ISO/IEC 27001** | Information security management system (ISMS) |
| **ISO/IEC 27002** | Code of practice for security controls |
| **ISO/IEC 27701** | **Privacy** information management system (PIMS). Extends 27001/27002. **Certifiable.** |
| **ISO/IEC 29100** | **Privacy framework** — actors + **11 privacy principles** |
| **ISO/IEC 29134** | Guidelines for **privacy impact assessment** |
| **ISO/IEC 29151** | **Code of practice for PII protection** (control catalogue) |
| **ISO/IEC 20889** | Vocabulary for **de-identification** techniques |
| **NIST SP 800-122** | Guide to protecting PII confidentiality |
| **NIST SP 800-53** | Combined security and privacy controls |
| **NIST Privacy Framework** | Core, profiles, tiers. **5 functions: Identify, Protect, Control, Inform, Respond** |

**ISO 29100's 11 principles:** consent and choice · purpose legitimacy and specification · collection limitation · data minimisation · use/retention/disclosure limitation · accuracy and quality · openness, transparency and notice · individual participation and access · accountability · information security · privacy compliance.

**Trap:** NIST **Privacy** Framework = Identify, Protect, **Control, Inform, Respond**. NIST **Cybersecurity** Framework = Identify, Protect, **Detect, Respond, Recover**.

### Viva Q&A
**Q. What are FIPPs?** Fair Information Practice Principles — the 1973 HEW list (5), expanded by OECD in 1980 (8). They are the base of modern privacy law.
**Q. Difference between a regulation and a directive?** A regulation applies directly in all member states; a directive must be implemented by national law.
**Q. Article vs recital?** Article = binding rule; recital = explanatory text.
**Q. Who is a controller and who is a processor?** Controller decides purpose and means; processor acts on the controller's instructions.
**Q. Name the six lawful bases.** Consent, contract, legal obligation, vital interests, public task, legitimate interests.
**Q. When is a DPO mandatory?** Public authority, or large-scale regular and systematic monitoring, or large-scale special-category data.
**Q. When is a DPIA needed?** When processing is likely to be high risk.
**Q. What is data protection by default?** By default, only process the data needed for the specific purpose.
**Q. Which ISO standard is certifiable for privacy?** ISO/IEC 27701.

### Remember
FIPPs 1973/1980 · GDPR 99/11/173 · 7 principles · 6 bases · 8 rights · 72 hours · child 16 · 250 employees · DPO 3 triggers · DPIA 7 steps · €20m/4% · ISO 27701 = certifiable PIMS.

---

# ═══════════════════════════════════════════
# TOPIC 6 — DPDP ACT, 2023 (INDIA)
# ═══════════════════════════════════════════
# ⊕ EXTRA — not in your PDF. In the syllabus as reference [5], "complete".

### Basic facts
- **Digital Personal Data Protection Act, 2023** — Act No. 22 of 2023, passed **11 August 2023**.
- Rules: **DPDP Rules, 2025** notified 13 January 2025.
- It applies to **digital personal data** processed in India, and to processing outside India if it is connected with offering goods or services to people in India.
- **Does not apply** to personal/domestic use, or to data the person has made public themselves.

### Vocabulary (the most asked part)
| DPDP term | GDPR term | Meaning |
|---|---|---|
| **Data Principal** | data subject | The person whose data it is. |
| **Data Fiduciary** | controller | Decides the purpose and means of processing. |
| **Data Processor** | processor | Processes for the fiduciary under a **valid contract**. |
| **Consent Manager** | (no GDPR equivalent) | A person **registered with the Board** who lets a Data Principal give, manage, review and **withdraw** consent in one place. |
| **Significant Data Fiduciary (SDF)** | (no GDPR equivalent) | A fiduciary notified by government because of volume/sensitivity of data, risk to rights, impact on sovereignty, electoral democracy, security of State or public order. |
| **Data Protection Board of India** | supervisory authority | The regulator and adjudicator. |
| **Data Protection Officer** | DPO | Required **only for SDFs**; must be **based in India**. |

### The consent model (sections 4–7)
- Processing is allowed only for a **lawful purpose** (not forbidden by law), and only with:
  - **consent** of the Data Principal, **or**
  - **certain legitimate uses** (section 7).
- **Consent must be:** free, specific, informed, unconditional, unambiguous, given by clear affirmative action, and **limited to what is necessary** for the stated purpose.
- **Notice** must be given before or with the consent request: what data, what purpose, how to exercise rights, how to complain.
- **Withdrawal** must be as easy as giving consent. After withdrawal, processing must stop.
- **Burden of proof:** the fiduciary must prove that notice was given and consent was taken.

**Section 7 "legitimate uses" (deemed consent) — examples:** data the person gives voluntarily · State functions like subsidies, benefits, licences, permits · during a disaster or epidemic · legal obligations and court orders · **medical emergency** · **employment** purposes · credit-worthiness and defaulter lists · mergers and acquisitions · debt recovery.

**Simple comparison:** GDPR gives you 6 lawful bases. DPDP gives you **consent + a list of legitimate uses**. So India's model is consent-first with state-friendly exceptions.

### Duties of a Data Fiduciary (section 8)
1. Responsible for compliance **even if** a processor does the work.
2. Appoint processors only under a **valid contract**.
3. Keep data **complete, accurate and consistent** if it is used for decisions or shared with another fiduciary.
4. Take **technical and organisational measures**.
5. Take **reasonable security safeguards** to prevent a breach.
6. **Report a breach** to the **Board** and to **each affected Data Principal**.
7. **Erase** data when consent is withdrawn or the purpose is over (unless law requires retention).
8. Publish **contact details** of the DPO (if any) or an authorised person.
9. Provide an **effective grievance redressal** mechanism.

### Children (section 9)
- A **child is below 18**.
- Processing a child's data needs **verifiable parental consent**.
- **Not allowed:** tracking or behavioural monitoring of children, and **targeted advertising** to children.
- Also not allowed: processing likely to cause a **detrimental effect on the child's well-being**.

### Significant Data Fiduciary duties (section 10)
- Appoint a **DPO based in India**, reporting to the board of directors.
- Appoint an **independent data auditor**.
- Do **periodic DPIAs**, periodic audits, and other prescribed measures (algorithmic due diligence, and controls like encryption, masking, tokenisation).

### Rights of the Data Principal (sections 11–14) — only FOUR
1. **Right to access** — a summary of the data being processed and who it is shared with.
2. **Right to correction and erasure**.
3. **Right to grievance redressal** — must be used before going to the Board.
4. **Right to nominate** — name someone to exercise your rights if you die or become incapacitated.

**Also:** duties of the Data Principal (section 15) — follow the law, don't impersonate, don't hide material information, don't file false complaints. Penalty: up to **₹10,000**. (India is unusual: the law also punishes the data subject.)

**Missing compared with GDPR:** no right to **data portability**, no general right to **object**, no right to **explanation of automated decisions**.

### Penalties (Schedule)
| Breach | Maximum penalty |
|---|---|
| No reasonable security safeguards | **₹250 crore** |
| Failure to notify a breach | **₹200 crore** |
| Children's data obligations | **₹200 crore** |
| SDF obligations | **₹150 crore** |
| Any other provision | **₹50 crore** |
| Data Principal's duties | ₹10,000 |

Penalty money goes to the **Consolidated Fund of India**. There is **no compensation** paid to the affected person (GDPR has Article 82 compensation).

### Other points
- **Cross-border transfer:** allowed **except** to countries on a **negative list** notified by government. GDPR does the opposite (an adequacy **whitelist**).
- **Exemptions (section 17):** State agencies for sovereignty, security of the State, public order, preventing offences; courts; research, archiving and statistics (with anonymised data); startups (by notification).
- **Implementation is phased** (Rules 2025): Part 1 from **13 Nov 2025**; consent-manager registration from **13 Nov 2026** (portal dpbi.gov.in); main fiduciary duties from **13 May 2027**. **⊕ current affairs — say this if asked "is it in force?"**

### GDPR vs DPDP — the table to hand-write
| Point | GDPR | DPDP 2023 |
|---|---|---|
| Style | Rights-first | Compliance-first |
| Lawful basis | **6** bases | **Consent + legitimate uses** |
| Rights | **8** | **4** (access, correction/erasure, grievance, nomination) |
| Portability / objection | Yes | **No** |
| Regulator | Independent supervisory authorities + EDPB | **Data Protection Board** |
| DPO | Broad trigger | **Only for SDFs**, must be in India |
| Child | **16** (some states 13) | **18** |
| Cross-border | Adequacy list | **Negative list** |
| Breach notice | Supervisory authority in **72 h** | Board **and** each affected person |
| Maximum penalty | **€20m / 4% turnover** + compensation | **₹250 crore**, no compensation |
| Source of authority | EU Charter, Articles 7 and 8 | **Puttaswamy**, Article 21 + statute |

### Viva Q&A
**Q. Who is a Data Fiduciary?** The person who decides the purpose and means of processing personal data.
**Q. What is a Consent Manager?** A Board-registered intermediary that lets a Data Principal give, manage, review and withdraw consent through one platform.
**Q. What is an SDF?** A fiduciary notified by government based on data volume, sensitivity, risk to rights, and impact on sovereignty, electoral democracy, State security or public order.
**Q. How many rights does DPDP give?** Four: access, correction/erasure, grievance redressal, nomination.
**Q. What is the age of a child under DPDP?** 18.
**Q. Maximum penalty?** ₹250 crore, for failure to take reasonable security safeguards.
**Q. How does DPDP differ from GDPR on consent?** GDPR has six lawful bases; DPDP has consent plus a closed list of legitimate uses.
**Q. Does DPDP give compensation to individuals?** No. Penalties go to the Consolidated Fund of India.

### Remember
22 of 2023, 11 Aug 2023 · Data Principal / Fiduciary / Consent Manager / SDF / Board · 4 rights · child 18 · ₹250/200/200/150/50 cr · negative list · 3 phases of commencement.

---

# ═══════════════════════════════════════════
# TOPIC 7 — DATA PRIVACY ATTACKS
# ═══════════════════════════════════════════
# PDF p34–38 (Stallings 1.2) · X.800 classification

### Definitions first
- **Security attack** — any action that compromises the security of information owned by an organisation.
- **Security mechanism** — a process or device that prevents, detects or recovers from an attack.
- **Security service** — a service that enhances security; it uses mechanisms to counter attacks.
- **Threat** — a *possible* danger (circumstance or event).
- **Attack** — an actual malicious act.

**In simple words:** a threat is "someone could break in"; an attack is "someone is breaking in".

### X.800 divides all attacks into two classes
- **Passive attack** — tries to **learn or use** information but does **not** change the system.
- **Active attack** — tries to **alter** the system or its operation.

### Passive attacks (2 types)
1. **Release of message contents** — reading the content: an email, a phone call, a file.
2. **Traffic analysis** — you cannot read the content (it is encrypted), but you study the **pattern**: who talks to whom, how often, how long, how much.

**Properties:** very hard to **detect** (nothing changes), but possible to **prevent** using encryption.
**Therefore:** for passive attacks, focus on **prevention**, not detection.

### Active attacks (4 types)
1. **Masquerade** — one entity pretends to be another. Special case: **man-in-the-middle (MITM)** — the attacker acts as client to the server and as server to the client.
2. **Replay** — capture a valid message and send it again later. Example: capture a "transfer ₹5,000" request and resend it.
3. **Modification of messages** — change, delay or reorder a message. Example: "Allow **John Smith** to read Accounts" becomes "Allow **Fred Brown** to read Accounts".
4. **Denial of service (DoS)** — stop normal use. Two forms: (a) block all messages to a target; (b) flood the system or trigger work that uses up resources.

**Properties:** hard to **prevent** completely (you would need physical protection of everything, always), but possible to **detect** and **recover**. Detection also acts as a deterrent.
**Therefore:** for active attacks, focus on **detection and recovery**.

### The 5-difference table (you asked for this earlier — keep it)
| # | Point | Passive attack | Active attack |
|---|---|---|---|
| 1 | Effect on data | **No change** to data or system | **Changes** data or system operation |
| 2 | Nature | Eavesdropping / monitoring | Modification, impersonation, disruption |
| 3 | Types | Release of contents (2 types) | Masquerade, replay, modification, DoS (4 types) |
| 4 | Detection | **Very difficult** to detect | **Comparatively easy** to detect |
| 5 | Defence | **Prevention** (encryption) | **Detection and recovery** |
| 6 | Harm | Loss of confidentiality | Loss of integrity, authenticity, availability |

### Attack vs breach (asked often)
- **Attack** = the attempt.
- **Breach** = a successful attack (or an accident) that actually exposes data.
An attack can fail. A breach means data was exposed.

### Viva Q&A
**Q. Classify security attacks.** Passive (release of contents, traffic analysis) and active (masquerade, replay, modification, DoS).
**Q. Why are passive attacks hard to detect?** Nothing is changed, so sender and receiver notice nothing.
**Q. What is a man-in-the-middle attack?** A masquerade where the attacker sits between client and server and pretends to be each one to the other.
**Q. Give one real example of replay.** Resending a captured payment or login request.
**Q. Which defence suits passive attacks?** Encryption (prevention).
**Q. Which defence suits active attacks?** Detection and recovery (plus deterrence).

### Remember
Passive = 2 types, prevent · Active = 4 types, detect · MITM is a masquerade · threat ≠ attack ≠ breach.

---

# ═══════════════════════════════════════════
# TOPIC 8 — DATA BREACHES
# ═══════════════════════════════════════════
# PDF context: p83–87 (PII), p141 (security of processing), p152 (breach notice) · ⊕ EXTRA examples

### Definition
A **data breach** is a security incident in which personal data is **accessed, disclosed, altered or destroyed without authorisation**, or is lost.

Under GDPR (Article 4), a **personal data breach** is "a breach of security leading to the accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data".

### Causes (learn these 7)
1. **Hacking / external attack** — exploiting a weakness.
2. **Phishing and social engineering** — tricking a person into giving credentials.
3. **Weak or reused passwords** — credential stuffing.
4. **Insider threat** — employee stealing or leaking data.
5. **Malware / ransomware** — encryption and extortion.
6. **Human error** — wrong email, misconfigured cloud storage, lost laptop.
7. **Unpatched software / design flaws** — known vulnerabilities not fixed.

### Types of breach
| Type | What happens | Example |
|---|---|---|
| **Confidentiality breach** | Data is exposed | Database dump posted online |
| **Integrity breach** | Data is altered | Medical record changed |
| **Availability breach** | Data is lost or locked | Ransomware |
| **Credential breach** | Passwords/keys stolen | Phishing campaign |

### ⊕ EXTRA — well-known examples (use one in the viva)
- **Equifax (2017)** — unpatched software; about 147 million people affected.
- **Aadhaar-linked data leaks (India)** — repeated reports of leaked databases and API access.
- **Cambridge Analytica (2018)** — data taken through a quiz app and used for political profiling. Not a "hack" — an **abuse of authorised access**, which is why privacy law must cover authorised processing too.

### Impact — two sides
**On the individual:** identity theft, financial fraud, harassment, discrimination, reputational harm, loss of control, mental distress.
**On the organisation:** regulatory fines (GDPR up to €20m/4%; DPDP up to ₹250 cr), law suits, compensation claims, loss of customers, share-price loss, investigation costs, long-term reputation damage.

### Legal duties after a breach
- **GDPR:** notify the supervisory authority within **72 hours**; tell affected people if the risk is high (Articles 33 and 34).
- **DPDP:** inform the **Board** and **each affected Data Principal** (section 8(6)).
- Both expect **technical and organisational measures** beforehand: encryption, pseudonymisation, access control, monitoring, testing.

### Prevention checklist (6 points)
1. Minimise data — do not store what you do not need.
2. Encrypt at rest and in transit; hash and salt passwords.
3. Strong access control — least privilege, MFA.
4. Patch and test regularly (vulnerability scans, penetration tests).
5. Monitor and log; have an incident response plan.
6. Train staff; test phishing awareness.

### Attack vs breach vs incident
| Term | Meaning |
|---|---|
| **Event** | Anything that happens in a system |
| **Incident** | An event that harms or threatens security policy |
| **Attack** | A deliberate attempt to cause harm |
| **Breach** | A confirmed exposure of data (deliberate or accidental) |

### Viva Q&A
**Q. Define a data breach.** Unauthorised access, disclosure, alteration, loss or destruction of personal data.
**Q. Name four causes of breaches.** Hacking, phishing, insider threat, human error (also malware, weak passwords, unpatched software).
**Q. Is every attack a breach?** No. An attack may fail; a breach means data was exposed.
**Q. What must an organisation do after a breach under GDPR?** Notify the supervisory authority within 72 hours, and inform affected people if the risk is high.
**Q. Which breach type is ransomware?** An availability breach (data locked), often also a confidentiality threat.
**Q. Give an example of a breach caused by authorised access.** Cambridge Analytica.

### Remember
7 causes · 4 breach types · 72 hours (GDPR) · Board + individuals (DPDP) · incident ≠ breach.

---

# ═══════════════════════════════════════════
# TOPIC 9 — IMPACT OF ATTACKS AND BREACHES (HARMS)
# ═══════════════════════════════════════════
# PDF p9–12 (Leenes §II) · p144 (GDPR Recital 75 risk list)

### Two kinds of harm (the most important idea in this topic)
The book by Taylor makes three claims:
1. Much of the harm people fear comes **not** from stolen or misused data, but from **authorised processing done badly**.
2. Data protection law protects against **insecure use**, not against **imprecise use**.
3. To judge harm you need **outcome data** — especially **false positive and false negative rates** — not just the purpose of processing.

### Insecure use vs imprecise use (learn this table)
| Point | **Insecure use** | **Imprecise use** |
|---|---|---|
| Meaning | Unauthorised or illegal use | Authorised use, but done badly |
| Examples | Theft, loss, sharing without permission, use outside legal authority | Bad recommendation algorithms, inaccurate medical apps, wrong credit scores, weak threat detection |
| Resulting harms | Identity theft, fraud, nuisance marketing, discrimination | The **same** harms: financial loss, nuisance, discrimination, wrong medical advice |
| Covered by law? | **Yes** — this is what data protection was built for | **Mostly no** |

**One line:** the law protects you from being robbed; it does not protect you from being judged wrongly by a legal algorithm.

### Evidence from the book (quote 2 of these)
- **3 out of 4 melanoma-detection apps wrongly labelled 30% or more melanomas as "not concerning"**.
- Symptom-checker and triage apps perform poorly in general.
- **Wearable fitness devices reduced** the effect of weight-loss programmes.
- App-based psychological treatments varied widely; some may do "more harm than good".
- **Filter bubbles**: you are told you are better informed, but you become less informed and more certain.
- **Differential pricing**: you share data hoping for a better price, and the algorithm marks you as a person who will pay more.

### The GDPR's own list of harms (Recital 75)
Discrimination · identity theft or fraud · financial loss · damage to reputation · loss of confidentiality (professional secrecy) · **unauthorised reversal of pseudonymisation** · any other significant economic or social disadvantage.

### Why imprecision is increasing
- Market incentives reward **engagement**, not accuracy. An app optimised for clicks or renewals can harm users while looking successful.
- Harm can appear **across a population without anyone noticing**.
- The operator's best trade-off (profit, loyalty) is **not** the user's best trade-off (safety, accuracy).
- So "rogue algorithms behaving legally" may become as big a threat as insecure data.

### The breast-screening example (best example to quote)
Mammography screening was assumed to be beneficial. A **Cochrane meta-analysis (2013)** suggested it may do **more harm than good**, because the cost of unnecessary tests is higher than the benefit of earlier detection.
**Why it matters:** knowing the *purpose* of screening could never reveal this. Only **false-positive and false-negative rates** reveal it.

### Types of impact to list in the viva
1. **Financial** — fraud, fines, compensation, business loss.
2. **Reputational** — trust and brand damage.
3. **Legal/regulatory** — penalties, investigations, licence issues.
4. **Operational** — downtime, recovery cost, loss of records.
5. **Individual** — identity theft, distress, discrimination, physical harm (medical).
6. **Social** — chilling effects, loss of trust in digital services, unfair group outcomes.

### Viva Q&A
**Q. What are the two types of harm from data processing?** Insecure use (unauthorised) and imprecise use (authorised but badly executed).
**Q. Why does the law fail on imprecise use?** Because it checks purpose and legality, not the accuracy of outcomes.
**Q. What information is needed to judge whether a system is beneficial?** False-positive and false-negative rates plus the cost of each error.
**Q. Give one example of imprecise use causing harm.** Melanoma apps misclassifying 30% of melanomas.
**Q. List four harms from the GDPR's risk list.** Discrimination, identity theft, financial loss, reputational damage.
**Q. Why do markets not fix imprecision?** Incentives reward engagement and profit, not user welfare.

### Remember
insecure vs imprecise · FP/FN rates needed · 3/4 melanoma apps · Cochrane 2013 · Recital 75 harms.

---

# ═══════════════════════════════════════════
# TOPIC 10 — INTRODUCTION TO CRYPTOGRAPHY
# ═══════════════════════════════════════════
# PDF p41–43 (Stallings 1.5)

### Definition
**Cryptography** — the discipline of transforming data so that its meaning is hidden, it cannot be used without authorisation, and changes cannot go undetected. (NIST definition.)

**Cryptographic algorithm** — a well-defined computational procedure that takes inputs (often including a **key**) and produces an output.

### The four goals
| Goal | Meaning |
|---|---|
| **Confidentiality** | Only the intended reader can read it |
| **Integrity** | Nobody can change it without detection |
| **Authenticity** | You can prove who sent it |
| **Non-repudiation** | The sender cannot later deny sending it |

### Basic vocabulary (define each in one line)
- **Plaintext** — the original readable message.
- **Ciphertext** — the scrambled output.
- **Encryption** — plaintext → ciphertext.
- **Decryption** — ciphertext → plaintext.
- **Key** — the secret value that controls the transformation.
- **Cipher / algorithm** — the mathematical procedure.
- **Cryptanalysis** — attacking the algorithm using its structure or known plaintext.
- **Brute force** — trying every possible key (on average half the keyspace).

**Kerckhoffs's principle (implied in the book):** the algorithm can be public; security must rest on the **key**. That is why NIST recommends standard algorithms (AES, SHA) rather than secret ones.

### Three families of algorithms (Figure 1.4)
| Family | Keys used | Examples | Used for |
|---|---|---|---|
| **Keyless** | none | **Hash function**, pseudorandom number generator | Integrity, fingerprints |
| **Single-key (symmetric)** | one **secret** key | **Block cipher** (AES, DES), **stream cipher**, **MAC** | Bulk encryption, integrity |
| **Two-key (asymmetric)** | **public + private** pair | **RSA**, **ECC**, **DSA/ECDSA** | Key exchange, signatures, authentication |

### Where cryptography is used in privacy
- Encrypt stored data and data in transit.
- Hash and salt passwords.
- Sign documents and software.
- Build MACs to detect tampering.
- Enable anonymous credentials, secure multi-party computation and zero-knowledge proofs (advanced).

### Viva Q&A
**Q. Define cryptography.** The science of transforming data to protect confidentiality, integrity, authenticity and non-repudiation.
**Q. What is a key?** A value that controls the encryption/decryption transformation; security depends on its secrecy.
**Q. Name the three families of cryptographic algorithms.** Keyless, single-key, two-key.
**Q. What is cryptanalysis?** Attacking a cipher by studying the algorithm and known plaintext/ciphertext pairs.
**Q. What is brute force?** Trying all possible keys; on average half the keyspace.
**Q. Difference between encryption and encoding?** Encoding is for format (Base64), not secrecy; encryption uses a key and provides confidentiality.

### Remember
4 goals · plaintext/ciphertext/key · 3 families · keyless = hash · single = AES · two = RSA.

---

# ═══════════════════════════════════════════
# TOPIC 11 — SYMMETRIC ENCRYPTION
# ═══════════════════════════════════════════
# PDF p43–45 (Stallings 1.6) · p51–53 (AES, key lengths)

### Definition
**Symmetric encryption** (also called **secret-key** encryption): the **same key** is used to encrypt and decrypt.

**In simple words:** one lock, one key, shared by both people.

### The five ingredients (Figure 1.5) — must know
1. **Plaintext** — the original data block.
2. **Encryption algorithm** — does substitutions and transformations.
3. **Secret key** — an input; the exact transformations depend on it.
4. **Ciphertext** — the scrambled output. Depends on plaintext **and** key.
5. **Decryption algorithm** — the inverse; uses ciphertext + the same key.

### The two security requirements
1. **A strong algorithm.** Even if the attacker knows the algorithm and has ciphertexts (and even matching plaintexts), they must not be able to decrypt or find the key.
2. **A secure key.** Sender and receiver must get the key safely and keep it secret. If the key leaks, everything using that key is readable.

### Key distribution — three ways
1. One party generates the key and sends it securely to the other.
2. Both parties run a **key-exchange protocol** and derive the same key.
3. A **third party** generates the key and sends it to both.

**How to send a new key safely:** encrypt it with an **older shared key**, or encrypt it with **public-key cryptography**.

### Two ways to attack a symmetric cipher
| Attack | How it works | Defence |
|---|---|---|
| **Cryptanalysis** | Uses the algorithm's structure, known plaintext, or patterns | Strong algorithm |
| **Brute force** | Tries every key (average half the keyspace) | Long keys |

**Danger:** if the key is found, **all past and future messages** under that key are exposed.

### Block cipher vs stream cipher
- **Block cipher** — encrypts fixed-size blocks (e.g., 128 bits) at a time. Example: **AES**.
- **Stream cipher** — encrypts bit by bit using a keystream. Good for real-time data.

### Approved algorithms and key sizes (PDF p51–53)
- **AES** — Advanced Encryption Standard — key sizes **128, 192 or 256 bits**. The worldwide standard. (DES is obsolete: 56-bit key is too short.)
- **MAC** — Message Authentication Code — uses a secret key plus a hash to check integrity (not confidentiality).
- **Lightweight cryptography** — small, low-power algorithms for **IoT** devices.
- **Post-quantum cryptography** — new asymmetric algorithms, because quantum computers would break RSA/ECC. Symmetric algorithms are much less affected.

### The main weakness
**Key distribution.** With n people, symmetric encryption needs about n(n−1)/2 keys. This does not scale — which is exactly why asymmetric encryption exists.

### Viva Q&A
**Q. What are the five ingredients of a symmetric cipher?** Plaintext, encryption algorithm, secret key, ciphertext, decryption algorithm.
**Q. How many keys for two people to communicate?** One shared secret key.
**Q. What are the two ways to attack a cipher?** Cryptanalysis and brute force.
**Q. Why is key distribution a problem?** Both sides must share the key safely; the number of keys grows very fast as users increase.
**Q. Which symmetric algorithm is recommended today and with what key sizes?** AES, 128/192/256 bits.
**Q. Difference between a block and a stream cipher?** Block encrypts fixed blocks; stream encrypts bit by bit with a keystream.
**Q. Why is DES not used?** Its 56-bit key is too short for brute force today.

### Remember
5 ingredients · 2 requirements · 3 key-distribution ways · 2 attack types · AES 128/192/256.

---

# ═══════════════════════════════════════════
# TOPIC 12 — ASYMMETRIC ENCRYPTION
# ═══════════════════════════════════════════
# PDF p45–48 (Stallings 1.7)

### Definition
**Asymmetric (public-key) encryption** uses **two related keys**: a **public key** that everyone may know, and a **private key** that only the owner knows. What one key locks, the other opens.

**In simple words:** a public mailbox slot (anyone can drop a letter in) and a private key to open it.

### The six ingredients
1. Plaintext
2. Encryption algorithm
3. **Public key**
4. **Private key**
5. Ciphertext
6. Decryption algorithm

### How the keys are made
Generate a random number → compute the **private key** from it → compute the **public key** from the private key.
You **cannot** compute the private key from the public key.

### Two directions — and this is the exam trick
| Direction | Who encrypts with what | Who can read | Gives you |
|---|---|---|---|
| **Confidentiality** | Alice encrypts with **Bob's public key** | Only Bob (his private key) | Secrecy |
| **Authentication** | Alice encrypts/signs with **her own private key** | Anyone with Alice's public key | Proof it came from Alice |

**Remember the rule:** *encrypt to the other person's public key for secrecy; encrypt with your own private key for proof.*

### Four uses of public-key cryptography
1. **Encryption** (confidentiality)
2. **Digital signature** (authentication + integrity + non-repudiation)
3. **Key exchange** — safely send a symmetric key
4. **User authentication** — prove a user or service is genuine

### The big limitation
Public-key algorithms are **much slower** than symmetric ones. So they are used only for **small blocks** — a key or a hash.

### Therefore: hybrid encryption (the real-world answer)
1. Use asymmetric crypto once to share a **symmetric session key**.
2. Use **AES** with that session key for the actual data.
This is how **TLS/HTTPS** works.

### Symmetric vs asymmetric — the table
| Point | Symmetric | Asymmetric |
|---|---|---|
| Keys | One shared **secret** key | A **public/private** pair |
| Speed | Fast | Slow |
| Key distribution | Hard (must share securely) | Easy (public key is published) |
| Number of keys for n users | ~n(n−1)/2 | 2 per user |
| Provides non-repudiation | **No** (both share the key) | **Yes** (only one holds the private key) |
| Typical use | Bulk data | Key exchange, signatures |
| Examples | AES, DES, 3DES | RSA, ECC, DSA |

### Algorithms to name
- **RSA** — based on factoring large numbers. Recommended size **2048 bits**.
- **ECC (elliptic curve)** — same security with a much smaller key (e.g., **224 bits** for ECDSA).
- **Diffie–Hellman** — key exchange only, not encryption.

### Viva Q&A
**Q. Why is asymmetric encryption called public-key cryptography?** Because one key is published openly and only the other is kept private.
**Q. Can you encrypt with a private key?** Yes. That is how digital signatures work — anyone can verify with the public key.
**Q. Why do we still use symmetric encryption?** It is far faster, so it encrypts the bulk data.
**Q. What is hybrid encryption?** Asymmetric crypto to exchange a symmetric key, then symmetric crypto for the data.
**Q. How many keys for n users in asymmetric crypto?** Two per user (one public, one private).
**Q. Why is RSA-2048 recommended?** Smaller keys are considered breakable with modern computing.
**Q. Which gives non-repudiation — symmetric or asymmetric?** Asymmetric, because only one person holds the private key.

### Remember
2 keys, 2 directions · encrypt-to-public = secrecy, sign-with-private = proof · 4 uses · slow → hybrid · RSA 2048, ECDSA 224.

---

# ═══════════════════════════════════════════
# TOPIC 13 — HASHING
# ═══════════════════════════════════════════
# PDF p48–50 (Stallings 1.8) · p51–53 (SHA sizes) · p207–208 (Jarmul: hashing as pseudonymization)

### Definition
A **hash function** takes input of **any length** and produces output of **fixed length** (the **hash value**, **digest** or **fingerprint**).

**In simple words:** a fingerprint for data. Same data → same fingerprint. Change one bit → completely different fingerprint.

### It is one-way and many-to-one
- **One-way:** you cannot go back from the hash to the original.
- **Many-to-one:** different inputs *can* produce the same hash (a **collision**). Good hash functions make this practically impossible to find.

### The six requirements (Table 1.3)
1. **Variable input size** — works on any length of data.
2. **Fixed output size** — always the same length (e.g., SHA-256 → 256 bits).
3. **Efficiency** — fast to compute.
4. **Preimage resistance (one-way)** — given h, you cannot find x with H(x) = h.
5. **Second-preimage resistance (weak collision)** — given x, you cannot find a different y with the same hash.
6. **Collision resistance (strong)** — you cannot find **any** two inputs with the same hash.
7. Also **pseudorandom output**.

### Use 1 — message authentication (integrity)
Steps:
1. Sender computes **H(message)**.
2. Encrypts the hash with the **shared secret key**.
3. Sends message + encrypted hash.
4. Receiver decrypts the hash, recomputes H(message), and compares.

If they match: the message was **not altered**, and it came from someone who has the key. Add a timestamp or sequence number to stop **replay**.

This is essentially a **MAC (Message Authentication Code)**.

### Use 2 — digital signatures
Hash first, then sign the hash (see Topic 14). Faster, and any change to the document changes the hash.

### Use 3 — password storage (the practical one)
Never store the password. Store **salt + hash**.

- **Salt** = random value added to each password before hashing, stored with the hash.
- **Why salt?** Two users with the same password get different hashes, so an attacker cannot use a pre-computed **rainbow table**, and cannot see that two accounts share a password.
- **Why slow hashes?** Use bcrypt, scrypt, Argon2 or PBKDF2, which are deliberately slow, so brute force is expensive. SHA-256 alone is too fast for passwords.

**SHA-256 example:** `hashlib.sha256(password.encode()).hexdigest()` gives 64 hex characters (256 bits).

### Hashing vs encryption — the table
| Point | Hashing | Encryption |
|---|---|---|
| Direction | **One-way** (cannot reverse) | **Two-way** (can decrypt) |
| Key | No key (salt is not a key) | Needs a key |
| Output size | Fixed | Same size as input (approx.) |
| Purpose | Integrity, password storage | Confidentiality |
| If attacker gets it | Cannot recover original (if strong) | Can recover if they get the key |
| Example | SHA-256, SHA-3, bcrypt | AES, RSA |

### Hashing is not anonymization (Jarmul's warning)
- Hashing is **deterministic**: the same input always gives the same hash, so records remain **linkable**.
- Low-entropy values (phone numbers, PIN codes, emails) can be **brute-forced** by hashing every possibility.
- So hashing is **pseudonymization**, not anonymization.

### Common algorithms
- **MD5** — broken (collisions easy). Do not use.
- **SHA-1** — broken (collisions demonstrated). Do not use for security.
- **SHA-2** family — SHA-224, SHA-256, SHA-384, SHA-512. Still secure.
- **SHA-3** — different internal design; a backup if SHA-2 is ever broken.
- **bcrypt / scrypt / Argon2** — for passwords (slow by design).

### Viva Q&A
**Q. Define a hash function.** A one-way function that maps any-length input to a fixed-length digest.
**Q. Can a hash be decrypted?** No. It is one-way; you can only compare hashes (or guess inputs and hash them).
**Q. What is a collision?** Two different inputs producing the same hash. Good hashes make this infeasible.
**Q. What is a salt and why is it used?** Random data added before hashing, so identical passwords give different hashes and rainbow tables fail.
**Q. Why is SHA-256 preferred over MD5?** MD5 has practical collisions; SHA-256 does not.
**Q. Difference between hashing and encryption?** Hashing is one-way without a key; encryption is reversible with a key.
**Q. Is hashing anonymization?** No — it is pseudonymization; identical inputs stay linkable.
**Q. How long is a SHA-256 hash?** 256 bits = 64 hex characters.

### Remember
6 requirements · one-way, fixed length · salt prevents rainbow tables · SHA-2/SHA-3 224–512 · hashing ≠ encryption ≠ anonymization.

---

# ═══════════════════════════════════════════
# TOPIC 14 — DIGITAL SIGNATURES (+ PKI)
# ═══════════════════════════════════════════
# PDF p50–51 (Stallings 1.9) · p53–56 (PKI, certificates)

### Definition (NIST FIPS 186-4)
A **digital signature** is the result of a cryptographic transformation of data that provides **origin authentication**, **data integrity**, and **signatory non-repudiation**.

**In simple words:** a cryptographic stamp that proves **who** signed and that **nothing changed** afterwards.

### The process — 4 steps
1. Bob computes the **hash** of the message.
2. Bob encrypts that hash with **his private key** → this is the **signature**.
3. Bob sends **message + signature**.
4. The receiver computes the hash again, and verifies the signature using **Bob's public key**.

If verification succeeds: the message came from Bob and was not modified.

### What it proves (three properties)
| Property | Why |
|---|---|
| **Origin authentication** | Only Bob has Bob's private key |
| **Integrity** | Any change to the message changes the hash, so verification fails |
| **Non-repudiation** | Bob cannot deny signing, because nobody else could produce that signature |

**It does NOT provide confidentiality.** Anyone can read the message; a signature only proves origin and integrity. For secrecy, also encrypt with the receiver's public key.

### Where digital signatures are used
- Signing email (sender authentication).
- Signing software (anti-tampering, update security).
- Signing documents and contracts (e-signature, e-governance).
- Authenticating online entities (TLS certificates).
- Verifying authorship and integrity of digital data.

### Digital signature vs electronic signature (asked often)
| Point | Digital signature | Electronic signature |
|---|---|---|
| Nature | A **cryptographic** technique | Any electronic mark (typed name, scanned signature, click-to-accept) |
| Technology needed | Public key cryptography + hash | None specific |
| Security | Cryptographically verifiable | Depends on the process; often no cryptographic proof |
| Legal weight | Strong, non-repudiable | Valid where the law allows, but easier to dispute |
| Example | A PDF signed with a certificate | A scanned signature on a PDF |

**One line:** every digital signature is an electronic signature; not every electronic signature is a digital signature.

### PKI — Public Key Infrastructure (PDF p53–56)
**Problem it solves:** if people just publish their public keys, an attacker can publish *their own* key and claim it is yours. A central key directory does not scale.

**Solution: the public-key certificate.**
A certificate contains:
- the owner's identity,
- the owner's **public key**,
- CA information and validity dates,
and it is **digitally signed by a trusted Certification Authority (CA)**.

Anyone can check the certificate with the CA's public key. So the key is bound to the identity **without contacting the CA every time**. Format: **X.509**.

**PKI components**
| Component | Job |
|---|---|
| **End entity** | The user, device or process that owns the certificate |
| **CA (Certification Authority)** | Signs certificates; issues CRLs; the trust anchor |
| **RA (Registration Authority)** | Checks identity of people requesting certificates (optional) |
| **Repository** | Stores and serves certificates and CRLs (e.g., LDAP) |
| **Relying party** | Anyone who trusts a certificate to make a decision |
| **CRL** | Certificate Revocation List — certificates cancelled before expiry |

**Why a certificate is revoked:** the private key is suspected compromised, the user is no longer certified, or the certificate itself is compromised.

**Hierarchy:** a **root CA** signs subordinate CAs. Root certificates are pre-installed in browsers, phones and operating systems — that is why HTTPS "just works".

### Viva Q&A
**Q. What is a digital signature?** A cryptographic value created with the signer's private key that proves origin, integrity and non-repudiation.
**Q. Why do we hash before signing?** Signing is slow and works on small blocks; signing the hash also gives integrity for the whole document.
**Q. Can a digital signature be forged?** Not without the private key. That is the security assumption.
**Q. Does a digital signature provide confidentiality?** No. It proves origin and integrity only.
**Q. Digital vs electronic signature?** Digital uses cryptography and a key pair; electronic is any electronic mark.
**Q. What is a digital certificate?** A CA-signed block containing an identity and a public key.
**Q. What is a CRL?** A list of certificates revoked before their expiry date.
**Q. Difference between CA and RA?** CA signs and issues certificates; RA verifies identities for the CA.

### Remember
FIPS 186-4 · hash → sign with private → verify with public · 3 properties · X.509 · CA/RA/repository/CRL · no confidentiality.

---

# ═══════════════════════════════════════════
# TOPIC 15 — HARMS ASSOCIATED WITH DATA COLLECTION
# ═══════════════════════════════════════════
# PDF p5–9, p161–163 (public attitudes, use cases)

### Why do companies collect so much data?
- To understand customers: spending patterns, credit-card use, investment behaviour, health.
- To provide value-added services, which raise revenue.
- To outsource work: IT support, testing, data mining, analytics, BPO.

**The catch:** the same data contains PII, which can be exploited. And outsourcing means the data leaves the organisation's control.

### What the public says (survey findings from the book)
**Benefits people value:** better or cheaper services · more personalised services · crime prevention · convenience.
**Harms people fear:** loss of control over data · privacy invasion (people knowing things about you) · identity theft and fraud · nuisance marketing and bad targeting · **discrimination** (by government or insurers).
**Also:** people distrust how companies use data and feel they are not told how they benefit.

### The privacy paradox (again, now as a "harm" question)
People express strong concern but keep sharing. Reasons given in research:
- they do not understand privacy policies;
- they do not understand how anonymised profiles are traded;
- they feel **resigned** — they believe they are getting a bad deal but have no better option.

**Taylor's conclusion:** the behaviour is rational, not contradictory. The market hides the price of the deal.

### Surveillance capitalism (Zuboff)
Business model: collect behavioural data → predict behaviour → sell targeted outcomes. It is the main value driver in retail, finance and media, and governments copy it for policing and public services.

### The harms of collection itself (before any misuse)
1. **Chilling effect** — people change behaviour when they know they are watched.
2. **Loss of autonomy** — decisions are shaped by profiling.
3. **Power asymmetry** — the collector knows more than the person.
4. **Aggregation risk** — harmless data becomes harmful when combined (see Topic 16).
5. **Mission creep** — data collected for one purpose slowly gets used for others.
6. **Security exposure** — every collection creates a future breach target. The only data that cannot leak is data you never collected.

### The book's use-case list (PDF p163–166)
| Use case | Data state | Protection needed |
|---|---|---|
| Data mining and analysis | At rest | Anonymization |
| Application testing | At rest | Anonymized / synthetic test data |
| Business operations (BPO) | In motion (live) | **Tokenization** at run time |
| Application support | In motion | Run-time masking |
| Auditing and reporting | Both | Access control + aggregation |

### Viva Q&A
**Q. Why do organisations collect personal data?** To understand customers, improve services, increase revenue, and support analysis and testing.
**Q. What harms arise from collection itself?** Chilling effects, loss of autonomy, power imbalance, aggregation risk, mission creep, and creating a breach target.
**Q. What is the privacy paradox?** Concerned behaviour in surveys but continued sharing in practice.
**Q. What is surveillance capitalism?** A business model that converts behavioural data into predictions and sells the outcomes.
**Q. Why is "don't collect it" the strongest privacy control?** Data that is never collected cannot be leaked, misused, or subpoenaed.

### Remember
benefits vs fears · privacy paradox · Zuboff · 5 at-rest/in-motion use cases · data minimisation is the strongest control.

---

# ═══════════════════════════════════════════
# TOPIC 16 — HARMS ASSOCIATED WITH DATA USE AND REUSE
# ═══════════════════════════════════════════
# PDF p9–12 (insecure vs imprecise) · p88–90 (re-identification, aggregation) · p161–162

### The four ways reuse causes harm
1. **Secondary use / function creep** — data collected for purpose A is used for purpose B. Example: a loyalty card used to infer pregnancy.
2. **Aggregation** — combining datasets. Harmless facts become identifying when joined.
3. **Re-identification** — de-anonymised data is linked back to a person.
4. **Imprecise use** — authorised use, but the algorithm is wrong (Topic 9).

### Re-identification (define properly)
**De-identification** = remove or obscure PII.
**Re-identification** = re-establish the link between de-identified data and a person.
**Anonymization** = de-identification where no code or key exists to reverse it.

**How re-identification is done:**
- Using a stored **code, algorithm or pseudonym** (if the key still exists, it is not anonymized).
- **Linking** with a public dataset (voter rolls, social media, purchase history).
- Using **background knowledge** (Topic 19).

**The classic example (Sweeney):** the Massachusetts hospital released "anonymized" records. Sweeney joined them with **voter registration data** using **ZIP + birth date + gender**, found Governor **William Weld's** record, and mailed it to him. The release was withdrawn.

### Aggregation and inference
- Combining data creates **new facts** that were never collected.
- Example: location data → home address, workplace, religion (from visits), medical conditions (from clinic visits).
- The book's warning: *"the whole becomes greater than the parts"*.

### The precautionary principle for reuse
Because you cannot predict all future re-identification methods, the safe approach is:
1. collect less,
2. keep it shorter,
3. aggregate it more,
4. and treat all released data as potentially identifiable.

### Use and reuse harms — summary table
| Harm | Cause | Example |
|---|---|---|
| Function creep | New purpose without consent | Loyalty data used for pregnancy prediction |
| Discrimination | Profiling by segment | Insurance or credit refusal |
| Differential pricing | Personalised pricing | Same product, higher price for you |
| Nuisance / manipulation | Targeting | Endless personalised ads, filter bubbles |
| Identity theft | Leak or sale of identifiers | Card and SSN misuse |
| Loss of autonomy | Behaviour shaping | Recommendation and persuasion systems |

### Viva Q&A
**Q. What is secondary use?** Using data for a purpose different from the one it was collected for.
**Q. What is re-identification?** Linking de-identified data back to a specific person.
**Q. Difference between de-identification and anonymization?** De-identification may be reversible with a key; anonymization has no key and cannot reasonably be reversed.
**Q. How did Sweeney re-identify Governor Weld?** By joining hospital data with voter records on ZIP, birth date and gender.
**Q. Why is aggregation risky?** Combined data creates new, more sensitive facts, and differencing two releases can isolate one person.
**Q. What is the best defence against reuse harm?** Data minimisation plus purpose limitation plus strong anonymization (preferably differential privacy).

### Remember
secondary use · aggregation · re-identification (Sweeney/Weld) · de-identification ≠ anonymization · minimisation is the base defence.

---

# ═══════════════════════════════════════════
# TOPIC 17 — INTRODUCTION TO DATA ANONYMIZATION
# ═══════════════════════════════════════════
# PDF p161–172 (Venk 1.2.2, 1.4–1.5) · p88–89 (Stallings 3.2)

### Definition
**Anonymization** = a process that **logically separates identifying information (EI and QI) from sensitive data (SD)**, so an adversary cannot link a person to their sensitive facts.

**Formula from the book:** D′ = T([D_QI])
- **EI** → completely masked, removed from the released data.
- **QI** → **transformed** by function T.
- **SD** → **left in original form**, so analysis still works.

**In simple words:** the sensitive facts stay; the link to the person is broken.

### The key idea behind it
Anonymized data is **not** useless data. That is the whole point. The medical facts are still true, and researchers can still study them — they just cannot see who the patient is.

### Why organisations anonymize (5 reasons)
1. **Legal compliance** — GDPR allows use of anonymous data outside the personal-data rules; HIPAA and DPDP encourage it.
2. **Sharing** — vendors, researchers and testers can work without seeing PII.
3. **Data mining and analytics**.
4. **Software testing** — realistic test data without real customers.
5. **Outsourcing / BPO** — work can be sent offshore safely.

### Privacy vs anonymity (Skopek) — the clean distinction
| | Known | Unknown |
|---|---|---|
| **Privacy** | Identity | The fact |
| **Anonymity** | The fact | Identity |

So "anonymity" answers "who?", "privacy" answers "what?".

### The four data-protection methods (PDF p167)
| Method | What it does | Strength | Weakness |
|---|---|---|---|
| **Cryptography** | Encrypts the data | Very strong | Unreadable → no analytics; key management; key loss = total loss |
| **Anonymization** | Changes values but keeps meaning | Data stays usable | Hard balance of privacy vs utility |
| **Tokenization** | Replaces values with tokens (same format) | Token useless outside its application | Needs a token vault; not for analytics |
| **Hashing** | One-way transformation | Irreversible | Linkable; brute-forceable for low-entropy data |

**Advanced options to name:** secure multi-party computation (MPC) and zero-knowledge proofs (ZKP) — compute on data without revealing it.

### Privacy vs utility — the trade-off (PDF p168–172)
- **Cryptography = 0 or 1:** encrypted data has full privacy and zero utility; decrypted data has full utility and zero privacy.
- **Anonymization = shades of grey:** you choose how much to distort, so you can tune both.
- **Anonymization is an optimization problem:** produce the dataset with the **smallest distortion** that still meets the privacy requirement.
- **Utility comes from correlation:** the QI–SD correlation is what makes data useful. Distorting QI weakens that correlation. If you destroy it entirely, the data is useless.

### The HIPAA example (best example to quote)
HIPAA lists **18 identifiers**, including **admission date**. If you anonymize the admission date, you can no longer study how quickly treatment started — so medical research suffers. That is the trade-off in one example.

### Measuring privacy and utility (short version)
- **Privacy:** (a) **statistical** — how much the perturbed values vary; (b) **probabilistic** — what an adversary with **background knowledge** can infer.
- **Utility:** how close the anonymized QI distribution is to the original (statistical distance), plus how much correlation survives.

### Viva Q&A
**Q. Define anonymization.** Irreversibly removing the link between a person's identity and their sensitive data.
**Q. What is the formula D′ = T(D_QI)?** Mask EI, transform QI, leave SD unchanged.
**Q. Difference between anonymization and pseudonymization?** Pseudonymization is reversible with a key and stays linkable; anonymization should not be reversible.
**Q. Why is anonymized data still useful?** Because the sensitive facts and their correlations are kept.
**Q. What is the privacy–utility trade-off?** Stronger protection reduces analytical usefulness; good design balances both.
**Q. Give an example where privacy law hurts research.** HIPAA anonymizes admission date, blocking treatment-timing studies.
**Q. Which method gives no utility at all?** Encryption (until it is decrypted).

### Remember
D′ = T(QI) · mask EI, transform QI, keep SD · 4 methods · crypto = 0/1, anonymization = grey · HIPAA 18 identifiers.

---

# ═══════════════════════════════════════════
# TOPIC 18 — DATA ANONYMIZATION TECHNIQUES
# ═══════════════════════════════════════════
# PDF p207–210 (pseudonymization) · p212–242 (DP, k-anonymity) · p174–177

### Map of all techniques
| Family | Technique | What it does |
|---|---|---|
| **Masking / substitution** | Masking, tokenization, pseudonyms | Replace identifiers with fake values |
| **Non-perturbative** | **Generalization**, **suppression** | Make values less precise; delete rows |
| **Perturbative** | Noise addition, swapping | Change values slightly |
| **Group-based** | **k-anonymity**, **l-diversity**, **t-closeness** | Ensure each record hides in a group |
| **Statistical** | **Differential privacy** | Add calibrated noise with a mathematical guarantee |

### 18.1 Pseudonymization (Jarmul)
Replace identifiers with **pseudonyms**. Keeps **linkability**, so it suits internal use.

| Approach | How | Example |
|---|---|---|
| **Masking** | Replace with a placeholder | `888-23-5322 → <XXX-XX-5322>` |
| **Tokenization (table)** | Lookup table replaces value one-to-one | `Mondo Bamber → Fiona Molyn` |
| **Hashing** | One-way but deterministic | `foo@bar.com → 32dz22945…` |
| **Format-preserving encryption** | Encrypts but keeps the format | `(0)30 4344 3333 → (0)44 4627 1111` |

**Benefit:** you can still join datasets internally; format stays valid.
**Warning (say this in viva):** *pseudonymization is **not** anonymization.* Linkage attacks can re-identify it, and it creates a **false sense of security**.

### 18.2 k-anonymity
**Origin:** Sweeney re-identified Governor Weld using ZIP + birth date + gender. She proposed k-anonymity to stop **linkage attacks**.

**How it works:** generalize QIs and remove rows until every combination of QI values appears **at least k times**. Then no person is unique.

**Example (k = 2):** ages 20–40 and 60+ instead of exact ages; ZIP `11189 → 1118*`.

**Failure — homogeneity:** if *all* 20–40-year-olds in ZIP 1118* have COVID, knowing your age and ZIP still reveals your diagnosis. k-anonymity hides **identity**, not the **attribute**.
**Real case:** an edX dataset was de-anonymised using LinkedIn.

### 18.3 l-diversity
Adds one rule: each group must have at least **l different sensitive values**. This fixes homogeneity.

**Failure — skew:** to satisfy it you must drop rows, so the dataset becomes unrepresentative (flu appears more common than COVID, unlike reality). Utility collapses.

### 18.4 t-closeness
Adds one more rule: each group's sensitive-value distribution must be within **t** of the **global** distribution.

**Failure — the punchline:** pushed to the limit, no rows can be released at all. The book's table ends up **empty**.

**The verdict to memorise:** *k-anonymity is a hatchet where you need a chisel* — no measurable guarantee, dataset-specific, compute-heavy, and it injects bias. That is why **differential privacy** replaced it.

### 18.5 Differential privacy (the current gold standard)
**The problem DP solves:** Dwork proved that **any** data release allows some information gain, because you cannot know the attacker's **auxiliary information** (now or in the future). So "is it anonymous?" is the wrong question. The right question is: **how much privacy loss?**

**Definition (know the symbols):**
Two databases D1 and D2 differ by **one person**. Algorithm A is ε-differentially private if, for every output set S:

**P[A(D1) ∈ S] ≤ e^ε × P[A(D2) ∈ S]**

**Plain English:** by looking at the output, an attacker cannot tell whether **you** were in the dataset, beyond a factor of e^ε.

**Two famous illustrations:**
- *Height example:* if someone knows you are 2 cm taller than the average, and the average is published, they can compute your exact height — even if you were never in the dataset.
- *Salary dashboard:* if the average salary rises by 1,000 after you join, and I know the team size, I can estimate your salary.

**Epsilon (ε) — privacy loss:**
- Smaller ε = more privacy, more noise.
- **ε ≈ 1 or below** is the usual recommendation.
- ε = 1 limits an attacker who was 50% sure to about 50% ± 20%.

**What DP guarantees / does not guarantee**
| It guarantees | It does not guarantee |
|---|---|
| A probabilistic **bound** on information gain | Zero information loss |
| A way to **measure and track** privacy loss | Protection of **group-level** facts |
| **Plausible deniability** for each person | A fix for every use case |
| Freedom from needing to model auxiliary information | That results are always accurate |

### 18.6 The Laplace mechanism (the main DP tool)
**Idea:** add random noise from the **Laplace distribution**, scaled to the query's sensitivity.

**Formula:** noise scale **b = sensitivity / ε**.

**Code shape:**
```python
noisy = value + np.random.laplace(0, sensitivity/epsilon)
```

**Never reveal how much noise you added** — that alone leaks the answer.

### 18.7 Sensitivity — the key idea
**Sensitivity** = the maximum change one person can cause in a query result.
- **Count** → sensitivity **1**.
- **Sum** → unbounded (one person with a huge value changes it a lot).
- **Average** → depends on sum and count.
- **Min / max** → unbounded and dangerous.
- **Fix: clamping** — bound the values first. If ages are clamped to 20–70, the sum's sensitivity becomes **50**.
- Rating 0–5 → sensitivity 5.

**Rule:** noise must be as large as sensitivity / ε. Bigger sensitivity → more noise → less utility.

### 18.8 Privacy budget and composition
- ε **adds up**. Two queries at ε = 0.5 cost 1.0 in total.
- So you keep a **privacy budget** and allocate it across queries.
- Spend more ε where accuracy matters (the US Census spent more on small areas).
- Libraries track the budget for you.

### 18.9 Gaussian mechanism
Relaxes the definition by adding **δ** (a small failure probability):

**P[A(D1) ∈ S] ≤ e^ε × P[A(D2) ∈ S] + δ**

- **δ must be tiny**: ≤ 1/n or ≤ 2⁻³⁰.
- Gaussian gives (ε, δ)-DP; Laplace gives (ε, 0)-DP.
- **Scaling difference (memorise):** Laplace noise grows **linearly** with k (number of statistics one person can affect) — L1 norm. Gaussian noise grows with **√k** — L2 norm. So Gaussian is better when one person can influence many values.

### 18.10 k-anonymity vs differential privacy (the comparison table)
| Point | k-anonymity | Differential privacy |
|---|---|---|
| Type | Grouping + generalization | Noise + mathematical guarantee |
| Guarantee | Informal ("k people look alike") | Formal (ε bound) |
| Protects | Identity, not attributes | Individual influence |
| Attacker model | Ignored | Assumed worst case |
| Utility | Unpredictable, biased | Tunable via ε |
| Composition | Not defined | ε adds up |
| Status today | **Not recommended** | **Gold standard** |

### Viva Q&A
**Q. Name four anonymization techniques.** Pseudonymization, generalization/k-anonymity, noise addition (differential privacy), tokenization.
**Q. What does k in k-anonymity mean?** Each record must be indistinguishable from at least k−1 others on the quasi-identifiers.
**Q. Why does k-anonymity fail?** Homogeneity — if the whole group shares the sensitive value, the attribute leaks.
**Q. What does l-diversity add?** At least l different sensitive values per group.
**Q. What does t-closeness add?** The group distribution must be close (within t) to the global distribution.
**Q. State the definition of ε-differential privacy.** P[A(D1) ∈ S] ≤ e^ε × P[A(D2) ∈ S].
**Q. What is sensitivity?** The maximum change one person can cause in a query result.
**Q. Laplace vs Gaussian noise?** Laplace is (ε, 0) and scales linearly with k; Gaussian is (ε, δ), needs tiny δ, and scales with √k.
**Q. What is a privacy budget?** The total ε you allow across all queries; ε values add up.

### Remember
pseudonymization ≠ anonymization · k (identity) → l (attribute spread) → t (distribution) → empty table · DP = (ε, δ) · scale = sensitivity/ε · clamping.

---

# ═══════════════════════════════════════════
# TOPIC 19 — CHALLENGES IN DATA ANONYMIZATION
# ═══════════════════════════════════════════
# PDF p174–180 (Venk 1.7) · p213–215, p221–223 (Jarmul)

### The 6 general challenges
1. **Background knowledge** — the attacker may already know something about you, so the boundary between QI and SD is unclear.
2. **High dimensionality** — with many attributes, almost everyone becomes unique (**curse of dimensionality**).
3. **Data dependencies** — rows are not independent in graphs, time series, and longitudinal data.
4. **Utility loss** — stronger anonymization breaks correlations that the analysis needs.
5. **Reversibility** — any released data can potentially be re-identified. Dwork's proof says you cannot guarantee zero information gain.
6. **Bias injection** — anonymization can distort the data and create unfair outcomes (see DP and minority undercounting).

### Challenges by data type — the table you must be able to draw
| Data type | Structure | Main challenge |
|---|---|---|
| **Multidimensional (relational)** | Rows independent; columns = attributes | QI/SD boundary, high dimensionality, clusters, utility balance |
| **Transaction** | Sparse binary matrix (0/1), thousands of columns | Sparsity + high dimensionality; fixed-schema methods do not apply |
| **Longitudinal** | Repeated measures on the same person over time | Preserve clustering, within-cluster correlation and temporal order |
| **Graph (social network)** | Nodes + edges | Identity, link and content disclosure; graph metrics (centrality, betweenness) identify nodes |
| **Time series** | Long sequence of measurements | High dimensionality, growing size, must preserve mean/variance and support range queries |

### The three disclosure types (use in any anonymization answer)
1. **Identity disclosure** — you learn *who* the record belongs to.
2. **Attribute (content) disclosure** — you learn a *sensitive fact* about a person.
3. **Link (relationship) disclosure** — you learn that two people are *connected* (graph data).

### Graph data specifics
- More complex structure → **easier** re-identification.
- Attackers use **graph metrics**: betweenness, closeness, centrality, reachability, path length.
- Changing labels can change the whole network structure, so utility drops fast.

### Differential privacy's own challenges
- **Group privacy:** DP protects individuals, not groups. If a study shows a pay gap by gender, group membership itself is revealed.
- **Underrepresentation:** noise can make small groups disappear from histograms. The US Census debate: does DP undercount minorities, affecting funding and redistricting?
- **Budget exhaustion:** many queries use up ε quickly.
- **Privacy units:** if the unit is a *device* or a *day* instead of a person, guarantees weaken, and "superusers" stay exposed.

### The measurement challenge
You cannot easily prove anonymity. Privacy is **relative**:
- statistical measures compare variance;
- probabilistic measures depend on the attacker's background knowledge.
So design must be based on **threat modelling**, not on a single metric.

### Viva Q&A
**Q. Name four challenges in anonymization.** Background knowledge, high dimensionality, utility loss, data dependencies (also reversibility and bias).
**Q. Why is high dimensionality a problem?** With many attributes, almost every record becomes unique, so k-anonymity fails.
**Q. Why is graph data hard to anonymize?** Structure itself identifies nodes, and changing it destroys utility.
**Q. What are the three disclosure types?** Identity, attribute (content), link.
**Q. What is the "curse of dimensionality" in privacy?** As attributes increase, the chance of unique combinations rises, and generalization destroys utility.
**Q. What is DP's biggest limitation?** It protects individuals, not groups, and can erase small groups from results.
**Q. What is a privacy unit?** The entity the guarantee protects — usually one person, but it can be a device, day or action.

### Remember
6 challenges · 5 data types · 3 disclosures · DP = individual not group · background knowledge is the root problem.

---

# ═══════════════════════════════════════════
# TOPIC 20 — PRIVACY AND SURVEILLANCE
# ═══════════════════════════════════════════
# PDF p18–22 (Leenes §IV)

### Definition
**Surveillance** here means **systematic monitoring of people's behaviour and data** to classify them and intervene. It is done by companies (marketing) and by governments (policing, security, welfare).

**Important:** modern surveillance is not only watching. It is **predicting**.

### The 5-step model (draw this in the viva)
1. **Define** — choose a **propensity** of interest (likely to buy, likely to respond to a drug, likely to commit a crime) and find attributes linked to it.
2. **Identify** — collect attribute data and put people into **segments** ("terrorist threat", "white van man", "hypertensive").
3. **Intervene** — act differently per segment: wiretap some, advertise to some, prescribe to some.
4. **Observe outcomes** — collect what actually happened (was the person prosecuted? did the patient recover?).
5. **Test error rate** — compare predictions with outcomes, find **false positives and false negatives**, and compute net benefit.

Old surveillance stops at step 3. **Digital systems do steps 4 and 5 continuously**, which is what makes them powerful — and dangerous.

### Net benefit = the only honest measure
You need:
- the **false positive rate**,
- the **false negative rate**,
- the **cost of each type of error**.

Without these, you cannot say whether a surveillance system helps or harms.

**Breast-screening example:** a Cochrane meta-analysis suggested screening may cause **more harm than good** — the cost of unnecessary tests exceeds the benefit of earlier detection. You could never learn this from knowing the purpose of screening.

### Why surveillance drifts towards harm (4 market reasons)
1. **Proxy optimisation** — the algorithm is optimised for clicks or renewals, not for your welfare.
2. **Filter bubbles** — the system hides what displeases you, so you become less informed but more confident.
3. **Misaligned incentives** — the operator's best error trade-off is not yours.
4. **Addictive products** — the same machinery pushes gambling, loans and alcohol.

### Surveillance capitalism (Zuboff)
Data about behaviour is the raw material; prediction is the product. Markets reward more data and better prediction, not better outcomes for people.

### Privacy vs surveillance — the balance
| Privacy interest | Surveillance interest |
|---|---|
| Freedom from being watched | Security, fraud detection, public safety |
| Control over data | Efficiency, personalisation |
| Protection from discrimination | Targeting and risk scoring |

**Legal test (India):** any state surveillance needs **legality, legitimate aim, proportionality** (Puttaswamy). **⊕ EXTRA.**

### Viva Q&A
**Q. Define surveillance in the data context.** Systematic monitoring of behaviour to classify people and intervene.
**Q. What are the five steps of a surveillance system?** Define, identify, intervene, observe outcomes, test error rate.
**Q. What two numbers are needed to judge a surveillance system?** False-positive and false-negative rates (with their costs).
**Q. Why can a legal surveillance system still be harmful?** If its precision is low, it can harm people while fully complying with the law.
**Q. Give an example where surveillance may do net harm.** Breast-cancer screening, according to the Cochrane meta-analysis.
**Q. What is surveillance capitalism?** Selling predictions built from behavioural data.
**Q. Which constitutional test applies to state surveillance in India?** The Puttaswamy three-fold test.

### Remember
5 steps · FP/FN + costs · breast screening 2013 · proxy optimisation · filter bubbles · Puttaswamy test.

---

# ═══════════════════════════════════════════
# TOPIC 21 — ETHICS OF DATA COLLECTION AND USE
# ═══════════════════════════════════════════
# PDF p12–18, p22–25 (Leenes §III, §V) · p63–65 (PbD ethics)

### The ethics problem in one paragraph
Privacy law was written for the world of **files and filing cabinets**. It asks: was the purpose lawful, and did we get consent? It does not ask: **is this processing good for people?** Modern systems can be lawful, consented, well-documented — and still harm millions of people. That gap is the ethics problem.

### 21.1 Informed consent — and why it fails
The theory: if you are properly informed, you can judge the risk and benefit, and choose.

The reality (problems listed in the book):
1. **Complexity** — nobody understands the notices.
2. **Power imbalance** — you cannot negotiate with a platform.
3. **Breadth** — consent is asked for far more than the service needs.
4. **Non-obvious consequences** — you cannot see what the data will infer.
5. **Continuous sensing** — with always-on devices, there is no clear moment to ask.
6. **False assurance** — a privacy notice makes people feel protected when they are not.

**The medical analogy (very strong viva answer):** consent to medical treatment includes the risks **even when everything goes as planned**, and consent only works **inside a system of professional regulation and trust**. Privacy consent has no equivalent oversight, so it cannot carry the same weight.

**Trust (book definition):** a willing dependency on another's actions, limited to an area of need, and subject to **overt and covert testing**. Regulation is what makes trust testable.

### 21.2 Transparency — and its limit
GDPR transparency duties: information must be concise, intelligible, easily accessible, in clear language, free of charge, available in writing or orally.

**But transparency of purpose is not transparency of quality.** The book's central claim: knowing *what* an algorithm is for tells you nothing about whether it *works*. You need **outcome data**.

**"Right to explanation" — does not exist.** Wachter, Mittelstadt and Floridi (2016) show that GDPR Articles 13–15 and 22 give only a **generic** explanation: e.g., "the consequence of a credit check is that you may or may not get a loan". It does not reveal precision. Article 22 (right not to be subject to automated decisions) does not help someone who **wants** the service but safely.

### 21.3 The three things regulators should do
1. **Independent access for audit** — trusted third parties (or regulators) examine the system and the data. External black-box testing is weaker and more expensive.
2. **Split consent into "intervention" and "monitoring"** — consenting to have decisions made about you is different from consenting to be studied for accuracy. Monitoring access should be **easier** to give, because it protects everyone.
3. **Reform data ownership** — population data is *collectively* created; some datasets act like **public infrastructure**. Think access rights, not just private ownership.

### 21.4 Ethical frameworks you can name
| Framework | In one line | How it applies here |
|---|---|---|
| **Deontology** | Some acts are wrong regardless of outcome | Lying in a privacy notice is wrong even if nobody is caught |
| **Utilitarianism** | Judge by total benefit and harm | A system with more false positives than benefit is unethical |
| **Virtue ethics** | Ask what a responsible person would do | Would a careful engineer ship this? |
| **Contextual integrity (Nissenbaum)** | Privacy = information flows appropriate to the context | A photo shared with friends should not reach an insurer |
| **boyd's social view** | Privacy = collective understanding of social boundaries | A whisper and a shout are different, even with the same words |

### 21.5 Ethical rules for collection and use (practical checklist)
1. Collect only what you can justify.
2. Tell people plainly, and let them withdraw easily.
3. Do not use data for a purpose people would not expect.
4. Test for bias before deployment, and monitor after.
5. Publish accuracy (FP/FN) honestly.
6. Give a human review path for high-impact decisions.
7. Delete when the purpose ends.
8. Treat "legal" as the minimum, not the goal.

### Viva Q&A
**Q. Why does informed consent fail in practice?** Complexity, power imbalance, broad consent, hidden consequences, and no clear moment of consent.
**Q. Does GDPR give a right to explanation of algorithms?** Not in a meaningful sense — only a generic explanation of consequences.
**Q. What is needed to make consent meaningful?** Transparency about **outcomes (accuracy)**, plus independent oversight and trust.
**Q. Why separate consent for intervention and monitoring?** Because monitoring protects others by enabling audit, while intervention affects you directly.
**Q. What is contextual integrity?** Information flows must match the norms of the context in which the data was given.
**Q. Give one ethical rule for data collection.** Collect only what you can justify, and delete it when the purpose ends.

### Remember
6 consent failures · medical analogy · "no right to explanation" · 3 regulatory fixes · Nissenbaum + boyd · legal ≠ ethical.

---

# ═══════════════════════════════════════════
# TOPIC 22 — BIAS AND DISCRIMINATION IN DATA ANALYSIS
# ═══════════════════════════════════════════
# PDF p131–132 (GDPR fairness/profiling) · p15 (differential harm) · p221–223 (DP bias)

### Definitions
- **Bias** — a systematic error that pushes results in one direction.
- **Algorithmic bias** — bias that enters through data, design, or use.
- **Discrimination** — unfair different treatment of a person or group because of a protected characteristic (race, sex, religion, caste, disability, age).

**Simple version:** bias is the flaw; discrimination is the harm.

### The 6 sources of bias
| # | Source | What happens | Example |
|---|---|---|---|
| 1 | **Historical bias** | Data records past unfairness | Hiring data reflects past male hiring |
| 2 | **Representation bias** | Some groups are missing or rare in the data | A face dataset with few dark-skinned faces |
| 3 | **Measurement bias** | The label or proxy is wrong | Using arrests as a proxy for crime |
| 4 | **Proxy discrimination** | A neutral field stands in for a protected one | ZIP code standing in for race |
| 5 | **Deployment bias** | The model is used for a different purpose | A risk model used for punishment, not support |
| 6 | **Feedback loops** | Predictions shape future data | Policing more in one area creates more arrests there |

### Examples from the book
- A **data broker** sells consumer profiles to finance companies without permission; people are categorised and put at a financial disadvantage.
- A **resume-aggregating service** uses gender in matching, and its algorithm is inadvertently **biased against women**.
- **Insurance or credit refusal** based on inferred profiles.
- **Differential pricing** — the same product costs more for some people.
- **Profiling** creates **derived data** that the person never provided — GDPR's fairness principle covers this.

### GDPR's fairness principle on profiling
- **Profiling** = automated evaluation of a person to analyse or predict aspects such as performance at work, economic situation, health, preferences, interests, reliability, behaviour, location or movements.
- Under GDPR, automated decisions with legal or significant effects are allowed only if: necessary for a contract, authorised by law, or based on **explicit consent**.
- **Recital 71** asks controllers to use proper statistical procedures and minimise errors — but this is weak in practice (Topic 21).

### The law's blind spot (the sharpest point in the PDF)
- If an algorithm performs **worse for one ethnicity**, it may be **illegal** discrimination.
- If it performs **badly for everyone**, it is generally **legal**.
- So the law catches **differential** harm but not **uniform** imprecision.

**Say this:** *"Discrimination law protects protected groups, not accuracy. That is why a biased-for-all system can be perfectly legal."*

### Bias in anonymization and DP (modern issue)
- Differential privacy noise can **erase small groups** from published statistics (US Census debate on undercounting minorities).
- Generalization in k-anonymity flattens categories and can **skew** distributions (the l-diversity example where flu suddenly outnumbers COVID).
- Result: the privacy tool itself can create unfairness.
- **Trade-off:** more privacy protects minorities from targeting, but can make them invisible in policy decisions.

### How to reduce bias (6 practical steps)
1. Document the data: who is in it, who is missing (**data cards**, **model cards**).
2. Measure accuracy **per group**, not just overall.
3. Remove or justify proxy variables.
4. Use fairness metrics (equal error rates, disparate impact).
5. Keep a **human in the loop** for high-impact decisions.
6. Monitor after deployment, because the world changes.

### Viva Q&A
**Q. Define algorithmic bias.** A systematic error in a model that produces unfair outcomes for some groups.
**Q. Difference between bias and discrimination?** Bias is the technical distortion; discrimination is the unfair treatment that results.
**Q. Name three sources of bias.** Historical data, proxy variables, missing representation (also measurement, deployment, feedback loops).
**Q. Why does the law miss imprecision?** It protects against differential treatment of protected groups, not against general inaccuracy.
**Q. Give an example of proxy discrimination.** Using ZIP code, which correlates with race, as a scoring factor.
**Q. How can differential privacy create unfairness?** Noise can make small groups disappear from published statistics.
**Q. How do you detect bias?** Measure error rates per group, not only aggregate accuracy.

### Remember
6 sources · proxy discrimination · GDPR profiling rules · differential vs uniform harm · DP can erase minorities · measure per group.

---

# ═══════════════════════════════════════════
# PRACTICALS — 10 LAB ITEMS (code + viva)
# ═══════════════════════════════════════════
# ⊕ EXTRA — the guidelines list these; the PDF has no code.

### P1. Caesar cipher (substitution)
**Idea:** shift every letter by k positions.
```python
def caesar(text, k, mode="enc"):
    if mode == "dec":
        k = -k
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + k) % 26 + base))
        else:
            out.append(ch)
    return "".join(out)
```
**Viva:** Why is it weak? Only 25 possible keys → brute force in seconds. It is a **monoalphabetic substitution**, so frequency analysis breaks it.
**Q (medium):** Decrypt `KHOOR` with k = 3. → `HELLO`.
**Q (hard):** Why does shifting by 26 give the same text? Because 26 ≡ 0 (mod 26).

### P2. Rail Fence cipher (transposition)
**Idea:** write the text in a zig-zag over `rails` rows, then read row by row. Letters are **moved**, not changed.
```python
def rail_fence_enc(text, rails=3):
    fence = [[] for _ in range(rails)]
    row, step = 0, 1
    for ch in text:
        fence[row].append(ch)
        if row == 0:
            step = 1
        elif row == rails - 1:
            step = -1
        row += step
    return "".join("".join(r) for r in fence)
```
**Viva:** Difference from Caesar? Caesar **substitutes** letters (changes them); Rail Fence **rearranges** them (transposition).
**Q (hard):** Where is Rail Fence weak? Letter frequencies are unchanged, so frequency analysis still works.

### P3. SHA-256 password hashing
```python
import hashlib
def sha256_hex(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()
```
**Viva:** Why 64 characters? 256 bits ÷ 4 bits per hex character = 64.
**Viva:** Can it be decrypted? No — one-way. You can only guess inputs and compare.
**Q (medium):** Why add a salt? To stop rainbow tables and hide identical passwords.
**Q (hard):** Why is SHA-256 not ideal for passwords? It is too **fast**; attackers can try billions per second. Use bcrypt/Argon2.

### P4. Breach check with Have I Been Pwned (k-anonymity API)
**Idea:** never send the full hash. Send only the **first 5 hex characters of the SHA-1**, get back a list of suffixes, and compare locally.
```python
import hashlib, requests
def pwned_count(password: str) -> int:
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    r = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}", timeout=10)
    for line in r.text.splitlines():
        h, count = line.split(":")
        if h == suffix:
            return int(count)
    return 0
```
**Viva:** Which privacy technique does this use? **k-anonymity** — your hash hides among hundreds of others with the same prefix.
**Viva:** Why SHA-1 here and not SHA-256? Because HIBP indexes SHA-1; it is a lookup key, not a security proof.
**Q (hard):** Why is this safer than sending the password? The server never learns the password or the full hash, so it cannot link your query to you.

### P5. Password generation from random words
```python
import secrets
words = ["orbit","ledger","cobalt","harbor","violet","quartz"]
pw = "-".join(secrets.choice(words) for _ in range(4)) + str(secrets.randbelow(90)+10)
```
**Viva:** Why `secrets` and not `random`? `random` is predictable (Mersenne Twister); `secrets` uses the OS CSPRNG.
**Viva:** Entropy? With 6 words choose 4 = 6⁴ = 1296 combinations; too low — a real dictionary needs 10,000+ words.

### P6. Brute-force attack simulation
```python
import itertools, string, time
def brute(target, max_len=4):
    chars = string.ascii_lowercase
    for n in range(1, max_len+1):
        for guess in itertools.product(chars, repeat=n):
            if "".join(guess) == target:
                return "".join(guess)
```
**Viva:** Why does length beat complexity? Keyspace = charset^length, so length multiplies the work exponentially.
**Q (medium):** Charset 26, length 6 → 26⁶ ≈ 309 million guesses.
**Q (hard):** With 10⁹ guesses/second, how long? ≈ 0.3 seconds. Now try length 12 → 26¹² ≈ 9.5×10¹⁶ → ~3 years.

### P7. Digital signature demonstration
```python
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
sig = key.sign(msg, padding.PKCS1v15(), hashes.SHA256())          # sign with private key
key.public_key().verify(sig, msg, padding.PKCS1v15(), hashes.SHA256())  # verify with public key
```
**Viva:** Which key signs? The **private** key. Which verifies? The **public** key.
**Viva:** What happens if the message changes by one byte? Verification fails — the hash changes.

### P8. Privacy audit of an organisation (method, not code)
6 steps: (1) data inventory — what PII, where; (2) flow map — collect → store → share → delete; (3) classification — sensitive vs not; (4) lawful basis and consent check; (5) control gap analysis against ISO 27701 or NIST Privacy Framework; (6) DPIA for high-risk processing + remediation register with owners and dates.
**Viva:** What is the first step of an audit? Data discovery and inventory — you cannot protect what you have not found.

### P9. Compliance plan for a regulation
5 steps: map obligations → assign owners → gap assessment → controls and policies → monitoring, audit and training. For GDPR add: records of processing, DPIA process, 72-hour breach plan, DPO appointment, transfer safeguards.
**Viva:** How do you prove compliance? Documentation: records of processing, DPIAs, policies, training logs, audit results.

### P10. Ethical case analysis
Structure: facts → stakeholders → harms and benefits → rights and duties → legal position → options → recommendation with justification.
**Viva:** Which framework did you use and why? (Name deontology, utilitarianism, virtue ethics or contextual integrity, and justify the choice.)

### Practical viva quick answers
- **Hash cannot be decrypted** — it is one-way; only guessing and comparing works.
- **Salt** — random per-password value; defeats rainbow tables and hides duplicates.
- **Brute force vs dictionary attack** — brute force tries all combinations; dictionary tries common words and leaked passwords (much faster).
- **Password strength** — length matters most, then unpredictability, then avoiding reuse.
- **API basics** — client sends a request to an endpoint; the server returns JSON; authenticate with a key; never send raw secrets.

---

# ═══════════════════════════════════════════
# APPENDIX A — NUMBERS TO MEMORISE
# ═══════════════════════════════════════════

| Area | Numbers |
|---|---|
| **GDPR** | 2016/679 · in force **25 May 2018** · repeals 95/46/EC · **99 articles** · **11 chapters** · **173 recitals** · 7 principles · 6 lawful bases · 10 Article 9 conditions · 8 rights · 7 DPIA steps · **72 hours** · child **16** · records exemption **250 employees** · **€20m / 4%** |
| **Crypto** | AES **128/192/256** · SHA-2/SHA-3 **224–512** · DSA **2048** · RSA **2048** · ECDSA **224** · FIPS 140-2 **4 levels** · certificate **X.509** |
| **Anonymization** | Sweeney **83%** (book) / 87% (original paper) — ZIP+DOB+gender · ε ≈ **1** · δ ≤ **1/n** or **2⁻³⁰** · Laplace scale = **sensitivity/ε** · Gaussian ∝ **√k**, Laplace ∝ **k** |
| **DPDP** | Act **22 of 2023**, 11 Aug 2023 · Rules 13 Jan 2025 · force **13 Nov 2025** · consent managers **13 Nov 2026** · duties **13 May 2027** · child **18** · 4 rights · **₹250/200/200/150/50 crore** · principal **₹10,000** |
| **Puttaswamy** | **2017** · **9 judges** · unanimous · Articles **14, 19, 21** · legality + legitimate aim + proportionality |
| **History** | HEW **1973** (5) · OECD **1980** (8) · Warren & Brandeis **1890** · Prosser **1960** (4 torts) |
| **Evidence** | 3 of 4 melanoma apps wrong by ≥30% · Census reconstruction 38% (72% small areas) · Cochrane 2013 |

# APPENDIX B — 10 TRAPS (never say these)
1. Privacy ≠ security. Security protects data; privacy also judges authorised use.
2. Encryption, hashing and pseudonymization are **not** anonymization.
3. k-anonymity protects identity, not attributes. DP protects individuals, not groups.
4. Consent is **one of six** GDPR bases, not the only basis.
5. A recital is not an article. A directive is not a regulation.
6. ISO 29100 = framework · 29151 = controls · 27701 = certifiable PIMS · 20889 = de-identification vocabulary.
7. NIST Privacy Framework = Identify, Protect, **Control, Inform, Respond**.
8. GDPR has **no meaningful** right to explanation of algorithms.
9. DPDP has **no** portability, no objection right, and **no compensation** to individuals.
10. Sensitivity depends on context — a name list is sensitive for police staff, not for a public meeting.

# APPENDIX C — 60-SECOND SUMMARY (say this if asked "summarise the subject")
"Data privacy is a person's control over their personal data. Regulation — FIPPs, GDPR, and India's DPDP Act — sets the rules: lawful purpose, limited collection, limited use, and enforceable rights. Security and cryptography enforce confidentiality and integrity, using symmetric encryption for bulk data, asymmetric encryption for keys and signatures, hashing for integrity, and digital signatures for proof of origin. Anonymization removes the link between identity and sensitive facts, but k-anonymity fails, so differential privacy — with a measurable epsilon — is now the standard. Beyond law and technology, the deeper problem is ethics: authorised systems can still be wrong, biased, or harmful, and consent cannot price what nobody discloses. So the real asks are accurate outcome data, independent audit, and limits on control of population-scale data."

# APPENDIX D — 4-HOUR CLOCK (syllabus topic order)
| Clock | Topics | Min |
|---|---|---|
| 0:00–0:20 | 1, 2 (privacy, notion, PbD) | 20 |
| 0:20–0:40 | 3, 4 (history, sensitive data) | 20 |
| 0:40–1:05 | 5, 6 (laws, GDPR, DPDP) | 25 |
| 1:05–1:40 | 7, 8, 9, 10 (attacks, breaches, harms, crypto intro) | 35 |
| 1:40–2:20 | 11, 12, 13, 14 (symmetric, asymmetric, hashing, signatures + PKI) | 40 |
| 2:20–2:50 | 15, 16, 17 (collection harms, reuse harms, anonymization intro) | 30 |
| 2:50–3:20 | 18, 19 (techniques, challenges) | 30 |
| 3:20–3:40 | 20, 21, 22 (surveillance, ethics, bias) | 20 |
| 3:40–4:00 | Practicals + Appendix A/B/C | 20 |

**If you fall behind:** skip Topic 3 detail, Topic 8 examples, Topic 10 (it repeats in 11–14), and Topic 15. **Never skip:** 5, 6, 13, 14, 18 (DP part), 21, 22.
