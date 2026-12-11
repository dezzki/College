---
title: Rapid Revision
tags: [enigma, viva, revision, cram]
priority: 10
---

# Rapid Revision — the last 20 minutes

> Read this on the way to the exam. Do not learn anything new here; just reactivate.

---

## 1. The number line

```text
0.00        0.50              0.90          1.00
  |-----------|-----------------|-------------|
   pending_admin   pending_peer     verified

fraud = true       → pending_admin (overrides confidence)
outside 0..1       → RangeError
```

**Both boundaries belong to the upper band:** `0.50` is peer, `0.90` is verified.

---

## 2. Your module in six lines

```ts
if (confidence < 0 || confidence > 1) throw RangeError;
if (fraudFlag) route = "pending_admin";
else if (confidence >= 0.90) route = "verified";
else if (confidence >= 0.50) route = "pending_peer";
else route = "pending_admin";
return route;
```

- File: `src/verification.ts`
- Requirement: **FR-4.4**
- V(G): **6** · E = 16 · N = 12 · P = 5
- Paths: **6** · EP: **6** · BVA: **12**
- Tests: **24/24 pass**
- Project: **84/84 pass**

---

## 3. Flow graph

```text
1 (c<0) ──yes──→ 3 (throw) ──→ 12 (exit)
   │no
   ↓
2 (c>1) ──yes──→ 3
   │no
   ↓
4 (fraud?) ──yes──→ 5 (admin) ──→ 11 (return)
   │no
   ↓
6 (c>=0.90?) ──yes──→ 7 (verified) ──→ 11
   │no
   ↓
8 (c>=0.50?) ──yes──→ 9 (peer) ──→ 11
   │no
   ↓
10 (admin) ──→ 11 ──→ 12
```

**Predicates:** 1, 2, 4, 6, 8.

**Paths:**

```text
P1 1–3–12
P2 1–2–3–12
P3 1–2–4–5–11–12
P4 1–2–4–6–7–11–12
P5 1–2–4–6–8–9–11–12
P6 1–2–4–6–8–10–11–12
```

---

## 4. V(G) — three ways

```text
E − N + 2 = 16 − 12 + 2 = 6
P + 1     = 5 + 1       = 6
regions   = 6
```

**Regions:** R1 1–2–3; R2 4–5–11–7–6; R3 6–7–11–9–8; R4 8–9–11–10; R5 2–3–12–11–5–4; R6 outer.

---

## 5. Boundary table

| Input | Output |
|---:|---|
| −0.01 | RangeError |
| 0.00 | pending_admin |
| 0.01 | pending_admin |
| 0.49 | pending_admin |
| **0.50** | **pending_peer** |
| 0.51 | pending_peer |
| 0.89 | pending_peer |
| **0.90** | **verified** |
| 0.91 | verified |
| 0.99 | verified |
| 1.00 | verified |
| 1.01 | RangeError |

---

## 6. Report numbers

| Thing | Number |
|---|---|
| Pages | 59 |
| Team | 4 |
| Use cases | 9 |
| Human actors | 3 (Member, Peer Verifier, Admin) |
| System actors | 2 (Identity Provider, AI) |
| Lifecycle states | 5 |
| Mobile tabs | 5 |
| DFD stores | 5 (D1–D5) |
| Level 1 processes | 4 |
| Verification sub-processes | 4 |
| Modules | 6 |
| Tests | 84 |
| Your tests | 24 |
| Check-in gap | 6 h |
| Peer quorum | 3 votes |
| Peer level | 3+ |
| Peer timeout | 24 h |
| Admin target | 72 h |
| AI target | 30 s |
| AI precision / recall | 95% / 90% |
| AI cost | < $0.03 |
| MVP completion | 45% |
| Day-7 retention | 25% |
| Max level | 100 |
| Level 2 XP | 282 |
| Level 3 XP | 519 |
| Level 100 XP | 100,000 |

---

## 7. The four rules

1. **Deadlines** — Draft → Announced → Live → Ending → Archived; server UTC.
2. **Dual verification** — AI first; peers or admin for uncertain/fraud/split.
3. **Liveness** — Posts/votes only Live; comments, Stories, Notes always.
4. **Progression** — XP, levels, streaks, badges; Level 3 unlocks peer verification.

---

## 8. Pipeline in five steps

```text
Screen → AI Review → routeSubmission → Peer Quorum / Admin Review → XP
```

- Screen: proof type, deadline, 6 h gap, EXIF/GPS, perceptual hash.
- AI: verdict + confidence + explanation.
- Peer: 3 agreeing Level 3+ votes; split → admin; 24 h timeout → admin.
- Admin: final verdict, note, audit; fraud → strike.
- XP: only verified check-ins.

---

## 9. DFD in five lines

```text
Level 0: 5 entities, 10 flows.
Level 1: 4 processes — Auth, Challenges & Feed, Verify, XP & Notify.
Stores: D1 Users, D2 Challenges, D3 Submissions, D4 Posts, D5 XP Ledger.
2.0 → Create, Advance, Enrol, Gate, Feed.
3.0 → Screen, AI Review, Peer Quorum, Admin Review.
```

**Balanced** = child inputs/outputs exactly match the parent bubble.

---

## 10. Design in five lines

- Structured / function-oriented design.
- Level 1 = **transaction analysis** (dispatch by request type).
- Process 3.0 = **transform analysis** (input → transform → output).
- High cohesion, low coupling, pure functions.
- Module specs → six functions tested in Chapter 6.

---

## 11. Ten traps

1. `0.90` is **verified**, not peer.
2. `0.50` is **peer**, not admin.
3. Fraud is checked **before** confidence.
4. Validation is checked **before** fraud.
5. It returns a **route**, not a final verdict.
6. V(G) = **6**, predicates = **5**.
7. Low confidence goes to **admin**, not automatic rejection.
8. `pending_peer` is **not** acceptance.
9. 24 tests are **yours**; 84 is the **project total**.
10. `NaN` would fall through to admin — a known hardening gap, not a report test.

---

## 12. Last-minute whiteboard

If asked to draw, draw this and narrate:

```text
             ┌──────────────────────────────┐
confidence → │ validate 0..1                │
fraudFlag  → │ fraud? → admin               │
             │ >=0.90 → verified            │
             │ >=0.50 → peer                │
             │ else   → admin               │
             └──────────────────────────────┘
                          ↓
                       Route
```

Then, only if asked, draw the 12-node flow graph.

---

## 13. The five sentences

1. “`routeSubmission` implements FR-4.4.”
2. “Fraud is checked before confidence, so a flagged 0.99 goes to admin.”
3. “0.90 is verified and 0.50 is peer because both comparisons are `>=`.”
4. “V(G) is 6: 16 edges, 12 nodes, 5 predicates, 6 regions.”
5. “24 of 24 tests pass; the project has 84 of 84.”

---

## 14. If you forget everything

Say this and breathe:

> “My module routes a submission after AI review. It validates confidence, sends fraud to admin, auto-verifies at least 0.90, sends 0.50 to 0.89 to peers, and the rest to admin. It’s pure, V(G) is 6, and all 24 of my tests pass.”

That sentence is 90% of the marks. Everything else is elaboration.

---

**You are ready. Go nail it.**
