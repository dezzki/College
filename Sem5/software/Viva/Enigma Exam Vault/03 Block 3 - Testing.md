---
title: Block 3 — Testing
tags: [enigma, viva, 3-hour, testing]
priority: 10
---

# Block 3 — Testing

> **Time: 25 minutes.** You need the vocabulary, the three V(G) calculations, the six paths, and the 24/84 totals. You do not need to memorise every other member’s table.

---

## 1. Why two kinds of testing?

| White-box | Black-box |
|---|---|
| You look inside the code | You look only at the specification |
| Tests paths, branches, statements | Tests inputs and outputs |
| Basis-path testing | Equivalence partitioning + boundary value analysis |

Why both? White-box can miss a missing requirement; black-box can miss untested code. Together they cover the inside and the outside.

---

## 2. What is a flow graph?

A map of the function:

- **Node** = one statement or one simple condition.
- **Edge** = an arrow showing what can run next.

Your graph: **12 nodes, 16 edges**.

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

**Predicates:** 1, 2, 4, 6, 8 — five.

---

## 3. Cyclomatic complexity

Three methods:

```text
1. E − N + 2 = 16 − 12 + 2 = 6
2. P + 1     = 5 + 1       = 6
3. regions   = 6
```

So **V(G) = 6**.

### What it means

Six linearly independent paths form a basis set. Six tests cover every statement and every branch.

### What it does **not** mean

- It is not 6 predicates; there are 5.
- It is not a quality score; it counts decisions.
- It is not “6 tests prove correctness”; they prove coverage, not perfect behaviour.

---

## 4. The six paths

| Path | Nodes | Situation |
|---|---|---|
| P1 | 1–3–12 | confidence below 0 |
| P2 | 1–2–3–12 | confidence above 1 |
| P3 | 1–2–4–5–11–12 | fraud |
| P4 | 1–2–4–6–7–11–12 | ≥ 0.90 |
| P5 | 1–2–4–6–8–9–11–12 | 0.50–0.89 |
| P6 | 1–2–4–6–8–10–11–12 | < 0.50 |

P1 skips node 2 because `||` short-circuits.

---

## 5. Path tests (6)

| Test | Input | Expected |
|---|---|---|
| TC-V1 | −0.20, false | RangeError |
| TC-V2 | 1.30, false | RangeError |
| TC-V3 | 0.95, true | pending_admin |
| TC-V4 | 0.95, false | verified |
| TC-V5 | 0.70, false | pending_peer |
| TC-V6 | 0.30, false | pending_admin |

---

## 6. Equivalence partitioning

Divide inputs into classes that behave the same; test one representative per class.

**Confidence:**

- C1: < 0 → error
- C2: 0 to < 0.50 → admin
- C3: 0.50 to < 0.90 → peer
- C4: 0.90 to 1 → verified
- C5: > 1 → error

**Fraud:**

- F1: true → admin
- F2: false → route by confidence

| Test | Input | Expected |
|---|---|---|
| EP-V1 | −0.50, false | RangeError |
| EP-V2 | 0.25, false | pending_admin |
| EP-V3 | 0.70, false | pending_peer |
| EP-V4 | 0.95, false | verified |
| EP-V5 | 1.50, false | RangeError |
| EP-V6 | 0.70, true | pending_admin |

EP-V6 is the proof that fraud overrides confidence.

---

## 7. Boundary value analysis

Test just below, exactly on, and just above each boundary.

| Test | Input | Expected |
|---|---|---|
| BV-V1 | −0.01 | RangeError |
| BV-V2 | 0.00 | pending_admin |
| BV-V3 | 0.01 | pending_admin |
| BV-V4 | 0.49 | pending_admin |
| **BV-V5** | **0.50** | **pending_peer** |
| BV-V6 | 0.51 | pending_peer |
| BV-V7 | 0.89 | pending_peer |
| **BV-V8** | **0.90** | **verified** |
| BV-V9 | 0.91 | verified |
| BV-V10 | 0.99 | verified |
| BV-V11 | 1.00 | verified |
| BV-V12 | 1.01 | RangeError |

The three rows that win marks: **0.50 → peer**, **0.90 → verified**, **1.01 → error**.

---

## 8. The totals

```text
6 path + 6 EP + 12 BVA = 24 tests
24 / 24 passed
```

Across the team:

| Member | Module | V(G) | Tests |
|---|---|---:|---:|
| **Vansh Garg** | **routeSubmission** | **6** | **24** |
| Natya Vidhan Biswas | canSubmitCheckIn | 5 | 18 |
| Sarthak Maurya | tallyPeerVotes | 6 | 18 |
| Sehej Arora | levelForXp | 5 | 21 |

Member total = **81**. Plus **3 core tests** for lifecycle/posting = **84**. All pass.

---

## 9. What the other modules do — one line each

- `canSubmitCheckIn`: Live + before deadline + 6-hour gap.
- `tallyPeerVotes`: 3 agreeing votes; split → admin.
- `levelForXp`: XP ≈ 100 × L^1.5, max level 100.
- `canPost`: liveness rule.
- `transition` / `stateAt`: lifecycle.

---

## 10. Questions you may be asked

**Q1. What is white-box testing?**
Testing based on internal structure — paths, branches, statements.

**Q2. What is black-box testing?**
Testing from the specification only, using EP and BVA.

**Q3. What is cyclomatic complexity?**
The number of independent paths through a flow graph.

**Q4. How did you calculate V(G)?**
`16 − 12 + 2`, `5 + 1`, or six regions.

**Q5. What is a basis path?**
A path that adds at least one new edge not covered by earlier paths.

**Q6. Why 24 tests?**
Six paths plus six equivalence classes plus twelve boundary values.

**Q7. Why test 0.89 and 0.91?**
To prove the threshold is exclusive below and inclusive at the boundary.

**Q8. Why test 1.01?**
To prove values above 1 are rejected, not verified.

**Q9. How many tests in the project?**
84, all pass. 81 from members plus 3 core tests.

**Q10. Does 100% coverage prove correctness?**
No. It proves execution, not that the specification is right.

---

## 11. Say this aloud

> “For white-box testing I drew a 12-node, 16-edge flow graph. Five predicates give V(G) = 6, and edges and regions agree. I listed six independent paths and ran one test per path. Then black-box: five confidence classes plus two fraud classes, and twelve boundary tests around 0, 0.50, 0.90 and 1. That is 24 tests, all passing. The project total is 84, all green.”

**Next:** [[04 Block 4 - Script and Viva]].
