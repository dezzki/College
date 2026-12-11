---
title: Use Cases
tags: [enigma, viva, use-cases, priority-7]
priority: 7
---

# Use Cases — UC-01 to UC-09

> Section 1.1.5, pages 9–13. Nine use cases, three human actors, two system actors.

---

## 1. Actors

| Actor | Type | Goal |
|---|---|---|
| Member | Primary | Complete challenges and prove progress |
| Peer Verifier | Primary (specialised Member) | Judge uncertain submissions and earn verifier XP |
| Community Admin | Primary | Run challenges and resolve disputes |
| Identity Provider | Secondary (system) | Confirm a user’s identity |
| AI Verification Service | Secondary (system) | Score evidence and return a verdict with confidence |

**Peer Verifier is a specialisation of Member.** A verifier can join challenges, submit check-ins, post, and earn XP — plus vote on the peer queue. In UML this is generalisation; in the database it is represented by `level >= 3` and the verifier role.

### Use case diagram (text form)

```mermaid
flowchart LR
    M([Member])
    V([Peer Verifier])
    A([Community Admin])
    IDP([Identity Provider])
    AI([AI Verification Service])

    M --> UC1[UC-01 Sign Up / Log In]
    M --> UC2[UC-02 Join Challenge]
    M --> UC3[UC-03 Submit Check-in]
    M --> UC6[UC-06 Post / Story / Note]
    M --> UC7[UC-07 View Progress]
    V --> UC4[UC-04 Vote on Peer Queue]
    A --> UC5[UC-05 Review Escalated]
    A --> UC8[UC-08 Create & Schedule]
    A --> UC9[UC-09 Manage Community]

    UC1 --- IDP
    UC3 --- AI
    V -.->|generalises| M
```

---

## 2. UC-01 — Sign Up / Log In

| Field | Detail |
|---|---|
| **Actors** | Member (primary), Identity Provider (secondary) |
| **Pre-condition** | App installed; device online |

**Main flow**

1. Member chooses **Continue with Google** or enters email and password.
2. For Google, the system sends an auth request and receives an identity token.
3. The system creates or loads the user record.
4. The system issues a signed session token (**JWT**) and opens the Home tab.

**Alternate flows**

- **2a.** Identity token invalid or expired → error shown; user stays on login screen.
- **3a.** Account suspended → access denied with reason.

**Post-condition:** Member has a valid session; role and level are loaded.

### What to remember

- Two login paths: Google OAuth or email/password.
- Session is a **signed JWT** carrying user_id, role, level, issued_at, expires_at.
- The identity provider is an external system actor, not part of Enigma.

---

## 3. UC-02 — Join Challenge

| Field | Detail |
|---|---|
| **Actors** | Member |
| **Pre-condition** | Logged in; belongs to the community; challenge is **Announced or Live** |

**Main flow**

1. Member opens a challenge and taps **Join**.
2. System checks challenge state and capacity.
3. System adds the member as a participant and shows target, milestones and countdown.

**Alternate flows**

- **2a.** Challenge is Ending or Archived → join refused.
- **2b.** Invite-only challenge and no invite → join refused.

**Post-condition:** Member appears in the participant list; **join XP is awarded**.

### Why Announced or Live?

Announced allows people to commit before the start; Live allows late joiners. Ending/Archived would let someone join after the work is effectively over.

### Join XP

`XP_REWARD.join = 10`. It is awarded on joining, which is a low-cost incentive to start.

---

## 4. UC-03 — Submit Check-in (your use case)

| Field | Detail |
|---|---|
| **Actors** | Member (primary), AI Verification Service (secondary) |
| **Pre-condition** | Member is a participant; challenge is **Live**; last check-in was at least **6 hours** ago |

**Main flow**

1. Member captures or attaches evidence: photo, video, link, quiz or wearable data.
2. System screens it: deadline, proof type, rate limit, duplicate hash; strips EXIF/GPS.
3. System sends evidence to the AI service and receives a verdict with a confidence score.
4. **Confidence ≥ 0.90 → submission is marked verified.**
5. System awards XP and notifies the member.

**Alternate flows**

- **2a.** Duplicate or tampered media → flagged and sent to admin review.
- **4a.** Confidence **0.50–0.89** → sent to the peer queue (**UC-04**).
- **4b.** Confidence **< 0.50** → sent to admin review (**UC-05**).

**Post-condition:** Submission stored with a status; the verdict is logged and **cannot be edited**.

### Where your module appears

Your `routeSubmission` is the decision behind step 4 and alternate flows 4a/4b. The use case deliberately states only the ≥ 0.90 branch in the main flow and pushes the other two to alternates — but the SRS requirement FR-4.4 covers all bands.

### The five statuses in this flow

```text
screening → (AI) → verified
                  → pending_peer → UC-04
                  → pending_admin → UC-05
```

### Why the 6-hour pre-condition is in the use case

It is a business rule, not a UI detail. Enforcing it before evidence processing saves AI cost and prevents spam. `canSubmitCheckIn` returns `TOO_SOON` when the gap is under 6 hours.

---

## 5. UC-04 — Vote on Peer Queue

| Field | Detail |
|---|---|
| **Actors** | Peer Verifier |
| **Pre-condition** | Verifier is **Level 3 or above** and is **not the author** of the submission |

**Main flow**

1. Verifier opens the **Verify** tab and sees a pending submission with the challenge rules.
2. Verifier votes **Approve** or **Reject**.
3. When **three votes agree**, the system records the quorum verdict.
4. Verifiers on the majority side receive verifier XP.

**Alternate flows**

- **3a.** Votes are split → submission escalated to admin review.
- **3b.** No quorum in **24 hours** → escalated to admin review.

**Post-condition:** Submission is verified or rejected, or waits for an admin.

### What “three votes agree” means

`tallyPeerVotes` returns:

- `pending` with fewer than 3 total votes;
- `verified` if 3+ votes and zero rejections;
- `rejected` if 3+ votes and zero approvals;
- `split` if there is any mix at 3+ votes.

### Why a verifier cannot vote on their own submission

FR-4.6 — conflict of interest. The eligibility check excludes the author, and the composite key `(submission_id, verifier_id)` stops duplicate votes.

### Why verifier XP

Risk R5 (verifier apathy). Correct votes earn 5 XP and count toward a Trusted Verifier badge. The daily cap of 20 votes prevents a few people from doing everything and burning out.

---

## 6. UC-05 — Review Escalated Submission

| Field | Detail |
|---|---|
| **Actors** | Community Admin |
| **Pre-condition** | Submission is pending-admin: low confidence, split vote, fraud flag, or appeal |

**Main flow**

1. Admin opens the review queue and sees evidence, AI explanation and any peer votes.
2. Admin accepts or rejects and adds a note.
3. System records the final verdict and notifies the member.

**Alternate flow**

- **2a.** Fraud confirmed → strike added to the member’s account.

**Post-condition:** Submission has a final verdict; the override is stored in the audit log.

### What the admin is really deciding

Not just “accept/reject” but **accountability**: the final verdict records `decided_by = admin`, `decided_at`, and a note. This is the audit trail for disputes and appeals.

### The 72-hour target

Performance requirement: admin review ≤ 72 hours. The queue is not allowed to become a graveyard.

---

## 7. UC-06 — Post / Story / Note

| Field | Detail |
|---|---|
| **Actors** | Member |
| **Pre-condition** | Member belongs to the community |

**Main flow**

1. Member chooses **Post**, **Story** or **Note** and writes content.
2. For a **Post**, the system reads the challenge state and accepts it only while the challenge is **Live** (liveness rule).
3. A **Story** is stored with a 24-hour expiry; a **Note** is checked to be at most **500 characters**.
4. The system publishes the item to the community feed.

**Alternate flows**

- **2a.** Challenge not Live → post refused with “Posting opens when the challenge goes Live”; Story and Note stay available.
- **3a.** Note longer than 500 characters → rejected with the character count.

**Post-condition:** Item appears in the feed; Stories disappear after 24 hours.

### The exact liveness logic

`canPost(surface, state)`:

```ts
if ((surface === "POST" || surface === "VOTE") && state !== "LIVE") {
  return { allowed: false, reason: "CHALLENGE_NOT_LIVE" };
}
return { allowed: true };
```

So:

| Surface | Allowed when |
|---|---|
| POST | only LIVE |
| VOTE | only LIVE |
| COMMENT | any state |
| STORY | any state |
| NOTE | any state |

**Why votes only while Live?** Peer review belongs to an active challenge; after the challenge ends, unresolved cases go to admin rather than staying open for votes.

### Why the rule “explains itself”

Interface principle 2: do not hide the button silently. Tell the user why posting is blocked and what is still allowed. This protects engagement between challenges (risk R4).

---

## 8. UC-07 — View Progress & Leaderboard

| Field | Detail |
|---|---|
| **Actors** | Member |
| **Pre-condition** | Logged in |

**Main flow**

1. Member opens Profile or a challenge.
2. System shows level, XP needed for next level, streak and badges.
3. System shows rank on weekly, all-time and per-challenge leaderboards.

**Alternate flow**

- **2a.** Another member’s profile is private → health data (e.g. weight) is hidden.

**Post-condition:** Read-only; no data changes.

### Why three leaderboards

- **Weekly:** rewards current effort, not past accumulation.
- **All-time:** recognises long-term consistency.
- **Per-challenge:** fair comparison within the same goal.

### Privacy

Health data is sensitive. Visibility is community-scoped, and a private profile hides weight even from community members. This supports GDPR/DPDP and risk R9.

---

## 9. UC-08 — Create & Schedule Challenge

| Field | Detail |
|---|---|
| **Actors** | Community Admin |
| **Pre-condition** | Admin role in the community |

**Main flow**

1. Admin enters title, target, start and end dates, milestones and proof type.
2. System validates dates (start before end, start in the future).
3. System saves the challenge as **Draft** and schedules the Announced and Live transitions.
4. At the start time the server moves the challenge to **Live** and notifies members.

**Alternate flow**

- **2a.** Invalid dates or missing proof type → form errors; nothing saved.

**Post-condition:** Challenge exists in Draft and follows the server-enforced lifecycle.

### Why Draft first?

It lets an admin prepare without announcing. The lifecycle is **Draft → Announced → Live → Ending → Archived**; `stateAt` derives the state from server time, and `transition` rejects illegal jumps.

### Why validation matters

A challenge with `start >= end` or no proof type would be unplayable. Fail at creation, not at the first check-in.

---

## 10. UC-09 — Manage Community

| Field | Detail |
|---|---|
| **Actors** | Community Admin |
| **Pre-condition** | Admin role in the community |

**Main flow**

1. Admin opens community settings.
2. Admin edits description, join policy (public or invite-only) and verification policy.
3. Admin assigns or removes roles (moderator, verifier) and removes members if needed.
4. System records every change in the audit log.

**Alternate flow**

- **3a.** Removing the last admin → refused; the community must keep one admin.

**Post-condition:** Settings and roles updated and logged.

### Why protect the last admin?

Otherwise a community could be left with no one able to run challenges or resolve escalations — an orphaned community. This is a simple invariant enforced by the system.

---

## 11. Use-case relationships to remember

| Relationship | Example |
|---|---|
| **Generalisation** | Peer Verifier is a Member |
| **Include / hand-off** | UC-03 sends `pending_peer` to UC-04, `pending_admin` to UC-05 |
| **Extend** | Appeal (FR-4.8) is a P1 extension of admin review |
| **Pre-condition** | UC-03 requires LIVE and a 6-hour gap |
| **Post-condition** | UC-03 stores an immutable verdict |

> The report does not draw UML «include»/«extend» arrows explicitly; it describes the hand-offs in the flows. If asked, describe them as flow hand-offs rather than claiming a specific UML stereotype.

---

## 12. Use-case viva questions

**Q1. How many use cases and actors?**
Nine use cases; three human actors and two system actors.

**Q2. Which use case contains your module?**
UC-03 Submit Check-in, steps 3–4 and alternates 4a/4b.

**Q3. What triggers UC-04?**
A `pending_peer` route from UC-03.

**Q4. What triggers UC-05?**
Low confidence, fraud flag, split peer vote, no quorum in 24 h, or an appeal.

**Q5. What is the pre-condition of UC-03?**
Participant, challenge Live, at least 6 hours since the last check-in.

**Q6. What are UC-03’s alternate flows?**
Duplicate/tampered media → admin; 0.50–0.89 → peers; < 0.50 → admin.

**Q7. Who can vote in UC-04?**
Level 3+ members who are not the author.

**Q8. What happens on a split vote?**
Escalated to admin (UC-05).

**Q9. What happens if peers do not vote?**
No quorum in 24 h → admin.

**Q10. What is the liveness rule in UC-06?**
Post only while Live; Stories and Notes always; Notes ≤ 500 chars.

**Q11. Why are Stories and Notes always allowed?**
So the community never goes silent between challenges (risk R4).

**Q12. What does UC-07 show?**
Level, XP to next level, streak, badges, and three leaderboards; read-only.

**Q13. What does UC-08 validate?**
Start before end, start in the future, required proof type; saves as Draft.

**Q14. What is the lifecycle in UC-08?**
Draft → Announced → Live → Ending → Archived, server-time driven.

**Q15. What is UC-09’s key invariant?**
A community must keep at least one admin.

**Q16. Which use case is P1?**
Appeal (FR-4.8) is P1; it extends admin review. UC-01 to UC-09 themselves are the core set.

**Q17. Why is the Identity Provider an actor?**
It is an external system that participates in login and returns an identity token.

**Q18. Why is the AI service an actor?**
It is an external system that performs evidence scoring and returns verdict + confidence.

**Q19. What is the post-condition of UC-03?**
Submission stored with a status; verdict logged and immutable.

**Q20. Which use cases award XP?**
UC-02 (join XP), UC-03 (verified check-in XP), UC-04 (correct vote XP), plus milestones/completion through progression.

---

## 13. One-minute use-case answer

> “There are nine use cases and five actors: Member, Peer Verifier as a specialised Member, Community Admin, plus the Identity Provider and AI service as system actors. My module sits inside UC-03 Submit Check-in: after screening and AI review, routeSubmission picks verified, peer or admin. UC-04 consumes pending_peer with three Level 3+ votes, and UC-05 consumes pending_admin. UC-06 enforces the liveness rule, UC-07 is read-only progress, UC-08 creates and schedules a challenge through the server lifecycle, and UC-09 manages the community while protecting the last admin.”

---

**Next:** [[06 DFD and Data Dictionary]].
