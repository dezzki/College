---
title: DFD and Data Dictionary
tags: [enigma, viva, dfd, data-dictionary, priority-7]
priority: 7
---

# DFD and Data Dictionary

> Sections 1.6–1.7, pages 16–25. DFDs show **what data moves**, not how or when. The report uses **Yourdon–DeMarco** notation.

---

## 1. DFD notation

| Symbol | Meaning |
|---|---|
| Rectangle | External entity (source/sink of data) |
| Circle / rounded bubble | Process (transforms data) |
| Open-ended rectangle | Data store |
| Arrow | Data flow, labelled with its data |

Two sets of diagrams:

- **Problem domain** — the manual situation *before* Enigma (a gym’s WhatsApp group). Shows where the three failures come from.
- **Solution domain** — the Enigma software itself. Each level breaks one bubble of the level above, and must be **balanced** with its parent.

---

## 2. Problem domain DFD — Level 0

One bubble for the whole manual process.

```mermaid
flowchart LR
    P([Participant]) -->|progress claim + photo| M((Manual<br/>Challenge<br/>Process))
    O([Organizer]) -->|challenge details| M
    M -->|results & standings| P
    M -->|reviewed progress| O
```

**Entities:** Participant (joins, reports progress) and Organizer (sets the challenge, judges claims).

**Key observation:** every input from the participant is a **claim**. Nothing checks claims against evidence, and nothing enforces a deadline.

---

## 3. Problem domain DFD — Level 1

Five steps and three informal stores.

```mermaid
flowchart TD
    O([Organizer]) -->|challenge details| P1((1.0 Announce<br/>Challenge))
    P1 -->|notice| D1[(D1 Challenge<br/>Notices)]
    P([Participant]) -->|enrolment request| P2((2.0 Enrol<br/>Participant))
    P2 -->|participant entry| D2[(D2 Participant<br/>List)]
    P -->|progress claim + photo| P3((3.0 Report<br/>Progress))
    P3 -->|progress claim| D3[(D3 Progress<br/>Log)]
    O -->|review request| P4((4.0 Review<br/>Progress))
    D3 --> P4
    P4 -->|review decision| D3
    D3 --> P5((5.0 Declare<br/>Results))
    P5 -->|results & standings| O
    P5 -->|results| P
```

### The five processes and their weaknesses

| Process | What happens today | Weakness exposed |
|---|---|---|
| **1.0 Announce Challenge** | Organizer posts goal and dates, pins message | Dates are only text; nothing enforces them |
| **2.0 Enrol Participant** | Members reply “I’m in”; organizer copies names | Manual and easily out of date |
| **3.0 Report Progress** | Members post a message, sometimes a photo | **Self-report** — the claim is the only evidence |
| **4.0 Review Progress** | Organizer reads claims when free and accepts/doubts | One person’s judgement; slow, awkward, inconsistent |
| **5.0 Declare Results** | Organizer tallies the thread and announces standings | **No deadline** — late claims still count |

### The three stores

| Store | Contents |
|---|---|
| **D1 Challenge Notices** | Pinned chat messages |
| **D2 Participant List** | Organizer’s notes |
| **D3 Progress Log** | Chat thread |

**The distraction problem:** the mission’s data is buried under unrelated messages in chat history. The solution domain replaces these informal stores with structured tables D1–D5.

---

## 4. Solution domain DFD — Level 0

The whole platform is one process, exchanging data with **five external entities**.

```mermaid
flowchart LR
    M([Member]) -->|credentials, join request,<br/>posts, check-in evidence| E((Enigma<br/>Platform))
    A([Community Admin]) -->|challenge setup, override| E
    V([Peer Verifier]) -->|peer votes| E
    IDP([Identity Provider]) -->|identity token| E
    AI([AI Verification<br/>Service]) -->|verdict + confidence| E
    E -->|session token, live feed,<br/>verdict & XP alerts| M
    E -->|challenge status,<br/>escalated cases| A
    E -->|peer queue| V
    E -->|auth request| IDP
    E -->|evidence| AI
```

### Entity ↔ flow table

| External entity | Sends to Enigma | Receives from Enigma |
|---|---|---|
| Member | credentials, join request, posts, check-in evidence | session token, live feed, verdict & XP alerts |
| Community Admin | challenge setup, override | challenge status, escalated cases |
| Peer Verifier | peer votes | peer queue |
| Identity Provider | identity token | auth request |
| AI Verification Service | verdict + confidence | evidence |

**Count: 5 entities, 10 flows.** These 10 flows must reappear in Level 1 exactly — that is balancing.

---

## 5. Solution domain DFD — Level 1

Four processes and five data stores.

```mermaid
flowchart TD
    M([Member]) -->|credentials| P1((1.0 Authenticate<br/>User))
    IDP([Identity<br/>Provider]) -->|identity token| P1
    P1 -->|session token| M
    P1 -->|user record| D1[(D1 Users)]

    A([Admin]) -->|challenge setup| P2((2.0 Run Challenges<br/>& Feed))
    M -->|join request, posts| P2
    P2 -->|live feed| M
    P2 -->|challenge status| A
    P2 --- D2[(D2 Challenges)]
    P2 --- D4[(D4 Posts)]

    M -->|check-in evidence| P3((3.0 Verify<br/>Check-in))
    V([Peer Verifier]) -->|peer votes| P3
    AI([AI Service]) -->|verdict + confidence| P3
    A -->|override| P3
    P3 -->|evidence| AI
    P3 -->|peer queue| V
    P3 -->|escalated cases| A
    P3 -->|final verdict| D3[(D3 Submissions)]

    P3 -->|verified check-in| P4((4.0 Award XP<br/>& Notify))
    P4 -->|XP event| D5[(D5 XP Ledger)]
    P4 -->|verdict & XP alerts| M
```

### The four processes

| Process | Description |
|---|---|
| **1.0 Authenticate User** | Signs in via identity provider or email, reads/creates the user record in D1, returns a session token |
| **2.0 Run Challenges & Feed** | Creates challenges, moves lifecycle, enrols members, gates posts by liveness, builds feed |
| **3.0 Verify Check-in** | Screens evidence, gets AI verdict, routes uncertain cases to peers/admin, writes final verdict to D3 |
| **4.0 Award XP & Notify** | Reads verified check-ins, writes XP events to D5, sends verdict/XP/level alerts |

### The five stores

| Store | Contents |
|---|---|
| **D1 Users** | Accounts, roles, levels, streaks |
| **D2 Challenges** | Challenges, state, rules, deadlines, participants |
| **D3 Submissions** | Check-ins with AI result, peer votes, status, final verdict |
| **D4 Posts** | Posts, Stories, Notes |
| **D5 XP Ledger** | Append-only record of every XP award |

**Processes 1.0 and 4.0 are simple enough to stay at Level 1.** Processes 2.0 and 3.0 are expanded.

---

## 6. Level 2 — Process 2.0 Run Challenges & Feed

```mermaid
flowchart LR
    A([Admin]) -->|challenge setup| P21((2.1 Create<br/>Challenge))
    P21 -->|draft challenge| D2[(D2 Challenges)]
    D2 --> P22((2.2 Advance<br/>Lifecycle))
    P22 -->|state change| D2
    P22 -->|challenge status| A
    M([Member]) -->|join request| P23((2.3 Enrol<br/>Member))
    D2 --> P23
    P23 -->|participant| D2
    M -->|post| P24((2.4 Gate &<br/>Publish Post))
    D2 -->|challenge state| P24
    P24 -->|accepted post| D4[(D4 Posts)]
    D4 --> P25((2.5 Build<br/>Feed))
    D2 --> P25
    P25 -->|live feed| M
```

| Process | Description |
|---|---|
| **2.1 Create Challenge** | Validates admin setup (dates, target, proof type), stores a Draft |
| **2.2 Advance Lifecycle** | Server-time scheduler moves Draft → Announced → Live → Ending → Archived; reports status to admin |
| **2.3 Enrol Member** | Accepts join only for Announced or Live; stores participant |
| **2.4 Gate & Publish Post** | Liveness rule: reads state, stores post only if Live |
| **2.5 Build Feed** | Reads live posts, returns ranked feed |

---

## 7. Level 2 — Process 3.0 Verify Check-in

```mermaid
flowchart TD
    M([Member]) -->|check-in evidence| P31((3.1 Screen<br/>Submission))
    D2[(D2 Challenges)] -->|proof rules,<br/>deadline, state| P31
    P31 -->|duplicate / tampered| D3[(D3 Submissions)]
    P31 -->|clean evidence| AI([AI Service])
    AI -->|verdict + confidence| P32((3.2 AI<br/>Review))
    P31 -->|clean evidence| P32
    P32 -->|routed status| D3
    D3 -->|pending-peer| P33((3.3 Peer<br/>Quorum))
    V([Peer Verifier]) -->|peer votes| P33
    P33 -->|quorum / split| D3
    D3 -->|pending-admin| P34((3.4 Admin<br/>Review))
    A([Admin]) -->|override| P34
    P34 -->|final verdict| D3
    P34 -->|escalated cases| A
```

| Process | Description |
|---|---|
| **3.1 Screen Submission** | Checks proof type, deadline, 6-hour limit against D2; strips EXIF/GPS; compares perceptual hashes. Clean evidence goes on; suspected fraud stored as pending-admin |
| **3.2 AI Review** | Sends evidence to AI, stores verdict + confidence. Routes: ≥ 0.90 verified; 0.50–0.89 pending-peer; < 0.50 pending-admin |
| **3.3 Peer Quorum** | Shows pending-peer to Level 3+ verifiers; three agreeing votes decide; split → pending-admin |
| **3.4 Admin Review** | Shows pending-admin cases to admin; decision is the final verdict |

### D3 as the hand-off point

Each step writes a status and the next step reads submissions waiting for it. A slow peer or admin never blocks the AI step. This is a **queue-based pipeline**, not a single synchronous request.

---

## 8. Balancing

A child diagram must have exactly the same inputs and outputs as its parent bubble.

| Parent bubble | Parent inputs / outputs | Child diagram | Balanced? |
|---|---|---|---|
| 0 Enigma Platform | 5 entities, 10 flows | Level 1 (Fig. 1.6) | Yes — same 10 flows |
| 2.0 Run Challenges & Feed | join request, posts, challenge setup / live feed, challenge status; D2, D4 | Level 2 (Fig. 1.7) | Yes |
| 3.0 Verify Check-in | check-in evidence, proof rules, verdict + confidence, peer votes, override / evidence, peer queue, escalated cases, final verdict | Level 2 (Fig. 1.8) | Yes |

### What “balanced” means in an exam answer

> “A child DFD is balanced when its external inputs and outputs match exactly the data flows into and out of the parent process. No new external entity appears and no flow disappears. The report checks all three decompositions and marks them balanced.”

---

## 9. Data dictionary notation

| Symbol | Meaning | Example |
|---|---|---|
| `=` | is composed of | `session token = user_id + role + expires_at` |
| `+` | and | |
| `[a|b]` | exactly one of a or b | `vote = [approve|reject]` |
| `{a}` | zero or more repetitions | `peer queue = {pending-peer item}` |
| `(a)` | optional | `(caption)` |
| `@` | primary key of a store | `@user_id` |
| `* text *` | comment | `* UTC, server time *` |

---

## 10. Data flows — the ones worth memorising

### Authentication and identity

```text
credentials = [ google_auth_code | email + password ]
auth request = client_id + redirect_uri + scope + state
identity token = subject_id + email + name + avatar_url + issued_at   * signed OIDC token *
session token = user_id + role + level + issued_at + expires_at       * signed JWT *
user record = @user_id + handle + email + avatar_url + role + level + xp_total + streak_days
```

### Challenges and participation

```text
challenge setup = community_id + title + description + target_type + target_value
                + start_at + end_at + { milestone } + proof_type
milestone = milestone_no + title + due_at
draft challenge = challenge setup + @challenge_id + state   * state = Draft *
state change = challenge_id + old_state + new_state + changed_at
challenge status = challenge_id + state + participant_count + completion_rate
join request = user_id + challenge_id
participant = challenge_id + user_id + joined_at + progress_value
challenge record = draft challenge + state + { participant }
```

### Posts

```text
post = user_id + challenge_id + post_type + body + { media_url }
challenge state = challenge_id + state
accepted post = post + @post_id + created_at
live posts = { accepted post + author_handle + verified_flag }
live feed = { live post }   * ranked hot / new / top-verified *
```

### Verification — your area

```text
check-in evidence = user_id + challenge_id + milestone_no + proof_type
                  + [ media_file | proof_link | quiz_answers | wearable_data ] + ( caption )
proof rules, deadline = challenge_id + proof_type + end_at + state
clean evidence = check-in evidence + media_hash + received_at   * EXIF/GPS removed *
fraud-flagged submission = clean evidence + fraud_reason + status   * status = pending_admin *
evidence = media_url + proof_type + challenge rules text
verdict + confidence = verdict + confidence + explanation + model_version
AI verdict, routed status = submission_id + verdict + confidence + explanation + status
pending-peer = { submission * status = pending_peer * }
peer queue = { submission_id + media_url + challenge rules text }
peer votes = { submission_id + verifier_id + vote + voted_at }
quorum verdict or split = submission_id + [ final_verdict | status = pending_admin ]
pending-admin = { submission * low confidence, split or fraud * }
escalated cases = submission + ( { peer vote } ) + escalation_reason
override = submission_id + admin_id + final_verdict + note
final verdict = submission_id + final_verdict + decided_by + decided_at
verified check-in = submission_id + user_id + challenge_id + final_verdict
```

### Progression

```text
XP event = @xp_event_id + user_id + xp_source + xp_amount + created_at
verdict & XP alerts = user_id + alert_type + message + ( xp_amount ) + ( new_level )
```

---

## 11. Data stores

```text
D1 Users = { @user_id + handle + email + avatar_url + role + level + xp_total
             + streak_days + created_at }

D2 Challenges = { @challenge_id + community_id + title + description + target_type
                  + target_value + start_at + end_at + state + proof_type
                  + { milestone } + { participant } }

D3 Submissions = { @submission_id + user_id + challenge_id + milestone_no
                   + proof_type + media_url + media_hash + status
                   + ( verdict + confidence + explanation )
                   + { peer vote }
                   + ( final_verdict + decided_by + decided_at ) }

D4 Posts = { @post_id + user_id + challenge_id + post_type + body
             + { media_url } + created_at + ( expires_at ) }

D5 XP Ledger = { @xp_event_id + user_id + xp_source + xp_amount + created_at }
               * append-only *
```

**D3 is the store your module writes to.** Note the optional blocks: verdict/confidence/explanation appear after AI review; final verdict/decided_by/decided_at appear after a human decision.

---

## 12. Elementary data items

| Item | Definition |
|---|---|
| `user_id`, `challenge_id`, `submission_id`, `post_id`, `xp_event_id` | UUID, 36 characters; unique identifier |
| `handle` | `3{letter|digit|_ }30` — public username, 3–30 characters |
| `email` | local_part + “@” + domain; at most 254 characters |
| `role` | `[ member | verifier | admin ]` |
| `level` | integer 1–100, derived from XP ≈ 100 × L^1.5 |
| `xp_total`, `xp_amount` | integer ≥ 0 |
| `streak_days` | integer ≥ 0; consecutive days with a verified check-in |
| `target_type` | `[ numeric | binary | checklist ]` |
| `target_value` | decimal(8,2) > 0, e.g. 5.00 kg |
| `start_at`, `end_at`, `created_at`, `received_at`, `decided_at` | date + time, UTC, server clock only |
| `state` | `[ Draft | Announced | Live | Ending | Archived ]` |
| `proof_type` | `[ photo | video | link | quiz | wearable ]` |
| `post_type` | `[ post | story | note ]`; story expires after 24 h; note ≤ 500 chars |
| `media_url` | HTTPS URL, S3 pre-signed |
| `media_hash` | perceptual hash for duplicate detection (printed as a 32-hex-character pattern) |
| `verdict` | `[ accept | needs_review | reject ]` |
| `confidence` | decimal 0.00–1.00; ≥ 0.90 verified, 0.50–0.89 peers, < 0.50 admin |
| `status` | `[ screening | pending_peer | pending_admin | verified | rejected ]` |
| `vote` | `[ approve | reject ]` |
| `final_verdict` | `[ verified | rejected ]` |
| `decided_by` | `[ ai | peers | admin ]` |
| `xp_source` | `[ join | check_in | milestone | completion | vote ]` |

---

## 13. Problem-domain data

| Data | Description |
|---|---|
| `challenge details` | goal_text + start_date + end_date; free text in a chat message |
| `notice` | challenge details + posted_at |
| `enrolment request` | participant_name; a reply such as “I’m in” |
| `participant entry` | participant_name + (phone_no) |
| `progress claim + photo` | participant_name + claim_text + (photo) |
| `claims & status` | {progress claim + (review_mark)} |
| `claims for review` | {progress claim} |
| `review decision` | [accepted | doubted] + (comment) |
| `reviewed progress` | {participant_name + accepted_total} |
| `results & standings` | {participant_name + rank + accepted_total} |
| `completion summary` | participant_count + completed_count |
| `D1 Challenge Notices` | {notice}; pinned chat messages |
| `D2 Participant List` | {participant entry}; organizer’s notes |
| `D3 Progress Log` | {progress claim + (review_mark)}; chat thread |

**The contrast to draw:** problem-domain data is free text and informal notes; solution-domain data is typed, keyed, and stored in relational tables.

---

## 14. DFD viva questions

**Q1. What notation do you use?**
Yourdon–DeMarco.

**Q2. What does a DFD show?**
Data flows between external entities, processes and data stores — what moves, not how or when.

**Q3. Why two sets of DFDs?**
Problem domain shows the manual process before Enigma and exposes the three failures; solution domain shows the software and replaces those steps.

**Q4. What are the problem domain’s five processes?**
Announce, Enrol, Report Progress, Review Progress, Declare Results.

**Q5. What are the problem domain’s three stores?**
Challenge Notices, Participant List, Progress Log.

**Q6. What are the solution domain’s five external entities?**
Member, Community Admin, Peer Verifier, Identity Provider, AI Verification Service.

**Q7. How many flows at Level 0?**
Ten (five entities, each with at least one in and one out).

**Q8. What are the four Level 1 processes?**
Authenticate User; Run Challenges & Feed; Verify Check-in; Award XP & Notify.

**Q9. What are the five stores?**
D1 Users, D2 Challenges, D3 Submissions, D4 Posts, D5 XP Ledger.

**Q10. Why are 1.0 and 4.0 not decomposed?**
They are simple enough; decomposition adds no useful detail.

**Q11. What are the five sub-processes of 2.0?**
Create Challenge, Advance Lifecycle, Enrol Member, Gate & Publish Post, Build Feed.

**Q12. What are the four sub-processes of 3.0?**
Screen Submission, AI Review, Peer Quorum, Admin Review.

**Q13. What does balanced mean?**
The child diagram’s external inputs and outputs match the parent bubble exactly.

**Q14. Why is D3 the hand-off point?**
Each stage writes a status; the next reads waiting submissions, so slow humans do not block the AI.

**Q15. What does D5 being append-only mean?**
XP events are inserted, never updated or deleted, preserving history for audits.

**Q16. Which store does your module write to?**
D3 Submissions, setting `status` to the route.

**Q17. What is a data couple vs a control flag?**
Data couple carries data (open circle); control flag carries a yes/no signal (filled circle). They belong to structure charts, not DFDs — a common trap.

**Q18. What is the difference between a data store and an external entity?**
A store is internal persistent data; an external entity is outside the system boundary.

**Q19. Why is the AI service external?**
It is a third-party service; Enigma sends evidence and receives verdict + confidence.

**Q20. What does `@` mean in the data dictionary?**
Primary key of a store.

**Q21. What does `{a}` mean?**
Zero or more repetitions.

**Q22. What does `[a|b]` mean?**
Exactly one of a or b.

**Q23. What is the type of `confidence`?**
Decimal 0.00–1.00.

**Q24. What are the five statuses?**
screening, pending_peer, pending_admin, verified, rejected.

**Q25. What are the three final-verdict deciders?**
ai, peers, admin.

---

## 15. One-minute DFD answer

> “The report has problem-domain DFDs that show the manual WhatsApp-style process — announce, enrol, report, review, declare — with three informal stores, and that is where self-report, no-deadline and distraction come from. The solution-domain Level 1 has four processes and five stores: Users, Challenges, Submissions, Posts and the XP Ledger. Process 2.0 decomposes into challenge creation, lifecycle, enrolment, posting gate and feed; process 3.0 decomposes into screening, AI review, peer quorum and admin review. All decompositions are balanced, and D3 Submissions is the hand-off point between stages.”

---

**Next:** [[07 Design and Coding]].
