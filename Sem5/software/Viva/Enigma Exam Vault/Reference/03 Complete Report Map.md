---
title: Complete Report Map
tags: [enigma, viva, report, overview]
priority: 7
---

# Complete Report Map — all 59 pages

> Use this note to answer **anything outside your module**. Each section says what the report contains, the facts worth quoting, and where to go deeper.

---

## Page map

| Pages | Chapter | One-line content |
|---:|---|---|
| 1–5 | Front matter | Title, certificate, table of contents |
| 6–7 | Problem Statement | Why goal communities fail; Enigma’s four rules; scope |
| 8–25 | 1. SRS | Overall description, use cases, interfaces, FRs, performance, constraints, DFDs, data dictionary |
| 26–27 | 2. Scheduling | Iterative model, Gantt chart, 14 activities, critical path |
| 28–30 | 3. Risk Management | Risk table R1–R12, cut-off, RMMM plans |
| 31–36 | 4. Design | Structured design, structure charts, module specs, data design, interface design |
| 37–41 | 5. Coding | Technology, standards, source code, build/run, 84 tests |
| 42–58 | 6. Testing | Four members’ white-box and black-box testing, summary, traceability |
| 59 | 7. References | 16 sources |

---

## Problem Statement (pages 6–7)

### The thesis

Modern social platforms **reward attention, not achievement**. A user can scroll for hours without learning, getting fitter, or finishing anything.

### Three structural failures

1. **Self-report problem** — progress is claimed, not proved. Challenging a friend is awkward, so false claims go unchallenged.
2. **No-deadline problem** — goals are wishes, not commitments. There is no moment when a goal is met or missed.
3. **Engagement-without-distraction problem** — the features that keep a group lively (memes, threads) pull it off course.

### Why existing products are insufficient

| Product | Strength | Limitation |
|---|---|---|
| Duolingo / Habitica | Streaks and XP | Single-player |
| Strava | Device-verified activity | Fitness only |
| Reddit / Discord | Strong communities | Reward activity, not outcomes |

### The formal problem statement

> To design a mobile-first social platform on which communities run real, time-boxed challenges whose progress is proved with evidence and verified by AI and peers rather than self-reported, while keeping members engaged without distracting them from the goal.

### Stakeholders

- Members who want to reach a goal.
- Community admins/organizers who run challenges and settle disputes.
- Peer verifiers — Level 3+ experienced members.
- Two pilot partners: **Hackathon A** (college hackathon group) and **Anytime Fitness** (gym).

### The four rules (memorise these four)

1. **Deadlines** — server-enforced lifecycle: Draft → Announced → Live → Ending → Archived. Submissions close on time.
2. **Dual verification** — AI + peers/admin, with confidence bands.
3. **Liveness rule** — mission Posts only while a challenge is Live; Stories and Notes always open.
4. **Progression** — verified activity earns XP, levels, streaks, badges; higher levels unlock privileges such as peer verification.

### MVP objectives and scope

- At least **two full challenge cycles** in **two pilot communities**.
- Support both verification paths.
- Enforce liveness and deadlines.
- Target challenge completion rate ≥ **45%**.
- Target day-7 retention ≥ **25%**.

**Out of scope:** cash staking/payments, advertising, anonymous posting, dating, e-commerce.
**Deferred:** chat rooms, wearable integrations, marketplace.

---

## 1. SRS (pages 8–25)

### 1.1 Overall description

- New, self-contained product.
- Mobile app for members; web dashboard for admins.
- Three external services: OAuth identity provider, multimodal AI service, cloud storage.
- Product functions: accounts, communities/challenges, participation, verification, progression, moderation.

### User classes

| Class | Description | Skill |
|---|---|---|
| Member | Joins challenges, submits proof, posts, earns XP | Basic smartphone |
| Peer Verifier | Level 3+ member who votes on uncertain submissions | Basic; in-app training |
| Community Admin | Creates challenges, reviews escalations, manages community | Moderate; web dashboard |

### General constraints

- Mobile-first (Android/iOS + admin web dashboard).
- **Server UTC time** — never the phone clock.
- **No cash staking** — legal reasons.
- **Gated posting** — no general timeline; posts belong to a Live challenge.

### Assumptions and dependencies

- AI reviews a check-in for **< US $0.03** and returns confidence.
- Google OAuth and email login remain available.
- Each pilot community supplies at least one admin and enough Level 3+ verifiers.

### 1.2 External interfaces

**Five mobile tabs:** Home, Community, Verify, Discover, Profile.

| Interface | Details |
|---|---|
| Hardware | Phone camera; weighing scale (AI reads photo of display); wearables P1 |
| Software | Google OAuth 2.0/OIDC; AI over HTTPS async job queue; GitHub REST; PostgreSQL via Prisma; AWS S3 pre-signed URLs |
| Communication | HTTPS TLS 1.2+ REST/tRPC; WebSocket for countdowns/verdicts/feed; FCM + APNs push |

### 1.3 Functional requirements (all of them)

**FR-1 Accounts and authentication**

| ID | Requirement | Priority |
|---|---|---|
| FR-1.1 | Google OAuth or email/password; issue JWT | P0 |
| FR-1.2 | Profile with handle, avatar, level, XP, streak, badges | P0 |
| FR-1.3 | Export or delete data | P1 |

**FR-2 Communities and challenges**

| ID | Requirement | Priority |
|---|---|---|
| FR-2.1 | Admin creates challenge with title, target, dates, milestones, proof type | P0 |
| FR-2.2 | Lifecycle Draft → Announced → Live → Ending → Archived using server time only | P0 |
| FR-2.3 | Join an Announced or Live challenge with one tap | P0 |
| FR-2.4 | Close submissions exactly at the deadline | P0 |
| FR-2.5 | Admin sees status, participant count, completion rate | P0 |

**FR-3 Content and liveness**

| ID | Requirement | Priority |
|---|---|---|
| FR-3.1 | Accept a post only while its challenge is Live | P0 |
| FR-3.2 | Stories deleted after 24 h; Notes up to 500 characters; both always available | P0 |
| FR-3.3 | Feed shows posts from Live challenges in joined communities; verified posts marked | P0 |

**FR-4 Verification** — the heart of your module

| ID | Requirement | Priority |
|---|---|---|
| FR-4.1 | Reject wrong proof type or check-in within 6 h of the previous one | P0 |
| FR-4.2 | Strip EXIF/GPS; flag duplicate images by perceptual hash | P0 |
| FR-4.3 | AI returns verdict, confidence 0–1, short explanation | P0 |
| **FR-4.4** | **Route by confidence: ≥ 0.90 verified; 0.50–0.89 peer queue; < 0.50 admin** | **P0** |
| FR-4.5 | Three agreeing Level 3+ votes decide; split → admin | P0 |
| FR-4.6 | A member cannot verify their own submission | P0 |
| FR-4.7 | Admin can override any verdict; every override logged | P0 |
| FR-4.8 | Member can appeal a rejection to admin | P1 |

**FR-5 Progression and notifications**

| ID | Requirement | Priority |
|---|---|---|
| FR-5.1 | XP for joining, verified check-ins, milestones, completion, correct votes | P0 |
| FR-5.2 | Level follows XP ≈ 100 × L^1.5; Level 3 unlocks peer verification | P0 |
| FR-5.3 | Weekly, all-time and per-challenge leaderboards | P0 |
| FR-5.4 | Notify verdicts, level-ups and deadlines at 24 h, 6 h and 1 h | P0 |

### 1.4 Performance requirements

| Category | Requirement |
|---|---|
| Response time | App launch < 2.5 s mid-range phone; feed < 1 s p95 |
| Verification time | AI ≤ 30 s; peer ≤ 24 h; admin ≤ 72 h |
| Capacity | 1,000 concurrent users MVP; design ceiling 100,000 concurrent submissions |
| Throughput | ≤ 1 check-in/challenge/6 h/member; ≤ 20 peer votes/verifier/day |
| Reliability | 99.9% availability while Live; atomic deadline cut-off |
| Accuracy | AI precision ≥ 95%, recall ≥ 90% |
| Cost | < US $0.03 per AI check-in |

### 1.5 Design constraints

- **Technology:** TypeScript, Next.js (T3), tRPC, Prisma, PostgreSQL, Redis + BullMQ, AWS S3.
- **Platform:** mobile-first; admin web dashboard.
- **Time integrity:** server UTC; never trust client clock.
- **Security:** OAuth 2.0 + JWT; RBAC on every endpoint; encryption in transit and at rest.
- **Auditability:** verdicts, votes, XP events append-only.
- **Privacy/law:** evidence visible only inside its community; GDPR / India DPDP export and delete; no cash staking.
- **Standards:** WCAG 2.1 AA; IEEE 830 for the SRS.

### 1.6 DFDs and 1.7 data dictionary

See [[06 DFD and Data Dictionary]].

---

## 2. Scheduling (pages 26–27)

### Model

**Iterative process model.** Each iteration passes through communication, planning, modeling, construction, and ends with a demonstration that decides whether the next iteration starts.

### Calendar facts

- Week 1 begins **Monday, 3 August 2026**.
- Weeks are working weeks; weekends closed.
- Diamonds mark release milestones.

### The 14 activities

| # | Activity | Start | End | Weeks | Depends on |
|---:|---|---|---|---:|---|
| 1 | Problem statement & requirement elicitation | 3 Aug | 7 Aug | 1 | — |
| 2 | SRS, use cases & risk table | 3 Aug | 14 Aug | 2 | — |
| 3 | DFDs & data dictionary | 10 Aug | 14 Aug | 1 | 1 |
| 4 | Functional & interface design | 10 Aug | 21 Aug | 2 | 3 (overlap 1) |
| 5 | Code: accounts, communities, challenge engine | 17 Aug | 28 Aug | 2 | 4 |
| 6 | Code: check-in & verification pipeline | 24 Aug | 4 Sep | 2 | 5 (overlap 1) |
| 7 | Code: feed, liveness gate, XP, notifications | 31 Aug | 11 Sep | 2 | 6 (overlap 1) |
| 8 | White-box & black-box testing | 7 Sep | 18 Sep | 2 | 5, 6, 7 |
| 9 | **Milestone: MVP pilot release** | 21 Sep | 25 Sep | 1 | 8 |
| 10 | Pilot feedback & re-planning | 28 Sep | 2 Oct | 1 | 9 |
| 11 | Build v1: chat, integrations, appeals, analytics | 5 Oct | 6 Nov | 5 | 10 |
| 12 | **Milestone: v1 testing & release** | 9 Nov | 13 Nov | 1 | 11 |
| 13 | Build v2: marketplace & sponsored challenges | 16 Nov | 11 Dec | 4 | 12 |
| 14 | **Milestone: v2 review & handover** | 14 Dec | 18 Dec | 1 | 13 |

### Critical path

```text
1 → 3 → 4 → 5 → 6 → 7 → 8 → 9
```

A slip there delays the pilot. **If a gate fails, cut scope rather than move the date.**

### Why the overlaps

- DFDs feed structure charts.
- The challenge engine must exist before check-ins attach to it.
- Testing starts as soon as the verification modules are written.

---

## 3. Risk Management (pages 28–30)

### Method

Risks identified from the SRS, product requirements and pilot talks; analysed with the risk table method: category, probability, impact, sorted, cut-off line separating full RMMM from “watch”.

- Categories: **PS** project size, **TE** technical, **CU** customer/user, **BU** business, **ST** staff.
- Impact: **1 catastrophic, 2 critical, 3 marginal, 4 negligible**.

### Risk table

| ID | Risk | Cat | Prob | Impact | RMMM |
|---|---|---|---:|---:|---|
| R1 | Cheating/fake evidence corrupts leaderboard | TE/CU | 70% | 1 | 3.2 |
| R2 | AI wrongly rejects valid proof (false negatives) | TE | 60% | 1 | 3.2 |
| R3 | Scope creep delays MVP | PS | 60% | 2 | 3.2 |
| R4 | Activity drops between challenges due to posting gate | BU | 55% | 2 | 3.2 |
| R5 | Verifier apathy leaves peer queue empty | CU | 45% | 2 | 3.2 |
| R6 | Community leaders burn out | CU/ST | 40% | 2 | 3.2 |
| R7 | Team member unavailable during exams | ST | 40% | 3 | 3.2 |
| — | **cut-off line** | | | | |
| R8 | Community toxicity drives members away | CU | 35% | 2 | watch |
| R9 | Privacy breach of health/evidence data | TE | 30% | 1 | 3.2 |
| R10 | AI inference cost > $0.03/check-in | BU | 30% | 3 | watch |
| R11 | Deadline/clock-skew disputes | TE | 25% | 3 | watch |
| R12 | Health-safety/legal claim in fitness pilot | BU | 15% | 1 | watch |

**Key point:** R9 is below the cut-off but has catastrophic impact, so it is managed anyway. The rest are reviewed at every iteration demo.

### RMMM highlights

- **R1:** strip EXIF/GPS, perceptual hash, 6-hour limit, fraud → admin; monitor hash matches, overrides, flags; reject with reason, three-strike rule, tighten proof type.
- **R2:** prefer recall; medium confidence to peers; monitor precision/recall/override/appeal; recalibrate thresholds.
- **R3:** enforce P0 cut; defer P1/P2; cut scope before deadline.
- **R4:** Stories/Notes always open; recurring templates; monitor day-7 retention and days without a Live challenge.
- **R5:** verifier XP + Trusted Verifier badge; 20 votes/day cap; monitor wait against 24 h; auto-escalate to admin.
- **R6/R7:** templates; every module has a second reviewer; co-organizer; buffer week.
- **R9:** community-only evidence, encryption, append-only audit; access audits; contain, notify, compliance review.

---

## 4. Design (pages 31–36)

### Approach

**Function-oriented (structured) design.** DFDs are converted to structure charts by **transaction analysis** and **transform analysis**.

### Structure chart notation

- **Data couple:** arrow with an open circle — carries data.
- **Control flag:** arrow with a filled circle — carries a yes/no signal.

### Three design rules

1. **High cohesion** — every module performs one function (e.g. `routeSubmission` only decides a route).
2. **Low coupling** — modules exchange only needed data as parameters; no global state.
3. **Factoring** — split a module that does too much into a controller and subordinates; decisions at the top, work at the bottom.

### First-level factoring

The Level 1 DFD has four processes; each user request starts exactly one. This is a **transaction structure**: a controller identifies the request type and dispatches to one transaction module. Children correspond to Level 2 processes.

### Transform analysis of Verify Check-in

Process 3.0 has input → transform → output shape:

- **Afferent (input):** read and screen evidence.
- **Central transform:** AI review, confidence routing, peer quorum.
- **Efferent (output):** record verdict, update XP.

Its leaf modules are the functions tested in Chapter 6.

### Six module specifications

| Module | Input | Output | Function | Source |
|---|---|---|---|---|
| `canSubmitCheckIn` | state, now, endAt, lastCheckInAt | decision (flag + reason) | Live, before deadline, ≥ 6 h since last | `src/checkin.ts` |
| **`routeSubmission`** | **confidence, fraudFlag** | **route** | **≥ 0.90 verified; 0.50–0.89 peer; lower/fraud admin** | **`src/verification.ts`** |
| `tallyPeerVotes` | votes | quorum result | pending below 3; verified/rejected if all agree; split otherwise | `src/verification.ts` |
| `levelForXp` | xp | level | XP ≈ 100 × L^1.5, capped at 100 | `src/progression.ts` |
| `canPost` | surface, state | allowed (flag) | Posts/votes only Live; comments/Stories/Notes always | `src/postingGate.ts` |
| `transition` / `stateAt` | state, time | next state | Lifecycle using server time | `src/lifecycle.ts` |

All six are **functionally cohesive and data coupled**: plain values in, value out, no side effects.

### Data design

DFD stores D1–D5 become PostgreSQL tables. Keys are UUIDs; times are UTC.

| Table | Key columns | From |
|---|---|---|
| `users` | user_id, handle, email, role, level, xp_total, streak_days | D1 |
| `challenges` | challenge_id, community_id, title, target_type, target_value, start_at, end_at, state, proof_type | D2 |
| `participants` | challenge_id + user_id, joined_at, progress_value | D2 |
| `submissions` | submission_id, user_id, challenge_id, proof_type, media_url, media_hash, status, confidence, final_verdict | D3 |
| `peer_votes` | submission_id + verifier_id, vote, voted_at | D3 |
| `posts` | post_id, user_id, challenge_id, post_type, body, created_at, expires_at | D4 |
| `xp_events` | xp_event_id, user_id, xp_source, xp_amount, created_at | D5 |

Verdicts, votes and XP events are **insert-only**. The composite key of `peer_votes` prevents double voting.

### Interface design — four principles

1. **Time is always visible** — state + live countdown on every challenge card.
2. **The rule explains itself** — when posting is blocked, say why and what is still allowed.
3. **Verdicts are transparent** — show AI confidence, reason, and the route taken.
4. **Five tabs, one job each** — Home, Community, Verify, Discover, Profile.

### Screens

- **Member:** Home (live challenges, countdowns, progress), Challenge (target, milestones, leaders), Check-in (evidence, AI confidence 0.93 → auto-verified, XP).
- **Community/verification:** Verify tab (confidence 0.72 peer case), Community (challenge Announced → posting locked, Stories/Notes open), Profile (level, XP to next, streak, badges).
- **Admin:** challenge wizard, review queue (duplicate image, split vote, low confidence), challenge list with state and completion rate.

---

## 5. Coding (pages 37–41)

### Technology

| Item | Choice |
|---|---|
| Language | TypeScript (strict), run directly by Node.js 24 |
| Tests | Node.js built-in `node:test` + `node:assert` |
| UI prototype | HTML/CSS screens in `prototype/ui/` |
| Production stack | Next.js (T3), tRPC, Prisma, PostgreSQL, Redis, AWS S3 |

### Structure

```text
prototype/
├── package.json
├── src/
│   ├── types.ts
│   ├── lifecycle.ts
│   ├── postingGate.ts
│   ├── checkin.ts
│   ├── verification.ts
│   └── progression.ts
├── test/
├── scripts/
└── ui/
```

### Coding standards

1. One function per decision; each structure-chart module maps to one exported function.
2. Functions are pure; callers pass server time.
3. Thresholds are named constants (`AUTO_VERIFY`, `PEER_REVIEW`, `QUORUM`, `MIN_GAP_HOURS`, `MAX_LEVEL`).
4. Invalid input fails loudly with `RangeError` or `TypeError`.
5. Comments name the requirement implemented (e.g. FR-4.4).

### Build and run

- Requires Node.js **23.6+**.
- `cd prototype && npm test`.
- **84 tests, 84 pass, 0 fail.**

See [[07 Design and Coding]] for all source.

---

## 6. Testing (pages 42–58)

Every member took one module (~15 lines) and tested it two ways:

- **White-box (basis path):** flow graph, V(G) by all three methods, independent paths, one test per path.
- **Black-box:** equivalence partitioning and boundary value analysis from the specification.

All tests run automatically with `node:test`; the “Actual output” columns come from execution, not prediction.

| Member | Module | V(G) | Path | EP | BVA | Passed |
|---|---|---:|---:|---:|---:|---|
| **Vansh Garg** | **routeSubmission** | **6** | **6** | **6** | **12** | **24/24** |
| Natya Vidhan Biswas | canSubmitCheckIn | 5 | 5 | 6 | 7 | 18/18 |
| Sarthak Maurya | tallyPeerVotes | 6 | 6 | 4 | 8 | 18/18 |
| Sehej Arora | levelForXp | 5 | 5 | 5 | 11 | 21/21 |

Member tests: **81**. Plus **3 core tests** (lifecycle + posting gate) = **84**.

### Traceability

| Requirement | Module | Tested by |
|---|---|---|
| FR-4.4 | routeSubmission | Vansh Garg |
| FR-2.4, FR-4.1 | canSubmitCheckIn | Natya Vidhan Biswas |
| FR-4.5 | tallyPeerVotes | Sarthak Maurya |
| FR-5.2 | levelForXp | Sehej Arora |
| FR-2.2, FR-3.1 | transition, stateAt, canPost | core tests |

See [[08 Testing and Viva Questions]] for the full tables.

---

## 7. References (page 59)

16 sources. The ones worth naming if asked:

- Pressman & Maxim, *Software Engineering: A Practitioner’s Approach*, 9th ed.
- Jalote, *An Integrated Approach to Software Engineering*, 3rd ed.
- Sommerville, *Software Engineering*, 10th ed.
- IEEE Std 830-1998 (SRS).
- McCabe, “A Complexity Measure”, IEEE TSE, 1976 (cyclomatic complexity).
- Myers, Sandler & Badgett, *The Art of Software Testing*, 3rd ed.
- DeMarco, *Structured Analysis and System Specification*.
- Yourdon & Constantine, *Structured Design*.
- Boehm, “Software Risk Management”.
- ISO/IEC 25010:2011, WCAG 2.1, Node.js test runner docs, TypeScript handbook, GDPR, India DPDP Act 2023.

---

## 19 rapid recall facts

1. Product name and subtitle.
2. Team of four and supervisor.
3. Three problem failures.
4. Four product rules.
5. Two pilots.
6. Two MVP targets: 45% completion, 25% day-7 retention.
7. Five lifecycle states.
8. Five tabs.
9. Nine use cases.
10. Five functional requirement groups.
11. Three confidence bands.
12. Six-hour check-in gap.
13. Three-peer quorum, Level 3+.
14. AI ≤ 30 s, peer ≤ 24 h, admin ≤ 72 h.
15. Five data stores D1–D5.
16. Four Level 1 processes.
17. Four verification sub-processes.
18. Six modules.
19. Four members’ V(G): 6, 5, 6, 5.
20. 84 tests, all pass.

---

**Next:** [[04 SRS and Requirements]] for the requirement detail.
