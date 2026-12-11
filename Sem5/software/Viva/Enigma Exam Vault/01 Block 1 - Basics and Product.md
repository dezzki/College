---
title: Block 1 — Basics and Product
tags: [enigma, viva, 3-hour, basics]
priority: 10
---

# Block 1 — Basics and Product

> **Time: 20 minutes.** Read once, then say the five checks at the end aloud.

---

## 1. Programming words you need

### Function

A named block that takes **inputs** and gives back an **output**.

```text
routeSubmission(confidence, fraudFlag) → route
```

- **Inputs** = `confidence`, `fraudFlag`.
- **Output** = one route label.

### Parameter and argument

A **parameter** is the name inside the function (`confidence`). An **argument** is the actual value you pass (`0.95`).

### Type

A type says what kind of value is allowed.

| Type | Example |
|---|---|
| `number` | `0.9`, `42`, `-0.2` |
| `boolean` | `true`, `false` |
| `string` | `"verified"` |

### Return

`return route;` sends the answer back to the caller.

### Throw

`throw new RangeError(...)` stops the function and reports an error. It is used when the input is invalid.

### Pure function

A function that:

- depends only on its inputs;
- does not read a database, clock, file or network;
- does not change anything outside itself.

Your function is pure. That is why it can be tested without a server.

### Confidence

The AI’s certainty, from **0 to 1**:

```text
0.00 = no confidence
0.50 = 50%
0.90 = 90%
1.00 = complete confidence
```

### Fraud flag

A true/false alarm raised by screening: duplicate image, tampered media, other suspicious evidence. `true` means “a human must look”.

### Route

Where the submission goes next:

| Route | Meaning |
|---|---|
| `verified` | accepted automatically |
| `pending_peer` | waiting for three Level 3+ peers |
| `pending_admin` | waiting for an administrator |

A route is **not** the final verdict. It is a queue label.

---

## 2. What Enigma is

Enigma is a mobile-first app where communities run **time-boxed challenges**:

> “Lose 5 kg in 30 days.”
> “Ship a Python project in 4 weeks.”

Members join, submit evidence at check-ins, and receive a verdict. Evidence can be a photo, video, link, quiz or wearable data.

### The problem it solves

A gym WhatsApp group has three failures:

1. **Self-report** — “I lost 2 kg” is a claim, not proof.
2. **No deadline** — goals are wishes; nothing closes.
3. **Distraction** — the mission gets buried under memes and chat.

### The four rules — memorise these

1. **Deadlines.**
   `Draft → Announced → Live → Ending → Archived`.
   Server time, not the phone clock.

2. **Dual verification.**
   AI reviews every check-in. High confidence is automatic; uncertain cases go to peers; low-confidence or fraud goes to admin.

3. **Liveness rule.**
   Mission **Posts** only while the challenge is **Live**. **Stories** and **Notes** are always open.
2
4. **Progression.**
   Verified activity earns **XP**, levels, streaks and badges. Level 3 unlocks peer verification.

### The lifecycle in one line

```text
Draft → Announced → Live → Ending → Archived
```

- Draft: admin is preparing.
- Announced: visible; people can join.
- Live: work and check-ins happen.
- Ending: closing window.
- Archived: finished.

### The actors

| Actor | Who |
|---|---|
| **Member** | Joins challenges, submits proof, posts, earns XP |
| **Peer Verifier** | Level 3+ member who votes on uncertain submissions |
| **Community Admin** | Runs challenges, reviews escalations |
| **Identity Provider** | External: Google login |
| **AI Verification Service** | External: scores evidence |

Three human actors, two system actors.

### The nine use cases

1. Sign up / log in
2. Join challenge
3. Submit check-in
4. Vote on peer queue
5. Review escalated submission
6. Post / Story / Note
7. View progress and leaderboard
8. Create and schedule challenge
9. Manage community

**Your module is inside UC-03 Submit Check-in** and feeds UC-04 (peers) and UC-05 (admin).

### The pilots and targets

- **Hackathon A** — college hackathon group.
- **Anytime Fitness** — gym.
- MVP target: at least two challenge cycles, **≥ 45% completion**, **≥ 25% day-7 retention**.

### Out of scope

Cash staking/payments, advertising, anonymous posting, dating, e-commerce.
Deferred: chat rooms, wearables, marketplace.

---

## 3. The verification pipeline in one line

```text
Screen → AI review → routeSubmission → peers/admin → XP
```

- **Screen:** Live, deadline, 6-hour gap, proof type, duplicate hash, EXIF/GPS.
- **AI:** verdict + confidence + explanation.
- **Route:** your module.
- **Peers:** Level 3+, not the author, 3 agreeing votes.
- **Admin:** final verdict, note, audit.
- **XP:** only verified check-ins.

---

## 4. Five checks — say these aloud

1. **What is Enigma?**
   A mobile-first app for time-boxed community challenges where progress is verified, not self-reported.

2. **What are the four rules?**
   Deadlines, dual verification, liveness, progression.

3. **What is the lifecycle?**
   Draft → Announced → Live → Ending → Archived.

4. **What is the liveness rule?**
   Posts and votes only while Live; comments, Stories and Notes always open.

5. **What are the confidence bands?**
   At least 0.90 verified; 0.50 to below 0.90 peers; below 0.50 admin.

---

## 5. If you remember nothing else

> “Enigma is a mobile-first challenge app. Communities run time-boxed goals, members submit evidence, and the AI plus peers or an admin verify it. The four rules are deadlines, dual verification, liveness and progression. My module routes the AI result.”

**Next:** [[02 Block 2 - Your Module]].
