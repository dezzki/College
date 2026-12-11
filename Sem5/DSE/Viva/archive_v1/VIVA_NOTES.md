# DATA PRIVACY VIVA — COMPLETE NOTES (4-HOUR ABSORPTION EDITION)

**Sources:** Consolidated PDF `0-Book-Consolidated chapters as per Guidelines.pdf` (page refs = PDF page numbers)
**Order:** UNIT 2 → UNIT 3 → UNIT 4 → UNIT 1 (your priority ranking)
**Total: 240 min** = Unit 2 (75) + Unit 3 (65) + Unit 4 (35) + Unit 1 (65)

**How to use these notes:** Read each block → say the **SAY-ALOUD** lines OUT LOUD → hand-write everything inside the **HAND-WRITE** boxes into your notebook → answer the **SELF-TEST** questions without looking. Hand-writing is your memory encoding; speaking is your viva rehearsal. Do both.

---

# ═══════════════════════════════════════════
# UNIT 2 — DATA PRIVACY ATTACKS, CRYPTOGRAPHY & DATA PROTECTION (75 min)
# ═══════════════════════════════════════════
# Stallings Ch. 1, PDF p30–59 · Syllabus: "Ch-1 till Sec 1.11"
# This is your FIRST block: highest recall density, done while you're fresh.

## 2.0 Foundations: Cyber vs Info vs Network Security (PDF p30–33)

- **Cybersecurity** (NISTIR): prevention of damage to / unauthorized use of / exploitation of / restoration of electronic information & communications systems, services, and wire communications — to ensure availability, integrity, authentication, confidentiality, nonrepudiation.
- **Information security** = preservation of **CIA** of information (+ authenticity, accountability, nonrepudiation, reliability). Covers *physical (paper) information too*.
- **Network security** = protecting networks & their services from unauthorized modification, destruction, disclosure; assurance networks perform critical functions correctly.
- Hierarchy: **Cybersecurity ⊃ {Information security (electronic), Network security}**. Info security is broader than cyber (includes paper).

### The CIA Triad (+ 2 extensions)
| Objective | Loss of it means |
|---|---|
| **Confidentiality** | unauthorized **disclosure** of information |
| **Integrity** | unauthorized **modification/destruction** (data integrity); system fails to do its job (system integrity) |
| **Availability** | disruption of access / denial of service |
| **Authenticity** (extension) | can't verify message/user is genuine |
| **Accountability** (extension) | can't trace an action uniquely to an entity |

- Accountability supports **nonrepudiation, deterrence, fault isolation, intrusion detection, after-action recovery, legal action**. Since truly secure systems don't exist, you must be able to *trace* a breach to a responsible party → keep records for **forensic analysis**.
- Standards to name-drop: **FIPS 199** (categorizes federal systems by CIA), **ITU-T X.800** (security architecture: attacks/mechanisms/services).

### The 10 Challenges of Information Security (know ~5 for viva)
1. Security looks simple (one-word requirements) but mechanisms are **complex with subtle reasoning**.
2. Designers must anticipate attacks — attackers exploit **unexpected weaknesses**.
3. Countermeasures seem **counterintuitive** until you consider the full threat.
4. Must decide **where** to place mechanisms (physical + logical).
5. Mechanisms need **secret information (keys)** → key creation/distribution/protection problems.
6. **Battle of wits**: attacker needs ONE weakness; defender must close ALL.
7. Users perceive **little benefit until failure occurs**.
8. Requires **constant monitoring** — hard in short-term overloaded environments.
9. Security is an **afterthought**, not part of design.
10. Seen as an **impediment** to user-friendly operation.

🔊 **"Security is a battle of wits: the attacker needs to find a single hole; the designer must eliminate every hole. That asymmetry is why perfect security is impossible — and why the same difficulty applies to privacy."**

✍️ HAND-NOTE (diagram): CIA triad box + Authenticity + Accountability; one arrow each: Conf→disclosure, Integ→modification, Avail→DoS.

---

## 2.1 Security Attacks (PDF p34–38) — X.800 classification

**Vocabulary (X.800):**
- **Security attack** = any action compromising security of information owned by an organization.
- **Security mechanism** = process/device designed to detect, prevent, or recover from an attack.
- **Security service** = service enhancing security of data processing/transfers; counters attacks using one or more mechanisms.
- **Threat** = circumstance/event with *potential* to cause harm. **Attack** = malicious activity attempting to collect, disrupt, deny, degrade, or destroy resources/info.

### PASSIVE attacks (eavesdropping / monitoring; do NOT alter resources)
1. **Release of message contents** — eavesdropping on a call, email, transferred file.
2. **Traffic analysis** — even with encryption, adversary observes *pattern*: who talks to whom, frequency, length, timing → guesses nature of communication.

**Properties:** hard to **detect** (data unaltered, traffic looks normal) but possible to **prevent** (encryption). Emphasis: **prevention > detection**.

### ACTIVE attacks (modify data / create false data)
1. **Masquerade** — one entity pretends to be another; usually piggybacks on replay (capture auth sequence, replay after valid auth to escalate privileges). Special case: **man-in-the-middle** (attacker poses as client to server AND server to client).
2. **Replay** — passive capture of a data unit + retransmission to produce unauthorized effect.
3. **Modification of messages** — alter a portion, delay, or reorder ("Allow **John Smith** to read confidential file Accounts" → "Allow **Fred Brown**…"). Can be MITM (in transit) or post-breach modification of stored data.
4. **Denial of Service** — (a) suppress messages to a target (e.g., security audit service); (b) disrupt an entire network by disabling or **flooding** it to degrade performance. Two forms in client/server: flood with data; trigger an action that consumes computing resources.

**Properties (opposite of passive):** difficult to **prevent absolutely** (would need physical protection of everything, always); goal is **detect + recover**; detection has deterrent effect.

🔊 **"Passive attacks: prevention is achievable but detection is not. Active attacks: detection is achievable but absolute prevention is not."** — memorize this mirror sentence; it's a favourite viva trap.

### Impact of breaches (map attacks → real harms)
- Identity theft & financial fraud (from release of contents / data modification)
- Privacy invasion (traffic analysis reveals associations)
- Extortion/downtime (DoS), reputation & regulatory loss (GDPR 72 h notification; DPDP penalty up to ₹250 cr)
- Loss of trust → customer churn (Venkataramanan: data leakage ranked **#1 threat above viruses, Trojans, worms** — IDC survey)

✅ SELF-TEST: Classify: (a) reading someone's encrypted email metadata to see who they contact → *passive, traffic analysis*. (b) re-sending a captured "transfer ₹5000" request → *replay*. (c) posing as a bank website → *masquerade (MITM)*. (d) 10,000 login attempts/second → *DoS (flooding)*.

✍️ HAND-NOTE: 2-column table Passive | Active, listing 2 vs 4 types, plus "prevent|detect" row.

---

## 2.2 Security Services & Mechanisms (PDF p38–41)

### Six X.800 Security Services
1. **Authentication** — verify identity of a message's source or connection's peer. Two variants: **peer-entity authentication** (corroborates identity during connection; guards against masquerade & unauthorized replay) and **data-origin authentication** (corroborates source of a *data unit*; no protection against duplication/modification; suits email).
2. **Access control** — limit & control access to hosts/apps via links; requires prior **identification/authentication** so rights can be tailored to the individual.
3. **Data confidentiality** — protect transmitted data from passive attacks + **traffic-flow confidentiality** (hide source, destination, frequency, length).
4. **Data integrity** — connection-oriented (stream: no duplication, insertion, modification, reordering, replay, destruction) vs connectionless (per-message modification only); with or without recovery.
5. **Nonrepudiation** — prevents sender OR receiver from later denying: receiver can prove origin; sender can prove receipt.
6. **Availability service** — protects the system so it's accessible & usable on demand; counters DoS; depends on access control + resource management.

### Eight Security Mechanisms (Figure 1.2c)
**Cryptographic algorithms · Data integrity · Digital signature · Authentication exchange · Traffic padding** (fill gaps in a data stream to frustrate traffic analysis) **· Routing control** (choose/re-route via secure routes when breach suspected) **· Notarization** (trusted third party guarantees exchange properties) **· Access control**.

🔊 one-liner: *"Services are what we want; mechanisms are how we get them; attacks are what we're stopping. X.800 organizes all three."*

---

## 2.3 Cryptographic Algorithm Taxonomy (PDF p41–43)

NIST glossary: **Cryptography** = discipline for transforming data to hide semantic content, prevent unauthorized use, prevent undetected modification (or: providing confidentiality, integrity, nonrepudiation, authenticity). **Cryptographic algorithm** = well-defined computational procedure taking variable inputs (often a key) and producing output.

### Three families (Figure 1.4)
| Family | Key | Examples |
|---|---|---|
| **Keyless** | none | **Cryptographic hash function**, pseudorandom number generator |
| **Single-key** | one **secret** key | **Symmetric encryption** (block/stream), **MAC** |
| **Two-key** | public + private pair | **Asymmetric encryption**, **digital signature**, key exchange, user authentication |

- **Hash function** turns variable-length text into a small fixed-length value (**hash value / digest**); a *cryptographic* hash has extra properties useful inside MACs and signatures.
- **PRNG**: deterministic sequence with the *appearance* of randomness; repeats after a period; sufficient for some purposes.
- **MAC (Message Authentication Code)**: value computed from message + secret key (typically using a hash). Whoever holds the key can verify integrity. NOT reversible, NOT a signature (same key both sides → no nonrepudiation).

✍️ HAND-NOTE: tree diagram — Root "Crypto" → Keyless {Hash, PRNG}, Single-key {Block cipher, Stream cipher, MAC}, Two-key {Asym enc, Digital signature, Key exchange, User auth}.

---

## 2.4 Symmetric Encryption (PDF p43–45)

**Symmetric (secret-key) encryption**: same key for encryption and decryption.

### Five ingredients (Figure 1.5)
1. **Plaintext** — original input block.
2. **Encryption algorithm** — performs substitutions/transformation on plaintext.
3. **Secret key** — input to the algorithm; the *exact* transformations depend on the key.
4. **Ciphertext** — scrambled output; depends on plaintext AND key (two keys → two different ciphertexts for same data).
5. **Decryption algorithm** — inverse; takes ciphertext + secret key → plaintext.

### Two requirements for secure use
1. **Strong algorithm**: opponent knowing the algorithm + possessing ciphertexts (even **with matching plaintexts** — a *chosen-plaintext* condition) still cannot decrypt or find the key.
2. **Key secrecy + secure distribution**: sender & receiver must obtain the key securely and keep it secret. If key is discovered, all communication with that key is readable.

### Three key-distribution routes
(a) One party generates and **securely transfers** it. (b) Parties run a **secure key-exchange protocol** (jointly derive a key only they know). (c) **Third party** generates and distributes to both. (A practical secure channel: encrypt the new key under an *older* shared key, or use public-key crypto to carry it.)

### Two attack approaches on a cipher
- **Cryptanalysis** — exploits the algorithm's structure + plaintext characteristics / known plaintext-ciphertext pairs to deduce plaintext or key. If the *key* falls, **all past and future messages** under it are compromised (catastrophic).
- **Brute force** — try every possible key; on average **half the keyspace** must be tried. Defence = long keys.

🔊 **"Security = a strong algorithm against cryptanalysis + a key long enough to make brute force infeasible."**

---

## 2.5 Asymmetric (Public-Key) Encryption (PDF p45–48)

**Public-key cryptography** uses two mathematically related keys. Key generation: derive **private** key from a random number, then compute **public** key as a function of the private key. Knowing the public key does **not** enable computing the private key.

### Six ingredients
plaintext · encryption algorithm · **public key + private key** (one encrypts ⇄ other decrypts; order interchangeable) · ciphertext · decryption algorithm.

### Two usage directions (Figure 1.6)
- **(a) Confidentiality:** Alice encrypts with **Bob's PUBLIC** key → only Bob (holder of the private key) can decrypt. Provides secrecy.
- **(b) Authentication:** Alice encrypts/signs with **her OWN PRIVATE** key → anyone can decrypt with Alice's public key → proves **only Alice** could have produced it. Provides origin authentication (foundation of digital signatures).

### Essential steps
1. Each user generates a key pair.
2. Public key published (register/directory); private key kept local — **never distributed**.
3. Confidential message → encrypt with recipient's public key.
4. Recipient decrypts with their private key; nobody else can.

Any user may rotate keys anytime by publishing a new public key.

### Three applications of public-key cryptosystems
1. **Encryption / confidentiality** (direction a)
2. **Digital signature** (direction b — private key to generate, public key to verify)
3. **Key exchange** — securely distribute a *symmetric* key
4. **User authentication** — prove user/service is genuine (often cited as 3–4 uses; say "three principal uses: encryption, signatures, key exchange")

### Symmetric vs Asymmetric (Table 1.2 — say it as one sentence)
*"Symmetric needs one shared secret key and is fast, but key distribution is the hard problem; asymmetric needs a published public key and a protected private key, solves distribution, enables signatures, but is far slower — so in practice we use asymmetric to carry a symmetric session key."*

🔊 **Hybrid answer (very likely asked):** "Public-key algorithms are orders of magnitude slower, so real systems are hybrid: TLS/HTTPS uses asymmetric crypto (or key agreement) once to establish a symmetric session key, then encrypts the bulk data symmetrically with AES."

---

## 2.6 Cryptographic Hash Functions (PDF p48–50)

**Hash function:** input of arbitrary length → **fixed-length** output (hash value/digest). It is **many-to-one** (multiple inputs → same output).

### Six requirements (Table 1.3)
1. **Variable input size** — works on data of any size.
2. **Fixed output size.**
3. **Efficiency** — H(x) easy to compute (HW & SW practical).
4. **Preimage resistance (one-way)** — given hash value h, infeasible to find y with H(y) = h. *(Protects stored password hashes.)*
5. **Second-preimage resistance (weak collision resistance)** — given x, infeasible to find y ≠ x with H(y) = H(x). *(Protects against substitution of a document with an equal-hash forgery.)*
6. **Collision resistance (strong)** — infeasible to find ANY pair (x, y) with H(x) = H(y). *(Protects digital signatures at scale.)*
7. (Plus **pseudorandomness** of output.)

### Use 1 — Message authentication with symmetric key
Generate H(message) → encrypt hash with **shared secret key** → send message + encrypted hash. Receiver decrypts hash, recomputes H, compares. If equal:
- message **not altered** (attacker can't change message without changing hash);
- message **from the claimed sender** (only the key-holder could produce the code);
- sequence number included → correct order guaranteed.
This is exactly how a **MAC** works. Also can verify *timeliness* (anti-replay) via timestamps/sequence numbers.

### Use 2 — Digital signature (next section)

✍️ HAND-NOTE: arrow diagram — M → H → h; h + Ksecret → E → tag; {M, tag} → receiver: E⁻¹(tag) with Ksecret → h′; recompute H(M) → compare.

---

## 2.7 Digital Signatures (PDF p50–51)

**NIST FIPS 186-4 definition:** a digital signature is *the result of a cryptographic transformation of data that provides a mechanism for verifying origin authentication, data integrity, and signatory non-repudiation.*

### Process (Figure 1.7b)
1. Bob hashes the message (H).
2. hash + **Bob's PRIVATE key** → signature-generation algorithm → short signature block.
3. Bob sends {message, signature}.
4. Any verifier computes H(message), feeds {hash, signature, **Bob's PUBLIC key**} → verification algorithm → valid/invalid.

### What it proves
- **Signed by Bob** — only Bob holds his private key.
- **Not altered** since signing — altering requires Bob's private key.
- **Nonrepudiation** — Bob cannot later deny it (nobody else could have signed).

### Three properties embedded in the definition
origin authentication · data integrity · non-repudiation.

### Uses
signing email (authenticate sender) · signing software (source authenticity, anti-tampering) · verifying authorship/origin of digital data · integrity against tampering · authenticating online entities.

⚠️ VIVA NUANCE: *"A digital signature gives integrity + nonrepudiation but NOT confidentiality — for secrecy you additionally encrypt with the recipient's public key. Sign-then-encrypt vs encrypt-then-sign is a real design question."*

✍️ HAND-NOTE: two-flow diagram: (i) Bob: M,H(M),Kpriv → S ; Verifier: H(M), S, Kpub(Bob) → V ✓/✗. (ii) label the 3 properties on the flows.

---

## 2.8 Practical Considerations (PDF p51–53)

### Algorithm + key-length selection (spend 90 seconds here)
- Source of guidance: **FIPS 140-2A** (approved security functions), **SP 800-131A** (transitioning algorithms/key lengths), **ENISA/ECRYPT** report.
- **Symmetric:** NIST recommends **AES**, key length **128 / 192 / 256 bits**. AES is the worldwide standard.
- **Hash:** **SHA-2** or **SHA-3**, lengths **224–512 bits**. SHA-3 structure differs substantially from SHA-2 → if one is broken you can switch to the other. SHA-2 remains secure; SHA-3 is a **complement, not replacement**; SHA-3's compactness suits **embedded/smart devices**.
- **Digital signatures:** three approved families — **DSA (2048 bits)**, **RSA (2048 bits)**, **ECDSA (224 bits)** — elliptic curve gives equal security with shorter keys.

### Implementation considerations (SP 800-12)
1. **Choose standards, not proprietary/secret algorithms** — public scrutiny (AES, SHA, DSS) is your security argument (Kerckhoffs in spirit).
2. **Hardware vs software vs firmware** — trade security/cost/simplicity/efficiency.
3. **Key management** — generation, creation, protection, storage, exchange, replacement, use; includes key servers, procedures, protocols. *Any key compromise = total loss of privacy for data under that key.*
4. **Module security** — cryptographic module = algorithms + control parameters + temporary key storage; validated under **FIPS 140-2** via the **CMVP** (Cryptographic Module Validation Program), **4 security levels**.

### Two frontier areas (free viva points)
- **Lightweight cryptography:** minimize execution time, memory, power for **IoT/embedded**; mostly **symmetric + hash**; NISTIR 8114; profiles for hardware+software and hardware-only.
- **Post-quantum cryptography:** quantum computers threaten current **asymmetric** algorithms → new asymmetric schemes; NISTIR 8105, NIST standardization effort. Symmetric crypto is far less threatened (Grover only halves effective key strength).

✍️ HAND-NOTE: mini-table AES | SHA-2/3 | DSA/RSA | ECDSA with the bit lengths. Draw a 2-row box: Lightweight→IoT/symmetric | PQC→asymmetric/quantum.

---

## 2.9 Public-Key Infrastructure (PDF p53–56)

**PKI** supports distribution & identification of public keys; binds public keys to entities; enables verification of bindings, **revocation**, and other key-management services.

### The problem it solves
If users just broadcast public keys, an attacker X can broadcast **X's key labelled as A's** (impersonation). A central authenticated key directory doesn't **scale**. Solution → certificates.

### Public-key certificate
Data block containing: **owner's ID + owner's public key** + CA info + certificate info (e.g., **expiration date**), **signed by a trusted Certification Authority** (CA) using the CA's private key over a hash of the block. Anyone can verify with the CA's public key → key is bound to the entity **without contacting the authority each time** (scales).

Generation (Figure 1.8): unsigned certificate → hash it → sign hash with CA's private key → signed certificate. Bob can attach it to anything he signs.

Standard format: **ITU-T X.509** — universally accepted.

### PKI architecture components (Figure 1.9)
| Component | Role |
|---|---|
| **End entity** | end user / device (router, server) / process — the subject of a certificate; may also be a consumer of PKI services |
| **Certification Authority (CA)** | trusted issuer: creates & signs certificates (binds subject name ↔ public key); issues **CRLs** |
| **Registration Authority (RA)** | optional; offloads admin: verifies identity of end entities registering; does NOT sign certs |
| **Repository** | stores/distributes certificates & CRLs (X.500/LDAP directory, or even FTP/HTTP flat files) |
| **Relying party** | user/agent that *relies* on a certificate (e.g., Alice using Bob's cert) |
| **CRL** | certificate revocation list: certs revoked before expiry — reasons: private key compromised, subject no longer certified, certificate compromised |

### Certificate-use flow (say it as a story)
*"Alice wants to send encrypted data to Bob. She first checks the repository whether Bob's certificate is revoked; if not, she fetches it, verifies it with the CA's public key, extracts Bob's public key, encrypts to Bob. Bob may instead send a document signed with his private key, attaching his certificate; Alice verifies the certificate with the CA's public key, then verifies Bob's signature with Bob's public key from the certificate."*

### Hierarchy
Multiple CAs arranged hierarchically under a widely trusted **root CA** which signs subordinate CAs' certificates; root certificates are **embedded in browsers/OS/devices** → built-in trust.

✍️ HAND-NOTE: boxes — Bob →(request)→ RA →(verify)→ CA →(sign+publish)→ Repository ←(fetch+check CRL)← Alice. Mark where X.509 and CRL live.

---

## 2.10 Network Security (PDF p57–58) — skim only

- **Communications security** via network protocols: **IPsec** (part of IP), **IEEE 802.11i** (Wi-Fi), standalone **TLS** and **SSH**. All use cryptographic algorithms as their mechanism.
- **Device security** — three noteworthy types:
  - **Firewall:** limits access between network and attached device per a security policy; filters in/outgoing traffic by content/pattern rules.
  - **Intrusion detection (IDS):** gathers & analyzes info to warn in (near-)real time of unauthorized access attempts.
  - **Intrusion prevention (IPS):** detects intrusive activity and **stops it before it reaches the target**.

✍️ HAND-NOTE (one line): "TLS/SSH/IPsec/802.11i = comms; Firewall/IDS/IPS = devices."

---

## 2.11 UNIT 2 — EXAM-GRADE ANSWER SCRIPTS (read aloud twice)

1. **"Differentiate symmetric and asymmetric encryption."** → Same key vs key pair; fast vs slow; key-distribution problem vs public directory; MAC/nonrepudiation impossible in pure symmetric; hybrid practice. (Table 1.2)
2. **"What is a MAC and why isn't it a signature?"** → Message + secret key → verification tag; both sides share the key, so a third party can't tell who generated it → **no nonrepudiation**.
3. **"What are the two general approaches to attacking a cipher?"** → Cryptanalysis (exploit algorithm/plaintext structure) and brute force (try all keys, expect ~50%).
4. **"Why do we hash before signing?"** → Sign the fixed-length digest, not the whole document: efficient, and any change flips the hash → collision resistance transfers document integrity to the signature.
5. **"What is the difference between a private key and a secret key?"** → Secret key = single key shared by parties in symmetric schemes; private key = one half of a public/private pair in asymmetric schemes, never shared.
6. **"Explain how PKI prevents impersonation."** → CA signs {ID, public key, validity}; verification with CA's public key detects a forged binding; CRL handles compromised keys.
7. **"Is hashing alone enough to protect passwords?"** → Preimage resistance stops trivial recovery, but off-line guessing/rainbow tables need **salting + slow KDFs** (mention bcrypt/scrypt/PBKDF2 if you know them); and leaking hashes of reused passwords is why **HIBP** exists.

## 2.12 UNIT 2 — RAPID NUMBERS
AES 128/192/256 · SHA-2/SHA-3 224–512 · DSA 2048 · RSA 2048 · ECDSA 224 · FIPS 140-2 = 4 levels · X.509 = certificate format · GDPR/DPDP breach: 72 h (EU) / "intimation" (India).

---
---

# ═══════════════════════════════════════════
# UNIT 3 — DATA COLLECTION, USE & REUSE + ANONYMIZATION (65 min)
# ═══════════════════════════════════════════
# Leenes Ch.3 §II (PDF p4–12) · Venkataramanan Ch.1 §1.4–1.7 (PDF p154–180)
# Jarmul Ch.1–2 (PDF p182–242)

## 3.0 Harms Associated with Data Collection, Use & Reuse (PDF p9–12)

**The paper's three propositions (Taylor):**
1. Much of the harm the public wants protection from comes **not** from unauthorized/insecure use, but from **poor implementation of authorized, desired processing**.
2. Data protection regulation offers **insufficient** protection against that.
3. Assessing benefit/harm needs information about **outcomes** — especially **false-positive and false-negative rates** — not about purpose or methodology.

### The two-way harm taxonomy (memorize verbatim)
| | **Insecure use** | **Imprecise use** |
|---|---|---|
| Meaning | **unauthorised/illegal** use — loss, theft, use beyond legal authority | use within legally authorised purpose, but **executed poorly** |
| Examples | identity theft, fraud, sharing with third parties without permission | personalisation showing irrelevant ads; **medical algorithms with high diagnostic error**; inaccurate credit-risk scoring; low-precision threat detection |
| Harms | financial loss, nuisance marketing, discrimination | **the same three**: financial loss, nuisance marketing, discrimination |
| Addressed by law? | YES — the entire data-protection apparatus was built for this | **NO — largely invisible to data protection law** |

**Evidence to quote (memorize 2):**
- **3 of 4 melanoma-diagnosis apps misclassified ≥30% of melanomas as "unconcerning"** (JAMA Dermatol 2013).
- Symptom-checker/triage apps perform poorly (BMJ audit).
- **Wearables diminished weight-loss programme effect** (IDEA trial, JAMA 2016).
- App-based psychological treatments were variable, some "more harm than good".
- **Filter bubbles:** information streams leave users *less* informed but more emotionally secure (Pariser).
- **Price discrimination:** sharing data hoping for keener prices; algorithm instead identifies you as a target for *higher* prices (White House 2015 report).

**Why imprecision worsens:** market incentives favour imprecise-but-engaging algorithms (optimised on proxies like clicks/resubscription), and harm can spread **across whole populations without being evident** → "rogue algorithms" behaving legally may rival insecure processing as a threat.

🔊 **Killer line:** *"The difference between 'unearthing dishonesty' and 'discrimination' when profiling insurance applicants is not the purpose — it is the precision of the risk score. The same algorithm, better calibrated, flips from discrimination to fraud detection."*

---

## 3.1 Notion of Data Privacy & Why It Matters (PDF p154–162)

- Enterprises (banking, insurance, retail, healthcare, manufacturing) hold customer data mined for insight; data may contain **PII**; in a snooper's hands → exploitation. **Data leakage (intentional or accidental exposure of sensitive information) is the #1 security issue.**
- **Regulations cited:** HIPAA (US healthcare), FIPPA (Canada), Sarbanes–Oxley, Video Privacy Protection Act, EU Data Protection Directive. *You can add: India → DPDP Act 2023 (Unit 1).*

### Stakeholders (Figure 1.1) — learn as 8 words
**Company** (custodian of customer data; loss → suits, penalties, reputation loss) · **Customer/record owner** (shares PII) · **Government** (defines compliance regulations) · **Data anonymizer** (anonymizes & provisions data) · **Data analyst** (mines anonymized data) · **Tester** (needs anonymized test data from production) · **Business-operations employee** (needs **run-time/in-motion** protection, e.g., BPO) · **Adversary/data snooper** (internal or external; design must thwart re-identification).

### The core data model (THE most-tested Unit 3 concept)
Dataset D = matrix of m rows × n columns, partitioned into four **disjoint** sets:
1. **EI — Explicit Identifiers:** identify a record owner *directly* (name, SSN, insurance ID).
2. **QI — Quasi-Identifiers:** *indirectly* identifying, **publicly available** combinations (ZIP, DOB, gender, phone, email, demographics).
3. **SD — Sensitive Data:** confidential attributes that must not be compromised (disease, salary, financial status).
4. **NSD — Non-Sensitive Data:** harmless in context.

**The punchline:** EI and QI alone are innocuous (they're in voter rolls/Facebook). **SD alone is a useful statistic. It is QI × SD that is lethal** — "ZIP + DOB + gender re-identifies 87% of the US population" (Sweeney).

**Definition — anonymization:** *a process of logically separating identifying information (EI, QI) from sensitive data (SD)* so an adversary cannot link a record owner to their sensitive value. Formally: **D′ = T([D_QI])** — EI fully masked (out of D′), SD left in original form (so knowledge can still be mined), **transformation applied only to QI**.

### Privacy vs Anonymity — two sides of the same coin (Skopek)
- **Privacy condition:** we know a person's **identity** but not an associated **personal fact**.
- **Anonymity condition:** we know a **personal fact** but not the associated person's **identity**.
→ "Flip sides of the same coin." Anonymization = **two steps: (1) data masking** (substitute/suppress/scramble EI) **+ (2) de-identification** (transform QI so values are modified but structure/correlation survives).

🔊 **"De-identification is applied to QI; masking to EI; SD is left intact — that's why mining still works. The trick is that the QI–SD correlation is the utility, and it's also the vulnerability."**

---

## 3.2 Methods of Protecting Data (PDF p167) — the 4-way comparison

| Method | Nature | Strengths | Weakness |
|---|---|---|---|
| **Cryptography** | reversible transform under a key | safest for data at rest & in motion | encrypted data **unreadable → no utility**; **key management** (compromise = total loss); not for analytics |
| **Anonymization** | modify data to not resemble original while **maintaining semantics & syntax** | data stays usable for analysis; shareable | it is an **optimization problem** — privacy vs utility balancing act |
| **Tokenization** | replace sensitive value with a **nonsensitive surrogate (token)** with no relationship to the original; same format | token usable **only within its native app context**, useless elsewhere; ideal for run-time protection (credit-card industry, BPO) | needs a token vault/mapping; doesn't preserve analytics values |
| **Hashing** | one-way function | irreversible, fixed length | linkable (same input → same hash) → **not anonymization**; brute-forceable for low-entropy values |

*(Advanced one-liners if asked: **Secure Multi-Party Computation (MPC)** and **Zero-Knowledge Proofs (ZKP)** compute on encrypted/partial data without revealing inputs.)*

---

## 3.3 Privacy vs Utility (PDF p168–172) — the balancing act

- **Anonymization is a constrained optimization:** produce the dataset with the **smallest distortion** that still satisfies the privacy requirements.
- **Cryptography = black/white** (0 or 1 utility-privacy). **Anonymization = shades of grey** — you can *tune* the level.
- **Privacy goals are set by data owners; utility goals by data users.**
- **The correlation is the crux:** utility = how much of the **QI–SD correlation** survives the transformation. Kill the correlation → the data is useless for any purpose.
- **Worked example (HIPAA):** HIPAA lists **18 PII identifiers** (name, SSN, geography, dates incl. **admission date**, etc.). Anonymizing admission date makes efficacy-of-treatment analysis impossible: privacy law protects the patient but **cripples medical research**. This is the concrete demonstration that the trade-off is real.
- **Utility example:** ZIP 56001 ≈ high-income. If anonymization swaps ZIPs (56001→56000), the demographic clue + income correlation breaks — privacy gained, utility lost; a design that flattens everything ("XXXX", single ZIP) has high privacy and *pathetic* utility.

### Measuring the two sides
- **Privacy measurement:** (i) **statistical** — variance in perturbed variables (larger variance ⇒ better privacy; for statistical databases); (ii) **probabilistic** — adversary's **background knowledge** (e.g., Bob knows Alice smokes + knows the SD distribution of her hospital's records → infers "cancer"). *This is why modelling the adversary is central.*
- **Utility measurement:** statistical distance between QI distribution **Q** (original) and **Q′** (anonymized) — closer distributions ⇒ higher utility; also "quality of anonymized test data drives test coverage".
- **Technique families:** **perturbative** (change values: noise, swapping) vs **nonperturbative** (generalization/suppression: k-anonymity family).

✍️ HAND-NOTE: draw the privacy–utility map (Figure 1.5): axes Privacy↗ / Utility↗, upper curve = good PbD design (both high), lower curve = naive design (see-saw). Annotate "crypto = corner points; anonymization = continuum".

---

## 3.4 Anonymization Design Drivers (PDF p172–173)

Drivers (Figure 1.6) — name 4 of 6: **regulatory compliance** · **the adversary profile ("who are we protecting data from?")** · **data structure/type** · **the intended use case (mining vs testing vs support)** · tool capabilities vs requirements · monitoring privacy-vs-utility across requirements.
- Principles philosophy (scientific vs **normative**): anonymization design needs *enforced* guiding principles (like architecture principles), each stated as **Name / Rationale / Implications** (Appendix A of the book).

---

## 3.5 Pseudonymization (Jarmul, PDF p207–210)

**Definition:** replace identifiers with "pseudonyms" while keeping (possibly) linkability — appropriate when data stays **inside a trusted internal group**.

### Four approaches (Table 1-2) — know all four with examples
| Approach | Mechanism | Example |
|---|---|---|
| **Masking** | replace with standard placeholders, optionally partial | `888-23-5322 → <ID-NUMBER>` or `<XXX-XX-5322>` |
| **Tokenization (table-based)** | one-to-one lookup replacement | `Mondo Bamber → Fiona Molyn` |
| **Hashing** | one-way, minimally interpretable, **still linkable** | `foo@bar.com → 32dz22945nzow` |
| **Format-preserving encryption (FPE)** | cipher producing same-format output, linkable, key-rotatable | `(0)30 4344 3333 → (0)44 4627 1111` (e.g., HashiCorp Vault transform) |

- **Benefit:** linkability helps join datasets; format preserved; a PbD-endorsed technique.
- **Drawback (say this!):** *pseudonymization is NOT anonymization* — **linkage attacks** re-identify it, and it breeds a **false sense of security** ("we anonymized it") leading to over-sharing. Best for: internal support/BI use cases, test-environment data (though real production data in tests is itself risky — prefer synthetic).

---

## 3.6 Anonymization & Differential Privacy (Jarmul Ch. 2, PDF p212–242) — THE core of Unit 3

### The SDC Myth (why old techniques died)
Early **Statistical Disclosure Control**: column removal, aggregation, scrambling/row-mixing. **Dwork et al. proved that releasing *any* data allows re-identification or information gain** given auxiliary information (data available today **and in the future** — unestimable).
- Canonical example: you know someone is **2 cm taller than the national average**; the agency releases the group's average height → you compute their exact height **even if they were never in the dataset**.
- Consequence: privacy is not binary ("on/off") but a **gradient**. Absolute privacy = delete all data (zero information). Absolute information = zero privacy.

### Differential Privacy — definition
For neighbouring databases **D1, D2** differing in **one row** (one person added or removed), algorithm A is ε-DP if for all outputs S:

**P[A(D1) ∈ S] ≤ e^ε × P[A(D2) ∈ S]**

Reading: a Bayesian attacker's ability to tell whether *you* are in the dataset is bounded by **e^ε**. **ε (epsilon) = the privacy-loss parameter; smaller ε = more privacy, more noise.** Practical guidance: **ε close to 1 or below**; an ε of 1 limits an attacker with prior suspicion 0.5 to ±~0.2 posterior shift.

Bayes reformulation: attacker's posterior on "D = D1" is bounded between functions of their prior and e^ε — the bounds are exactly what you choose when you pick ε.

**What DP guarantees / doesn't (Table 2-1):**
- IS: a *probabilistic* bound on information gain; a way to **quantify & track** privacy loss; the best-known route to **plausible deniability** ("true for my group, not for me").
- IS NOT: zero privacy loss; a magic wand for every use case; protection of **group membership inferences** (e.g., a study's gender-gap result reveals something about you as a group member).
- **Key philosophical shift: DP protects the PROCESS, not the RESULT** — you reason about the algorithm's guarantee instead of eyeballing an output dataset for "anonymity". This frees you from enumerating auxiliary information.

**DP in practice:** US **Census 2020** adopted DP after a **reconstruction attack on the 2010 census** recovered age/gender/race with **38% accuracy nationally and up to 72% in small blocks** by joining released tables with consumer/voter databases. Implementation: top-down noisy histograms (Spark). **Critique = the ethics hook:** DP can **undercount small/underrepresented groups** (a lone member of an ethnicity in a block may vanish from the histogram) → funding & redistricting consequences. Post-processing doesn't weaken DP guarantees.

### The Laplace Mechanism
- Noise sampled from the **Laplace distribution** (double exponential), pdf ∝ exp(−|x−μ|/b). With μ = 0, most noise is small (good utility) but tail samples preserve deniability.
- **Scale b = sensitivity / ε**.
- Toy code (know the shape): `np.random.laplace(value, sensitivity/epsilon)`.
- **Never print the noise** — revealing how much noise was added leaks the mechanism and defeats the guarantee.

### Sensitivity — the load-bearing concept
**Sensitivity = maximum change in the query result caused by adding or removing ONE person.**
- **Count** → sensitivity = 1.
- **Sum/average of ages** → unbounded (an 81-year-old moves the sum by 81!) → **clamp/bound** the values first: ages bounded to [20, 70] ⇒ sum sensitivity = 50. Clamping is a deterministic floor/ceiling (**filter_bounds**); bounds themselves define the noise.
- **min/max** → unbounded and catastrophic when they change → either refuse such queries or clamp.
- Rating 0–5 → sensitivity 5. A person with up to 10 complaints × scale 5 ⇒ sensitivity 50 for that metric.

### Privacy Budgets & Composition
- ε composes **additively**: answering k queries costs up to the sum of their ε. **Privacy budget** = total ε you are willing to spend.
- Allocate per query (Census spent more ε on small geographies, less on national level); track relative error when allocating. Libraries (OpenDP/Google DP etc.) automate budget accounting and prevent double-counting.

### Gaussian Mechanism — the (ε, δ) relaxation
Definition adds δ: **P[A(D1) ∈ S] ≤ e^ε · P[A(D2) ∈ S] + δ**. δ covers an improbable "distinguishing event". Choose δ **cryptographically small**: ≤ 2⁻³⁰ (~9×10⁻¹⁰) or ≤ 1/n. Formula: σ² = 2s²·ln(1.25/δ)/ε² (analytic Gaussian mechanism of Balle & Wang is the modern refinement).

### L1 vs L2 (why Gaussian sometimes wins)
- A person may influence **k** statistics (HR example: 10 complaints × 5 scale = sensitivity 50).
- **Laplace noise scales linearly (k) — Manhattan/L1 norm.** **Gaussian noise scales √k — Euclidean/L2 norm.** Rule of thumb: **high sensitivity / many influenced statistics ⇒ prefer Gaussian**; Gaussian also fits science's "errors are normal" assumption and linear algebra (normal distribution preserved under affine transforms).
- **Debiasing:** noisy outputs have inflated error; model priors with Bayesian tools (PyMC3) and reason about plausible true values — you may denoise as long as you can't *prove* the original value.

### Privacy Units
- Default privacy unit = **one person**. Alternatives: **device** (shared car/router/speaker), **time-interval budget** (reset per day/week), **per-action** (per click). Smaller units = **weaker guarantees**; **superusers** remain over-exposed.

### k-Anonymity and its ladder (know the whole chain)
- **Origin:** Latanya Sweeney de-anonymised Massachusetts hospital records and identified **Governor William Weld** by joining the "anonymized" release with **purchased voter-registration records on ZIP + birth date + gender** — then mailed him his record; the release was pulled. **k-anonymity** was designed to stop exactly this **linkage attack**.
- **Mechanism:** group records on QIs; **generalize** (age → range, ZIP → 1118*) and **suppress/drop** rows so every QI combination is shared by **≥ k** people.
- **Failure — homogeneity:** if all 20–40-year-olds in ZIP 1118* are COVID-positive, being in that group reveals your diagnosis (the "you were probably in the dataset" attack). Real-world exploit: an edX dataset de-anonymised via LinkedIn.
- **l-diversity:** require ≥ l distinct sensitive values per group. **Failure:** to satisfy it you drop rows → **skew** (dataset now over-represents flu vs COVID) → destroys ML/statistical use.
- **t-closeness:** each group's sensitive-value distribution must be within t of the **global** distribution. **Failure (the punchline):** pushed to the end, **no rows can be released at all** (empty table in the book's example).
- **Verdict (memorize):** *"k-anonymity is a hatchet where you need a chisel: no quantifiable guarantee, dataset-specific customisation, compute-heavy, injects bias, and never lets you reason about an attacker's information gain. DP replaced it as the gold standard."*

✍️ HAND-NOTE: a ladder — **k-anonymity (identity) → l-diversity (attribute variety) → t-closeness (distribution match) → empty table** — with one failure word next to each rung: *homogeneity, skew, no data*.

---

## 3.7 Challenges in Anonymizing Data (Venkataramanan §1.7, PDF p174–180) — syllabus bullet "challenges"

### Multidimensional (relational) data
- Most common enterprise format; row = independent vector; EI masked, QI anonymized, SD untouched.
- Techniques: **random perturbation** + **group anonymization (k-anonymity, l-diversity)** to prevent **identity disclosure** and **attribute disclosure**.
- **Challenges:** (1) QI/SD boundary is fuzzy once adversary background knowledge is considered; (2) **high dimensionality** (curse of dimensionality kills k-anonymity); (3) **clusters in sensitive data**; (4) realistic privacy–utility balance.

### Transaction data (sparse high-dimensional)
- Supermarket baskets, diagnosis-code sets; binary 0/1 matrix, thousands of columns, **sparsely filled**.
- Sensitivity is *contextual*: bread & cheese is trivial; a **blood-glucose monitor** reveals diabetes.
- **Challenges:** high dimensionality; sparsity; fixed-schema relational techniques (generalization etc.) **don't apply**.

### Longitudinal data
- Repeated measurements on the **same person over time** (treatment response studies).
- Three properties an anonymizer must preserve: **clustered** (repeated measures per person), **correlated within cluster**, **temporally ordered**.
- **Challenges:** masking EI alone is insufficient — adversaries still link sensitive attributes to public medical records → need **both identity- AND attribute-disclosure protection**, plus preserve the three structural properties (else "the truth in the data is lost").

### Graph data (social networks etc.)
- G = (V, E); models friendships, financial networks. **The more complex the structure, the EASIER re-identification becomes.**
- **Three disclosure categories:** **identity disclosure** (identify users), **content/attribute disclosure** (sensitive node content: preferences, relationships), **link disclosure** (edges themselves reveal relationships).
- Extra attack surface: **graph metrics** — betweenness, closeness, centrality, reachability, path length — can single out a node even after label anonymization.
- **Challenges:** altering nodes/labels can cascade and change network structure; adversary background knowledge is hard to model; must perturb "just enough".

### Time series
- Regular-interval measurements (sensor temp, stock NAV, weekly BP). Differs from longitudinal: **high-dimensional and growing**, measurements not tied to a treatment response.
- **Challenges:** high dimensionality; **preserve statistical properties** (mean, variance); support queries (range queries, pattern matching); prevent identity disclosure & linkage attacks.

### Cross-cutting challenge list (say in one breath)
*"Background knowledge, high dimensionality, sparse or structured dependencies, adversary modelling, utility loss, and the fact that every release is potentially re-identifiable — which is why DP shifted the question from 'is it anonymous?' to 'how much privacy loss?'"*

✅ SELF-TEST: (1) Which data type breaks "anonymize one row independently"? → time series/graph/longitudinal (dependencies). (2) What is measured by L1 vs L2? → Laplace vs Gaussian noise growth. (3) Which mechanism has δ? → Gaussian. (4) Name the attack that motivated k-anonymity → Sweeney/Weld linkage attack. (5) Why is t-closeness the end of the line? → forces distributions so tight no rows are releasable.

---
---

# ═══════════════════════════════════════════
# UNIT 4 — ETHICAL CONSIDERATIONS IN DATA PRIVACY (35 min)
# ═══════════════════════════════════════════
# Leenes Ch.3 §III–§IV (PDF p12–25) + ethics threads from §II

## 4.0 Privacy and Surveillance — the 5-Step Model (PDF p18–22)

A **dynamic surveillance system** = an automated intelligent data-driven decision system. Surveillance capitalism = collect data → segment audiences → predict behaviour → tailor products/offers; used by retail, finance, media; governments for policing/security; ambitions in health & education. Applies equally to Google/Facebook/Amazon/Spotify and future AI diagnostics/HR.

**Five steps (Figure: define → identify → intervene → observe → test)**
1. **Define** — choose a **propensity of interest** (tendency to buy, respond to a drug, commit a crime) and find associations with attributes known about the population (from historic data, studies, or a priori beliefs). E.g., criminality ↔ communications metadata; purchase ↔ browsing history.
2. **Identify** — collect & process attributes across the population; categorise into **segments** (clustering on attributes + propensities): "terrorist threat", "white van man", "hypertensive".
3. **Intervene** — systematically intervene by segment: wiretap some, advertise to some, prescribe to some. *Non-digital surveillance stops here* (static segments, static rules).
4. **Observe outcomes** — collect outcome data across the population *related to the propensity* (was the flagged person prosecuted? did the prospect buy? did the patient respond?). **Ideally outcomes are observed for the whole population, treated and untreated** — rarely possible.
5. **Test error rate** — outcome data tests **sensitivity & specificity** of the categories; assign costs to wrong interventions and benefits to accurate ones → compute the **net benefit** of the surveillance.

### Estimating net benefit — the heart of the ethics argument
- Need: **false-positive rate, false-negative rate, and the cost of each error type.**
- **Breast screening case study:** mammography was assumed beneficial; a **Cochrane meta-analysis (2013)** suggests it may cause **more harm than good** — unnecessary follow-up tests outweigh earlier cancer detection. **"A description of the purposes of breast screening or the way the data was used could never reveal this."** Only FP/FN outcome data can.
- Same logic applies to news, diet, investment, exercise recommendations: ask what fraction of followers improved vs were harmed.

### Market-driven failure modes (why good intentions aren't enough)
1. **Proxy optimisation:** the algorithm is optimised on a *proxy* for benefit (resubscription rate, clicks) — users can be delighted by recommendations that damage them (exercise app optimised for engagement, not heart health).
2. **Filter bubble** = mismatch between the user's goal (be informed) and the system's goal (keep the user clicking → hide displeasing info).
3. **Divergent optima:** even calibrated to the right outcome, the **operator's optimal FP/FN mix ≠ the socially optimal mix the data subject would choose** (product-recommender: operator optimises loyalty + margin, not just lowest price). Most troubling for **gambling, loans, alcohol**.
→ Conclusion: without stronger transparency, GDPR's ambition ("processing should serve mankind") fails — with AI spreading to cars, diagnostics, trading, employment, imprecise processing may become "a significant cause of harm to mankind".

---

## 4.1 Ethics of Data Collection & Use — consent, transparency, trust (PDF p12–18)

### The regulatory gap
- Data protection lineage: **US HEW Fair Information Practices (1973)** → know what's collected/how used, correct data, no secondary use without consent → **OECD (1980)** → GDPR (specified categories of use, proportionality, rights to be informed/correct/limit via consent).
- This framework predates ADM systems: it secures **insecure use**, not **imprecise use**. Even Recital 71's "appropriate mathematical or statistical procedures… minimise the risk of errors" fails: an organisation diligently recording the *outputs* of an imprecise algorithm can claim compliance — precision of the algorithm ≠ accuracy of recorded data.
- **The "right to explanation" doesn't exist** (Wachter, Mittelstadt, Floridi 2016): Arts 13–15/22 give only a **generic** explanation ("the consequence of a credit check is that you may or may not get a loan") — not the FP/FN precision needed to judge the system. And the right not to be subject to ADM (Art 22) doesn't help someone who *wants* the service, safely.
- **The asymmetry absurdity:** an insurance-price algorithm performing worse **for one ethnicity** may breach the law; performing badly **for everyone** does not. Protection attaches to protected characteristics, not to imprecision as such.
- Art 15 access rights can't fix it: assessing an algorithm's precision requires **population-level** information; your own record is one sample.

### Consent — the structural critique
- Consent assumes the individual can assess a risk/benefit trade-off (Canadian regulator's formulation). Reality: **complexity, power imbalance, breadth of consent sought, non-obvious consequences**; notices risk **false assurance**; and continuous sensing devices make the *moment* of consent unclear.
- **The privacy paradox, resolved:** people simultaneously express concern and keep sharing. Taylor's reframe: this is **not irrational** — companies trade "anonymised" records that infer highly personal facts (the pregnancy-prediction story); the public is offered a trade-off **without the means to price it**. *"None of them have ever told me how I benefit."* Rational response to a rigged market: insist the terms are unfair — and still participate.
- **Medical-consent analogy (beautiful viva answer):** in medicine, informed consent includes risks **even when the procedure goes exactly as planned**, and consent operates *inside* a trust framework built by professional regulation. Trust = "a willing dependency on another's actions… subject to overt and covert testing". Privacy regulation needs the same: accountability regimes that make consent meaningful, **not consent as a substitute for oversight**.
- **Privacy vs consumer protection:** should imprecision be a consumer issue? No — (1) it doesn't match how the public experiences harm; (2) the practical mechanisms (transparency, audit) are the same; (3) policing algorithmic harm requires access to the **underlying datasets** — the same skill-set and power as privacy regulation. EU precedent: the Google €2.42bn antitrust fine came from scenario-testing search results.

### What regulators should do (three steps, PDF p22–25)
1. **Independent access for audit/assurance** — trusted third parties (or supervisory authorities with expanded powers) examine automated decision systems; raw-data access beats external black-box testing (economically inefficient, less reliable). Rights of scientific/public-interest access (Art 21 helps). Fixed-formula "transparency reports" invite **gaming**, not transparency.
2. **Split consent by data use — intervention vs monitoring:** consent currently covers both, but interests differ: third-party access for *intervention* is risky, for *monitoring* protective; for intervention minimise data, for monitoring **wider data is safer** (widest data maximises the chance of discovering harmful associations — e.g., an exercise/supplement recommender whose target pattern is unknowingly a *proxy for smokers* would be discovered only if smoking data were in scope).
3. **Data ownership pluralism:** data about *me* increasingly "belongs to me" (genetic data, browsing history are **unique records**, not representative samples), and population data is **collectively created** (we typed the search queries — Pasquale's *Black Box Society*). Research vs **audit** distinction from medicine: research needs explicit consent; **audit** (assuring service quality) may proceed because withholding it *harms others* (reduces everyone's ability to assess the system's net benefit).
- Conclusion: treat population-wide data assets like **strategic public infrastructure** (rail/power): private ownership allowed, but with limited exclusivity, scientific & community access rights, possibly **common-carriage** obligations; splitting data-asset control from service provision would also curb **rent-seeking**.

🔊 **The 20-second unit summary:** *"Privacy ethics today is not mainly about spies and leaks; it is about consenting to systems whose precision we cannot inspect. The fix is not stronger consent forms — it is independent audit access to outcomes, consent that separates intervention from monitoring, and limits on monopoly control of the data assets that decide our lives."*

---

## 4.2 Bias and Discrimination in Data Analysis

**Sources of bias (chain them):**
1. **Historical bias** — training data encodes past discrimination (resume aggregator using gender as a matching factor; algorithm *inadvertently biased against women*).
2. **Proxy discrimination** — neutral attributes correlate with protected ones (the smoker-proxy example; ZIP ↔ race/income).
3. **Profiling & derived data** — GDPR *fairness* principle: profiling creates inferred data never provided by the subject; a data broker sells consumer profiles that put people "at an unwarranted financial disadvantage" without permission or knowledge.
4. **Measurement/imprecision bias** — the melanoma-app / symptom-checker class: systematically worse performance for some populations.
5. **DP bias (modern, mention it)** — noise can erase small/underrepresented groups from published histograms (US Census undercount debate; Gilliard/Benjamin cited by Jarmul): the privacy tool itself redistributes visibility and resources.
6. **Aggregation invisibility** — Taylor's sharpest point: the law catches *differential* harm, not *uniform* imprecision.

**Ethical frames to name (one sentence each):**
- **Contextual integrity (Nissenbaum):** privacy = information flows appropriate to their context; technology obfuscates context → design must restore it.
- **danah boyd:** privacy is not a property of data but a **collective understanding of a social situation's boundaries** — whisper vs shout in a public square.
- **Proportionality / Puttaswamy (India):** any privacy-invading measure needs legality + legitimate aim + proportionality — the constitutional frame for algorithmic systems.
- **Zuboff — surveillance capitalism:** behavioural data as the primary engine of value creation.

✅ SELF-TEST: (1) Why can't informed consent fix imprecise algorithms? → consent needs priceable risk; FP/FN rates are undisclosed and even a "right to explanation" yields only generic consequences. (2) Why is monitoring-data consent ethically different from intervention-data consent? → withholding monitoring consent harms others (system can't be audited); withholding intervention consent harms only you. (3) Give one example where the privacy tool creates the ethical problem. → DP undercounting minorities.

---
---

# ═══════════════════════════════════════════
# UNIT 1 — INTRODUCTION TO DATA PRIVACY & REGULATIONS (65 min)
# ═══════════════════════════════════════════
# Stallings Ch.2 §2.1 (PDF p60–62), Ch.3 §3.1–3.4 (PDF p82–96), Ch.14 (PDF p122–152)
# Leenes history (PDF p5–9) · DPDP Act 2023 (NOT in PDF — this section is your source)

## 1.0 Notion of Privacy & Key Terminology (PDF p60–62)

- Two general characteristics of privacy: **the right to be left alone** (freedom from observation/disturbance) + **the ability to control information released about oneself**.
- **Information privacy (ITU-T X.800):** the right of individuals to *control or influence what information related to them may be collected and stored and by whom and to whom it may be disclosed*.
- **PII (NIST SP 800-122):** (1) information that can **distinguish or trace** an individual's identity — name, SSN, date/place of birth, mother's maiden name, biometric records — and (2) any information **linked or linkable** to an individual — medical, educational, financial, employment.
  - **Distinguish** = identify a specific individual. **Trace** = determine a specific aspect of activities/status (audit logs trace behaviour). **Linked** = logically associated (same/close system). **Linkable** = *possible* to logically associate (public records, another org's data).
- PII categories: government IDs, contact info, online identifiers/passwords/PINs, **geolocation data**, device addresses (IP/MAC), verification data, medical records, **biometric & genetic**, account numbers. Roles through which orgs hold PII: parent, citizen, employee, consumer, investor, patient, internet user, hobbyist, volunteer.

### PbD vs Privacy Engineering (the conceptual spine of the whole course)
- **Privacy by Design (ISO 29100 / Cavoukian):** considering privacy **safeguards at the time of design** of systems processing PII — a *design-phase discipline*; holistic across IT, business practices, physical design, networked infrastructure.
- **Privacy engineering (NISTIR 8062):** a *specialty discipline of systems engineering* focused on achieving freedom from conditions creating problems for individuals with unacceptable consequences as the system processes PII — takes privacy into account **across the entire ICT life cycle** so privacy "is and remains an integral part of function".
- **EDPS linkage:** *"the principles of privacy by design must be translated into privacy engineering methodologies."* PbD = the philosophy/requirements; privacy engineering = the implementation machinery.

🔊 One-liner: *"PbD tells you privacy must be designed in; privacy engineering is the discipline that builds, tests, and operates it across the SDLC."*

---

## 1.1 Historical Context of Data Privacy (PDF p5–9 + India)

**Western lineage (name-drop chain):**
1. **Aristotle, *Politics*** — private = the household sphere vs the state; first public/private split.
2. **J.S. Mill, *On Liberty* (1869)** — spheres where law/public censure only reduce happiness; autonomy should be *encouraged*. Used in modern cases (contraception, sexual relations).
3. **US case law:** *Griswold v. Connecticut* (1965), *Roe v. Wade* (1973) — privacy as constitutional limitation.
4. **Warren & Brandeis, "The Right to Privacy" (1890, Harvard Law Review)** — the first articulation of a *legal* right to privacy, prompted by the "too enterprising press, the photographer" and instant photography making "gossip… a trade"; protection from the effect of publication on self-estimate.
5. **Prosser, "Privacy" (1960, California Law Review)** — consolidated US privacy torts: **intrusion, public disclosure of private facts, false light, appropriation** (name/likeness for ads, fraudulent posing as a relative). Identity theft was rare then — constant now.
6. **New-generation harms:** Facebook's 2010 FTC submission — privacy on the social web is about **user expectations in context**, not one static conception. AI creates harms *the old remedies (constitutional limits, press regulation, data protection) were never shaped for*.
7. **Zuboff — surveillance capitalism**; **Pasquale — the Black Box Society**.
8. **Public-attitude research:** Westin's balancing; UK polls (risks a "necessary evil" justified by personal benefit; tailored services #1, public benefit #2); harms named: loss of control → privacy invasion or identity theft/fraud; nuisance marketing; discrimination by government/insurers. **Privacy paradox** (Barnes 2006) and Taylor's resolution (see Unit 4).

**Indian lineage (ref [6] — K.S. Puttaswamy context):**
- No explicit "privacy" in the Constitution → traced through **Art 21 (life & personal liberty)**, *M.P. Sharma v. Satish Chandra* (1954, 8-judge: no privacy right in search/seizure) and *Kharak Singh v. State of UP* (1962, majority: no constitutional right; but the **dissent** on "being watched" sowed the seed).
- **K.S. Puttaswamy v. Union of India (2017), 9-judge bench, unanimous:** overruled M.P. Sharma/Kharak Singh; **privacy is intrinsic to Art 14 (equality), Art 19 (freedoms), Art 21 (liberty)**; informational privacy included. Test for state invasion: **(1) legality — existence of a law, (2) legitimate State aim, (3) proportionality** (nexus of means–ends, least restrictive, procedural safeguards).
- *Puttaswamy (Aadhaar) 2018* applied the test; **Justice Puttaswamy (Retd.) v. Union of India (2025)** later reviewed the DPDP context — if asked about recent law, anchor on the **DPDP Act 2023** and its Rules (below).

🔊 India opener: *"Privacy in India is judge-made first, statute-made second: Puttaswamy 2017 made it a fundamental right under Articles 14/19/21 with a three-fold test; the DPDP Act 2023 is the first general-purpose statute to operationalise it."*

---

## 1.2 Types of Sensitive Data (PDF p86–87, p190–192, p134)

- **Sensitive PII** (no universal definition; IAPP: data more significantly related to a *reasonable expectation of privacy*; OECD: no universally sensitive set — **context and jurisdiction decide**).
- **US Commerce Dept list (sensitive when linked to an individual):** SSN (incl. truncated) · place of birth · DOB · mother's maiden name · biometric · medical info · personal financial info · credit/purchase card numbers · passport numbers · potentially sensitive employment info (performance ratings, disciplinary actions, background investigations) · criminal history · information that may stigmatize.
- **Non-sensitive PII example:** name, work email, work address, work phone.
- **Context flips sensitivity (DHS example):** a list of names = non-sensitive for a public meeting's attendees; **SPII** for law-enforcement personnel or employees with overdue mandatory training.
- **Jarmul's three buckets:** **PII** (unique/near-unique per policy: IP address, DOB, workplace count!) · **person-related data** (interests, beliefs, locations, behaviours — *inferable* to identity: Facebook likes predicted orientation/politics/parents' marital status) · **proprietary & confidential data** (trade secrets, contracts; whistleblowing exception).
- **GDPR Art 9 "special categories"** (see §1.4): racial/ethnic origin, political opinions, religious/philosophical beliefs, trade-union membership, genetic data, biometric data *for unique identification*, health, sex life/sexual orientation.
- **HIPAA 18 identifiers** (for the anonymization crossover): name, SSN, geography, dates incl. admission date, etc.

✍️ HAND-NOTE: three-column table GDPR special categories | US sensitive PII | DPDP (children + SDF sensitivity) — and circle the overlaps (health, biometric, genetics, political/religious).

---

## 1.3 Fair Information Practice Principles (PDF p91–94)

- **Origin: US HEW report "Records, Computers, and the Rights of Citizens" (1973)** — 5 principles; core idea of **mutuality**: a record about you must be governed by procedures giving you a *right to participate* in deciding its content, disclosure, and use; anything else is an **unfair information practice** unless authorised by law.
- **OECD Guidelines (1980) — 8 principles (the exam standard):**
| Principle | Essence |
|---|---|
| **Collection limitation** | lawful & fair means, knowledge/consent of the data subject |
| **Data quality** | relevant, accurate, complete, up-to-date |
| **Purpose specification** | purposes stated no later than at collection; use limited to them |
| **Use limitation** | no disclosure/other use without consent or authority of law |
| **Security safeguards** | reasonable protection against loss, unauthorised access/destruction/use/modification/disclosure |
| **Openness** | general policy of openness; data controller identifiable |
| **Individual participation** | confirmation of holding, communication of data, reasons for denial, challenge → erasure/rectification |
| **Accountability** | data controller accountable for complying with all the above |

- Legacy: these are the *minimum standards*; GDPR principles and ISO 29100 are their descendants (accountability was GDPR's big upgrade).

---

## 1.4 Privacy Regulations (PDF p94–96) + GDPR deep-dive (PDF p122–152)

### The GDPR in one table
| Fact | Value |
|---|---|
| Official name | Regulation (EU) **2016/679** |
| Adopted | 27 April 2016 · **in force 25 May 2018** |
| Repeals | **Directive 95/46/EC** |
| Nature | **Regulation** (directly applicable, no national transposition) vs old **Directive** |
| Reach | EU + **EEA** (Iceland, Liechtenstein, Norway); personal data of EU residents **anywhere in the world** |
| Structure | **99 articles in 11 chapters + 173 recitals** (recital 172 unlinked) |
| Enforcement | **Supervisory authorities** + **EDPB** (replaced the Article 29 Working Party in 2018) |

**Chapter map (quick):** Ch1 General (arts 1–4) · **Ch2 Principles (5–11)** · **Ch3 Rights of the data subject (12–23)** · **Ch4 Controller/Processor (24–43)** · Ch5 Transfers to third countries (44–50) · Ch6 Supervisory authorities · Ch7 Cooperation (EDPB) · Ch8 Remedies & penalties · Ch9 special situations · Ch10–11 delegated acts/final.

### 14.1 Key roles (definitions, exact)
- **Data subject:** an identified or identifiable **natural person** (directly — name, ID number, location data, online identifier — or indirectly via physical/physiological/genetic/mental/economic/cultural/social identity factors).
- **Controller:** determines the **purposes and means** of processing (may delegate processing to an agent).
- **Processor:** processes **on behalf of and per the instructions of** a controller (may be the same entity).
- **Third party:** anyone other than subject/controller/processor *and* those under their direct authority authorised to process.
- **DPO:** independent member of the privacy team reporting to senior management; monitors internal compliance, advises on DPIA, cooperates with & is contact point for the supervisory authority, prioritises higher-risk issues, keeps the processing register.
- **Supervisory authority:** independent public authority monitoring GDPR application (member-state bodies; "DPA" is not a GDPR term).

**Terminology table (GDPR vs common):** controller = PII controller · processor = PII processor · data protection = information privacy · data protection by default = privacy by default · by design = PbD · DPIA = PIA · DPO = chief privacy officer · data subject = PII principal · **personal data = PII** · personal data breach = privacy breach/violation.

### 14.3 Objectives & Scope
**Objectives:** fundamental right to personal-data protection; **harmonise** protection + free flow of data; balance rights via **proportionality**; coherent framework with strong enforcement to build **trust for the digital single market**; **give individuals control of their data**; consistent application; detailed rights & obligations; account for **SMEs**.
**Material scope:** processing **wholly/partly by automated means**, plus manual processing in a **filing system** (structured set accessible by criteria). **Technologically neutral** (Recital 15). **Personal data definition (Art 4):** "any information relating to an identified or identifiable natural person" — 4 elements: **any information** (incl. genetic/mental/cultural/economic/social — first time), **relating to** (content, purpose, or *result* — impact on how one is treated/evaluated), **identified or identifiable** (Recital 26: all means *reasonably likely*; cost/time; state of technology; anonymous data excluded), **natural person** only.
**Exclusions:** national security, foreign policy, certain law enforcement; **purely personal/household activity**.
**Territorial scope:** (1) establishment **in the EU** processing anyone's data in the context of its activities; (2) establishment **outside the EU** processing data of people **in the EU** related to offering goods/services (paid or **free**) or **monitoring their behaviour**; (3) outside-EU controllers where member-state law applies by public international law (diplomatic missions/consular posts).

### 14.4 The seven principles (Ch. 2, arts 5–11)
1. **Fair, lawful, transparent** — tell subjects what data will be used for.
2. **Purpose limitation** — no incompatible new purposes; archiving/scientific/historical/statistical processing allowed under Art 89 safeguards.
3. **Data minimisation** — only what is actually needed.
4. **Accuracy** — erase or rectify without delay.
5. **Storage limitation** — no longer than necessary for the purposes.
6. **Integrity & confidentiality (security)** — protection against accidental/unlawful destruction, loss, alteration, unauthorised disclosure/access.
7. **Accountability** — the controller must **demonstrate** compliance (not just comply).

**Fairness detail (viva gold):** GDPR doesn't define "fair"; EDPB guidance (wp251) — profiling may be unfair when it creates **discrimination** (denying employment/credit/insurance; risky/costly financial products). **Profiling = any automated evaluation of a natural person, especially predictive/targeting**; builds **derived/inferred data** the subject never supplied. Examples: data broker selling consumer profiles to finance companies; resume aggregator whose matching algorithm is inadvertently biased against women. Fairness also implicates **reasonable expectations** (Recital 47: adverse consequences for the given purpose; Recital 50: power imbalance between subject and controller for further processing).

**Lawfulness (Art 6, six bases — pick any ONE):** (1) informed consent for specific purposes · (2) necessary for a **contract** with the subject / pre-contractual steps at their request · (3) compliance with a **legal obligation** of the controller · (4) protection of **vital interests** (subject or another natural person) · (5) **public interest / official authority** task · (6) **legitimate interests** of controller or third party — *unless overridden by the subject's interests/fundamental rights, particularly where the subject is a child*.

**Transparency:** concise, intelligible, easily accessible; **clear and plain language** (extra care for children); written/other means incl. electronic; **orally on request**; **free of charge**. Practical test (wp260): a "Privacy" link clearly visible on every page; **dark patterns** (positioning/colour making it hard to find) fail accessibility.

### 14.5 Special restrictions
- **Children's data (Art 8):** applies when processing is **(i) consent-based AND (ii) information-society services offered directly to a child under 16** → lawful only with consent/authorisation of the **holder of parental responsibility**. (Member states may lower the age to 13.)
- **Special categories (Art 9):** the 8 categories listed above. **Dual gate:** satisfy an Art 6 basis **AND** one of **10 Art 9 conditions** — (a) **explicit consent**; (b) employment/social-security obligations under law/collective agreement; (c) **vital interests** where the subject can't consent; (d) not-for-profit bodies' members/former members/regular contacts, no outside disclosure; (e) **manifestly made public by the subject**; (f) legal claims/courts acting judicially; (g) **substantial public interest** under law, proportionate, with safeguards; (h) **preventive/occupational medicine, medical diagnosis, health/social care** under law or with a health professional's contract; (i) **public health** (cross-border threats, quality/safety of care & medicinal products), professional secrecy; (j) **archiving in the public interest / scientific-historical research / statistics** per Art 89(1).
- **No mechanical link between Art 6 basis and Art 9 condition** (ICO): choose each independently, though vital interests usually pairs with the Art 9 vital-interests condition.

### 14.6 Rights of the data subject (Ch. 3 — enumerate all 8)
1. **Right to be informed** (data collected *from* the subject: identity & contacts of controller, DPO contacts, purposes + legal basis, recipients, intent to transfer to third countries + safeguards) — and the same information **within a reasonable time** when collected from *other sources*.
2. **Right of access** — response within **a month**, generally free, plus retention info.
3. **Right to rectification** — correct inaccurate / complete incomplete data.
4. **Right to erasure ("right to be forgotten")** — subject to restrictions.
5. **Right to restrict processing** — e.g., move data to another system, make it unavailable, take it offline.
6. **Right to data portability** — obtain & **reuse** data across services; move/copy/transfer between IT environments safely without losing usability.
7. **Right to object** — on grounds of the subject's situation, at any time; controller may continue only by demonstrating **compelling legitimate grounds that override** the subject's rights.
8. **Rights re: automated decision-making & profiling** — permitted only where the decision is **necessary for contract entry/performance**, **authorised by law**, or based on **explicit consent**.

### 14.7 Controller / processor / DPO obligations
- **Data protection by design (Art 25):** implement appropriate **technical & organisational measures** at design and at operation, satisfying the principles. Examples: **de-identification** (technical), **privacy awareness** (organisational). EDPS four dimensions of the obligation: **outcome of the design project** (whole SDLC), **risk-management approach** (incl. DPIA), **appropriate & effective measures** (benchmarked to GDPR-compliance + principle-implementation + rights protection), **safeguards integrated into the processing** (not after-the-fact add-ons).
- **Data protection by default:** only data **necessary for each specific purpose** processed by default (links to minimisation + purpose limitation). EDPS example: car-sharing app may use location & contact details for the service, but must not by default pass them to bike sellers for advertising. Also EDPS's demarcation: **privacy by design** = the broad visionary/ethical notion; **data protection by design/default** = the specific *legal* obligations.
- **Records of processing (Art 30):** controller's record = controller/joint-controller/representative/DPO contacts, **purposes**, categories of **data subjects & data**, categories of **recipients** (incl. third countries + safeguards), envisaged **erasure time limits**, description of security measures. Processors keep a similar record; provided to the supervisory authority. **Exemption: < 250 employees**, UNLESS processing is likely to result in risk to rights/freedoms, is **not occasional**, or involves Art 9 special categories / criminal-conviction data. ("Occasional" ≈ coincidental/unforeseen/not usual — customer mgmt, HR, supplier mgmt are *regular*.)
- **Security of processing (Art 32):** appropriate-to-the-risk technical & organisational measures; specifically **pseudonymisation & encryption** of personal data; ongoing **confidentiality, integrity, availability, resilience**; ability to **restore availability/access** after a physical/technical incident; **regular testing/assessing/evaluating** effectiveness. Guidance: ISO 27001 / 27002.
- **DPO (Art 37) — mandatory if ANY of:** (1) processing by a **public authority/body** (except courts acting judicially); (2) core activities = **regular & systematic monitoring on a large scale**; (3) core activities = **large-scale special categories or criminal-conviction data**.
  - *Monitoring* = all internet tracking/profiling incl. behavioural advertising + offline tracking. *Regular* = ongoing/periodic. *Systematic* = integral to the data activity.
  - *Large scale* (EDPB wp243): number of subjects (absolute or proportion), volume/range of items, duration/permanence, geographic extent. Examples: hospital patient data; city transit-card travel data; real-time geolocation for a fast-food chain; insurance/bank customer data; search-engine behavioural advertising; telecom/ISP data. Hospital/social-media/fitness-app ⇒ yes DPO; **hair salon ⇒ no**.
- **DPO tasks (wp243):** monitor compliance; support the DPIA (whether to do it, methodology, in-house vs outsourced, safeguards, whether it was correctly done); cooperate with SA; **risk-based prioritisation**; support record-keeping.

### 14.8 DPIA (Art 35) — the exam workhorse
- **Risk (Recital 75):** risks to rights and freedoms, varying likelihood & severity, that may cause **physical, material, or non-material damage**. Examples: discrimination; identity theft/fraud; financial loss; reputational damage; loss of professional-secrecy confidentiality; **unauthorised reversal of pseudonymisation**; significant economic/social disadvantage; special-category processing; profiling; vulnerable subjects (children); large amounts & many subjects. Each can be *high* risk depending on likelihood & severity judged against **nature, scope, context, purposes**.
- **DPIA mandatory when processing is likely to result in high risk.** Triggers: high-risk data (Recital 84); **first-time new business process** (Recital 90); process never DPIA'd; old data sets; **profiling with IP addresses** (Recital 91); **large-scale monitoring of public areas**; large-scale sensitive/criminal/national-security data; **new technology** (Art 35); **automated decision-making**; systematised processing; **change of risk**.
- **Exceptions:** SA-defined list of operations not requiring DPIA; DPIA already done under EU/member-state law.
- **Residual high risk after mitigation → prior consultation with the supervisory authority (Art 36)** — effectively prior authorisation; the full DPIA goes to the SA.
- **7-step process (WP248):** ① describe the envisaged processing (flow diagram; scope: nature, volume, storage duration, number affected) → ② assess **necessity & proportionality** → ③ **measures already envisaged** → ④ assess risks to rights & freedoms (impact × likelihood) → ⑤ **measures to address risks** (treatment plan) → ⑥ **documentation** (treatment plan, residual risks, DPO advice) → ⑦ **monitor & review** (DPO monitors; controller reviews on risk change).
- **Supporting tasks:** DPO advises; codes of conduct (voluntary accountability rule-books); **seek the views of data subjects** where appropriate; controller review.
- **Compliance checklist items (Smart Grid Task Force, generalisable):** Art 5 principles; Art 6 lawfulness; Art 7 consent; Art 9 special categories; Arts 13–14 information; Art 15 access; 16 rectification; 17 erasure; 18 restriction; 19 recipient notification; 20 portability; 21 objection; 22 automated decisions; 25 by design/default; 26 joint controllers; 28 processor guarantees; 29 processing under instructions; 30 records; 32 security; **33/34 breach notification (SA and individuals)**; 35 DPIA; 36 prior consultation; 37 DPO; 40 codes; 42 certification; **44–49 transfers**.
- **Criteria for an acceptable DPIA (WP248):** systematic description (nature/scope/context/purpose, data, recipients, storage period, functional description, assets incl. hardware/software/networks/people/paper, codes of conduct) · necessity & proportionality of measures (specified explicit legitimate purposes, lawfulness, adequacy/minimisation, limited duration) · necessity & proportionality of measures for subjects' rights (information, access, portability, rectification/erasure, restriction/objection, processor relations, transfer safeguards, prior consultation) · risk assessment addressing **illegitimate access, undesired modification, disappearance of data** (threat sources, impacts, threats, likelihood & severity) · **involvement of interested parties** (DPO advice; data subjects' views).

🔊 30-second DPIA answer: *"A DPIA is mandatory where processing is likely to cause high risk to rights and freedoms — new technology, large-scale monitoring, profiling, special categories. Its seven steps: describe, proportionality, existing measures, risk assessment, treatment plan, documentation, review; and if residual risk stays high, Article 36 forces prior consultation with the supervisory authority."*

---

## 1.5 THE DIGITAL PERSONAL DATA PROTECTION ACT, 2023 (India) — NOT in your PDF; learn this

**Basis:** No. 22 of 2023, enacted **11 August 2023**. Rules notified **13 Jan 2025 (DPDP Rules, 2025)**; phased commencement — **Phase 1 (13 Nov 2025)**: definitions, Board, rules 1–2, 17–21 · **Phase 2 (13 Nov 2026)**: s.6(9) Consent-Manager registration (portal dpbi.gov.in live), s.27(1)(d), Rule 4 · **Phase 3 (13 May 2027)**: the main fiduciary obligations (ss.3–5, rest of 6, 7–17, 27–34, 36–37, 44(2), rules 3, 5–16, 22–23). *Citing these dates = instant credibility.*

### Vocabulary (the #1 asked thing)
| DPDP | GDPR equivalent |
|---|---|
| **Data Principal** | data subject (the natural person; also includes child/guardian context) |
| **Data Fiduciary** | **controller** (alone or with others determines purpose & means) |
| **Data Processor** | processor (acts only under a **valid contract**, for the fiduciary's activities) |
| **Consent Manager** | *no GDPR analogue* — a person **registered with the Board** acting as single point of contact to give, manage, review and **withdraw** consent through an accessible, transparent, interoperable platform; accountable to the principal; must be an Indian company (First Schedule: e.g., ₹2 cr net worth, secure neutral platform, 7-year audit trails) |
| **Significant Data Fiduciary (SDF)** | *no GDPR analogue* — notified class based on volume & sensitivity of data, risk to principals' rights, impact on sovereignty/integrity, **electoral democracy**, State security, public order |
| **Data Protection Board of India** | supervisory authority + adjudicator (executive-appointed; not a standalone independent DPA) |
| **Data Protection Officer** | only for **SDFs** — based **in India**, answers to the governing board, grievance point of contact (GDPR: much broader trigger) |

### Scope (s.3)
- Applies to processing **within India** of digital personal data — collected digitally, **or non-digitally then digitised**.
- Also **outside India** if connected to offering goods/services to Data Principals **in India**.
- **Does NOT apply to:** personal/domestic purposes; data **made publicly available by** the Principal (or under law/by the State, with obligations on further processing).

### Consent architecture (ss.4–7)
- **s.4:** processing only for a **lawful purpose** (not forbidden by law) AND — consent of the Principal **or** "certain legitimate uses". *India runs a consent-first model + legitimate uses, NOT GDPR's six lawful bases.*
- **s.5 notice:** given before/with the consent request; states the personal data & purpose, how to exercise rights (s.6(4), s.13), how to complain to the Board.
- **s.6 consent:** **free, specific, informed, unconditional, unambiguous**, clear affirmative action, **limited to what is necessary** for the specified purpose. In plain language, English or an Eighth-Schedule language, with DPO/contact details. **Withdrawal at any time, as easy as giving it**; consequences fall on the Principal; legality of prior processing unaffected; fiduciary must stop (and cause processors to stop) within a reasonable time. Consent given/managed **through a Consent Manager**. **Burden of proof:** the fiduciary must prove notice + consent. Illustration to quote: telemedicine app bundling consent for *accessing the contact list* — that part is invalid because it isn't necessary; insurance consent waiving the right to complain to the Board — invalid.
- **s.7 legitimate uses ("deemed consent")** (name a few): data **voluntarily provided** by the Principal who doesn't object; **State & instrumentalities** performing functions (services/benefits/subsidies/licences/permits) or responding to a disaster; compliance with **judgments/legal obligations**; **medical emergency** or epidemic/public-health threat (treatment by State/hospital); **employment** (protecting employer's interest re: employees, preventing corporate asset loss); **voluntary transactions** with other fiduciaries not involving payments; **creditworthiness/defaulter checks**; **mergers & acquisitions**; debt recovery.

### Fiduciary duties (s.8) — enumerate in order
1. Responsible for compliance **irrespective of** contracts or the Principal's own failures (incl. for processing by its Data Processor).
2. Engage processors only under a **valid contract**.
3. Ensure **completeness, accuracy & consistency** of personal data likely to (a) affect decisions about the Principal, or (b) be disclosed to another fiduciary.
4. **Appropriate technical & organisational measures** for observance of the Act.
5. **Reasonable security safeguards** to prevent a personal data breach.
6. **Breach intimation to the Board AND to each affected Data Principal** in the prescribed form/manner.
7. **Erasure** when consent is withdrawn or the purpose is no longer served (unless retention is required by law), and cause processor erasure. "Purpose no longer served" if the Principal neither approaches the fiduciary nor exercises rights for the prescribed period.
8. Publish business contact of the **DPO** (if applicable) or an authorised person for Principal questions.
9. **Effective grievance-redressal mechanism.**

### Children (s.9)
- Processing a **child (<18)** or person with disability with lawful guardian → **verifiable parental/guardian consent**.
- Prohibited: processing likely to cause **detrimental effect on well-being**; **tracking or behavioural monitoring of children**; **targeted advertising directed at children**. (Exemptions/age thresholds possible for verifiably safe processing.)

### SDF obligations (s.10)
**(a) India-based DPO** answering to the governing board & grievance point · **(b) independent data auditor** evaluating compliance · **(c) periodic DPIA** (describes rights of Principals & purpose; assesses & manages risk), **periodic audit**, other prescribed measures (algorithmic due-diligence, encryption/obfuscation/tokenisation/masking controls in the Rules).

### Rights of the Data Principal (ss.11–14) — FOUR rights
- **s.11 Access:** summary of personal data being processed + processing activity + identities of fiduciaries/processors shared with.
- **s.12 Correction & erasure:** correction/completion/updating; **erasure** of data no longer necessary for the purpose & not retained by law.
- **s.13 Grievance redressal:** fiduciary/Consent Manager must respond within prescribed time; **must exhaust before approaching the Board**.
- **s.14 Nomination:** nominate another person to exercise rights in specified circumstances (incapacity/death).
- **Duties of the Data Principal (s.15):** comply with applicable laws; not impersonate; not suppress material information when giving proof of identity/contact; not submit false/falsehood-infl grievous complaints. *(Only Act with principal-side duties + a penalty for principals!)*

### Enforcement & penalties
- **Board (s.27):** acts on breach intimations, complaints, references; directs urgent remedial measures; inquires & imposes penalties.
- **Penalty Schedule (§33–34):**
| Breach | Max penalty |
|---|---|
| Failure of **reasonable security safeguards** (s.8(5)) | **₹250 crore** |
| Failure to **notify Board/principals of breach** (s.8(6)) | **₹200 crore** |
| **Children's** obligations (s.9) | **₹200 crore** |
| **SDF** obligations (s.10) | **₹150 crore** |
| Data-Principal duty breach (s.15) | **₹10,000** |
| Voluntary-undertaking breach (s.32) | up to the underlying breach's penalty |
| Any other provision | **₹50 crore** |
- Determinants: nature/gravity/duration; type & nature of data; repetition; gain realised/loss avoided; mitigation effort & timeliness; proportionality & deterrence; impact on the person. **All sums credited to the Consolidated Fund of India — no compensation mechanism for individuals (unlike GDPR's Art 82).**

### Other key provisions
- **Cross-border (s.16):** transfers allowed except to countries on a **notified negative/restricted list** (GDPR: adequacy *whitelist* + safeguards).
- **Exemptions (s.17):** State agencies for specified purposes (sovereignty & integrity, security of State, friendly relations with foreign states, **public order**, preventing cognizable offences — with deletion timelines), courts/tribunals, domestic purposes, **research/archiving/statistics** (anonymized), startups (notification), etc.
- **Architecture:** Data Protection Board — digital office, term limits, removal only on proven misbehaviour/incapacity after inquiry; appeals to **TDSAT**.

### GDPR vs DPDP — THE comparison table (hand-write this whole table)
| Dimension | **GDPR** | **DPDP 2023** |
|---|---|---|
| Model | rights-first, comprehensive | compliance-first, government-anchored |
| Lawful bases | **6** (consent, contract, legal obligation, vital interests, public task, legitimate interests) | **consent + legitimate uses (s.7)** |
| Rights | **8** (informed, access, rectification, erasure, restriction, **portability**, objection, ADM) | **4** (access, correction/erasure, grievance, nomination) — **no portability, no objection, no ADM-explanation right** |
| Regulator | independent supervisory authorities + EDPB | **Data Protection Board** (executive-appointed) |
| DPO | mandatory for public bodies / large-scale monitoring / large-scale special categories | **only for SDFs**, must be India-based |
| Children | < **16** (MS may set 13–16); parental consent for info-society services | < **18**; parental consent + **no tracking/behavioural monitoring/targeted ads** |
| Cross-border | adequacy list + safeguards (Ch. V) | **negative list** |
| Breach notice | SA within **72 h**; individuals if high risk | Board **and** each affected Principal, prescribed manner |
| Penalties | up to **€20 m / 4% global turnover** (+ Art 82 compensation) | up to **₹250 cr**; no individual compensation; → Consolidated Fund |
| Basis | EU Charter Arts 7, 8 | **Puttaswamy (Art 21) + statute** |

---

## 1.6 Privacy Standards (PDF p96–115) — skim, know the map

- **ISO/IEC 27701** — **Privacy Information Management System (PIMS)**; extends **27001/27002**; clauses 5 (PIMS requirements for controller/processor), 6–8 (27002 guidance, controller guidance, processor guidance); **certifiable** — the big deal.
- **ISO 29100 series:** **29100 Privacy framework** (11 principles + actors), **29134 PIA guidelines**, **29151 Code of practice for PII protection** (control catalogue), **29184 online privacy notices & consent** (draft), plus **ISO 20889** — de-identification terminology & technique classification (the standards-language for Unit 3 techniques!).
- **ISO 29100's 11 principles:** consent & choice · purpose legitimacy & specification · collection limitation · data minimisation · use/retention/disclosure limitation · accuracy & quality · openness, transparency & notice · individual participation & access · accountability · information security · **privacy compliance**.
- **NIST side:** SP 800-122 (PII confidentiality guide), **SP 800-53** (combined security+privacy control catalogue), **NIST Privacy Framework** — Core/Profiles/Tiers with **five functions: Identify–Protect–Control–Inform–Respond** (pairs with the CSF's Detect/Recover).
- **Best practice bodies:** **ISF Standard of Good Practice (SGP)** — business-focused, 300+ pages, privacy section; **Cloud Security Alliance (CSA)** — cloud controls, **Privacy Level Agreement** concept.

✍️ HAND-NOTE: draw the ISO figure 3.3 relationship map: 27001 (ISMS) ← extends — 27701 (PIMS); 27002 (controls) ← 29151 (PII controls); 27005 (risk) ← 29134 (PIA); all grounded in 29100 (framework). Note "20889 = de-identification vocabulary".

---

## 1.7 UNIT 1 — EXAM SCRIPTS (read aloud)

1. **"Define data privacy."** → Control over what information about you is collected, by whom, for what purpose, and to whom disclosed — operationalised as rules for lawful processing of PII.
2. **"PbD vs privacy engineering."** → Design-phase philosophy vs SDLC-wide engineering discipline; EDPS: PbD principles must be *translated* into engineering methodologies. (Then name 3 of the 7 Cavoukian principles.)
3. **"GDPR vs DPDP."** → Six bases vs consent+legitimate uses; eight rights vs four (no portability/objection); independent SAs vs Board; 16 vs 18; adequacy vs negative list; 72 h vs Board-and-principal intimation; €20m/4% vs ₹250 cr with no compensation.
4. **"Why is India's Act different?"** → Constitutional anchor came first (Puttaswamy 2017, Arts 14/19/21, three-fold test); the statute is consent-centric, Board-centric, and adds Principal *duties* + Consent Managers — no Western analogue.
5. **"What makes data 'personal'?"** → GDPR: anything relating to an identifiable natural person, incl. indirect identifiers; anonymous data excluded — which is why anonymization standards (ISO 20889) and DP matter.
6. **"DPIA trigger and outcome."** → High risk (new tech, profiling, large-scale special categories) → 7 steps → residual high risk ⇒ prior consultation (Art 36).

---

# ═══════════════════════════════════════════
# FINAL 15 MINUTES — THE ONE-PAGE VIVA ARSENAL
# ═══════════════════════════════════════════

## A. NUMBERS (cover and recite)
**GDPR:** 2016/679 · force 25-5-2018 · repeals 95/46/EC · 99 articles · 11 chapters · 173 recitals · 7 principles · 6 lawful bases · 10 Art 9 conditions · 8 rights · 7 DPIA steps · 72 h breach · child 16 · records exemption < 250 employees · max fine €20 m/4%.
**Stallings:** AES 128/192/256 · SHA-2 & SHA-3 224–512 · DSA/RSA 2048 · ECDSA 224 · FIPS 140-2 = 4 levels · X.509.
**Anonymization:** Sweeney 87% (ZIP+DOB+gender) · ε ≈ 1 · δ ≤ 1/n or 2⁻³⁰ · Laplace scale = Δf/ε · Gaussian noise ∝ √k · k-anon → l-div → t-closeness → empty table.
**DPDP:** Act No. 22 of 2023 (11 Aug 2023) · Rules 13-1-2025 · force 13-11-2025 · phase 2 13-11-2026 · fiduciary duties 13-5-2027 · child < 18 · 4 rights · ₹250 cr / ₹200 cr / ₹200 cr / ₹150 cr / ₹50 cr / ₹10 k.
**Puttaswamy:** 2017 · 9 judges · unanimous · Arts 14, 19, 21 · legality–legitimate aim–proportionality.
**History:** HEW 1973 · OECD 1980 · Warren & Brandeis 1890 · Prosser 1960 · Puttaswamy 2017.
**Unit-3 evidence:** melanoma apps 3/4 misclassify ≥30% · Census reconstruction 38% (72% small blocks) · breast screening Cochrane 2013.

## B. TRAPS (never say these)
1. Privacy ≠ security — security protects data; privacy governs *authorised* processing too.
2. Encryption/hashing/pseudonymization ≠ anonymization.
3. k-anonymity ≠ attribute protection; DP ≠ group protection.
4. Consent is ONE of six GDPR bases; under DPDP it coexists with legitimate uses.
5. Recital ≠ article. Directive ≠ regulation.
6. ISO 29100 = framework · 29151 = controls · 27701 = certifiable PIMS · 20889 = de-identification vocabulary.
7. NIST Privacy Framework = Identify–Protect–**Control–Inform–Respond** (not Detect/Recover).
8. The GDPR "right to explanation" **does not exist** (Wachter et al.).
9. DPDP has **no portability, no objection right, no compensation** to principals.
10. Sensitive ≠ context-free: the same name list is SPII for police rosters, not for a public meeting.

## C. THE 60-SECOND COURSE SUMMARY (last thing you rehearse)
*"Data privacy is an individual's control over information about them. Regulation — OECD FIPPs, GDPR, and now India's DPDP Act — governs lawful purpose, minimisation, and rights. Security and cryptography enforce confidentiality and integrity; but the deeper problem is that authorised processing can still harm people, either through insecurity or through imprecision. Anonymization tries to cut identifiers from sensitive data, but k-anonymity's ladder dead-ends, and differential privacy is now the only quantifiable standard — bounding each individual's influence with calibrated noise at the cost of utility. The frontier, ethically, is that consent cannot price what it cannot inspect: so the real asks are independent audit of algorithmic outcomes, consent that separates intervention from monitoring, and limits on monopoly control of population-scale data."*

## D. RAPID-FIRE SELF-CHECK (answer each in <15 s, no notes)
1. Two passive attack types? 2. Four active attack types? 3. Five ingredients of a symmetric cipher? 4. Six of a public-key system? 5. Three uses of public-key crypto? 6. Secret key vs private key? 7. Six hash requirements? 8. Why hash before signing? 9. What does a CA bind, and with what? 10. Name 4 PKI components beyond CA. 11. QI vs SD — with the 87% fact. 12. The four data-protection methods and their key weakness? 13. Privacy vs anonymity (Skopek)? 14. DP definition in symbols? 15. Sensitivity of a count? of an unclamped sum? 16. Laplace vs Gaussian scaling? 17. k → l → t: what does each add and how does each fail? 18. 5 steps of the surveillance model? 19. Insecure vs imprecise use? 20. Why can informed consent fail? 21. Intervention vs monitoring consent? 22. 7 Cavoukian principles — name 4. 23. NISTIR 8062's three privacy objectives (Predictability, Manageability, Disassociability)? 24. 7 GDPR principles? 25. 6 Art 6 bases? 26. Art 9 categories — name 6. 27. 8 subject rights? 28. Controller vs processor? 29. DPO triggers? 30. DPIA steps? 31. What happens on residual high risk? 32. GDPR vs DPDP child age? 33. DPDP penalties ladder? 34. DPDP four rights? 35. Who is a Consent Manager? 36. Puttaswamy three-fold test? 37. ISO 29100's 11 principles — name 5. 38. NIST PF five functions? 39. Which standard certifies a PIMS? 40. Your 5-line course summary?

---

## SUGGESTED 4-HOUR CLOCK (with your priority order)

| Clock | Block | Min |
|---|---|---|
| 0:00–1:15 | **UNIT 2** — read 2.0–2.10, hand-notes on ✍️ boxes, scripts aloud | 75 |
| 1:15–2:20 | **UNIT 3** — 3.0–3.7, DP math on paper once (sensitivity → clamp → budget → k-ladder) | 65 |
| 2:20–2:55 | **UNIT 4** — 5-step model + consent critique + bias (read the 🔊 lines, don't reread paper) | 35 |
| 2:55–4:00 | **UNIT 1** — history → sensitive data → FIPPs → GDPR → **DPDP table (hand-write it whole)** → standards | 65 |
| (anywhere) | Final 15 min = the Arsenal above | 15* |

\* If you're tight, do Arsenal A (numbers) + C (summary) inside Unit 1's last 10 minutes and skip §1.6 standards detail — it's the lowest-yield page in the syllabus.

**Contingency:** running late? Cut §2.10 network security, §3.3 measurement detail, §4's step-3 ownership discussion, §1.6 — in that order. Never cut: DPDP table, DPIA steps, DP definition + k-ladder, AES/SHA numbers.

Good luck — you've got this.
