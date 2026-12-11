---
title: SRS and Requirements
tags: [enigma, viva, srs, requirements, priority-7]
priority: 7
---

# SRS and Requirements

> Chapter 1, pages 8–25. The SRS follows the **IEEE 830** structure. If an examiner asks “what is your SRS?”, the answer is not “a document” — it is four components plus models.

---

## 1. What an SRS is

IEEE 830 is the recommended practice for software requirements specifications. The report uses it to answer:

- **What** must the system do? (functional requirements)
- **How well** must it do it? (performance)
- **Under what restrictions?** (design constraints)
- **With what external connections?** (interfaces)
- **What data moves?** (DFDs + data dictionary)

### The report’s SRS structure

| Section | Content |
|---|---|
| 1.1 Overall description | Product functions, users, constraints, assumptions, use cases |
| 1.2 External interface requirements | User, hardware, software, communication |
| 1.3 Functional requirements | FR-1 to FR-5 |
| 1.4 Performance requirements | Response, verification, capacity, throughput, reliability, accuracy, cost |
| 1.5 Design constraints | Technology, platform, time, security, audit, privacy, standards |
| 1.6 Data flow diagrams | Problem domain and solution domain, levels 0–2 |
| 1.7 Data dictionary | Flows, stores, elementary items |

### Why this order matters

Requirements first, then models. The DFDs are not decoration: they are the bridge from the SRS to the **design** in Chapter 4. Each Level 1 DFD process becomes a transaction module; process 3.0 becomes the transform structure that contains your function.

---

## 2. Overall description

### Product perspective

Enigma is a **new, self-contained product**:

- Mobile app for members.
- Web dashboard for community admins.
- Three external services: OAuth identity provider, multimodal AI service, cloud storage.

It is not a plugin or an extension of an existing platform. That matters for scope: it must define its own accounts, communities, challenges, feed, and verification.

### Product functions (six groups)

1. **Accounts** — sign-up, login, profiles, privacy.
2. **Communities and challenges** — time-boxed challenges with targets, milestones, required proof type.
3. **Participation** — join, check-ins, posts while Live; Stories/Notes always.
4. **Verification** — AI review, peer quorum, admin review; a verdict for every check-in.
5. **Progression** — XP, levels, streaks, badges, leaderboards.
6. **Moderation** — reporting, anti-cheat, admin overrides.

### User characteristics

| User class | Description | Technical skill |
|---|---|---|
| Member | Joins challenges, submits proof, posts, earns XP | Basic smartphone use |
| Peer Verifier | Level 3+ member who votes on uncertain submissions | Basic; trained by in-app guidelines |
| Community Admin | Creates challenges, reviews escalations, manages community | Moderate; uses web dashboard |

### General constraints — and why each exists

| Constraint | Reason |
|---|---|
| **Mobile-first** | Target users live on phones; admins get a web dashboard |
| **Server time (UTC)** | A user can change the phone clock; deadlines must be tamper-proof |
| **No cash staking** | Legal reasons; paid stakes and betting excluded from MVP |
| **Gated posting** | A general timeline would recreate the distraction problem; posts belong to a Live challenge |

### Assumptions and dependencies

- AI reviews a check-in for **< US $0.03** and returns confidence.
- Google OAuth and email login remain available.
- Each pilot community provides at least one admin and enough Level 3+ verifiers.

> An assumption is something we believe but do not control. A dependency is something we rely on. If the AI cost rises or Google login fails, the product is at risk — which is why R10 and the OAuth dependency are in the risk table.

---

## 3. External interface requirements

### 3.1 User interfaces

**Five mobile tabs:**

| Tab | Job |
|---|---|
| Home | Live challenges, countdowns, check-in button |
| Community | Feed, Stories, Notes, members |
| Verify | Peer queue |
| Discover | Communities and challenges |
| Profile | Level, XP, badges |

**Admin web dashboard:** challenge wizard, review queue, member management, CSV reports.

The five-tab design is a deliberate constraint: **one job per tab**. It prevents the app from becoming a generic social feed.

### 3.2 Hardware interfaces

| Device | Use |
|---|---|
| Phone camera | Photo and video evidence |
| Weighing scale | Weight read from a photo of the display by AI |
| Wearables | Step/workout/weight via vendor APIs — **P1** |

The scale is clever: Enigma does not need a Bluetooth integration for the MVP. The AI reads the number in the photo. Wearables are deferred.

### 3.3 Software interfaces

| System | Protocol | Purpose |
|---|---|---|
| Google identity provider | OAuth 2.0 / OpenID Connect | Sign-in and identity token |
| AI verification service | HTTPS, asynchronous job queue | Evidence scoring with confidence |
| GitHub | REST API | Repository checks for coding challenges |
| PostgreSQL | SQL via Prisma | Persistent relational data |
| AWS S3 | S3 API, pre-signed URLs | Evidence media storage |

**Why asynchronous AI?** A 30-second model call must not block the mobile request. The submission is stored first, then updated when the verdict arrives. This is why D3 Submissions is a hand-off point.

**Why pre-signed S3 URLs?** The app uploads/downloads directly without exposing AWS credentials, and evidence stays private to the community.

### 3.4 Communication interfaces

- **HTTPS (TLS 1.2+)** REST/tRPC between app and server.
- **WebSocket** for live countdowns, verdicts and feed updates.
- **Push** via Firebase Cloud Messaging and Apple Push Notification service.

WebSocket is for freshness; push is for when the app is closed. The 24 h / 6 h / 1 h deadline reminders use push (FR-5.4).

---

## 4. Functional requirements — what each one really means

### Priority scheme

- **P0:** required for the MVP. Must ship.
- **P1:** planned for v1. Nice to have after the pilot.

Only **FR-1.3** (export/delete) and **FR-4.8** (appeal) are P1. Everything else is P0. If scope slips, P1 is cut first (risk R3 mitigation).

### FR-1 — Accounts and authentication

| ID | Meaning | Testable? |
|---|---|---|
| FR-1.1 | Google OAuth or email/password; issue JWT | Yes: login succeeds, token has user_id/role/expiry |
| FR-1.2 | Profile: handle, avatar, level, XP, streak, badges | Yes: fields displayed and persisted |
| FR-1.3 | Export or delete data (P1) | Yes: export file, deletion removes records |

### FR-2 — Communities and challenges

| ID | Meaning | Why |
|---|---|---|
| FR-2.1 | Challenge has title, target, dates, milestones, proof type | Defines what “done” means |
| FR-2.2 | Server-enforced lifecycle | Removes the no-deadline problem |
| FR-2.3 | One-tap join for Announced/Live | Low friction |
| FR-2.4 | Submissions close exactly at deadline | Fairness; atomic cut-off |
| FR-2.5 | Admin sees status, participants, completion rate | Operators need evidence the challenge worked |

### FR-3 — Content and liveness

| ID | Meaning | Why |
|---|---|---|
| FR-3.1 | Post only while Live | Keeps the mission central; no off-topic drift |
| FR-3.2 | Stories 24 h, Notes ≤ 500 chars, always available | Community never goes silent between challenges |
| FR-3.3 | Feed from Live challenges in joined communities; verified marked | Relevance + trust signal |

**The liveness rule is the answer to “engagement without distraction”.** It does not ban social content; it channels it. Stories and Notes are the pressure valve.

### FR-4 — Verification (your chapter)

| ID | Meaning |
|---|---|
| FR-4.1 | Wrong proof type or < 6 h since last check-in → reject |
| FR-4.2 | Strip EXIF/GPS; flag duplicates by perceptual hash |
| FR-4.3 | AI returns verdict, confidence 0–1, explanation |
| **FR-4.4** | **Confidence routing — your module** |
| FR-4.5 | 3 agreeing Level 3+ votes; split → admin |
| FR-4.6 | No self-verification |
| FR-4.7 | Admin override, logged |
| FR-4.8 | Appeal a rejection (P1) |

### FR-5 — Progression and notifications

| ID | Meaning |
|---|---|
| FR-5.1 | XP for join, verified check-ins, milestones, completion, correct votes |
| FR-5.2 | XP ≈ 100 × L^1.5; Level 3 unlocks peer verification |
| FR-5.3 | Weekly, all-time, per-challenge leaderboards |
| FR-5.4 | Deadline reminders at 24 h, 6 h, 1 h |

**XP sources in code:** join 10, check-in 25, milestone 50, completion 200, correct vote 5. The report’s `XP_REWARD` object makes these explicit.

---

## 5. Performance requirements — why each number

| Category | Number | Interpretation |
|---|---|---|
| App launch | < 2.5 s mid-range phone | Mobile-first product must feel instant |
| Feed load | < 1 s p95 | 95% of requests faster than 1 s |
| AI verdict | ≤ 30 s | Async, so the user is not blocked |
| Peer verdict | ≤ 24 h | Human-speed; matches UC-04 timeout |
| Admin review | ≤ 72 h | Escalation must still resolve |
| Capacity | 1,000 concurrent MVP; 100,000 design ceiling | Pilot vs long-term |
| Throughput | 1 check-in/6 h; 20 peer votes/day | Anti-spam and fairness |
| Reliability | 99.9% while Live; atomic cut-off | Deadlines are the product |
| Accuracy | precision ≥ 95%, recall ≥ 90% | Trust in AI |
| Cost | < $0.03/check-in | Unit economics |

### Precision vs recall

- **Precision** = of the submissions the AI accepts, how many are truly valid? High precision means few false accepts.
- **Recall** = of the truly valid submissions, how many does the AI accept? High recall means few false rejects.

The report prioritises **recall** in the R2 mitigation: “prefer recall over precision; send medium-confidence cases to peers instead of rejecting them.” A false negative punishes an honest member, which is worse for retention than a false positive that peers catch.

### “p95” explained

If 100 feed requests are made, 95 of them must complete under 1 second. It is a percentile, not an average; averages hide slow tails.

---

## 6. Design constraints — the non-functional contract

| Area | Constraint | Consequence |
|---|---|---|
| Technology | TypeScript, Next.js T3, tRPC, Prisma, PostgreSQL, Redis/BullMQ, S3 | One language across client/server; typed end-to-end; queues for AI jobs |
| Platform | Mobile-first; admin web | Two UI targets, one API |
| Time integrity | Server UTC only | Client clock never trusted; prevents deadline cheating |
| Security | OAuth 2.0 + JWT; RBAC on every endpoint; encryption | Every request authorised by role |
| Auditability | Verdicts, votes, XP append-only | Disputes and appeals can be reconstructed |
| Privacy/law | Community-only evidence; GDPR/DPDP export/delete; no staking | Legal compliance |
| Standards | WCAG 2.1 AA; IEEE 830 | Accessibility and documentation quality |

### Why append-only?

If an admin could edit a verdict in place, the audit trail would be worthless. Insert-only events preserve **who decided what, when**. This connects directly to the `decided_by` and `decided_at` fields in D3.

### Why server time?

A phone clock can be changed to “before the deadline”. Every deadline check uses server UTC epoch milliseconds. In code, callers pass `now` into pure functions; the functions never read the clock themselves. This makes time testable too.

---

## 7. Requirements traceability

| Requirement | Design module | Test |
|---|---|---|
| FR-4.4 | `routeSubmission` | 24 tests by Vansh Garg |
| FR-2.4, FR-4.1 | `canSubmitCheckIn` | 18 tests by Natya Vidhan Biswas |
| FR-4.5 | `tallyPeerVotes` | 18 tests by Sarthak Maurya |
| FR-5.2 | `levelForXp` | 21 tests by Sehej Arora |
| FR-2.2, FR-3.1 | `transition`, `stateAt`, `canPost` | 3 core tests |

**Traceability** means every requirement has a design element and a test. If asked “how do you know FR-4.4 is implemented?”, the answer is: the module specification maps it to `routeSubmission`, and 24 executed tests cover it.

---

## 8. SRS viva questions

**Q1. What standard did you follow for the SRS?**
IEEE 830.

**Q2. What are the four components of an SRS?**
External interfaces, functional requirements, performance requirements, design constraints. The report adds overall description and data models.

**Q3. Why is Enigma a “new, self-contained” product?**
It is not an extension of an existing platform; it defines its own accounts, communities, challenges and verification.

**Q4. What are the three external services?**
OAuth identity provider (Google), multimodal AI verification service, cloud storage (AWS S3).

**Q5. What are the three human actors?**
Member, Peer Verifier (specialised Member), Community Admin.

**Q6. What are the two system actors?**
Identity Provider and AI Verification Service.

**Q7. Why is the Peer Verifier a specialisation of Member?**
A verifier can do everything a member can, plus vote; the use-case diagram shows generalisation.

**Q8. What is P0 vs P1?**
P0 is required for the MVP; P1 is planned for v1. P1 features are cut first under schedule pressure.

**Q9. Which requirements are P1?**
FR-1.3 (export/delete) and FR-4.8 (appeal).

**Q10. What is the most important functional requirement for your module?**
FR-4.4, with FR-4.3 supplying the confidence and FR-4.5 handling the peer branch.

**Q11. Why does the app use server time?**
To prevent clock manipulation and enforce deadlines fairly. All times are UTC.

**Q12. Why no cash staking?**
Legal reasons; paid stakes and betting are out of MVP scope.

**Q13. What does “gated posting” mean?**
No general timeline; a mission Post is allowed only while its challenge is Live. Stories and Notes remain open.

**Q14. What is the difference between a constraint and a requirement?**
A requirement is what the system must do; a constraint restricts how it may be built (technology, platform, law, standards).

**Q15. Why is AI asynchronous?**
A verdict may take up to 30 s; the submission is stored first and updated later, so the mobile request is not blocked.

**Q16. What does “99.9% availability while Live” mean?**
At most about 43 minutes of downtime per month during a Live challenge window. It reflects that deadlines are the core promise.

**Q17. What does “atomic deadline cut-off” mean?**
The transition at the deadline happens as a single indivisible operation; no submission can slip in between “still open” and “closed”.

**Q18. What is the difference between precision and recall?**
Precision: accepted evidence that is truly valid. Recall: valid evidence that is accepted. The project prefers recall to avoid punishing honest members.

**Q19. Why is the feed limited to joined communities?**
Privacy and relevance; evidence and posts are visible only inside the community.

**Q20. What are the five mobile tabs?**
Home, Community, Verify, Discover, Profile.

**Q21. What are the two pilot communities?**
Hackathon A (college hackathon group) and Anytime Fitness (gym).

**Q22. What are the MVP success targets?**
≥ 45% challenge completion and ≥ 25% day-7 retention, over at least two challenge cycles.

**Q23. What is out of scope?**
Cash staking/payments, advertising, anonymous posting, dating, e-commerce. Chat, wearables, marketplace are deferred.

**Q24. Why use a JWT?**
It carries user_id, role and expiry in a signed token, so every endpoint can authorise without a session lookup, and the client cannot forge it.

**Q25. What is RBAC?**
Role-based access control: member, verifier, admin permissions enforced on every endpoint.

---

## 9. One-minute SRS answer

> “The SRS follows IEEE 830. Enigma is a new, self-contained mobile-first product with an admin web dashboard and three external services: Google OAuth, an AI verification service, and S3 storage. It has three human actors and two system actors, nine use cases, five functional requirement groups, measurable performance targets, and design constraints covering the T3 stack, server UTC, OAuth/JWT with RBAC, append-only audit, GDPR/DPDP privacy, and WCAG 2.1 AA. The key verification requirements are FR-4.4 for confidence routing, FR-4.5 for the three-peer quorum, and FR-4.7 for logged admin overrides.”

---

**Next:** [[05 Use Cases]].
