---
title: Memory Drills
tags: [enigma, viva, drills, active-recall, priority-10]
priority: 10
---

# Memory Drills — do, don’t reread

> Reading creates familiarity, not recall. These drills force you to produce the answer. Do them in order. If you fail a drill, reread only the matching section of [[14 The Viva Bible - Zero to Ready]], then retry.

---

## Drill 1 — Write the function from memory (10 min)

Close everything. On paper, write the function signature, the validation, the fraud branch, the two thresholds, the fallback, and the return.

**Target:**

```ts
export function routeSubmission(confidence: number, fraudFlag: boolean): Route {
  if (confidence < 0 || confidence > 1) {
    throw new RangeError("confidence must be between 0 and 1");
  }
  let route: Route;
  if (fraudFlag) {
    route = "pending_admin";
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

**Pass condition:** you can write the structure without looking. Exact comments and spacing do not matter; the branches and order do.

---

## Drill 2 — The decision table (5 min)

Fill this in from memory:

| Confidence | Fraud | Result |
|---:|:---:|---|
| −0.20 | false | |
| 1.30 | false | |
| 0.95 | true | |
| 0.95 | false | |
| 0.90 | false | |
| 0.70 | false | |
| 0.50 | false | |
| 0.30 | false | |
| 0.00 | false | |
| 1.00 | false | |

<details>
<summary>Answers</summary>

RangeError, RangeError, pending_admin, verified, verified, pending_peer, pending_peer, pending_admin, pending_admin, verified.

</details>

**Pass condition:** 10/10, and you can say why 0.50 and 0.90 are inclusive.

---

## Drill 3 — The number line (2 min)

Draw this without looking:

```text
0.00        0.50              0.90          1.00
  |-----------|-----------------|-------------|
   pending_admin   pending_peer     verified
```

Then say aloud:

> “Below 0.50 is admin. From 0.50 to below 0.90 is peer. From 0.90 to 1 is verified. Fraud overrides all of it. Outside 0 to 1 is an error.”

**Pass condition:** correct labels and boundaries.

---

## Drill 4 — Flow graph nodes (10 min)

Without looking, list nodes 1–12 and what each is.

<details>
<summary>Answers</summary>

1. confidence < 0?
2. confidence > 1?
3. throw RangeError
4. declare route; fraud?
5. route = admin
6. confidence >= 0.90?
7. route = verified
8. confidence >= 0.50?
9. route = peer
10. route = admin
11. return route
12. exit

</details>

Then mark the predicates: **1, 2, 4, 6, 8**.

**Pass condition:** 12 nodes, 5 predicates.

---

## Drill 5 — V(G) three ways (5 min)

Write all three calculations:

```text
E − N + 2 = ___ − ___ + 2 = ___
P + 1     = ___ + 1       = ___
regions   = ___
```

<details>
<summary>Answers</summary>

`16 − 12 + 2 = 6`; `5 + 1 = 6`; `6`.

</details>

**Pass condition:** all three give 6 and you can name E, N and P.

---

## Drill 6 — The six paths (8 min)

Write P1–P6 as node sequences.

<details>
<summary>Answers</summary>

P1 1–3–12
P2 1–2–3–12
P3 1–2–4–5–11–12
P4 1–2–4–6–7–11–12
P5 1–2–4–6–8–9–11–12
P6 1–2–4–6–8–10–11–12

</details>

**Pass condition:** all six, in order, and you can explain why P1 skips node 2.

---

## Drill 7 — Boundary table (8 min)

Write the 12 boundary inputs and outputs.

<details>
<summary>Answers</summary>

−0.01 error; 0.00 admin; 0.01 admin; 0.49 admin; 0.50 peer; 0.51 peer; 0.89 peer; 0.90 verified; 0.91 verified; 0.99 verified; 1.00 verified; 1.01 error.

</details>

**Pass condition:** 12/12, especially 0.50, 0.90 and 1.01.

---

## Drill 8 — Test totals (3 min)

Fill in:

```text
Path tests: ___
EP tests: ___
BVA tests: ___
My total: ___
Project total: ___
```

<details>
<summary>Answers</summary>

6, 6, 12, 24, 84.

</details>

**Pass condition:** 5/5. Then say: “24 of 24 mine; 84 of 84 project.”

---

## Drill 9 — The pipeline (5 min)

Say the five stages in order:

```text
___ → ___ → ___ → ___ → ___
```

<details>
<summary>Answer</summary>

Screen → AI review → routeSubmission → peers/admin → XP.

</details>

Then answer: who votes? Level 3+, not the author. How many? Three agreeing. What if split? Admin. What if no quorum? Admin after 24 hours.

**Pass condition:** all five stages and three rules.

---

## Drill 10 — The report numbers (5 min)

Cover the right column and answer aloud:

| Prompt | Answer |
|---|---|
| Pages | 59 |
| Use cases | 9 |
| Human actors | 3 |
| System actors | 2 |
| Lifecycle states | 5 |
| Mobile tabs | 5 |
| DFD stores | 5 |
| Level 1 processes | 4 |
| Verification sub-processes | 4 |
| Modules | 6 |
| Project tests | 84 |
| Your tests | 24 |
| Check-in gap | 6 h |
| Peer quorum | 3 |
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

**Pass condition:** at least 20/26. The critical ones are 0.50, 0.90, 6 h, 3 votes, 24/24, 84, V(G) 6.

---

## Drill 11 — 60-second speech (5 min)

Set a timer. Say the 2-minute script from [[09 Presentation Script]], but stop at 60 seconds. If you finish early, add the testing detail. If you run over, cut the problem background.

**Pass condition:** fluent, no reading, correct thresholds, V(G), 24/24.

---

## Drill 12 — Mock questions (10 min)

Answer these aloud without notes:

1. What does your module do?
2. Why fraud before confidence?
3. What happens at 0.90?
4. What happens at 0.50?
5. What happens at 1.01?
6. What is V(G) and how did you get it?
7. Which nodes are predicates?
8. List the six paths.
9. How many tests and what kinds?
10. What is the difference between route and verdict?

**Pass condition:** 8/10 in under 4 minutes.

---

## Drill 13 — First-person ownership (5 min)

Say these without reading:

> “I started from the AI contract — confidence is 0 to 1 — so the first guard is the range check. I put fraud before confidence because a duplicate can score 0.99; safety must override the score. I used named constants so the code reads like FR-4.4. I kept it pure so I could test every path without a database. I tested the boundaries explicitly because off-by-one is the likely bug in a threshold function.”

**Pass condition:** you sound like you are explaining your own decisions, not reciting.

---

## Drill 14 — Whiteboard (3 min)

Draw the number line and code skeleton on paper. Then draw the 12-node flow graph if you can.

**Pass condition:** number line correct; code skeleton correct; flow graph roughly correct.

---

## The 3-hour drill schedule

| Time | Drills |
|---|---|
| 0:00–0:30 | 1, 2, 3 |
| 0:30–1:00 | 4, 5, 6 |
| 1:00–1:30 | 7, 8, 9 |
| 1:30–2:00 | 10, 11 |
| 2:00–2:30 | 12, 13 |
| 2:30–3:00 | 14 + full 2-minute speech twice |

If you only have 30 minutes: **Drills 1, 2, 3, 5, 8, 11**.

---

## Final self-check

- [ ] I can write the function from memory.
- [ ] I can state the routing table.
- [ ] I can draw the number line.
- [ ] I can list 12 nodes and 5 predicates.
- [ ] I can compute V(G) three ways.
- [ ] I can list six paths.
- [ ] I can state 12 boundary results.
- [ ] I can say 24/24 and 84/84.
- [ ] I can explain the pipeline in five stages.
- [ ] I can give the 2-minute speech without notes.
- [ ] I can answer “why fraud first?” in one sentence.
- [ ] I can explain route vs verdict.

If you tick 10 of 12, you are ready enough.
