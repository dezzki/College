# Solution – Assignment 1: Data Privacy (August 2026)

**Course:** 2026-27 CS (H) Data Privacy Sec -B · **Max Marks:** 20 · All questions compulsory

---

## Q1. Define Data Privacy and why it is important?

Data privacy is the control you have over your own information. Who collects it, what they use it for, whether they pass it on. Is it important? Yeah. Once your info is out there, it doesn't come back. People have lost money because someone got their Aadhaar number and an OTP. And trust, you use an app, it leaks your data, you stop using it. There are laws too, the DPDP Act, GDPR, and companies get fined heavily when they slip up. So it isn't just technical talk, it's basic safety.

---

## Q2. List and explain various methods of protecting the data.

There are lots of ways, usually used together.

Encryption scrambles data, without the right key it's just noise. Your banking app does this constantly. Access control means not everyone sees everything, you authenticate with a password or fingerprint and reach only what you're allowed to. Hashing converts data into a fixed code that can't be reversed, which is why sites never store your actual password.

Backups save you when ransomware hits, boom, you restore. Firewalls keep the junk out. Data masking swaps real values for fake ones during testing. Physical security, locked server rooms, restricted entry. And data minimization, if you don't collect it, you can't lose it.

---

## Q3. What is the full form of PII? Write a short note on it.

PII. Personally Identifiable Information. Any data that can point to a real human being.

Direct PII nails you instantly, full name, Aadhaar, passport, phone, your face. But there's indirect PII, which is sneakier, date of birth, gender, pincode, workplace. Useless alone, but combine a few and you know exactly who someone is.

Most privacy regulations exist because of PII. Companies need consent before collecting it, need to secure it, and sharing it without reason is a big no.

---

## Q4. What is the importance of Balancing Data Privacy and Utility?

This is a real conflict. Utility is the value you get from data, using it for analysis and research. Privacy is protecting that same data. They pull in opposite directions. Lock everything down and it becomes useless. Open everything up and privacy is gone.

Think of a hospital. It needs patient records to research diseases, real data, not synthetic. But those records are deeply personal, nobody wants their medical history floating around. So it sits somewhere in the middle.

Anonymization and differential privacy help. You extract insight while making it hard to pinpoint any single person. Good balance, data works, risk stays acceptable.

---

## Q5. What is Hashing? Name two applications where hashing is used.

Hashing is a one way function. Put any input in, you get a fixed length output called a hash. SHA-256 gives 256 bits every time. There's no way back, the hash can't be reversed. Same input gives the same hash, but a tiny change scrambles the output.

Most people meet it through passwords. The site hashes your password and stores the hash. Leak happens, attackers get only hashes, can't turn them into real passwords. The other use is integrity checking, compare a file's hash before and after sending, match means untouched.

---

## Q6. Explain the Public Key Infrastructure.

PKI. Sounds scary, isn't actually. It's the setup that makes public key cryptography usable, software, hardware, rules, people, handling digital certificates.

Key player is the Certificate Authority, a trusted organization that issues certificates. Before that, it verifies who you are. The certificate ties a public key to an owner. Issued certs live in a repository, revoked ones on a revocation list.

Why does it exist? Public key crypto has a problem. You need my public key, but how do you know it's really mine? That's the CA's job, its signature is the proof. That gives us confidentiality, authentication, integrity, non-repudiation. HTTPS and secure email ride on PKI.

---

## Q7. Describe the use of Public-Key Certificates and Certificate Authorities.

A public key certificate is an ID card for a public key. It carries the owner's public key, name, who issued it, validity period, and the CA's digital signature, which is the important part.

The CA is the third party everyone trusts. It verifies your identity, then issues the certificate signed with its own private key, renewing on expiry, revoking early if the key gets compromised. Since everyone trusts the CA's root, you get a chain of trust.

Without certificates, anyone could claim to be anyone. Fake banking site, attacker's key presented as the bank's. The browser checks the certificate, verifies the CA's signature, only then trusts the connection.

---

## Q8. List and Define Principal Security Objectives.

The core ones are the CIA triad plus a few extras.

Confidentiality, only authorized people access the info, that's encryption and access control. Integrity, data stays correct, nobody changes it without permission, hashing and signatures handle that. Availability, systems are there when needed, backups, redundancy, DoS protection.

Then authenticity, the user or data is what it claims to be. Non-repudiation, you can't deny what you did. Accountability, every action traces to someone through logs.

---

## Q9. Define the following:

### a. Digital Signatures

Digital signature, signing your name in code, way harder to fake. It proves who sent the message and that nothing got changed.

Sender hashes the message, encrypts that hash with their private key. That's the signature. Receiver decrypts it with the public key and compares it with the hash they received. Match means the message is genuine and really came from that person, only they own the private key. So you get authentication, integrity, and non-repudiation. RSA and DSA are common, and in India they're legally recognized under the IT Act.

### b. CIA Triads

CIA triad is the model everything builds on, Confidentiality, Integrity, Availability.

Confidentiality keeps information private. Integrity keeps it correct, nobody messes with it unnoticed. Availability keeps everything reachable when needed.

The triad works as a checklist. Firewall, confidentiality. Hashing, integrity. Backups, availability. A breach always hurts at least one of the three.

---

## Q10. What is the difference between the following:

### a. Threat and Attack

Threat is the possibility, a danger that could happen, a hacker planning to break in. Nothing has happened yet.

Attack is the actual act, the hacker actually breaking in, the virus actually infecting machines. Intention versus execution. A threat can sit around for years. An attack is an event, it happened.

### b. Active and Passive Attack

Active attack, the attacker does something. Modifies messages, replays an old one, floods a server until it dies. System changes visibly, so easier to spot.

Passive attack, the attacker just watches. Sniffs the network, reads traffic, touches nothing. Harder to detect by a mile. Active attacks hit integrity and availability, passive attacks only break confidentiality.

### c. Privacy and Anonymity

Privacy is about your data. Personal information stays controlled, only the right people see it. Bank keeping your account details confidential, that's privacy.

Anonymity is about your identity. Nobody can link an action back to you. Browsing with Tor, that's anonymity.

You can have one without the other. A hospital knows who you are but keeps records private. Anonymity is the stronger condition, because if nobody can identify you, your data is protected automatically.

### d. Symmetric and Asymmetric Encryption

Symmetric uses one key for both encrypting and decrypting. Fast, great for large data, AES and DES. Catch is, both parties need the key, and sharing a secret secretly is hard.

Asymmetric uses two keys, public and private. Public encrypts, private decrypts. Slower, but it kills the key sharing problem: the public key goes out openly, the private key never leaves its owner.

Real world uses both. Asymmetric starts the handshake, then symmetric takes over for the actual data.

---

*Answers written in simple words. Review once and write out by hand for the scanned submission.*