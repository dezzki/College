---
title: Testing and Viva Questions
tags: [enigma, viva, testing, priority-6]
priority: 6
---

# Testing and Viva Questions

> Chapter 6, pages 42–58, plus general testing theory you need to answer “why”.

---

## 1. The testing strategy in one paragraph

Each team member took one module of about fifteen lines and tested it two ways:

- **White-box (basis-path) testing** — draw the flow graph, compute cyclomatic complexity V(G) by all three methods, list the independent paths, and write one test case per path.
- **Black-box testing** — derive tests from the specification using **equivalence partitioning** and **boundary value analysis**.

All tests execute automatically with the Node.js test runner (`npm test`). The “Actual output” columns are produced by running the module, not predicted.

---

## 2. Key definitions

| Term | Definition |
|---|---|
| **White-box testing** | Testing with knowledge of internal structure; exercises paths, branches and statements |
| **Basis-path testing** | A white-box method that selects a basis set of linearly independent paths through the flow graph |
| **Flow graph** | Nodes = statements/simple conditions; edges = control flow |
| **Cyclomatic complexity V(G)** | Number of linearly independent paths through a program; a measure of decision complexity |
| **Independent path** | A path that introduces at least one new edge not covered by previous paths |
| **Black-box testing** | Testing from the specification only, without internal structure |
| **Equivalence partitioning** | Divide inputs into classes treated alike; test one representative per class |
| **Boundary value analysis** | Test just below, on, and just above boundaries, where defects cluster |
| **Test case** | Inputs + expected output + actual output + pass/fail |
| **Regression test** | Re-running tests after a change (not a separate chapter here, but implied by automation) |
| **Unit test** | Testing one function/module in isolation |

### Why both white-box and black-box?

They find different defects:

- White-box can miss **missing requirements** — code can be fully covered and still do the wrong thing.
- Black-box can miss **unreachable or dead code** and untested branches.
- Together: inside-out and outside-in.

---

## 3. Cyclomatic complexity — the three methods

For a connected planar flow graph:

```text
Method 1: V(G) = E − N + 2
Method 2: V(G) = P + 1        (P = number of predicate nodes)
Method 3: V(G) = number of regions
```

Where:

- **E** = edges
- **N** = nodes
- **P** = predicate (decision) nodes

### What V(G) tells you

- The maximum number of linearly independent paths in a basis set.
- A lower bound on the number of tests needed for branch/statement coverage.
- It is **not** a direct measure of quality or correctness.

### Common mistake

V(G) = 6 means **6 paths**, not 6 predicates. With 5 predicates, `P + 1 = 6`.

---

## 4. Your module — routeSubmission (recap)

| Item | Value |
|---|---|
| V(G) | **6** |
| E, N | 16, 12 |
| Predicate nodes | 1, 2, 4, 6, 8 (P = 5) |
| Path tests | 6 |
| EP tests | 6 |
| BVA tests | 12 |
| Result | **24/24 pass** |

If you need the full explanation, see [[01 Your Module - routeSubmission]].

### Quick path list

```text
P1 1–3–12
P2 1–2–3–12
P3 1–2–4–5–11–12
P4 1–2–4–6–7–11–12
P5 1–2–4–6–8–9–11–12
P6 1–2–4–6–8–10–11–12
```

### Quick boundary list

```text
-0.01 → error    0.00 → admin    0.01 → admin
 0.49 → admin    0.50 → peer     0.51 → peer
 0.89 → peer     0.90 → verified 0.91 → verified
 0.99 → verified 1.00 → verified 1.01 → error
```

---

## 5. Member 2 — Natya Vidhan Biswas: `canSubmitCheckIn`

### Module

Accepts a check-in only while the challenge is Live, before the deadline, and at least 6 hours after the previous check-in.

### Flow graph nodes

| Node | Lines | Statement |
|---:|---|---|
| 1 | 3 | Predicate: `state !== "LIVE"` |
| 2 | 4 | return `CHALLENGE_NOT_LIVE` |
| 3 | 6 | Predicate: `now > endAt` |
| 4 | 7 | return `DEADLINE_PASSED` |
| 5 | 9 | Predicate: `lastCheckInAt !== null` |
| 6 | 10–11 | Compute hours; predicate `hours < 6` |
| 7 | 12 | return `TOO_SOON` |
| 8 | 15 | return `ok` |
| 9 | 16 | exit |

### Complexity

```text
E = 12, N = 9  → V(G) = 12 − 9 + 2 = 5
P = 4 (nodes 1, 3, 5, 6) → V(G) = 4 + 1 = 5
Regions = 5
```

### Independent paths

| Path | Nodes | Condition |
|---|---|---|
| P1 | 1–2–9 | challenge not Live |
| P2 | 1–3–4–9 | Live, deadline passed |
| P3 | 1–3–5–8–9 | Live, in time, first check-in |
| P4 | 1–3–5–6–7–9 | Live, previous check-in under 6 h ago |
| P5 | 1–3–5–6–8–9 | Live, previous check-in 6 h or more ago |

### Path tests

| Test | Path | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| TC-N1 | P1 | state = ANNOUNCED | CHALLENGE_NOT_LIVE | CHALLENGE_NOT_LIVE | Pass |
| TC-N2 | P2 | LIVE, now = deadline + 1 h | DEADLINE_PASSED | DEADLINE_PASSED | Pass |
| TC-N3 | P3 | LIVE, before deadline, first check-in | ok | ok | Pass |
| TC-N4 | P4 | LIVE, before deadline, last check-in 2 h ago | TOO_SOON | TOO_SOON | Pass |
| TC-N5 | P5 | LIVE, before deadline, last check-in 8 h ago | ok | ok | Pass |

### Equivalence classes

| Input | Class | Type |
|---|---|---|
| state | S1: LIVE | Valid |
| state | S2: DRAFT/ANNOUNCED/ENDING/ARCHIVED | Invalid → CHALLENGE_NOT_LIVE |
| now | D1: now ≤ endAt | Valid |
| now | D2: now > endAt | Invalid → DEADLINE_PASSED |
| lastCheckInAt | G1: null | Valid |
| lastCheckInAt | G2: gap ≥ 6 h | Valid |
| lastCheckInAt | G3: 0 ≤ gap < 6 h | Invalid → TOO_SOON |

| Test | Classes | Input | Expected | Result |
|---|---|---|---|---|
| EP-N1 | S1, D1, G1 | LIVE, deadline tomorrow, first check-in | ok | Pass |
| EP-N2 | S1, D1, G2 | LIVE, deadline tomorrow, last 10 h ago | ok | Pass |
| EP-N3 | S2 (DRAFT) | state = DRAFT | CHALLENGE_NOT_LIVE | Pass |
| EP-N4 | S2 (ARCHIVED) | state = ARCHIVED | CHALLENGE_NOT_LIVE | Pass |
| EP-N5 | S1, D2 | LIVE, now = deadline + 2 h | DEADLINE_PASSED | Pass |
| EP-N6 | S1, D1, G3 | LIVE, last check-in 3 h ago | TOO_SOON | Pass |

### Boundary tests

Two boundaries: deadline (31 Oct 2026, 23:59 IST) by ±1 minute, and the 6-hour gap at 0 h, 5 h 59 m, 6 h 00 m, 6 h 01 m.

| Test | Input | Expected | Result |
|---|---|---|---|
| BV-N1 | deadline − 1 min, first check-in | ok | Pass |
| BV-N2 | deadline exactly, first check-in | ok | Pass |
| BV-N3 | deadline + 1 min, first check-in | DEADLINE_PASSED | Pass |
| BV-N4 | gap = 0 h 00 min | TOO_SOON | Pass |
| BV-N5 | gap = 5 h 59 min | TOO_SOON | Pass |
| BV-N6 | gap = 6 h 00 min | ok | Pass |
| BV-N7 | gap = 6 h 01 min | ok | Pass |

**Totals:** 5 path + 6 EP + 7 BVA = **18/18 pass**.

### Key boundary lesson

- `now = endAt` is **allowed** (`now > endAt` is false).
- `gap = 6 h` is **allowed** (`hours < 6` is false).

---

## 6. Member 3 — Sarthak Maurya: `tallyPeerVotes`

### Module

Counts peer votes; below quorum is pending; 3+ unanimous decide; any mix is split.

### Flow graph nodes

| Node | Lines | Statement |
|---:|---|---|
| 1 | 2–3 | approvals = 0; rejections = 0 |
| 2 | 4 | Loop predicate: another vote? |
| 3 | 5 | Predicate: `vote.approve` |
| 4 | 6 | approvals++ |
| 5 | 8 | rejections++ |
| 6 | 11 | Predicate: total < QUORUM |
| 7 | 11 | return `pending` |
| 8 | 12 | Predicate: `rejections === 0` |
| 9 | 12 | return `verified` |
| 10 | 13 | Predicate: `approvals === 0` |
| 11 | 13 | return `rejected` |
| 12 | 14 | return `split` |
| 13 | 15 | exit |

### Complexity

```text
E = 17, N = 13 → V(G) = 17 − 13 + 2 = 6
P = 5 (nodes 2, 3, 6, 8, 10) → V(G) = 5 + 1 = 6
Regions = 6
```

### Independent paths

| Path | Nodes | Condition |
|---|---|---|
| P1 | 1–2–6–7–13 | no votes |
| P2 | 1–2–3–4–2–6–7–13 | one approve |
| P3 | 1–2–3–5–2–6–7–13 | one reject |
| P4 | 1–2–(3–4–2)×3–6–8–9–13 | three approvals |
| P5 | 1–2–(3–5–2)×3–6–8–10–11–13 | three rejections |
| P6 | 1–2–(3–4–2)×2–3–5–2–6–8–10–12–13 | two approvals, one rejection |

`(…)×n` means the loop body runs n times. P4–P6 need at least three iterations, because node 6 only takes its false branch once three votes are counted.

### Path tests

| Test | Path | Input | Expected | Result |
|---|---|---|---|---|
| TC-S1 | P1 | `[]` | pending | Pass |
| TC-S2 | P2 | `[A]` | pending | Pass |
| TC-S3 | P3 | `[R]` | pending | Pass |
| TC-S4 | P4 | `[A, A, A]` | verified | Pass |
| TC-S5 | P5 | `[R, R, R]` | rejected | Pass |
| TC-S6 | P6 | `[A, A, R]` | split | Pass |

### Equivalence classes

| Class | Description | Result |
|---|---|---|
| Q1 | fewer than 3 votes | pending |
| Q2 | 3 or more, all approve | verified |
| Q3 | 3 or more, all reject | rejected |
| Q4 | 3 or more, mixed | split |

There is no invalid class at run time: a non-list is rejected by the TypeScript compiler.

| Test | Class | Input | Expected | Result |
|---|---|---|---|---|
| EP-S1 | Q1 | `[A, R]` | pending | Pass |
| EP-S2 | Q2 | `[A, A, A, A]` | verified | Pass |
| EP-S3 | Q3 | `[R, R, R, R, R]` | rejected | Pass |
| EP-S4 | Q4 | `[A, R, R, A]` | split | Pass |

### Boundary tests

The boundary is the quorum size of **3 votes**.

| Test | Input | Expected | Result |
|---|---|---|---|
| BV-S1 | 0 votes | pending | Pass |
| BV-S2 | 1 vote `[A]` | pending | Pass |
| BV-S3 | 2 votes `[A, A]` | pending | Pass |
| BV-S4 | 3 votes `[A, A, A]` | verified | Pass |
| BV-S5 | 4 votes `[A, A, A, A]` | verified | Pass |
| BV-S6 | 2 votes `[R, R]` | pending | Pass |
| BV-S7 | 3 votes `[R, R, R]` | rejected | Pass |
| BV-S8 | 3 votes `[A, A, R]` | split | Pass |

**Totals:** 6 path + 4 EP + 8 BVA = **18/18 pass**.

---

## 7. Member 4 — Sehej Arora: `levelForXp`

### Module

Converts total XP into a level. Level L needs `floor(100 × L^1.5)` XP. Level 2 starts at 282, Level 3 at 519, Level 100 at 100,000. The loop climbs until the next threshold is out of reach.

### Flow graph nodes

| Node | Lines | Statement |
|---:|---|---|
| 1 | 2 | Predicate: xp not a whole number |
| 2 | 3 | throw TypeError |
| 3 | 5 | Predicate: xp < 0 |
| 4 | 6 | throw RangeError |
| 5 | 8 | level = 1 |
| 6 | 9 | Loop predicate: level < MAX_LEVEL |
| 7 | 10 | Predicate: xp < xpForLevel(level + 1) |
| 8 | 11 | break |
| 9 | 13 | level++ |
| 10 | 15 | return level |
| 11 | 16 | exit |

### Complexity

```text
E = 14, N = 11 → V(G) = 14 − 11 + 2 = 5
P = 4 (nodes 1, 3, 6, 7) → V(G) = 4 + 1 = 5
Regions = 5
```

### Independent paths

| Path | Nodes | Condition |
|---|---|---|
| P1 | 1–2–11 | xp is not a whole number |
| P2 | 1–3–4–11 | xp is negative |
| P3 | 1–3–5–6–7–8–10–11 | xp below Level 2 threshold |
| P4 | 1–3–5–6–7–9–6–7–8–10–11 | xp reaches Level 2 only |
| P5 | 1–3–5–6–(7–9–6)×99–10–11 | xp reaches maximum level |

`(…)×99` means the loop body runs 99 times, raising level from 1 to 100, after which node 6 is false.

### Path tests

| Test | Path | Input | Expected | Result |
|---|---|---|---|---|
| TC-H1 | P1 | `12.5` | TypeError | Pass |
| TC-H2 | P2 | `−10` | RangeError | Pass |
| TC-H3 | P3 | `100` | 1 | Pass |
| TC-H4 | P4 | `300` | 2 | Pass |
| TC-H5 | P5 | `150000` | 100 | Pass |

### Equivalence classes

| Class | Description | Result |
|---|---|---|
| X1 | not a whole number | TypeError |
| X2 | xp < 0 | RangeError |
| X3 | 0 ≤ xp < 282 | Level 1 |
| X4 | 282 ≤ xp < 100,000 | Level 2–99 |
| X5 | xp ≥ 100,000 | Level 100 |

| Test | Class | Input | Expected | Result |
|---|---|---|---|---|
| EP-H1 | X1 | `40.75` | TypeError | Pass |
| EP-H2 | X2 | `−250` | RangeError | Pass |
| EP-H3 | X3 | `150` | 1 | Pass |
| EP-H4 | X4 | `5000` | 13 | Pass |
| EP-H5 | X5 | `250000` | 100 | Pass |

### Boundary tests

Boundaries: 0, 282, 519, 100,000.

| Test | Input | Expected | Result |
|---|---|---|---|
| BV-H1 | `−1` | RangeError | Pass |
| BV-H2 | `0` | 1 | Pass |
| BV-H3 | `1` | 1 | Pass |
| BV-H4 | `281` | 1 | Pass |
| BV-H5 | `282` | 2 | Pass |
| BV-H6 | `283` | 2 | Pass |
| BV-H7 | `518` | 2 | Pass |
| BV-H8 | `519` | 3 | Pass |
| BV-H9 | `99,999` | 99 | Pass |
| BV-H10 | `100,000` | 100 | Pass |
| BV-H11 | `100,001` | 100 | Pass |

**Totals:** 5 path + 5 EP + 11 BVA = **21/21 pass**.

---

## 8. Test summary and the 84 total

| Member | Module | V(G) | Path | EP | BVA | Passed |
|---|---|---:|---:|---:|---:|---|
| **Vansh Garg** | **routeSubmission** | **6** | **6** | **6** | **12** | **24/24** |
| Natya Vidhan Biswas | canSubmitCheckIn | 5 | 5 | 6 | 7 | 18/18 |
| Sarthak Maurya | tallyPeerVotes | 6 | 6 | 4 | 8 | 18/18 |
| Sehej Arora | levelForXp | 5 | 5 | 5 | 11 | 21/21 |

```text
Member tests: 24 + 18 + 18 + 21 = 81
Core tests (lifecycle + posting gate): 3
Total: 84
All 84 pass.
```

### Traceability

| Requirement | Module | Tested by |
|---|---|---|
| FR-4.4 Route by confidence | `routeSubmission` | Vansh Garg |
| FR-2.4 Deadline and FR-4.1 check-in limit | `canSubmitCheckIn` | Natya Vidhan Biswas |
| FR-4.5 Peer quorum | `tallyPeerVotes` | Sarthak Maurya |
| FR-5.2 Levels from XP | `levelForXp` | Sehej Arora |
| FR-2.2 Lifecycle, FR-3.1 Liveness | `transition`, `stateAt`, `canPost` | core tests |

### Why 84 and not 81?

The four members cover 81 tests. Three further tests cover the lifecycle and posting gate, which are core modules not assigned to a single member. `81 + 3 = 84`.

---

## 9. What “pass” means

A test passes when the **actual output equals the expected output**. For thrown errors, the expected and actual are both the error type (`RangeError` / `TypeError`). The report’s Actual column comes from execution, so it is evidence, not a claim.

### Why test the error cases?

Because an error is part of the contract. If `routeSubmission(1.3, false)` silently returned `verified`, the system would accept corrupt AI output. The test asserts that the function fails loudly.

---

## 10. Testing viva questions

**Q1. What is white-box testing?**
Testing based on internal structure — paths, branches, statements. Here, basis-path testing.

**Q2. What is black-box testing?**
Testing from the specification without looking at internals. Here, EP and BVA.

**Q3. Why use both?**
White-box covers code paths but can miss missing requirements; black-box covers behaviour but can miss dead or untested code.

**Q4. What is cyclomatic complexity?**
The number of linearly independent paths through a flow graph; computed as E − N + 2, P + 1, or number of regions.

**Q5. What is a basis set of paths?**
A set of linearly independent paths such that every edge/statement can be exercised by combining them. V(G) is the size of that set.

**Q6. What is an independent path?**
A path that adds at least one edge not covered by earlier paths.

**Q7. Why is V(G) = 6 enough tests for your module?**
Six basis paths cover all statements and branches; additional tests come from black-box methods for boundaries and classes.

**Q8. What is equivalence partitioning?**
Divide the input domain into classes treated identically; one representative per class.

**Q9. What is boundary value analysis?**
Test values just below, on and just above boundaries, where off-by-one defects concentrate.

**Q10. Why are boundaries 0, 0.50, 0.90, 1?**
0 and 1 are the valid domain limits; 0.50 and 0.90 are the routing thresholds.

**Q11. Why test 0.89 and 0.91?**
To prove the threshold is exclusive below and inclusive at the boundary; an off-by-one would show up.

**Q12. What is the most important boundary in `canSubmitCheckIn`?**
The deadline (`now = endAt` allowed, `+1 min` rejected) and the 6-hour gap (`6 h` allowed, `5 h 59 m` rejected).

**Q13. What is the quorum boundary?**
3 votes: 2 → pending, 3 → verified/rejected/split.

**Q14. Why does `levelForXp` test 281, 282, 283?**
282 is the Level 2 threshold; the neighbours prove the comparison is exact.

**Q15. How were tests executed?**
`npm test` with Node’s built-in test runner (`node:test` + `node:assert`), 84 tests, all pass.

**Q16. What is the difference between a test case and a test path?**
A path is a route through the flow graph; a test case supplies inputs and expected output to execute that path.

**Q17. What is statement coverage?**
The percentage of statements executed. Six basis paths cover every statement in `routeSubmission`.

**Q18. What is branch coverage?**
The percentage of decision outcomes exercised. Basis paths cover every true/false branch.

**Q19. Does 100% coverage prove correctness?**
No. It proves the code was executed, not that the specification is right or that all input combinations are handled.

**Q20. What is a limitation of your tests?**
They test the module in isolation with representative values; they do not prove integration behaviour, performance, or AI accuracy.

**Q21. Why are the functions pure, from a testing perspective?**
No mocks, no clock, no database; deterministic inputs and outputs make tests fast and reliable.

**Q22. What is a regression risk after changing a threshold?**
Existing boundary tests would fail, which is desirable: they pin the contract.

**Q23. Why are actual outputs recorded?**
To show execution evidence rather than predicted behaviour.

**Q24. How many tests does the project have in total?**
84; 81 from the four members plus 3 core tests.

**Q25. Which requirement does your test suite trace to?**
FR-4.4, and the peer branch connects to FR-4.5.

---

## 11. One-minute testing answer

> “We combined white-box and black-box testing. For my module I drew a 12-node, 16-edge flow graph; V(G) is 6 by edges, predicates and regions. I listed six independent paths and ran one test per path. Then I used equivalence partitioning with five confidence classes and two fraud classes, and boundary value analysis around 0, 0.50, 0.90 and 1. That gave 6 plus 6 plus 12 — 24 tests, all passing. Across the team, 81 member tests plus 3 core tests make 84, all executed with Node’s test runner.”

---

**Next:** [[09 Presentation Script]].
