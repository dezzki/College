---
title: Block 5 — Drills and Rapid Revision
tags: [enigma, viva, 3-hour, drills, revision]
priority: 10
---

# Block 5 — Drills and Rapid Revision

> **Time: 25 minutes.** Do not read the answers first. Write or say, then check.

---

## Drill 1 — Write the function (8 min)

On paper, write:

- the signature;
- the range check;
- the fraud branch;
- the two thresholds;
- the fallback;
- the return.

### Target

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

**Pass:** structure correct without looking.

---

## Drill 2 — Decision table (4 min)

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

---

## Drill 3 — Number line (2 min)

Draw and label:

```text
0.00        0.50              0.90          1.00
  |-----------|-----------------|-------------|
   pending_admin   pending_peer     verified
```

Say: “Below 0.50 admin; 0.50 to below 0.90 peer; 0.90 to 1 verified; fraud overrides; outside 0 to 1 error.”

---

## Drill 4 — Nodes (5 min)

List nodes 1–12.

<details>
<summary>Answers</summary>

1 confidence < 0; 2 confidence > 1; 3 throw; 4 declare route/fraud; 5 admin; 6 >= 0.90; 7 verified; 8 >= 0.50; 9 peer; 10 admin; 11 return; 12 exit.

</details>

Predicates: **1, 2, 4, 6, 8**.

---

## Drill 5 — V(G) (3 min)

```text
E − N + 2 = ___ − ___ + 2 = ___
P + 1     = ___ + 1       = ___
regions   = ___
```

<details>
<summary>Answers</summary>

`16 − 12 + 2 = 6`; `5 + 1 = 6`; `6`.

</details>

---

## Drill 6 — Paths (5 min)

Write P1–P6.

<details>
<summary>Answers</summary>

P1 1–3–12
P2 1–2–3–12
P3 1–2–4–5–11–12
P4 1–2–4–6–7–11–12
P5 1–2–4–6–8–9–11–12
P6 1–2–4–6–8–10–11–12

</details>

---

## Drill 7 — Boundaries (5 min)

Write the 12 inputs and outputs.

<details>
<summary>Answers</summary>

−0.01 error; 0.00 admin; 0.01 admin; 0.49 admin; 0.50 peer; 0.51 peer; 0.89 peer; 0.90 verified; 0.91 verified; 0.99 verified; 1.00 verified; 1.01 error.

</details>

---

## Drill 8 — Totals (2 min)

```text
Path ___
EP ___
BVA ___
Mine ___
Project ___
```

<details>
<summary>Answers</summary>

6, 6, 12, 24, 84.

</details>

---

## Rapid numbers

| Prompt | Answer |
|---|---|
| Auto-verify | 0.90 |
| Peer | 0.50 |
| Check-in gap | 6 h |
| Quorum | 3 votes |
| Peer level | 3+ |
| Peer timeout | 24 h |
| Admin target | 72 h |
| AI target | 30 s |
| V(G) | 6 |
| E, N | 16, 12 |
| Predicates | 5 |
| Your tests | 24 |
| Project tests | 84 |
| Lifecycle states | 5 |
| DFD stores | 5 |
| Level 1 processes | 4 |
| Verification sub-processes | 4 |
| Use cases | 9 |
| Human actors | 3 |
| System actors | 2 |
| MVP completion | 45% |
| Day-7 retention | 25% |
| AI precision / recall | 95% / 90% |
| AI cost | < $0.03 |
| Max level | 100 |
| Level 2 XP | 282 |
| Level 3 XP | 519 |
| Level 100 XP | 100,000 |

---

## Ten traps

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

## Final checklist

- [ ] I can write the function.
- [ ] I can state the routing table.
- [ ] I can draw the number line.
- [ ] I can list 12 nodes and 5 predicates.
- [ ] I can compute V(G) three ways.
- [ ] I can list six paths.
- [ ] I can state 12 boundary results.
- [ ] I can say 24/24 and 84/84.
- [ ] I can explain the pipeline in five stages.
- [ ] I can give the 2-minute script without notes.
- [ ] I can answer “why fraud first?” in one sentence.
- [ ] I can explain route vs verdict.

**Next:** [[06 Backup - Whole Report]] (only if time).
