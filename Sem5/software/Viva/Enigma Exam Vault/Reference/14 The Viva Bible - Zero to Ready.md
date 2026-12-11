---
title: The Viva Bible — Zero to Ready
tags: [enigma, viva, bible, beginner, priority-10]
priority: 10
---

# The Viva Bible — Zero to Ready

> **Read this if you know nothing.** It assumes no programming background and no memory of the report. By the end you will be able to explain the product, your code, your tests, and the rest of the 59 pages in simple language.

**Your situation:** viva tomorrow, 3 hours, blank. This note is the one to use. The other notes are reference; this is the teaching.

---

# Part 0 — How to use this note

## The 3-hour route

| Time | Do this |
|---|---|
| 0:00–0:15 | Part 1: the absolute basics |
| 0:15–0:45 | Part 2: what Enigma is |
| 0:45–1:15 | Part 3: the verification pipeline |
| 1:15–2:00 | Part 4: your code, line by line |
| 2:00–2:30 | Part 5: your testing |
| 2:30–2:45 | Part 6: the rest of the report |
| 2:45–3:00 | Part 7 + Part 8: say it aloud, answer questions |

If you have less time, do **Part 4 first**, then Part 3, then Part 7. Your module is 60–70% of the marks you can control.

## The one thing to understand

You are not memorising 59 pages. You are learning **one decision** deeply, then learning how it sits inside a product. Everything else is context.

---

# Part 1 — The absolute basics

## 1.1 What is a program?

A program is a list of instructions a computer follows. A **function** is a named block of instructions that does one job.

Example from daily life:

```text
function makeTea(sugar, milk):
    if sugar < 0: throw error
    if milk is true: add milk
    return tea
```

- **Input** = what you give the function (`sugar`, `milk`).
- **Output** = what it gives back (`tea`).
- **Parameter** = the name of an input inside the function.
- **Argument** = the actual value you pass, e.g. `2`.

Your function is exactly this shape:

```text
routeSubmission(confidence, fraudFlag) → route
```

It takes two inputs and returns one label.

## 1.2 What is TypeScript?

TypeScript is JavaScript with **types**. A type says what kind of value is allowed.

| Type | Meaning | Example |
|---|---|---|
| `number` | a number | `0.9`, `42`, `-0.2` |
| `boolean` | true or false | `true`, `false` |
| `string` | text | `"verified"` |
| union | one of a fixed set | `"verified" \| "pending_peer" \| "pending_admin"` |

Types stop mistakes early. If you try to pass `"hello"` where a number is expected, TypeScript complains before the program runs.

## 1.3 What is `return`?

`return` sends a value back to whoever called the function.

```ts
return route;
```

The caller receives `"verified"`, `"pending_peer"` or `"pending_admin"`.

## 1.4 What is `throw`?

`throw` stops the function and reports an error.

```ts
throw new RangeError("confidence must be between 0 and 1");
```

`RangeError` means: the **type** was right (a number), but the **value** was outside the allowed range.

## 1.5 What is a “pure function”?

A pure function:

- depends only on its inputs;
- does not read a database, clock, file or network;
- does not change anything outside itself.

Your function is pure. That is why it can be tested without a server.

## 1.6 What is “confidence”?

The AI looks at evidence and gives a score from **0 to 1**:

- `0.00` = no confidence;
- `0.50` = 50% confidence;
- `0.90` = 90% confidence;
- `1.00` = complete confidence.

Think of it as the AI’s certainty, not a percentage mark in an exam.

## 1.7 What is a “fraud flag”?

A true/false alarm raised by screening:

- duplicate image;
- tampered media;
- other suspicious evidence.

`fraudFlag = true` means “a human must look at this”.

## 1.8 What is a “route”?

A route is **where the submission goes next**:

| Route | Meaning |
|---|---|
| `verified` | accepted automatically; XP can be awarded |
| `pending_peer` | waiting for three Level 3+ members to vote |
| `pending_admin` | waiting for an administrator |

A route is not the final verdict. It is a queue label.

## 1.9 What is a “threshold”?

A cutoff. Here:

- `0.90` is the auto-verify cutoff;
- `0.50` is the peer-review cutoff.

“At least 0.90” means `>= 0.90`.

## 1.10 What is a “test”?

A test gives the function an input and checks the output.

```text
Input: confidence 0.95, fraud false
Expected: "verified"
Actual: "verified"
Result: pass
```

---

# Part 2 — What Enigma is, in plain English

## 2.1 The problem

Imagine a gym WhatsApp group. Someone posts:

> “I lost 2 kg this week.”

Everyone has to trust them. There is no proof, no deadline that actually closes, and the message gets buried under memes. Honest people lose motivation because cheaters are never challenged.

That is the **self-report problem**. The report identifies two more:

- **No-deadline problem:** goals are wishes; there is no moment when you pass or fail.
- **Engagement-without-distraction problem:** the features that keep the group active also pull it off-topic.

## 2.2 The product

**Enigma** is a mobile app where communities run **time-boxed challenges**:

> “Lose 5 kg in 30 days.”
> “Ship a Python project in 4 weeks.”

Members join, submit evidence at check-ins, and get a verdict. Evidence can be a photo, video, link, quiz or wearable data.

## 2.3 The four rules — memorise these

1. **Deadlines.** Every challenge moves through a fixed lifecycle:
   `Draft → Announced → Live → Ending → Archived`.
   The server decides the time, not the phone.

2. **Dual verification.** An AI reviews every check-in. High confidence is accepted; uncertain cases go to peers; suspicious or low-confidence cases go to an admin.

3. **Liveness rule.** Mission **Posts** are allowed only while a challenge is **Live**. **Stories** and **Notes** stay open all the time, so the community never goes silent.

4. **Progression.** Verified activity earns **XP**, levels, streaks and badges. Level 3 unlocks peer verification.

## 2.4 The lifecycle in one line

```text
Draft → Announced → Live → Ending → Archived
```

- **Draft:** admin is preparing.
- **Announced:** visible; people can join.
- **Live:** work happens; check-ins and mission posts allowed.
- **Ending:** closing window.
- **Archived:** finished, read-only.

## 2.5 The actors

| Actor | Who they are |
|---|---|
| **Member** | Joins challenges, submits proof, posts, earns XP |
| **Peer Verifier** | A Level 3+ member who votes on uncertain submissions |
| **Community Admin** | Runs challenges, reviews escalations, manages the community |
| **Identity Provider** | External system: Google login |
| **AI Verification Service** | External system: scores evidence |

Three human actors, two system actors.

## 2.6 The nine use cases

You do not need every flow, but know the names:

1. Sign up / log in
2. Join challenge
3. Submit check-in
4. Vote on peer queue
5. Review escalated submission
6. Post / Story / Note
7. View progress and leaderboard
8. Create and schedule challenge
9. Manage community

**Your module lives inside UC-03 Submit Check-in**, and feeds UC-04 (peers) and UC-05 (admin).

## 2.7 The two pilot communities

- **Hackathon A** — a college hackathon group.
- **Anytime Fitness** — a gym.

The MVP must run at least two full challenge cycles in both.

## 2.8 The success targets

- Challenge completion rate **≥ 45%**.
- Day-7 retention **≥ 25%**.

## 2.9 What is out of scope

Cash staking/payments, advertising, anonymous posting, dating, e-commerce.

Deferred: chat rooms, wearable integrations, marketplace.

## 2.10 Why existing apps do not solve it

| App | Strength | Missing |
|---|---|---|
| Duolingo / Habitica | Streaks and XP | Single-player |
| Strava | Device-verified activity | Fitness only |
| Reddit / Discord | Strong communities | Reward activity, not outcomes |

Enigma combines community + deadlines + verified proof.

---

# Part 3 — The verification pipeline

## 3.1 The big picture

```text
Member submits evidence
        ↓
1. Screen it
        ↓
2. AI reviews it
        ↓
3. Route it  ← YOUR MODULE
        ↓
4. Peers or admin decide
        ↓
5. XP and notification
```

## 3.2 Step 1 — Screening

Before the AI sees anything, the system checks:

- Is the challenge **Live**?
- Is it before the **deadline**?
- Has it been at least **6 hours** since the member’s last check-in?
- Does the **proof type** match the challenge?
- Is the media a **duplicate** (perceptual hash)?
- Strip **EXIF/GPS** metadata for privacy.

If the challenge is not Live → `CHALLENGE_NOT_LIVE`.
If late → `DEADLINE_PASSED`.
If under 6 hours → `TOO_SOON`.
If duplicate/tampered → `pending_admin`.

## 3.3 Step 2 — AI review

The AI returns:

- a verdict (`accept`, `needs_review`, `reject`);
- a **confidence** from 0 to 1;
- a short **explanation**;
- a model version.

Then your function decides the route.

## 3.4 Step 3 — Your routing table

| Confidence | Fraud | Route |
|---:|:---:|---|
| 0.90–1.00 | false | `verified` |
| 0.50–0.89 | false | `pending_peer` |
| 0.00–0.49 | false | `pending_admin` |
| any valid | true | `pending_admin` |
| outside 0–1 | any | `RangeError` |

## 3.5 Step 4 — Peers

- Only **Level 3+** members.
- They cannot vote on their own submission.
- **Three agreeing votes** decide:
  - all approve → `verified`;
  - all reject → `rejected`;
  - any mix → `split` → admin;
  - no quorum in **24 hours** → admin.
- Maximum **20 peer votes per day** per verifier.

## 3.6 Step 5 — Admin

The admin sees:

- the evidence;
- the AI verdict, confidence and explanation;
- the peer votes;
- the escalation reason.

They accept or reject with a note. The final verdict is recorded and audited. If fraud is confirmed, a strike is added.

## 3.7 Step 6 — XP

Only `verified` check-ins earn XP. XP sources:

| Action | XP |
|---|---:|
| Join | 10 |
| Verified check-in | 25 |
| Milestone | 50 |
| Completion | 200 |
| Correct peer vote | 5 |

## 3.8 The five statuses

```text
screening | pending_peer | pending_admin | verified | rejected
```

`verified` and `rejected` are final. The others are waiting states.

---

# Part 4 — Your module, line by line

## 4.1 The analogy

Imagine a hospital triage desk.

- **Confidence** = how sure the doctor is.
- **Fraud flag** = a red alarm saying “this patient may be faking”.
- **Your function** = the person at the desk deciding which room they go to.

Rules:

1. If the paperwork is invalid (confidence outside 0–1), stop and report an error.
2. If the red alarm is on, send to a senior doctor (admin) — even if the doctor is 99% sure.
3. If confidence is at least 90%, discharge automatically (verified).
4. If 50–89%, send to a panel of experienced nurses (peers).
5. Below 50%, send to the senior doctor (admin).

That is the entire module.

## 4.2 The code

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

Constants:

```ts
export const AUTO_VERIFY = 0.9;
export const PEER_REVIEW = 0.5;
```

Type:

```ts
export type Route = "verified" | "pending_peer" | "pending_admin";
```

## 4.3 What each line means

### `export function routeSubmission(...)`

“Export” makes the function available to other files. It takes two inputs and promises to return a `Route`.

### `if (confidence < 0 || confidence > 1)`

`||` means “or”. If confidence is below 0 **or** above 1, the input is invalid.

### `throw new RangeError(...)`

Stop and report an error. Do not guess a route.

### `let route: Route;`

Create a variable to hold the answer. `Route` means it can only be one of the three labels.

### `if (fraudFlag)`

If the alarm is on, go to admin. This is checked **before** confidence.

### `else if (confidence >= AUTO_VERIFY)`

Only reached if fraud is false. `>= 0.90` means 0.90 itself counts.

### `else if (confidence >= PEER_REVIEW)`

Only reached if confidence is below 0.90. So this covers 0.50 up to 0.899…

### `else`

Everything left is below 0.50 → admin.

### `return route;`

Give the answer back.

## 4.4 Why this order?

1. **Validate** — never route corrupt data.
2. **Fraud** — safety overrides confidence.
3. **Auto-verify** — highest threshold first.
4. **Peer** — middle band.
5. **Admin** — residual low-confidence band.

If fraud were checked after confidence, a 0.99 fraudulent submission could be auto-verified. That is the key design decision.

## 4.5 The decision table

| Confidence | Fraud | Result |
|---:|:---:|---|
| −0.20 | false | `RangeError` |
| 1.30 | false | `RangeError` |
| 0.95 | true | `pending_admin` |
| 0.95 | false | `verified` |
| **0.90** | false | **`verified`** |
| 0.70 | false | `pending_peer` |
| **0.50** | false | **`pending_peer`** |
| 0.30 | false | `pending_admin` |
| 0.00 | false | `pending_admin` |
| 1.00 | false | `verified` |

## 4.6 The number line

```text
0.00        0.50              0.90          1.00
  |-----------|-----------------|-------------|
   pending_admin   pending_peer     verified
```

- `0.50` is the **first** peer value.
- `0.90` is the **first** verified value.
- `0.00` is valid but admin.
- `1.00` is valid and verified.

## 4.7 What I was thinking when I wrote it

Say this in first person; it sounds like ownership, not recitation:

> “I started with the AI contract: confidence is always 0 to 1. So the first thing I wrote was the range check, because if the AI ever returns 1.3 or −0.2, I want the system to fail loudly rather than route bad data.
>
> Then I handled fraud. I deliberately put it before the confidence checks because fraud is not a confidence problem. A duplicated image can score 0.99. If I checked confidence first, that submission would be auto-verified and the anti-cheat flag would be wasted. So fraud always goes to admin.
>
> After that the thresholds are just FR-4.4: at least 0.90 verified, at least 0.50 peer, otherwise admin. I used `>=` because the SRS says 0.90 and 0.50 are included in the upper bands. I declared the route once and returned it once, so there is a single exit. The whole function is pure — two scalars in, one label out — which is why I could test it exhaustively without a database or a clock.”

## 4.8 Tricky cases

| Case | Answer | Why |
|---|---|---|
| `(0.90, false)` | verified | `>=` includes the boundary |
| `(0.50, false)` | peer | `>=` includes the boundary |
| `(0.89, false)` | peer | still below 0.90 |
| `(0.49, false)` | admin | below 0.50 |
| `(0.99, true)` | admin | fraud wins |
| `(1.01, false)` | RangeError | outside valid range |
| `(-0.01, true)` | RangeError | validation runs first |
| `(0.00, false)` | admin | valid but no confidence |
| `(1.00, false)` | verified | valid maximum |

## 4.9 What your function does **not** do

- It does not call the AI.
- It does not read the database.
- It does not read the clock.
- It does not decide the final verdict.
- It does not award XP.

It only chooses the next queue. This is **high cohesion**.

---

# Part 5 — Testing, from zero

## 5.1 Why test?

A function can look right and still be wrong at a boundary. Testing gives evidence.

Two approaches:

- **White-box:** look inside the code; test the paths.
- **Black-box:** look only at the specification; test inputs and outputs.

## 5.2 What is a flow graph?

A flow graph is a map of the function:

- **Node** = one statement or one simple condition.
- **Edge** = an arrow showing what can run next.

Your graph has **12 nodes** and **16 edges**.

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

**Predicates:** 1, 2, 4, 6, 8. That is **5**.

## 5.3 What is cyclomatic complexity?

It is the number of independent paths through the graph. Three ways to compute it:

```text
1. E − N + 2 = 16 − 12 + 2 = 6
2. P + 1     = 5 + 1       = 6
3. regions   = 6
```

So **V(G) = 6**.

It does **not** mean 6 predicates. It means 6 independent paths.

### The six regions

- R1: 1–2–3
- R2: 4–5–11–7–6
- R3: 6–7–11–9–8
- R4: 8–9–11–10
- R5: 2–3–12–11–5–4
- R6: outer

## 5.4 The six independent paths

| Path | Nodes | Situation |
|---|---|---|
| P1 | 1–3–12 | confidence below 0 |
| P2 | 1–2–3–12 | confidence above 1 |
| P3 | 1–2–4–5–11–12 | fraud |
| P4 | 1–2–4–6–7–11–12 | ≥ 0.90 |
| P5 | 1–2–4–6–8–9–11–12 | 0.50–0.89 |
| P6 | 1–2–4–6–8–10–11–12 | < 0.50 |

Why does P1 skip node 2? Because `||` short-circuits: if the first condition is true, the second is never checked.

## 5.5 Path tests (6)

| Test | Input | Expected |
|---|---|---|
| TC-V1 | −0.20, false | RangeError |
| TC-V2 | 1.30, false | RangeError |
| TC-V3 | 0.95, true | pending_admin |
| TC-V4 | 0.95, false | verified |
| TC-V5 | 0.70, false | pending_peer |
| TC-V6 | 0.30, false | pending_admin |

## 5.6 Equivalence partitioning (6)

Divide inputs into groups that behave the same; test one from each.

**Confidence classes:**

- C1: < 0 → error
- C2: 0 to < 0.50 → admin
- C3: 0.50 to < 0.90 → peer
- C4: 0.90 to 1 → verified
- C5: > 1 → error

**Fraud classes:**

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

## 5.7 Boundary value analysis (12)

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

## 5.8 The totals

```text
6 path + 6 EP + 12 BVA = 24 tests
24 / 24 passed
```

Across the team:

| Member | Module | V(G) | Tests |
|---|---|---:|---:|
| Vansh Garg | routeSubmission | 6 | 24 |
| Natya Vidhan Biswas | canSubmitCheckIn | 5 | 18 |
| Sarthak Maurya | tallyPeerVotes | 6 | 18 |
| Sehej Arora | levelForXp | 5 | 21 |

Member total = **81**. Plus **3 core tests** for lifecycle/posting = **84**. All pass.

## 5.9 What to say if asked to prove it

> “I can show the node table, the three V(G) calculations, the six paths, and the 24 executed test cases. The Actual column in the report comes from running `npm test`, not from prediction. The project total is 84 passing tests.”

---

# Part 6 — The rest of the report in 15 minutes

## 6.1 SRS

The SRS follows **IEEE 830**. It contains:

- overall description;
- external interfaces;
- functional requirements FR-1 to FR-5;
- performance requirements;
- design constraints;
- DFDs;
- data dictionary.

**P0** = required for MVP. **P1** = planned for v1. Only FR-1.3 (export/delete) and FR-4.8 (appeal) are P1.

## 6.2 The functional requirement groups

| Group | Topic |
|---|---|
| FR-1 | Accounts and authentication |
| FR-2 | Communities and challenges |
| FR-3 | Content and liveness |
| FR-4 | Verification |
| FR-5 | Progression and notifications |

**Your requirement is FR-4.4.**

## 6.3 Performance targets

| Target | Number |
|---|---|
| App launch | < 2.5 s |
| Feed load | < 1 s p95 |
| AI verdict | ≤ 30 s |
| Peer verdict | ≤ 24 h |
| Admin review | ≤ 72 h |
| MVP concurrency | 1,000 users |
| Availability | 99.9% while Live |
| AI precision | ≥ 95% |
| AI recall | ≥ 90% |
| AI cost | < $0.03/check-in |

## 6.4 DFDs

Two sets:

- **Problem domain:** the manual WhatsApp process. Five steps: announce, enrol, report, review, declare. Three informal stores: notices, participant list, progress log. This exposes self-report, no deadline and distraction.
- **Solution domain:** Enigma. Four Level 1 processes and five stores.

### Solution Level 1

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

### Balancing

A child DFD is **balanced** when its inputs and outputs exactly match the parent bubble. All decompositions in the report are balanced.

## 6.5 Data dictionary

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

## 6.6 Design

- **Structured / function-oriented design.**
- DFDs → structure charts.
- Level 1 = **transaction analysis** (dispatch by request type).
- Process 3.0 = **transform analysis** (input → transform → output).
- **High cohesion, low coupling.**
- Six modules, all pure and data-coupled.

Structure chart arrows:

- open circle = data couple;
- filled circle = control flag.

## 6.7 Data design

DFD stores become PostgreSQL tables:

`users`, `challenges`, `participants`, `submissions`, `peer_votes`, `posts`, `xp_events`.

Verdicts, votes and XP events are **append-only**. The composite key `(submission_id, verifier_id)` prevents double voting.

## 6.8 Scheduling

Iterative process model. Week 1 starts **3 August 2026**. Fourteen activities.

**Critical path:** `1 → 3 → 4 → 5 → 6 → 7 → 8 → 9`.

If a gate fails, **cut scope, not the date**.

Milestones:

- MVP pilot release: 21–25 Sep.
- v1 testing and release: 9–13 Nov.
- v2 review and handover: 14–18 Dec.

## 6.9 Risk management

Categories: PS, TE, CU, BU, ST.
Impact: 1 catastrophic, 2 critical, 3 marginal, 4 negligible.

Top risks:

| ID | Risk | Probability | Impact |
|---|---|---|---|
| R1 | Cheating/fake evidence | 70% | 1 |
| R2 | AI false negatives | 60% | 1 |
| R3 | Scope creep | 60% | 2 |
| R4 | Activity drops between challenges | 55% | 2 |
| R5 | Verifier apathy | 45% | 2 |

**R9 privacy breach** is below the cut-off but catastrophic, so it is still managed.

## 6.10 Other modules

You only need the headline:

- `canSubmitCheckIn`: Live + before deadline + 6-hour gap. V(G) 5, 18 tests.
- `tallyPeerVotes`: 3 agreeing votes; split → admin. V(G) 6, 18 tests.
- `levelForXp`: XP ≈ 100 × L^1.5, max 100. V(G) 5, 21 tests.
- `canPost`: liveness rule.
- `transition` / `stateAt`: lifecycle.

## 6.11 References

If asked, name:

- Pressman & Maxim, *Software Engineering*.
- IEEE 830 (SRS).
- McCabe (cyclomatic complexity).
- Myers et al., *The Art of Software Testing*.
- Yourdon & Constantine (structured design).

---

# Part 7 — What to say

## 7.1 30-second answer

> “Enigma is a mobile-first platform for time-boxed community challenges where progress is proved with evidence, not self-reported. An AI reviews each check-in, and my module routes it: at least 0.90 is verified, 0.50 to 0.89 goes to peers, and below 0.50 or fraud goes to an admin. It’s pure, V(G) is 6, and all 24 of my tests pass.”

## 7.2 2-minute answer

> “Our problem was that social platforms reward attention, not achievement. Goal groups on WhatsApp have no deadlines, no proof and no structure — progress is just a claim in a chat.
>
> Enigma fixes that with four rules: server-enforced deadlines, dual verification, a liveness rule, and progression. A challenge moves through Draft, Announced, Live, Ending and Archived. Members submit evidence at check-ins. The AI returns a confidence score from 0 to 1 and a fraud flag.
>
> My module is `routeSubmission` in `src/verification.ts`, implementing FR-4.4. It first rejects a confidence outside 0 to 1 with a `RangeError`. Then fraud is checked first: any flagged submission goes to `pending_admin`, even at 0.99, because anti-cheat needs a human. Otherwise, at least 0.90 is verified; 0.50 up to but not including 0.90 goes to the peer queue; below 0.50 goes to admin.
>
> It’s a pure function — no database, clock or network — so it’s fully testable. Its cyclomatic complexity is 6: five predicates plus one. I drew the flow graph, found six independent paths, and tested them. Then equivalence partitioning and boundary value analysis around 0, 0.50, 0.90 and 1. That gave 24 tests, all passing. Across the team, 84 tests pass.”

## 7.3 First-person ownership lines

Use these if asked “how did you build it?”:

- “I started from the AI contract — confidence is 0 to 1 — so the first guard is the range check.”
- “I put fraud before confidence because a duplicate can score 0.99; safety must override the score.”
- “I used named constants so the code reads like FR-4.4.”
- “I kept it pure so I could test every path without a database.”
- “I chose a string union for the route so the compiler rejects any other value.”
- “I tested the boundaries explicitly because off-by-one is the likely bug in a threshold function.”

## 7.4 Whiteboard

```text
0.00        0.50              0.90          1.00
  |-----------|-----------------|-------------|
   pending_admin   pending_peer     verified

fraud → admin
outside 0..1 → RangeError
```

Then the code skeleton:

```text
validate → fraud? → >=0.90? → >=0.50? → else
```

---

# Part 8 — 40 questions, simple answers

**1. What is Enigma?**
A mobile-first platform where communities run time-boxed challenges and progress is verified by AI and peers.

**2. What problem does it solve?**
Self-reported progress, no deadlines, and distraction in goal groups.

**3. What are the four rules?**
Deadlines, dual verification, liveness, progression.

**4. What is the lifecycle?**
Draft → Announced → Live → Ending → Archived.

**5. What is the liveness rule?**
Posts and votes only while Live; comments, Stories and Notes always open.

**6. Who are the actors?**
Member, Peer Verifier, Community Admin; plus Identity Provider and AI service.

**7. What is your module?**
`routeSubmission` in `src/verification.ts`.

**8. Which requirement?**
FR-4.4.

**9. What does it take?**
Confidence (0–1) and a fraud flag.

**10. What does it return?**
`verified`, `pending_peer` or `pending_admin`.

**11. What happens at 0.90?**
Verified, because the check is `>=`.

**12. What happens at 0.50?**
Peer, because the check is `>=`.

**13. What happens at 0.89?**
Peer.

**14. What happens at 1.01?**
`RangeError`.

**15. What happens with fraud at 0.99?**
`pending_admin`.

**16. Why is fraud checked first?**
Fraud is independent of confidence; a high score must not clear a fraud alarm.

**17. Why validate first?**
Invalid data should fail loudly, not be routed.

**18. What is V(G)?**
6.

**19. How is it calculated?**
`16 − 12 + 2`, `5 + 1`, or six regions.

**20. Which nodes are predicates?**
1, 2, 4, 6, 8.

**21. How many paths?**
Six.

**22. How many tests?**
24: 6 path, 6 EP, 12 BVA.

**23. How many project tests?**
84, all pass.

**24. What is a pure function?**
Same inputs give the same output; no side effects.

**25. Why is that useful?**
It can be tested without a database, clock or network.

**26. What is a route vs a verdict?**
Route is the next queue; verdict is the final accept/reject.

**27. What happens after `pending_peer`?**
Three Level 3+ peers vote; split or 24-hour timeout goes to admin.

**28. What happens after `pending_admin`?**
An admin reviews evidence, AI explanation and votes, then accepts or rejects.

**29. Who can peer-verify?**
A Level 3+ member who is not the author.

**30. What is the quorum?**
Three agreeing votes.

**31. What if votes are split?**
Escalate to admin.

**32. What if peers do not vote?**
After 24 hours, escalate to admin.

**33. What is the 6-hour rule?**
At most one check-in per challenge every 6 hours.

**34. What is stripped from media?**
EXIF/GPS metadata.

**35. What detects duplicate images?**
Perceptual hashing.

**36. What are the five stores?**
Users, Challenges, Submissions, Posts, XP Ledger.

**37. What is D3?**
Submissions — the hand-off point between verification stages.

**38. What is transaction vs transform analysis?**
Transaction dispatches by request type; transform is input → transform → output.

**39. What is the critical path?**
1 → 3 → 4 → 5 → 6 → 7 → 8 → 9.

**40. What is the biggest risk?**
Cheating/fake evidence (R1, 70%, catastrophic).

---

# Part 9 — Last-minute sheet

```text
Your module: routeSubmission, src/verification.ts, FR-4.4.
Inputs: confidence 0–1, fraudFlag.
Routes: >=0.90 verified; >=0.50 peer; else admin; fraud admin; invalid RangeError.
V(G) 6; E 16; N 12; P 5; 6 paths.
24 tests: 6 + 6 + 12. Project: 84.
0.50 peer; 0.90 verified; 1.01 error.
Fraud before confidence. Validate before fraud.
Route is not verdict.
```

---

# Part 10 — If you truly do not know

Do not invent. Use this structure:

> “I don’t have that detail memorised, but I can reason from the design. The SRS requires X, so the consistent answer would be Y.”

Then give one sentence of reasoning from the four rules or the pipeline.

If you are asked about another member’s module, say:

> “That module isn’t mine, but its role is [one sentence from Part 6.10].”

That is honest and still shows you understand the system.

---

**You do not need to be perfect. You need to be clear about the one decision you own, and honest about the rest. Start with Part 4.**
