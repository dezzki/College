---
title: Block 2 — Your Module
tags: [enigma, viva, 3-hour, module, fr-4.4]
priority: 10
---

# Block 2 — Your Module

> **Time: 45 minutes.** This is the block that earns the marks. Read it twice, then close it and write the function from memory.

**File:** `src/verification.ts`
**Requirement:** FR-4.4
**Function:** `routeSubmission`
**Result:** 24/24 tests, V(G) = 6

---

## 1. What the function does

After the AI reviews a check-in, it returns:

- a **confidence** score from 0 to 1;
- a **fraud flag** (true/false);
- an explanation.

Your function decides **where the submission goes next**:

|  Confidence | Fraud | Route           |
| ----------: | :---: | --------------- |
|   0.90–1.00 | false | `verified`      |
|   0.50–0.89 | false | `pending_peer`  |
|   0.00–0.49 | false | `pending_admin` |
|   any valid | true  | `pending_admin` |
| outside 0–1 |  any  | `RangeError`    |

---

## 2. The code

```ts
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

Constants and type:

```ts
export const AUTO_VERIFY = 0.9;
export const PEER_REVIEW = 0.5;

export type Route = "verified" | "pending_peer" | "pending_admin";
```

---

## 3. Line by line

### `export function routeSubmission(confidence: number, fraudFlag: boolean): Route`

- `export` makes it available to other files.
- `confidence: number` — a number from 0 to 1.
- `fraudFlag: boolean` — true or false.
- `: Route` — it promises to return one of three strings.

### `if (confidence < 0 || confidence > 1)`

`||` means “or”. If confidence is below 0 **or** above 1, the input is invalid.

### `throw new RangeError(...)`

Stop and report an error. Do not guess a route. `RangeError` is right because the **type** is correct (a number) but the **value** is outside the allowed range.

### `let route: Route;`

Create a variable to hold the answer. The type ensures only the three allowed labels can be assigned.

### `if (fraudFlag)`

If the fraud alarm is on, go to admin. This is checked **before** confidence.

### `else if (confidence >= AUTO_VERIFY)`

Only reached if fraud is false. `>= 0.90` means 0.90 itself counts.

### `else if (confidence >= PEER_REVIEW)`

Only reached if confidence is below 0.90. So this covers 0.50 up to 0.899…

### `else`

Everything left is below 0.50 → admin.

### `return route;`

Give the answer back.

---

## 4. Why this order?

1. **Validate** — never route corrupt data.
2. **Fraud** — safety overrides confidence.
3. **Auto-verify** — highest threshold first.
4. **Peer** — middle band.
5. **Admin** — residual low-confidence band.

If fraud were checked after confidence, a 0.99 fraudulent submission could be auto-verified. That is the key design decision.

---

## 5. The number line

```text
0.00        0.50              0.90          1.00
  |-----------|-----------------|-------------|
   pending_admin   pending_peer     verified
```

- `0.50` is the **first** peer value.
- `0.90` is the **first** verified value.
- `0.00` is valid but admin.
- `1.00` is valid and verified.

### Tricky cases

| Input | Answer | Why |
|---|---|---|
| `(0.90, false)` | `verified` | `>=` includes the boundary |
| `(0.50, false)` | `pending_peer` | `>=` includes the boundary |
| `(0.89, false)` | `pending_peer` | still below 0.90 |
| `(0.49, false)` | `pending_admin` | below 0.50 |
| `(0.99, true)` | `pending_admin` | fraud wins |
| `(1.01, false)` | `RangeError` | outside valid range |
| `(-0.01, true)` | `RangeError` | validation runs first |
| `(0.00, false)` | `pending_admin` | valid but no confidence |
| `(1.00, false)` | `verified` | valid maximum |

---

## 6. Flow graph

12 nodes, 16 edges.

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

### Node table

| Node | Line | Meaning |
|---:|---|---|
| 1 | 2 | confidence < 0? |
| 2 | 2 | confidence > 1? |
| 3 | 3 | throw RangeError |
| 4 | 5–6 | declare route; fraud? |
| 5 | 7 | route = admin |
| 6 | 8 | confidence >= 0.90? |
| 7 | 9 | route = verified |
| 8 | 10 | confidence >= 0.50? |
| 9 | 11 | route = peer |
| 10 | 13 | route = admin |
| 11 | 15 | return route |
| 12 | 16 | exit |

**Predicates:** 1, 2, 4, 6, 8 — five.

---

## 7. Cyclomatic complexity

Three ways, all 6:

```text
E − N + 2 = 16 − 12 + 2 = 6
P + 1     = 5 + 1       = 6
regions   = 6
```

**Regions:**

- R1: 1–2–3
- R2: 4–5–11–7–6
- R3: 6–7–11–9–8
- R4: 8–9–11–10
- R5: 2–3–12–11–5–4
- R6: outer

**Meaning:** at most six linearly independent paths form a basis set, so six tests cover every statement and branch.

---

## 8. The six paths

| Path | Nodes | Situation |
|---|---|---|
| P1 | 1–3–12 | confidence below 0 |
| P2 | 1–2–3–12 | confidence above 1 |
| P3 | 1–2–4–5–11–12 | fraud |
| P4 | 1–2–4–6–7–11–12 | ≥ 0.90 |
| P5 | 1–2–4–6–8–9–11–12 | 0.50–0.89 |
| P6 | 1–2–4–6–8–10–11–12 | < 0.50 |

Why does P1 skip node 2? Because `||` short-circuits: if `confidence < 0` is true, the second condition is not evaluated.

---

## 9. The 24 tests

### Path tests (6)

| Test | Input | Expected |
|---|---|---|
| TC-V1 | −0.20, false | RangeError |
| TC-V2 | 1.30, false | RangeError |
| TC-V3 | 0.95, true | pending_admin |
| TC-V4 | 0.95, false | verified |
| TC-V5 | 0.70, false | pending_peer |
| TC-V6 | 0.30, false | pending_admin |

### Equivalence partitioning (6)

Classes:

- C1: < 0 → error
- C2: 0 to < 0.50 → admin
- C3: 0.50 to < 0.90 → peer
- C4: 0.90 to 1 → verified
- C5: > 1 → error
- F1: fraud true → admin
- F2: fraud false → route by confidence

| Test | Input | Expected |
|---|---|---|
| EP-V1 | −0.50, false | RangeError |
| EP-V2 | 0.25, false | pending_admin |
| EP-V3 | 0.70, false | pending_peer |
| EP-V4 | 0.95, false | verified |
| EP-V5 | 1.50, false | RangeError |
| EP-V6 | 0.70, true | pending_admin |

### Boundary value analysis (12)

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

**Total:** 6 + 6 + 12 = **24**, all pass.

---

## 10. What I was thinking when I wrote it

Say this in first person; it sounds like ownership:

> “I started from the AI contract — confidence is 0 to 1 — so the first guard is the range check. I put fraud before confidence because a duplicate can score 0.99; safety must override the score. I used named constants so the code reads like FR-4.4. I kept it pure so I could test every path without a database. I tested the boundaries explicitly because off-by-one is the likely bug in a threshold function.”

---

## 11. Traps

| Do not say | Say instead |
|---|---|
| “0.90 goes to peer” | 0.90 is **verified** |
| “0.50 goes to admin” | 0.50 is **peer** |
| “Fraud is checked after confidence” | Fraud is **before** confidence |
| “It returns a verdict” | It returns a **route** |
| “V(G) = 5” | V(G) = **6**; predicates = 5 |
| “Low confidence is rejected” | It goes to **admin** |
| “24 tests total in the project” | 24 are **mine**; 84 total |

---

## 12. Ten questions — answer aloud

1. What does your module do?
2. What are its inputs and output?
3. What happens at 0.90?
4. What happens at 0.50?
5. What happens at 1.01?
6. What happens with fraud at 0.99?
7. Why is fraud checked first?
8. Why validate first?
9. What is V(G) and how did you get it?
10. How many tests and what kinds?

If you can answer all ten, you are ready for the module section.

---

## 13. One paragraph

> “`routeSubmission` implements FR-4.4. It validates confidence 0 to 1, sends fraud to admin, auto-verifies at least 0.90, sends 0.50 to 0.89 to peers, and below 0.50 to admin. It is pure, V(G) is 6, and 24 of 24 tests pass.”

**Next:** [[03 Block 3 - Testing]].
