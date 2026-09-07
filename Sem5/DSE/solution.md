# Solution – Assignment 1: Data Privacy (August 2026)

**Course:** 2026-27 CS (H) Data Privacy – B · **Max Marks:** 20 · **All questions compulsory**

---

## Q1. Define Data Privacy and why it is important?

**Definition:** Data Privacy (or Information Privacy) is the branch of data protection that deals with the proper handling of personal data — specifically, the right of an individual to decide what information about them is collected, how it is stored, processed, and shared, and with whom. It governs the lawful and fair collection, use, retention, and disclosure of personal information by organizations.

**Why it is important:**
- **Protects individuals from identity theft and fraud** — misuse of personal data (name, Aadhaar, bank details, etc.) can lead to financial loss and impersonation.
- **Preserves individual autonomy and dignity** — people have a right to control what is known about them and to keep sensitive matters (health, beliefs, location) private.
- **Builds trust** — users share data willingly only when they trust that an organization will protect it; trust is essential for digital services and e-commerce.
- **Legal compliance** — laws such as the Indian DPDP Act 2023, GDPR (EU), and HIPAA (health data) impose heavy penalties for non-compliance.
- **Prevents misuse and discrimination** — unregulated data can be used for price discrimination, targeted manipulation, or profiling of individuals.
- **Protects national security and business secrets** — data breaches can compromise organizational and national interests.

---

## Q2. List and explain various methods of protecting the data.

1. **Encryption** — Converting plaintext into unreadable ciphertext using an algorithm and a key. Only the holder of the correct key can decrypt it. Used for data at rest (hard disks, databases) and data in transit (TLS/HTTPS).
2. **Access Control** — Restricting who can view or use data. Includes Authentication (verifying identity via passwords, OTPs, biometrics) and Authorization (RBAC — Role-Based Access Control grants permissions only to roles that need them).
3. **Hashing** — A one-way mathematical function that converts data into a fixed-length digest. Passwords are stored as hashes so the original value is never stored in plaintext.
4. **Data Masking / Tokenization** — Replacing sensitive values with fictitious or substitute values (tokens) so the real data is not exposed during testing or processing.
5. **Anonymization / Pseudonymization** — Removing or replacing identifiers so individuals cannot be re-identified from a dataset (e.g., aggregating or generalizing data).
6. **Backup and Recovery** — Regularly copying data to safe storage so it can be restored after loss, corruption, or ransomware attacks.
7. **Network Security Controls** — Firewalls, Intrusion Detection/Prevention Systems (IDS/IPS), and VPNs protect data while it travels across networks.
8. **Data Minimization** — Collecting only the minimum amount of personal data required for a purpose, reducing the damage if a breach occurs.
9. **Secure Disposal** — Permanently and securely deleting data that is no longer needed (shredding, secure erasure) to prevent recovery.
10. **Monitoring and Auditing** — Logging who accessed what and when, so breaches and insider misuse can be detected and investigated.

---

## Q3. What is the full form of PII? Write a short note on it.

**Full form:** PII stands for **Personally Identifiable Information**.

**Short note:** PII is any data that can be used, either alone or combined with other information, to identify, locate, or contact a specific individual. It is classified into:
- **Direct identifiers** — uniquely identify a person on their own: full name, Aadhaar number, Social Security Number, passport number, phone number, email address, biometric data.
- **Indirect (quasi) identifiers** — do not identify alone but can re-identify a person when combined: date of birth, gender, postal code, IP address, job title, vehicle registration number.

Since PII can be misused for identity theft, fraud, and profiling, it is the central subject of privacy regulations (DPDP Act, GDPR, HIPAA). Organizations must apply the principles of data minimization, encryption, access control, and consent before collecting or processing PII.

---

## Q4. What is the importance of Balancing Data Privacy and Utility?

**Explanation:** Data utility is the value that data provides — for analytics, research, machine learning, business decisions, and public services. Data privacy restricts how that data can be used and shared. More privacy protection generally means less utility, and more utility means greater privacy risk — this is known as the **privacy–utility trade-off**.

**Why balancing is important:**
- **Organizations need usable data** — hospitals, banks, and researchers need real data to deliver services, detect fraud, and advance medicine. Over-protecting data destroys its usefulness.
- **Individuals need protection** — without control on use, data can be exploited, leaked, or misused, harming individuals and eroding trust.
- **Prevents over-collection vs. under-use** — perfect privacy (e.g., deleting all data) makes systems useless; perfect utility (unrestricted sharing) invites breaches and abuse.
- **Enables responsible innovation** — techniques like **differential privacy**, **k-anonymity**, **data perturbation**, and **federated learning** allow useful analysis while mathematically limiting what can be learned about any individual.

A correct balance ensures maximum analytical value with an acceptable, legally compliant level of privacy risk.

---

## Q5. What is Hashing? Name two applications where hashing is used.

**Definition:** Hashing is a one-way mathematical function that takes an input (message) of any size and produces a fixed-size output called a **hash value or digest** (e.g., SHA-256 always outputs 256 bits). Its key properties are:
- **One-way (irreversible)** — the original input cannot be recovered from the hash.
- **Deterministic** — the same input always produces the same hash.
- **Avalanche effect** — a tiny change in input produces a completely different hash.
- **Collision-resistant** — two different inputs producing the same hash is computationally infeasible.

**Two applications:**
1. **Password storage** — instead of storing plaintext passwords, systems store their hash (e.g., SHA-256, bcrypt). Even if the database leaks, the actual passwords are not exposed.
2. **Data integrity verification / checksums** — hashes of files or messages are compared to detect any unauthorized modification or corruption during transmission or storage (e.g., verifying downloaded files, digital forensics).
3. *(Additional)* — Digital signatures, blockchain technology, and file deduplication also rely on hashing.

---

## Q6. Explain the Public Key Infrastructure.

**Explanation:** Public Key Infrastructure (PKI) is the complete framework of **hardware, software, policies, procedures, and people** required to create, manage, distribute, use, store, and revoke **digital certificates** and to manage **public-key (asymmetric) encryption**. It establishes trust in electronic communications so that parties who have never met can communicate securely.

**Main components:**
- **Certificate Authority (CA)** — the trusted third party that issues and digitally signs digital certificates.
- **Registration Authority (RA)** — verifies the identity of the certificate requester before the CA issues a certificate.
- **Certificates** — electronic documents that bind a public key to the identity of its owner.
- **Certificate Repository / Directory** — a central storage where issued (and revoked) certificates are published.
- **Certificate Revocation List (CRL)** — a list of certificates that have been revoked before their expiry date.

**Functions supported by PKI:**
- **Confidentiality** — encrypting data with the recipient's public key.
- **Authentication** — proving the identity of the sender.
- **Integrity** — ensuring data was not tampered with.
- **Non-repudiation** — a sender cannot deny having sent a message (via digital signatures).

PKI is widely used in HTTPS/SSL, email encryption (S/MIME), digital signatures on documents, VPNs, and e-governance applications.

---

## Q7. Describe the use of Public-Key Certificates and Certificate Authorities.

**Public-Key (Digital) Certificates:**
A digital certificate is an electronic document that **binds a public key to the identity** of its owner (person, organization, or device). It typically contains:
- Owner's public key and name/details
- Issuer (CA) information
- Validity period (issue and expiry dates)
- Serial number
- The **digital signature of the issuing CA** (which authenticates the contents)

The standard format is **X.509**. A website's SSL certificate is the most common example — it lets a browser confirm the site's public key genuinely belongs to that site.

**Certificate Authorities (CAs):**
A CA is a **trusted third party** that:
1. **Verifies the identity** of the applicant (through an RA) before issuing a certificate.
2. **Issues certificates** signed with the CA's own private key.
3. **Manages the lifecycle** — renews, suspends, and **revokes** certificates (via CRLs) when a private key is compromised.
4. **Publishes its own root certificate**, which everyone trusts, creating a **chain of trust**.

**Why they are needed:** Without a CA, an attacker could impersonate a website or person by substituting their own public key (man-in-the-middle attack). The CA's signature is the mechanism by which a receiver can trust that a public key truly belongs to the claimed entity — solving the **key-distribution problem** in public-key cryptography.

---

## Q8. List and Define Principal Security Objectives.

The principal security objectives (the **CIA Triad** extended) are:

1. **Confidentiality** — Ensuring that information is accessible only to authorized individuals, entities, or processes. Achieved through encryption, access control, and authentication; prevents unauthorized disclosure.
2. **Integrity** — Ensuring that data has not been altered, modified, or destroyed in an unauthorized manner. Achieved through hashing, digital signatures, and checksums; ensures data accuracy and completeness.
3. **Availability** — Ensuring that information and systems are accessible and usable by authorized users whenever required. Achieved through redundancy, backups, and protection against DoS attacks.
4. **Authenticity** — Verifying that a user, system, or piece of data is genuine and not an impostor or forgery. Achieved through digital certificates, digital signatures, and strong authentication.
5. **Non-repudiation** — Ensuring that a party cannot deny having performed a particular action (e.g., sending a message or signing a document). Achieved through digital signatures and audit logs.
6. **Accountability** — Ensuring that actions of entities can be traced uniquely to them, through logging and monitoring, so violations can be attributed.

*(The first three — Confidentiality, Integrity, Availability — are the classic "CIA Triad"; the rest are supporting objectives.)*

---

## Q9. Define the following:

### a. Digital Signatures
A **digital signature** is a cryptographic mechanism used to provide **authentication, integrity, and non-repudiation** for digital messages or documents. It is created by:
1. Computing the **hash** of the message.
2. **Encrypting that hash with the sender's private key** (asymmetric cryptography).

On receipt, the receiver **decrypts the signature using the sender's public key**, computes the hash of the received message, and compares the two:
- If they match → the message is **genuine and unaltered** (integrity) and came from the claimed sender (authentication).
- The sender cannot deny signing it because only they hold the private key (**non-repudiation**).

Standard algorithms include RSA, DSA, and ECDSA. Digital signatures are legally recognized (e.g., Aadhaar eSign, IT Act in India) and used in e-governance, contracts, and software distribution.

### b. CIA Triad
The **CIA Triad** is the fundamental model of information security, composed of three objectives:
- **C — Confidentiality:** information is accessible only to authorized parties (encryption, access control).
- **I — Integrity:** information is accurate and unaltered by unauthorized action (hashing, digital signatures).
- **A — Availability:** information and systems are reliably accessible to authorized users when needed (backups, hardware redundancy, DoS protection).

Every security control (policy, firewall, encryption, backup) exists to preserve one or more of these three pillars, and any security breach impacts at least one of them.

---

## Q10. What is the difference between the following:

### a. Threat and Attack
| Basis | Threat | Attack |
|---|---|---|
| Definition | A **potential danger** or condition that could cause harm to a system or data. | The **actual act** of exploiting a vulnerability to cause harm. |
| Nature | Passive — it exists as a possibility; harm may or may not occur. | Active — a deliberate, executed action against the system. |
| Example | A hacker with a motive and the existence of a software bug; a virus circulating online. | Actually launching a malware payload or a phishing email against the organization. |
| Relation | A threat becomes an attack when it is actually carried out through a vulnerability. | An attack is the realization of a threat. |

### b. Active and Passive Attack
| Basis | Active Attack | Passive Attack |
|---|---|---|
| Definition | Attacker **modifies, alters, or affects** the system/data, or injects messages. | Attacker only **observes/eavesdrops** on communication without altering it. |
| Effect on data | Data integrity and availability are affected (data changed, services disrupted). | Data is only read — confidentiality is violated; integrity is unaffected. |
| Examples | Masquerade (impersonation), replay of messages, data modification, Denial of Service (DoS). | Network sniffing/packet capture, traffic analysis, wiretapping. |
| Detection | Easy to detect because the system state is changed. | Very hard to detect — communication appears normal. |

### c. Privacy and Anonymity
| Basis | Privacy | Anonymity |
|---|---|---|
| Definition | The right to control **what personal data** is collected and how it is used/disclosed. | The state of being **unidentifiable** — no link can be established between an action (or data) and a specific person. |
| Focus | Focuses on **information** — who can see and use your data. | Focuses on **identity** — who you are in relation to the data/action. |
| Example | A bank keeping account details confidential. | Browsing the web through Tor so your identity cannot be traced. |
| Relationship | Privacy can exist without anonymity (you may be known, but your data is protected). Anonymity is a stronger condition that itself provides privacy. |

### d. Symmetric and Asymmetric Encryption
| Basis | Symmetric Encryption | Asymmetric Encryption |
|---|---|---|
| Key used | **Same single key** for both encryption and decryption. | **Two keys** — a public key (encryption) and a private key (decryption). |
| Speed | **Fast** — efficient for bulk data. | **Slow** — computationally expensive. |
| Key distribution | Problematic — the shared key must be secretly exchanged between parties. | Solved — only the public key needs to be shared; the private key never leaves the owner. |
| Algorithms | AES, DES, 3DES, Blowfish, RC4. | RSA, ECC, ElGamal, Diffie–Hellman. |
| Uses | Encrypting large amounts of data (disk, file, channel encryption). | Key exchange, digital signatures, and encrypting small/sensitive data (e.g., TLS handshakes). |

---

*Prepared for submission — review answers, then convert to your handwriting for the scanned copy.*