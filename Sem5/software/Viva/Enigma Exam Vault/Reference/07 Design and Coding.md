---
title: Design and Coding
tags: [enigma, viva, design, coding, priority-6]
priority: 6
---

# Design and Coding

> Chapters 4 and 5, pages 31–41. Design converts DFDs into structure charts; coding implements the leaf modules as pure TypeScript functions.

---

## 1. Design approach

Enigma uses **function-oriented (structured) design**. The DFDs of Section 1.6 are converted into structure charts using:

- **Transaction analysis** for the first level (the four Level 1 processes).
- **Transform analysis** for process 3.0 Verify Check-in.

### Structure chart notation

| Symbol | Meaning |
|---|---|
| Rectangle | Module |
| Arrow | “calls” |
| Arrow with **open circle** | Data couple — carries data |
| Arrow with **filled circle** | Control flag — carries a yes/no signal |

### Three design rules

1. **High cohesion** — one module, one job. `routeSubmission` only decides a route.
2. **Low coupling** — only necessary data passed as parameters; no shared global state.
3. **Factoring** — a controller at the top makes decisions; leaf modules do the work. Split a module that does too much.

### Why structured design fits this project

The product’s core rules are **decisions**: is the challenge Live? is the check-in too soon? which route? who wins the quorum? Each decision is small, testable and independent. Structured design maps naturally onto that.

---

## 2. First-level factoring — transaction analysis

The Level 1 DFD has four processes. Each user request starts exactly **one** of them:

- login request → Authenticate User
- challenge/feed request → Run Challenges & Feed
- check-in → Verify Check-in
- verified result → Award XP & Notify

That is a **transaction structure**: a controller reads the request, identifies its type, and dispatches it to one transaction module.

```text
                 Enigma controller
        ┌───────────┬───────────┬───────────┬───────────┐
   Authenticate  Run Challenges  Verify      Award XP
      User          & Feed      Check-in     & Notify
```

Each transaction module corresponds to one Level 1 DFD bubble; its children correspond to that bubble’s Level 2 processes.

---

## 3. Transform analysis of Verify Check-in

Process 3.0 has a clear **input → transform → output** shape:

```text
AFFERENT (input)        CENTRAL TRANSFORM              EFFERENT (output)
read + screen     →   AI review, confidence routing,  →  record verdict,
evidence              peer quorum                        update XP
```

### Resulting leaf modules

| Leaf | Responsibility |
|---|---|
| `canSubmitCheckIn` | screen deadline, liveness, 6-hour gap |
| `routeSubmission` | confidence routing |
| `tallyPeerVotes` | peer quorum |
| `transition` / `stateAt` | lifecycle |
| `canPost` | liveness gate |
| `levelForXp` | XP → level |

> These leaf modules are exactly the functions tested in Chapter 6. The structure chart is not a separate artefact — it predicts the test plan.

---

## 4. Module specifications

| Module | Input | Output | Function | Source |
|---|---|---|---|---|
| `canSubmitCheckIn` | state, now, endAt, lastCheckInAt | decision (flag + reason) | Live, before deadline, at least 6 h after previous | `src/checkin.ts` |
| **`routeSubmission`** | **confidence, fraudFlag** | **route** | **≥ 0.90 verified; 0.50–0.89 peer; lower or fraud admin** | **`src/verification.ts`** |
| `tallyPeerVotes` | votes | quorum result | pending below 3; verified/rejected when all agree; split otherwise | `src/verification.ts` |
| `levelForXp` | xp | level | XP ≈ 100 × L^1.5, capped at 100 | `src/progression.ts` |
| `canPost` | surface, state | allowed (flag) | posts/votes only Live; comments/Stories/Notes always | `src/postingGate.ts` |
| `transition` / `stateAt` | state, time | next state | lifecycle using server time | `src/lifecycle.ts` |

All six are **functionally cohesive** and **data coupled**: plain values in, a value out, no side effects.

---

## 5. Data design

DFD stores D1–D5 become relational tables in PostgreSQL. Primary keys are UUIDs; every time is UTC.

| Table | Key columns | From store |
|---|---|---|
| `users` | user_id, handle, email, role, level, xp_total, streak_days | D1 Users |
| `challenges` | challenge_id, community_id, title, target_type, target_value, start_at, end_at, state, proof_type | D2 Challenges |
| `participants` | (challenge_id, user_id), joined_at, progress_value | D2 Challenges |
| `submissions` | submission_id, user_id, challenge_id, proof_type, media_url, media_hash, status, confidence, final_verdict | D3 Submissions |
| `peer_votes` | (submission_id, verifier_id), vote, voted_at | D3 Submissions |
| `posts` | post_id, user_id, challenge_id, post_type, body, created_at, expires_at | D4 Posts |
| `xp_events` | xp_event_id, user_id, xp_source, xp_amount, created_at | D5 XP Ledger |

### Why append-only?

Verdicts, votes and XP events are **inserted only, never updated**. The history of every decision is preserved for audits and appeals. This is a design constraint, not just a table choice.

### Why the composite key on `peer_votes`?

`(submission_id, verifier_id)` makes double voting impossible at the database level, complementing the application-level FR-4.6 rule.

---

## 6. Interface design

Four principles:

1. **Time is always visible** — every challenge card shows state and a live countdown.
2. **The rule explains itself** — a blocked post says why and what is still allowed.
3. **Verdicts are transparent** — each check-in shows AI confidence, reason, and route.
4. **Five tabs, one job each** — Home, Community, Verify, Discover, Profile.

### Screens to know

- **Home:** live challenges, countdowns, progress.
- **Challenge:** target, milestones, leaders.
- **Check-in:** screened evidence, AI confidence **0.93** → auto-verified, XP earned.
- **Verify:** peer case at confidence **0.72**.
- **Community:** challenge only **Announced** → posting locked, Stories/Notes open.
- **Profile:** level, XP to next, streak, badges.
- **Admin dashboard:** challenge wizard, review queue (duplicate image, split vote, low confidence), challenge list with state and completion rate.

> The UI numbers are deliberate examples of the routing bands: 0.93 auto-verifies, 0.72 goes to peers.

---

## 7. Coding standards

1. **One function per decision** — every structure-chart module maps to one exported function.
2. **Pure functions** — take values, return values; never read the clock or database. Callers pass server time.
3. **Named constants** — `AUTO_VERIFY`, `PEER_REVIEW`, `QUORUM`, `MIN_GAP_HOURS`, `MAX_LEVEL`; the rule and the code read the same.
4. **Fail loudly** — `RangeError` or `TypeError` instead of a guess.
5. **Comments name the requirement** — e.g. FR-4.4.

### Technology

| Item | Choice |
|---|---|
| Language | TypeScript (strict) |
| Runtime | Node.js 24 (needs 23.6+ for direct TS execution) |
| Tests | `node:test` + `node:assert` |
| UI prototype | HTML/CSS |
| Production stack | Next.js (T3), tRPC, Prisma, PostgreSQL, Redis/BullMQ, S3 |

---

## 8. Source code — shared types

```ts
// Shared domain types for the Enigma prototype.

export type State = "DRAFT" | "ANNOUNCED" | "LIVE" | "ENDING" | "ARCHIVED";

export type Surface = "POST" | "VOTE" | "COMMENT" | "STORY" | "NOTE";

export type Route = "verified" | "pending_peer" | "pending_admin";

export type QuorumResult = "pending" | "verified" | "rejected" | "split";

export interface PeerVote {
  verifierId: string;
  approve: boolean;
}

export type CheckInDecision =
  | { ok: true }
  | { ok: false; reason: "CHALLENGE_NOT_LIVE" | "DEADLINE_PASSED" | "TOO_SOON" };
```

### What to notice

- `State` mirrors the lifecycle exactly.
- `Surface` includes `COMMENT`, `STORY`, `NOTE` — the always-open surfaces.
- `Route` is your return type: exactly three values.
- `CheckInDecision` is a **discriminated union**: `ok: true` or `ok: false` with a reason. TypeScript forces callers to handle the failure case.

---

## 9. Source code — lifecycle

```ts
// Challenge lifecycle: Draft -> Announced -> Live -> Ending -> Archived (FR-2.2).
import type { State } from "./types.ts";

export const VALID_TRANSITIONS: Record<State, readonly State[]> = {
  DRAFT: ["ANNOUNCED"],
  ANNOUNCED: ["LIVE"],
  LIVE: ["ENDING"],
  ENDING: ["ARCHIVED"],
  ARCHIVED: [],
};

export function transition(from: State, to: State): State {
  if (!VALID_TRANSITIONS[from].includes(to)) {
    throw new Error(`illegal transition ${from} -> ${to}`);
  }
  return to;
}

// The state a challenge should be in at server time `now` (all times UTC ms).
export function stateAt(now: number, announceAt: number, startAt: number,
                        endAt: number, graceMs: number): State {
  if (now < announceAt) return "DRAFT";
  if (now < startAt) return "ANNOUNCED";
  if (now <= endAt) return "LIVE";
  if (now <= endAt + graceMs) return "ENDING";
  return "ARCHIVED";
}
```

### Key points

- `transition` enforces **legality**: no skipping from Draft to Live.
- `stateAt` is a **pure clock-free function**: the caller supplies `now`; the function does not read the system clock.
- Boundaries: `now <= endAt` means the deadline instant is still Live; after that comes Ending for `graceMs`.
- Ending is a grace/closure window before Archived.

---

## 10. Source code — posting gate

```ts
// Liveness rule (FR-3.1, FR-3.2): posts and votes only while a challenge is Live;
// comments, Stories and Notes are always open.
import type { State, Surface } from "./types.ts";

export function canPost(surface: Surface, state: State): { allowed: boolean; reason?:
string } {
  if ((surface === "POST" || surface === "VOTE") && state !== "LIVE") {
    return { allowed: false, reason: "CHALLENGE_NOT_LIVE" };
  }
  return { allowed: true };
}
```

### Truth table

| Surface | DRAFT | ANNOUNCED | LIVE | ENDING | ARCHIVED |
|---|---|---|---|---|---|
| POST | ✗ | ✗ | ✓ | ✗ | ✗ |
| VOTE | ✗ | ✗ | ✓ | ✗ | ✗ |
| COMMENT | ✓ | ✓ | ✓ | ✓ | ✓ |
| STORY | ✓ | ✓ | ✓ | ✓ | ✓ |
| NOTE | ✓ | ✓ | ✓ | ✓ | ✓ |

**The liveness rule is deliberately narrow:** it blocks mission posts and votes, not all social interaction.

---

## 11. Source code — check-in screening

```ts
// Check-in screening (FR-2.4, FR-4.1). Times are UTC epoch milliseconds.
import type { CheckInDecision, State } from "./types.ts";

export const HOUR_MS = 60 * 60 * 1000;
export const MIN_GAP_HOURS = 6;

export function canSubmitCheckIn(state: State, now: number, endAt: number,
                                 lastCheckInAt: number | null): CheckInDecision {
  if (state !== "LIVE") {
    return { ok: false, reason: "CHALLENGE_NOT_LIVE" };
  }
  if (now > endAt) {
    return { ok: false, reason: "DEADLINE_PASSED" };
  }
  if (lastCheckInAt !== null) {
    const hours = (now - lastCheckInAt) / HOUR_MS;
    if (hours < MIN_GAP_HOURS) {
      return { ok: false, reason: "TOO_SOON" };
    }
  }
  return { ok: true };
}
```

### Order of checks

1. **LIVE?** If not, stop.
2. **Before deadline?** If `now > endAt`, stop. At exactly `endAt`, still allowed.
3. **First check-in?** `null` → allowed.
4. **Gap ≥ 6 h?** If `< 6`, stop; exactly 6 is allowed.

### Boundary facts

- `now = endAt` → allowed.
- `now = endAt + 1 ms` → `DEADLINE_PASSED`.
- gap `= 5 h 59 m` → `TOO_SOON`.
- gap `= 6 h` → allowed.

V(G) for this module is **5**, with predicate nodes 1, 3, 5 and 6.

---

## 12. Source code — verification (your file)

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

// Three agreeing votes decide a peer case; any disagreement goes to the admin.
export function tallyPeerVotes(votes: PeerVote[]): QuorumResult {
  let approvals = 0;
  let rejections = 0;
  for (const vote of votes) {
    if (vote.approve) {
      approvals++;
    } else {
      rejections++;
    }
  }
  if (approvals + rejections < QUORUM) return "pending";
  if (rejections === 0) return "verified";
  if (approvals === 0) return "rejected";
  return "split";
}
```

### How the two functions cooperate

- `routeSubmission` creates the `pending_peer` queue.
- `tallyPeerVotes` resolves it.
- `tallyPeerVotes` never calls the AI or the database; it is pure and testable with arrays.

### `tallyPeerVotes` edge cases

- `[]` → `pending`.
- `[A, A]` → `pending` (quorum not reached).
- `[A, A, A]` → `verified`.
- `[A, A, R]` → `split`.
- `[R, R, R]` → `rejected`.
- `[A, A, A, A]` → `verified` (more than quorum, still unanimous).

---

## 13. Source code — progression

```ts
// XP and levels (FR-5.1, FR-5.2): level L needs floor(100 * L^1.5) XP.
export const MAX_LEVEL = 100;

export const XP_REWARD = {
  join: 10,
  check_in: 25,
  milestone: 50,
  completion: 200,
  correct_vote: 5,
} as const;

export function xpForLevel(level: number): number {
  return Math.floor(100 * level ** 1.5);
}

export function levelForXp(xp: number): number {
  if (!Number.isInteger(xp)) {
    throw new TypeError("xp must be a whole number");
  }
  if (xp < 0) {
    throw new RangeError("xp cannot be negative");
  }
  let level = 1;
  while (level < MAX_LEVEL) {
    if (xp < xpForLevel(level + 1)) {
      break;
    }
    level++;
  }
  return level;
}
```

### Numbers to memorise

| Level | XP required (`floor(100 × L^1.5)`) |
|---:|---:|
| 1 | 100 (start) |
| 2 | 282 |
| 3 | 519 |
| 100 | 100,000 |

- Level 3 unlocks peer verification.
- `xpForLevel(2) = floor(100 × 2^1.5) = floor(282.84) = 282`.
- `xpForLevel(3) = floor(100 × 3^1.5) = floor(519.61) = 519`.
- `xpForLevel(100) = floor(100 × 1000) = 100,000`.
- `levelForXp(100)` → 1, because 100 < 282.
- `levelForXp(282)` → 2.
- `levelForXp(150000)` → 100 (capped).

### Why `TypeError` vs `RangeError`

- `12.5` is a number but not a whole number → **TypeError** (wrong kind of value for this contract).
- `-10` is a whole number but negative → **RangeError** (correct type, out of range).

This distinction is a likely viva question.

---

## 14. Build and run

```text
Requires Node.js 23.6 or later (Node 24 in the report).

$ cd prototype
$ npm test

ℹ tests 84
ℹ pass 84
ℹ fail 0
```

### Why Node’s built-in test runner?

- Zero extra dependencies.
- Direct TypeScript execution in modern Node.
- `node:assert` gives simple, readable assertions.
- The same pure functions run in the API server and in tests.

---

## 15. Design and coding viva questions

**Q1. What design method did you use?**
Function-oriented / structured design, converting DFDs into structure charts.

**Q2. What is transaction analysis?**
A structure where a controller identifies the request type and dispatches it to one transaction module. Used for the four Level 1 processes.

**Q3. What is transform analysis?**
A structure based on input → transform → output. Used for process 3.0: screen evidence → AI/route/quorum → record verdict and XP.

**Q4. What is cohesion?**
How focused a module is. High cohesion means one job per module; `routeSubmission` only routes.

**Q5. What is coupling?**
How much modules depend on each other. Low coupling means only necessary data passed as parameters, no global state.

**Q6. What is a data couple?**
An arrow with an open circle carrying data between modules.

**Q7. What is a control flag?**
An arrow with a filled circle carrying a yes/no signal that steers the caller.

**Q8. Why are the modules pure?**
No side effects; deterministic; easy to test; reusable in server and tests.

**Q9. Where is server time passed in?**
As a `now` parameter to functions such as `canSubmitCheckIn` and `stateAt`; functions never read the clock.

**Q10. Why named constants?**
The rule and the code read the same; thresholds change in one place; `AUTO_VERIFY`, `PEER_REVIEW`, `QUORUM`, `MIN_GAP_HOURS`, `MAX_LEVEL`.

**Q11. Why fail loudly?**
Invalid input should surface as an error, not produce a silently wrong decision.

**Q12. Why TypeScript?**
Strict types catch mistakes at compile time; discriminated unions model decisions; the same language runs client and server in the T3 stack.

**Q13. What is the production stack?**
Next.js (T3), tRPC, Prisma, PostgreSQL, Redis with BullMQ, AWS S3.

**Q14. Why Redis/BullMQ?**
For asynchronous jobs, especially AI review and notifications; a 30-second AI call should not block the request.

**Q15. How many tests and what result?**
84 tests, 84 pass, 0 fail.

**Q16. What does `transition` prevent?**
Illegal lifecycle jumps, e.g. Draft → Live or Archived → anything.

**Q17. What does `stateAt` not do?**
It does not read the clock; the caller passes `now`.

**Q18. Why does `canPost` allow comments in every state?**
To keep the community alive between challenges without reopening mission posting.

**Q19. Why is `levelForXp` a loop?**
It climbs one level at a time until the next threshold is out of reach; capped at 100.

**Q20. What is the difference between a route and a status?**
`Route` is the function’s return (`verified`, `pending_peer`, `pending_admin`); `status` is the stored field, which also includes `screening` and `rejected`.

**Q21. Why does `tallyPeerVotes` return `split` rather than a winner?**
A split is not a decision; it must escalate to an admin.

**Q22. What is the input to `routeSubmission` and where does it come from?**
AI confidence + fraud flag from screening/AI review.

**Q23. Why is `routeSubmission` about fifteen lines?**
It has one responsibility; small size is a consequence of high cohesion, not a goal by itself.

**Q24. What is the role of `types.ts`?**
Shared domain types — State, Surface, Route, QuorumResult, PeerVote, CheckInDecision — so every module uses the same vocabulary.

**Q25. What would you change in production?**
Persist route decisions as events, add structured logging/metrics, validate `Number.isFinite(confidence)`, and load thresholds from configuration rather than constants.

---

## 16. One-minute design answer

> “We used structured design. The Level 1 DFD is a transaction structure: a controller dispatches login, challenge/feed, check-in and XP requests to four modules. Process 3.0 is a transform structure: screen evidence, transform it through AI review, confidence routing and peer quorum, then record the verdict and update XP. Every leaf is a pure TypeScript function with named constants, no clock or database access, and a single responsibility. The six modules are functionally cohesive and data coupled, which is why we can test each one in isolation with node:test.”

---

**Next:** [[08 Testing and Viva Questions]].
