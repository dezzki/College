---
title: Block 6 — Backup Whole Report
tags: [enigma, viva, 3-hour, backup, report]
priority: 8
---

# Block 6 — Backup Whole Report

> **Time: 15 minutes.** Only read this after Blocks 1–5. It covers the rest of the 59 pages at headline level. You do not need every detail.

---

## 1. The report at a glance

| Item | Fact |
|---|---|
| Title | *Enigma — Social Challenges with Real Outcomes* |
| Team | Vansh Garg (25821), Natya Vidhan Biswas (25771), Sarthak Maurya (25800), Sehej Arora (25803) |
| Supervisor | Prof. Anjali Thukral |
| Institution | Department of Computer Science, Keshav Mahavidyalaya, University of Delhi |
| Pages | 59 |
| Product | Mobile-first challenge platform with verified proof |
| Tests | 84 automated, all pass |

---

## 2. Problem statement

Three failures:

1. **Self-report** — progress is claimed, not proved.
2. **No deadline** — goals are wishes; nothing closes.
3. **Distraction** — the mission is buried under chat and memes.

Existing products:

- Duolingo / Habitica: streaks and XP, but single-player.
- Strava: device verification, but fitness only.
- Reddit / Discord: strong communities, but reward activity, not outcomes.

**Enigma’s answer:** time-boxed challenges + evidence + AI/peer/admin verification + progression.

---

## 3. SRS

Follows **IEEE 830**. Four components:

1. External interfaces.
2. Functional requirements.
3. Performance requirements.
4. Design constraints.

Plus overall description, DFDs and data dictionary.

### Functional requirement groups

| Group | Topic |
|---|---|
| FR-1 | Accounts and authentication |
| FR-2 | Communities and challenges |
| FR-3 | Content and liveness |
| FR-4 | Verification |
| FR-5 | Progression and notifications |

**P0** = MVP-required. **P1** = v1. Only FR-1.3 (export/delete) and FR-4.8 (appeal) are P1.

### External interfaces

- Mobile tabs: Home, Community, Verify, Discover, Profile.
- Admin web dashboard.
- Google OAuth 2.0/OIDC.
- AI over HTTPS async queue.
- PostgreSQL via Prisma.
- AWS S3 pre-signed URLs.
- WebSocket + FCM/APNs.

### Performance

| Target | Number |
|---|---|
| App launch | < 2.5 s |
| Feed | < 1 s p95 |
| AI verdict | ≤ 30 s |
| Peer verdict | ≤ 24 h |
| Admin review | ≤ 72 h |
| MVP concurrency | 1,000 |
| Availability | 99.9% while Live |
| AI precision / recall | 95% / 90% |
| AI cost | < $0.03/check-in |

### Design constraints

- TypeScript, Next.js T3, tRPC, Prisma, PostgreSQL, Redis/BullMQ, S3.
- Mobile-first; admin web.
- Server UTC only.
- OAuth 2.0 + JWT + RBAC.
- Append-only verdicts, votes, XP.
- GDPR / India DPDP; community-only evidence; no cash staking.
- WCAG 2.1 AA; IEEE 830.

---

## 4. Use cases

Nine:

1. Sign up / log in
2. Join challenge
3. Submit check-in
4. Vote on peer queue
5. Review escalated submission
6. Post / Story / Note
7. View progress and leaderboard
8. Create and schedule challenge
9. Manage community

Actors: Member, Peer Verifier (specialised Member), Community Admin, Identity Provider, AI service.

**Your module:** UC-03, steps 3–4 and alternates 4a/4b.

---

## 5. DFDs

Two sets:

### Problem domain

Manual WhatsApp-style process:

```text
Announce → Enrol → Report Progress → Review Progress → Declare Results
```

Three stores: Challenge Notices, Participant List, Progress Log.

Weaknesses: self-report, no deadline, distraction.

### Solution domain

Level 1: four processes, five stores.

| Process | Job |
|---|---|
| 1.0 Authenticate User | login, session |
| 2.0 Run Challenges & Feed | challenges, lifecycle, posts, feed |
| 3.0 Verify Check-in | screen, AI, peers, admin |
| 4.0 Award XP & Notify | XP events, alerts |

| Store | Contents |
|---|---|
| D1 Users | accounts, roles, levels, streaks |
| D2 Challenges | challenges, states, deadlines, participants |
| D3 Submissions | check-ins, AI result, votes, status, verdict |
| D4 Posts | posts, stories, notes |
| D5 XP Ledger | append-only XP events |

### Level 2 of 3.0

```text
3.1 Screen → 3.2 AI Review → 3.3 Peer Quorum → 3.4 Admin Review
```

**D3 is the hand-off point.** Each step writes a status; the next reads waiting submissions.

**Balanced** means the child diagram’s inputs and outputs exactly match the parent bubble.

---

## 6. Data dictionary

Notation:

| Symbol | Meaning |
|---|---|
| `=` | is composed of |
| `+` | and |
| `[a|b]` | exactly one |
| `{a}` | zero or more |
| `(a)` | optional |
| `@` | primary key |
| `*...*` | comment |

Key fields:

```text
confidence = decimal 0.00–1.00
status = [screening | pending_peer | pending_admin | verified | rejected]
final_verdict = [verified | rejected]
decided_by = [ai | peers | admin]
```

---

## 7. Design

- **Structured / function-oriented design.**
- DFDs → structure charts.
- Level 1 = **transaction analysis** (dispatch by request type).
- Process 3.0 = **transform analysis** (input → transform → output).
- High cohesion, low coupling.
- Six pure modules.

Structure chart arrows:

- open circle = data couple;
- filled circle = control flag.

### Six modules

| Module | Job |
|---|---|
| `canSubmitCheckIn` | Live + deadline + 6 h gap |
| `routeSubmission` | confidence routing |
| `tallyPeerVotes` | 3-vote quorum |
| `levelForXp` | XP → level |
| `canPost` | liveness rule |
| `transition` / `stateAt` | lifecycle |

### Data tables

`users`, `challenges`, `participants`, `submissions`, `peer_votes`, `posts`, `xp_events`.

Verdicts, votes and XP events are **append-only**. The composite key `(submission_id, verifier_id)` prevents double voting.

---

## 8. Scheduling

Iterative model. Week 1 starts **3 August 2026**. Fourteen activities.

**Critical path:** `1 → 3 → 4 → 5 → 6 → 7 → 8 → 9`.

If a gate fails: **cut scope, not the date**.

Milestones:

- MVP pilot: 21–25 Sep.
- v1 release: 9–13 Nov.
- v2 handover: 14–18 Dec.

---

## 9. Risk management

Categories: PS, TE, CU, BU, ST.
Impact: 1 catastrophic, 2 critical, 3 marginal, 4 negligible.

| ID | Risk | Probability | Impact |
|---|---|---|---|
| R1 | Cheating/fake evidence | 70% | 1 |
| R2 | AI false negatives | 60% | 1 |
| R3 | Scope creep | 60% | 2 |
| R4 | Activity drops | 55% | 2 |
| R5 | Verifier apathy | 45% | 2 |

**R9 privacy breach** is below the cut-off but catastrophic, so it is still managed.

---

## 10. Other members’ modules

- **Natya — `canSubmitCheckIn`:** Live, before deadline, 6-hour gap. V(G) 5, 18 tests.
- **Sarthak — `tallyPeerVotes`:** 3 agreeing votes; split → admin. V(G) 6, 18 tests.
- **Sehej — `levelForXp`:** XP ≈ 100 × L^1.5, max 100. V(G) 5, 21 tests.

---

## 11. References to name

- Pressman & Maxim, *Software Engineering*.
- IEEE 830 (SRS).
- McCabe (cyclomatic complexity).
- Myers et al., *The Art of Software Testing*.
- Yourdon & Constantine (structured design).

---

## 12. If asked something outside your module

Say:

> “That module isn’t mine, but its role is [one line from section 10].”

Or:

> “I don’t have that detail memorised, but from the design, the consistent answer would be…”

Do not invent a number.

---

## 13. The whole report in one paragraph

> “Enigma is a mobile-first challenge platform. The SRS follows IEEE 830 with FR-1 to FR-5; the DFDs move from a manual problem domain to a four-process, five-store solution; the design is structured, with transaction analysis at Level 1 and transform analysis for verification; the code is six pure TypeScript modules; and testing combines basis-path white-box testing with EP and BVA. My module is the confidence router, and the project has 84 passing tests.”

**Back to:** [[00 START HERE]].
