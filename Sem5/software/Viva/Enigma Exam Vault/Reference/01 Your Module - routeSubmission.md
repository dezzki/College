---
title: Your Module — routeSubmission
tags: [enigma, viva, module, priority-10, fr-4.4]
priority: 10
---

# Your Module — `routeSubmission`

> **Priority 10/10.** This is the part you own. If you know only one thing, know this note.
> File: `prototype/src/verification.ts` · Requirement: **FR-4.4** · Test result: **24/24 pass** · V(G) = **6**.

---

## 1. The problem in one sentence

After the AI scores a check-in, **something must decide where that check-in goes next** — automatic acceptance, a peer queue, or an administrator — and that decision must be deterministic, testable and impossible to bypass with a fraud flag.

That “something” is your function.

### Where it sits

```text
Member submits evidence
        ↓
3.1 Screen Submission  (proof type, deadline, 6-hour gap, EXIF/GPS, duplicate hash)
        ↓
3.2 AI Review  ← YOUR MODULE DECIDES THE ROUTE HERE
        ↓
   ┌────────────┬─────────────────┬──────────────────┐
   ↓            ↓                 ↓                  ↓
verified     pending_peer      pending_admin      (invalid input)
   ↓            ↓                 ↓                  ↓
XP awarded   3.3 Peer Quorum   3.4 Admin Review   RangeError
              ↓                   ↓
          verified/rejected   final verdict
```

---

## 2. The requirement

**FR-4.4 (P0):**

> The system shall route by confidence: **≥ 0.90 verified; 0.50–0.89 peer queue; < 0.50 admin review.**

Two named constants make the code read like the requirement:

```ts
export const AUTO_VERIFY = 0.9;
export const PEER_REVIEW = 0.5;
```

The AI contract (FR-4.3) supplies:

- a verdict,
- a **confidence score from 0 to 1**,
- a short explanation.

The fraud flag comes from screening (FR-4.2 / FR-4.1): duplicate images, tampered media, failed checks. It is a separate input, not a confidence value.

---

## 3. The code

```ts
// Verification pipeline (FR-4.4, FR-4.5).
import type { PeerVote, QuorumResult, Route } from "./types.ts";

export const AUTO_VERIFY = 0.9;
export const PEER_REVIEW = 0.5;
export const QUORUM = 3;

// Decide where a submission goes after the AI review.
export function routeSubmission(confidence: number, fraudFlag: boolean): Route {
  if (confidence < 0 || confidence > 1) {
    throw new RangeError("confidence must be between 0 and 1");
  }
  let route: Route;
  if (fraudFlag) {
    route = "pending_admin";          // anti-cheat flags always go to a human
  } else if (confidence >= AUTO_VERIFY) {
    route = "verified";
  } else if (confidence >= PEER_REVIEW) {
    route = "pending_peer";
  } else {
    route = "pending_admin";
  }
  return route;
}
```

Type:

```ts
export type Route = "verified" | "pending_peer" | "pending_admin";
```

### Signature

| Part | Meaning |
|---|---|
| `confidence: number` | AI confidence, expected `0.00`–`1.00` |
| `fraudFlag: boolean` | `true` if screening suspects fraud/tampering |
| returns `Route` | One of exactly three workflow destinations |
| throws `RangeError` | Confidence outside `[0, 1]` |

It does **not** return a final verdict. It returns a **route**. `pending_peer` and `pending_admin` are workflow states, not decisions about the evidence yet.

---

## 4. Line-by-line explanation

### Line 1 — signature

```ts
export function routeSubmission(confidence: number, fraudFlag: boolean): Route
```

Two scalar inputs, one string-union output. No database, no clock, no network.

### Lines 2–4 — input validation

```ts
if (confidence < 0 || confidence > 1) {
  throw new RangeError("confidence must be between 0 and 1");
}
```

- The AI contract says confidence is in `[0, 1]`. Anything else is corrupt or invalid input.
- `RangeError` is the right error: the **type** is correct (`number`), the **range** is wrong.
- The function fails loudly instead of guessing a route.
- **This check runs before the fraud check.** So `routeSubmission(-0.5, true)` throws, rather than returning `pending_admin`.

### Line 5 — declare the result

```ts
let route: Route;
```

Declared before the branches, assigned in every reachable branch, returned once at line 15. This gives a single exit for the normal flow.

### Lines 6–7 — fraud has priority

```ts
if (fraudFlag) {
  route = "pending_admin";
```

Any fraud-flagged submission goes to a human administrator, regardless of confidence. Even `(0.99, true)` → `pending_admin`.

Why? Anti-cheat is not a confidence problem. A high AI score does not clear a duplicate-hash match or tampering. A human must judge it.

### Lines 8–9 — automatic verification

```ts
} else if (confidence >= AUTO_VERIFY) {
  route = "verified";
```

`confidence >= 0.90` → `verified`. The boundary belongs to verification: **0.90 exactly is verified**.

### Lines 10–11 — peer review

```ts
} else if (confidence >= PEER_REVIEW) {
  route = "pending_peer";
```

Reached only when confidence `< 0.90`, so this covers:

```text
0.50 ≤ confidence < 0.90
```

`0.50` exactly is peer review. The 0.89 row in the report is shorthand for the whole `0.50–0.89` range at two decimal places.

### Lines 12–13 — residual: admin review

```ts
} else {
  route = "pending_admin";
```

Everything left is `confidence < 0.50`. Low-confidence evidence is not rejected automatically; it is escalated to an administrator. This protects against false negatives (risk **R2**).

### Line 15 — single return

```ts
return route;
```

### Why this order matters

1. **Validate** — never route corrupt data.
2. **Fraud** — safety overrides confidence.
3. **Auto-verify** — highest threshold first.
4. **Peer** — middle band.
5. **Admin** — residual low-confidence band.

If fraud were checked after confidence, `(0.99, true)` could be auto-verified and the anti-cheat flag would be ignored. That is the key design decision in the function.

---

## 5. Decision table (memorise this)

| Confidence | Fraud | Result | Reason |
|---:|:---:|---|---|
| `< 0` | any | **RangeError** | invalid domain |
| `> 1` | any | **RangeError** | invalid domain |
| `0.95` | `true` | `pending_admin` | fraud overrides |
| `0.90` | `false` | `verified` | boundary inclusive |
| `0.95` | `false` | `verified` | ≥ 0.90 |
| `0.70` | `false` | `pending_peer` | 0.50–0.89 |
| `0.50` | `false` | `pending_peer` | boundary inclusive |
| `0.30` | `false` | `pending_admin` | < 0.50 |
| `0.00` | `false` | `pending_admin` | < 0.50 |
| `1.00` | `false` | `verified` | valid maximum |

### The four numbers

```text
0.00 ─────── 0.50 ─────────── 0.90 ─────────── 1.00
   admin        peer             verified
```

- `0.50` belongs to **peer** because the comparison is `>=`.
- `0.90` belongs to **verified** because the comparison is `>=`.
- `1.00` is valid.
- `0.00` is valid but goes to admin.

---

## 6. Flow graph

The report numbers the flow graph from the first line of the function. Consecutive statements are merged into one node. The compound condition on line 2 is split into **two** predicate nodes because each simple condition is a separate decision.

```mermaid
flowchart TD
    N1{"1 · confidence < 0?"}
    N2{"2 · confidence > 1?"}
    N3["3 · throw RangeError"]
    N4{"4 · fraudFlag?"}
    N5["5 · route = pending_admin"]
    N6{"6 · confidence >= 0.90?"}
    N7["7 · route = verified"]
    N8{"8 · confidence >= 0.50?"}
    N9["9 · route = pending_peer"]
    N10["10 · route = pending_admin"]
    N11["11 · return route"]
    N12(["12 · exit"])

    N1 -->|yes| N3
    N1 -->|no| N2
    N2 -->|yes| N3
    N2 -->|no| N4
    N3 --> N12
    N4 -->|yes| N5
    N4 -->|no| N6
    N5 --> N11
    N6 -->|yes| N7
    N6 -->|no| N8
    N7 --> N11
    N8 -->|yes| N9
    N8 -->|no| N10
    N9 --> N11
    N10 --> N11
    N11 --> N12
```

### Node table (exact report mapping)

| Node | Line(s) | Statement |
|---:|---|---|
| 1 | 2 | Predicate: `confidence < 0` |
| 2 | 2 | Predicate: `confidence > 1` |
| 3 | 3 | `throw RangeError` |
| 4 | 5–6 | Declare `route`; predicate: `fraudFlag` |
| 5 | 7 | `route = "pending_admin"` |
| 6 | 8 | Predicate: `confidence >= AUTO_VERIFY` |
| 7 | 9 | `route = "verified"` |
| 8 | 10 | Predicate: `confidence >= PEER_REVIEW` |
| 9 | 11 | `route = "pending_peer"` |
| 10 | 13 | `route = "pending_admin"` |
| 11 | 15 | `return route` |
| 12 | 16 | End / exit node |

**Predicate nodes: 1, 2, 4, 6, 8 → P = 5.**
**Nodes N = 12. Edges E = 16.**

> Note: node 10 is **line 13**, not line 12. Line 12 is the `else {` keyword and is merged into the branch.

---

## 7. Cyclomatic complexity — all three methods

### Method 1 — edges and nodes

```text
E = 16, N = 12
V(G) = E − N + 2 = 16 − 12 + 2 = 6
```

### Method 2 — predicate nodes

```text
Predicates P = 5  (nodes 1, 2, 4, 6, 8)
V(G) = P + 1 = 5 + 1 = 6
```

### Method 3 — regions

The planar graph divides the plane into 6 regions:

- **R1:** 1–2–3
- **R2:** 4–5–11–7–6
- **R3:** 6–7–11–9–8
- **R4:** 8–9–11–10
- **R5:** 2–3–12–11–5–4
- **R6:** the outer region

```text
V(G) = number of regions = 6
```

### What the answer means

All three methods agree: **V(G) = 6**. Therefore at most **6 linearly independent paths** form a basis set, and **6 test cases** are enough to execute every statement and every branch.

> V(G) is a count of independent decision paths, **not** a quality score. A value of 6 for a small routing function is expected because there are five independent decisions.

---

## 8. Independent paths

Each path adds at least one edge not covered by the earlier paths.

| Path | Nodes | Condition |
|---|---|---|
| **P1** | 1–3–12 | confidence below 0 |
| **P2** | 1–2–3–12 | confidence above 1 |
| **P3** | 1–2–4–5–11–12 | valid confidence, fraud flagged |
| **P4** | 1–2–4–6–7–11–12 | confidence ≥ 0.90 |
| **P5** | 1–2–4–6–8–9–11–12 | 0.50 ≤ confidence < 0.90 |
| **P6** | 1–2–4–6–8–10–11–12 | confidence < 0.50 |

`P1` skips node 2 because of short-circuit evaluation: if `confidence < 0` is true, the second half is not evaluated and control goes straight to the throw node, then to exit.

---

## 9. Path test cases — 6 tests

| Test | Path | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| TC-V1 | P1 | `confidence = −0.20`, `fraud = false` | `RangeError` | `RangeError` | Pass |
| TC-V2 | P2 | `confidence = 1.30`, `fraud = false` | `RangeError` | `RangeError` | Pass |
| TC-V3 | P3 | `confidence = 0.95`, `fraud = true` | `pending_admin` | `pending_admin` | Pass |
| TC-V4 | P4 | `confidence = 0.95`, `fraud = false` | `verified` | `verified` | Pass |
| TC-V5 | P5 | `confidence = 0.70`, `fraud = false` | `pending_peer` | `pending_peer` | Pass |
| TC-V6 | P6 | `confidence = 0.30`, `fraud = false` | `pending_admin` | `pending_admin` | Pass |

**Why these inputs?** Each path must be exercised at least once; the values sit safely inside their bands, not on boundaries. Boundaries are handled separately by BVA.

---

## 10. Equivalence partitioning — 6 tests

The input domain is divided into classes whose members the module treats alike, so one value stands for the whole class.

### Confidence classes

| Class | Range | Type / outcome |
|---|---|---|
| **C1** | `confidence < 0` | Invalid → `RangeError` |
| **C2** | `0 ≤ confidence < 0.50` | Valid → `pending_admin` |
| **C3** | `0.50 ≤ confidence < 0.90` | Valid → `pending_peer` |
| **C4** | `0.90 ≤ confidence ≤ 1` | Valid → `verified` |
| **C5** | `confidence > 1` | Invalid → `RangeError` |

### Fraud classes

| Class | Value | Outcome |
|---|---|---|
| **F1** | `true` | `pending_admin` |
| **F2** | `false` | Route by confidence |

### EP test cases

| Test | Classes | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| EP-V1 | C1 | `−0.50`, false | `RangeError` | `RangeError` | Pass |
| EP-V2 | C2, F2 | `0.25`, false | `pending_admin` | `pending_admin` | Pass |
| EP-V3 | C3, F2 | `0.70`, false | `pending_peer` | `pending_peer` | Pass |
| EP-V4 | C4, F2 | `0.95`, false | `verified` | `verified` | Pass |
| EP-V5 | C5 | `1.50`, false | `RangeError` | `RangeError` | Pass |
| EP-V6 | C3, F1 | `0.70`, true | `pending_admin` | `pending_admin` | Pass |

EP-V6 is the important one: it shows that **fraud overrides an otherwise valid peer-range confidence**.

---

## 11. Boundary value analysis — 12 tests

The confidence domain has four boundaries: **0, 0.50, 0.90 and 1**. Each is tested just below, on, and just above (step 0.01), with `fraudFlag = false`.

| Test | Input | Expected | Actual | Result |
|---|---|---|---|---|
| BV-V1 | `−0.01` | `RangeError` | `RangeError` | Pass |
| BV-V2 | `0.00` | `pending_admin` | `pending_admin` | Pass |
| BV-V3 | `0.01` | `pending_admin` | `pending_admin` | Pass |
| BV-V4 | `0.49` | `pending_admin` | `pending_admin` | Pass |
| BV-V5 | `0.50` | `pending_peer` | `pending_peer` | Pass |
| BV-V6 | `0.51` | `pending_peer` | `pending_peer` | Pass |
| BV-V7 | `0.89` | `pending_peer` | `pending_peer` | Pass |
| BV-V8 | `0.90` | `verified` | `verified` | Pass |
| BV-V9 | `0.91` | `verified` | `verified` | Pass |
| BV-V10 | `0.99` | `verified` | `verified` | Pass |
| BV-V11 | `1.00` | `verified` | `verified` | Pass |
| BV-V12 | `1.01` | `RangeError` | `RangeError` | Pass |

### The three rows that win marks

- **BV-V5:** `0.50` → peer, not admin.
- **BV-V8:** `0.90` → verified, not peer.
- **BV-V12:** `1.01` → error, not verified.

### Test total

```text
6 path tests + 6 EP tests + 12 BVA tests = 24 tests
24 / 24 passed
```

This matches the report’s **Test Summary** table exactly.

---

## 12. Why the function is pure, and why that matters

Pure means:

- output depends only on `confidence` and `fraudFlag`;
- no database read/write;
- no clock read;
- no network call;
- no mutation of shared state.

Benefits:

1. **Testable in isolation** — no mocks, no database, no server.
2. **Deterministic** — same input always gives the same output.
3. **Reusable** — the same function runs in the API server and in tests.
4. **Reason-able** — the whole decision fits on one screen.

This is why Chapter 4 says all six modules are **functionally cohesive and data coupled**, and Chapter 5 says they are pure.

---

## 13. How it fits the rest of the system

| Layer | Connection |
|---|---|
| Screen | `3.1 Screen Submission` produces clean evidence or a fraud flag |
| AI | `3.2 AI Review` returns `verdict + confidence + explanation` |
| **You** | `routeSubmission(confidence, fraudFlag)` returns a route |
| Peer | `3.3 Peer Quorum` reads `pending_peer` submissions; `tallyPeerVotes` decides |
| Admin | `3.4 Admin Review` reads `pending_admin`; admin decision is final |
| XP | Only `verified` check-ins feed `4.0 Award XP & Notify` |
| Store | Status is written to **D3 Submissions** |

### Route vs verdict

- **Route** = where it goes next: `verified`, `pending_peer`, `pending_admin`.
- **Final verdict** = what was decided: `verified` or `rejected`, with `decided_by` = `ai`, `peers`, or `admin`.

A `pending_peer` route is not an acceptance. It is a hand-off.

### What happens next

- `verified` → XP event, notification, streak update.
- `pending_peer` → Level 3+ verifiers vote; three agreeing votes decide; split → admin.
- `pending_admin` → admin accepts/rejects with a note; override is logged.

---

## 14. Design rationale — questions the examiner may probe

### Why these thresholds?

They come from the SRS, not from the code. FR-4.4 fixes them. The constants `AUTO_VERIFY` and `PEER_REVIEW` keep code and specification aligned. Changing a threshold is a one-line change in one place.

### Why not reject low-confidence evidence automatically?

Because false negatives are the bigger product risk (**R2**). A valid but unusual photo (poor lighting, unusual scale) could score low. Sending it to a human is safer than punishing an honest member.

### Why send medium confidence to peers instead of admin?

Peer review scales. Admins are scarce; Level 3+ members are the community’s trusted reviewers. Peers handle the uncertain middle; admins handle fraud, low confidence, and split votes.

### Why can fraud not be auto-verified?

Fraud is a separate signal from confidence. A duplicated image can look perfectly valid to the model. The flag means “a human must look”, so it overrides the score.

### Why validate confidence before checking fraud?

Garbage in, garbage out. If the AI returns `1.7`, the system has a contract violation. Routing it anywhere would hide the bug. A loud `RangeError` surfaces it in logs and tests.

### Why a string union rather than an enum?

TypeScript’s string union is simple, serialises directly to JSON, and the compiler rejects any other value. It matches the data dictionary’s `status` values.

---

## 15. Viva questions on your module — with answers

**Q1. What does your module do?**
It routes a submission after AI review, using confidence and a fraud flag, per FR-4.4.

**Q2. What are its inputs and output?**
`confidence: number` (0–1), `fraudFlag: boolean`; returns `Route` — `verified`, `pending_peer`, or `pending_admin`; throws `RangeError` for invalid confidence.

**Q3. What happens at exactly 0.90?**
`verified`, because the check is `>= AUTO_VERIFY`.

**Q4. What happens at exactly 0.50?**
`pending_peer`, because the check is `>= PEER_REVIEW`.

**Q5. What happens at 0.89?**
`pending_peer`. The SRS shorthand “0.50–0.89” means all values from 0.50 up to but not including 0.90.

**Q6. Fraud flag with 0.99?**
`pending_admin`. Fraud is checked before confidence.

**Q7. Fraud flag with −0.5?**
`RangeError`. Validation runs before fraud.

**Q8. Why throw `RangeError`?**
The type is valid but the value is outside the allowed range. It is a range error, not a type error.

**Q9. What is V(G)?**
6.

**Q10. How is it calculated?**
`E − N + 2 = 16 − 12 + 2 = 6`; or `P + 1 = 5 + 1 = 6`; or six regions.

**Q11. Which nodes are predicates?**
1, 2, 4, 6 and 8.

**Q12. Why is the compound condition split into two nodes?**
Each simple condition is a separate decision for basis-path coverage; short-circuit evaluation means they are distinct control points.

**Q13. How many independent paths?**
Six, P1–P6.

**Q14. How many tests did you run?**
24: 6 path, 6 equivalence-partition, 12 boundary-value. All passed.

**Q15. What is the most important boundary test?**
The pair `0.50 → pending_peer` and `0.90 → verified`; plus `1.01 → RangeError`.

**Q16. Why is the function pure?**
No side effects, no external state; output depends only on arguments.

**Q17. What is the difference between route and verdict?**
Route is the next workflow destination; verdict is the final decision (`verified`/`rejected`) made by AI, peers, or admin.

**Q18. Where is the route stored?**
In D3 Submissions as `status`, alongside verdict, confidence and explanation.

**Q19. What happens after `pending_peer`?**
`tallyPeerVotes`: fewer than 3 votes → pending; 3 agreeing → verified/rejected; any split → admin.

**Q20. What if peers never vote?**
UC-04 alternate flow: no quorum within 24 hours → escalated to admin.

**Q21. What does the admin do with `pending_admin`?**
Reviews evidence, AI explanation and peer votes; accepts or rejects with a note; may add a strike if fraud is confirmed.

**Q22. Is your function called for every submission?**
Yes, after AI review, on the normal path; screening may bypass the AI and mark suspected fraud as `pending_admin` directly.

**Q23. Can confidence be `1`?**
Yes, valid; `verified`.

**Q24. Can confidence be `0`?**
Yes, valid; `pending_admin`.

**Q25. What is one weakness or improvement?**
The function does not explicitly reject `NaN`; all comparisons with `NaN` are false, so it would fall through to `pending_admin`. A hardening change would add `Number.isFinite(confidence)`. The report’s contract assumes the AI supplies a valid number.

---

## 16. Common traps — do not say these

| Trap | Correct statement |
|---|---|
| “0.90 goes to peer” | No — `0.90` is **verified**. |
| “0.50 goes to admin” | No — `0.50` is **peer**. |
| “Fraud is checked after confidence” | No — validation, then **fraud**, then confidence. |
| “The function returns a verdict” | It returns a **route**. |
| “V(G) = 5” | V(G) = **6**; there are 5 predicates. |
| “6 predicates” | 5 predicates → 6 paths. |
| “The function rejects invalid confidence silently” | It **throws** `RangeError`. |
| “Low confidence is rejected” | It is **escalated to admin**, not rejected. |
| “pending_peer means accepted” | It means **awaiting peer votes**. |
| “24 tests total in the project” | 24 are **yours**; the project has **84**. |

---

## 17. Three ready-made answers

### 10 seconds

> “`routeSubmission` implements FR-4.4: it validates confidence, sends fraud to admin, auto-verifies ≥ 0.90, sends 0.50–0.89 to peers, and the rest to admin.”

### 60 seconds

> “After the AI reviews a check-in it returns a confidence score between 0 and 1 plus a fraud flag. My function is the router. It first rejects any confidence outside that range with a `RangeError`, because the AI contract guarantees 0 to 1. Then fraud is checked first: any flagged submission goes to `pending_admin`, even at 0.99, because anti-cheat needs a human. Otherwise confidence at least 0.90 is verified automatically; 0.50 up to but not including 0.90 goes to the peer queue; below 0.50 goes to admin. It’s a pure function, about fifteen lines, with cyclomatic complexity 6. I tested all six basis paths, six equivalence classes and twelve boundary values — 24 of 24 passed.”

### If asked “why is this good design?”

> “It has high cohesion — it only decides a route — and low coupling — two scalar parameters, no shared state. The thresholds are named constants, so the code reads like FR-4.4. It fails loudly on invalid input, and because it’s pure it can be tested without a database, network or clock. The ordering encodes the safety rule: validation, then fraud, then confidence.”

---

## 18. Self-test (cover the answers)

1. What are the five predicate nodes?
2. What are E and N?
3. List P1–P6.
4. What is the output for `(0.90, false)`?
5. `(0.50, true)`?
6. `(1.01, false)`?
7. Why does P1 skip node 2?
8. How many EP classes exist for confidence?
9. Which EP test proves fraud overrides confidence?
10. Which BVA test proves `0.50` is peer?
11. Why is node 10 on line 13?
12. What is the difference between route and final verdict?
13. Where does a `pending_peer` submission go after 24 hours with no quorum?
14. What are the three ways to compute V(G)?

<details>
<summary>Answers</summary>

1. 1, 2, 4, 6, 8.
2. E = 16, N = 12.
3. P1 1–3–12; P2 1–2–3–12; P3 1–2–4–5–11–12; P4 1–2–4–6–7–11–12; P5 1–2–4–6–8–9–11–12; P6 1–2–4–6–8–10–11–12.
4. `verified`.
5. `pending_admin` (fraud wins; 0.50 would otherwise be peer).
6. `RangeError`.
7. Short-circuit evaluation: `confidence < 0` is true, so `confidence > 1` is not evaluated.
8. Five: C1–C5.
9. EP-V6.
10. BV-V5.
11. Line 12 is the `else {` keyword; line 13 is the assignment, and consecutive lines are merged into one node.
12. Route = next workflow destination; final verdict = accepted/rejected decision with `decided_by`.
13. Escalated to admin (UC-04 alternate flow 3b).
14. Edges/nodes, predicate nodes + 1, regions.

</details>

---

**Next:** [[02 Verification Pipeline]] to see how your route is consumed.
