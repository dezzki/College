---
title: Verification Pipeline
tags: [enigma, viva, verification, priority-9]
priority: 9
---

# Verification Pipeline — from evidence to verdict

> **Why this matters:** your module is one decision inside this pipeline. Examiners often follow up with “and what happens after your route?” This note gives you the whole chain.

---

## 1. The product rule

Enigma’s second defining rule is **dual verification**:

> An AI model reviews every check-in. High confidence (≥ 0.90) is accepted automatically; medium confidence (0.50–0.89) goes to a quorum of three Level 3+ peers; low-confidence, fraud-flagged or split cases go to a community admin.

“Dual” means **machine + human**, not two machines. The AI is the first filter; humans handle uncertainty and suspicion.

### Why not AI only?

- AI can be wrong on unusual but valid evidence (**false negatives**, risk R2).
- Cheating can look valid to a model (**fake evidence**, risk R1).
- Communities need an accountable human decision for disputes.

### Why not humans only?

- Reviewing every check-in does not scale.
- One organizer’s judgement is slow, awkward and inconsistent (the problem-domain DFD’s weakness).
- Peer review distributes the load across trusted members.

---

## 2. End-to-end flow

```mermaid
flowchart TD
    A[Member captures evidence] --> B[3.1 Screen Submission]
    B -->|wrong proof type / deadline / under 6h| X[Reject with reason]
    B -->|duplicate or tampered| PADM[pending_admin]
    B -->|clean| C[3.2 AI Review]
    C --> D{routeSubmission}
    D -->|>= 0.90| V[verified]
    D -->|0.50–0.89| PP[pending_peer]
    D -->|< 0.50| PADM
    D -->|fraud flag| PADM
    V --> E[4.0 Award XP & Notify]
    PP --> F[3.3 Peer Quorum]
    F -->|3 agree approve| V
    F -->|3 agree reject| R[rejected]
    F -->|split| PADM
    F -->|no quorum in 24h| PADM
    PADM --> G[3.4 Admin Review]
    G -->|accept| V
    G -->|reject| R
```

### The five submission statuses

From the data dictionary:

```text
screening | pending_peer | pending_admin | verified | rejected
```

`verified` and `rejected` are terminal. `pending_peer` and `pending_admin` are waiting states. `screening` is the brief pre-AI state.

---

## 3. Step 3.1 — Screen Submission

Implemented conceptually by `canSubmitCheckIn` plus media screening.

### Checks, in order

1. **Challenge is Live** — otherwise `CHALLENGE_NOT_LIVE`.
2. **Deadline not passed** — otherwise `DEADLINE_PASSED`.
3. **6-hour gap** — otherwise `TOO_SOON`.
4. **Proof type matches** the challenge (FR-4.1).
5. **Duplicate detection** by perceptual hash (FR-4.2).
6. **Strip EXIF/GPS** metadata (privacy, FR-4.2).

### Outcomes

- Clean evidence → AI review.
- Wrong proof type or rate-limit breach → rejected with a reason.
- Duplicate/tampered media → stored as `pending_admin` and flagged; a human looks.
- The report says suspected fraud is stored as pending-admin directly by 3.1.

> **Nuance worth knowing:** fraud can enter in two places — screening can short-circuit to admin, and `routeSubmission` also sends a fraud-flagged AI result to admin. Either way, **fraud never auto-verifies**.

### Why the 6-hour gap?

- Prevents spam and repeated attempts to game the AI.
- At most 1 check-in per challenge per 6 hours per member.
- Enforced on the server, using UTC epoch milliseconds.

---

## 4. Step 3.2 — AI Review

The AI service receives evidence and returns:

- `verdict` ∈ `accept | needs_review | reject`
- `confidence` ∈ `[0.00, 1.00]`
- `explanation`
- `model_version`

The system stores the AI result and calls:

```ts
routeSubmission(confidence, fraudFlag)
```

### The routing table

| Confidence | Fraud | Route | Next owner |
|---:|:---:|---|---|
| `0.90 – 1.00` | false | `verified` | automatic; XP awarded |
| `0.50 – 0.89` | false | `pending_peer` | Level 3+ verifiers |
| `0.00 – 0.49` | false | `pending_admin` | community admin |
| any valid | true | `pending_admin` | community admin |
| outside `[0,1]` | any | `RangeError` | contract violation; logged |

### Performance contract

- AI verdict ≤ **30 seconds**.
- AI precision ≥ **95%**, recall ≥ **90%** on valid evidence.
- Cost below **US $0.03** per check-in.

### Why the AI is asynchronous

The interface table lists “HTTPS, asynchronous job queue”. A 30-second AI call must not block the mobile request; the submission is stored with `status = screening`, and the verdict arrives later. D3 Submissions is the hand-off point, so a slow peer or admin never blocks the AI step.

---

## 5. Step 3.3 — Peer Quorum

### Who can vote

- Level **3 or above**.
- Not the author of the submission (FR-4.6).
- At most **20 peer votes per day** per verifier, to spread the work.

### Code

```ts
export const QUORUM = 3;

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

### Behaviour

| Votes | Result |
|---|---|
| 0, 1 or 2 votes | `pending` |
| 3+ votes, all approve | `verified` |
| 3+ votes, all reject | `rejected` |
| 3+ votes, mixed | `split` |

Examples:

```ts
tallyPeerVotes([])                    // pending
tallyPeerVotes([A])                   // pending
tallyPeerVotes([A, R])                // pending
tallyPeerVotes([A, A, A])             // verified
tallyPeerVotes([R, R, R])             // rejected
tallyPeerVotes([A, A, R])             // split
tallyPeerVotes([A, R, R, A])          // split
```

### Rules around the quorum

- **Three agreeing votes decide.** The report’s wording is “when three votes agree”.
- **A split goes to admin.** Any disagreement at or beyond quorum → `pending_admin`.
- **No quorum within 24 hours → admin.** UC-04 alternate flow 3b.
- **Majority-side verifiers earn verifier XP** (`correct_vote`, 5 XP).
- Votes are append-only; the composite key `(submission_id, verifier_id)` stops double voting.

### Why peer review is not a vote of popularity

Verifiers see the evidence plus the challenge rules, not the author’s identity as a reason to approve. The design relies on Level 3+ status as a trust signal.

### Why verifier apathy is a risk

Risk **R5**: verifier apathy leaves the peer queue empty. Mitigations: verifier XP, a Trusted Verifier badge, a 20-vote daily cap to spread work, monitoring median wait against 24 hours, and auto-escalation to admin.

---

## 6. Step 3.4 — Admin Review

### When a case reaches admin

- Low confidence (`< 0.50`).
- Fraud flag / duplicate / tampering.
- Split peer vote.
- No peer quorum within 24 hours.
- Appeal of a rejection (P1, FR-4.8).

### What the admin sees

- The evidence (media, link, quiz, wearable data).
- The AI verdict, confidence and explanation.
- Any peer votes and the escalation reason.

### What the admin does

1. Accept or reject.
2. Add a note.
3. The final verdict is recorded and the member is notified.

If fraud is confirmed, a **strike** is added to the member’s account (three-strike rule mentioned under R1).

### Override and audit

- An admin may override any verdict (FR-4.7).
- Every override is logged.
- Verdicts, votes and XP events are **append-only** — never updated.
- Admin review target: ≤ **72 hours**.

---

## 7. The data model behind the pipeline

### D3 Submissions

```text
{ @submission_id + user_id + challenge_id + milestone_no
  + proof_type + media_url + media_hash + status
  + ( verdict + confidence + explanation )
  + { peer vote }
  + ( final_verdict + decided_by + decided_at ) }
```

### Tables

| Table | Key columns |
|---|---|
| `submissions` | `submission_id`, `user_id`, `challenge_id`, `proof_type`, `media_url`, `media_hash`, `status`, `confidence`, `final_verdict` |
| `peer_votes` | `(submission_id, verifier_id)`, `vote`, `voted_at` |
| `users` | `user_id`, `handle`, `email`, `role`, `level`, `xp_total`, `streak_days` |
| `xp_events` | `xp_event_id`, `user_id`, `xp_source`, `xp_amount`, `created_at` |

The composite key on `peer_votes` is a database-level guarantee of FR-4.6-style integrity: one verifier, one vote per submission.

---

## 8. Requirements covered by this pipeline

| ID | Requirement | Where handled |
|---|---|---|
| FR-4.1 | Reject wrong proof type or check-in within 6 hours | 3.1 `canSubmitCheckIn` |
| FR-4.2 | Strip EXIF/GPS; flag duplicate images by perceptual hash | 3.1 screening |
| FR-4.3 | AI returns verdict, confidence 0–1, explanation | 3.2 |
| FR-4.4 | Confidence routing | 3.2 **your module** |
| FR-4.5 | Three agreeing Level 3+ votes; split → admin | 3.3 `tallyPeerVotes` |
| FR-4.6 | No self-verification | 3.3 eligibility |
| FR-4.7 | Admin override, logged | 3.4 |
| FR-4.8 | Appeal a rejection (P1) | 3.4 |

---

## 9. The problem this pipeline solves

The problem-domain DFD shows the old process:

| Old step | Weakness |
|---|---|
| 1.0 Announce Challenge | Dates are only text; nothing enforces them |
| 2.0 Enrol Participant | Manual list, easily out of date |
| 3.0 Report Progress | Self-report; the claim is the only evidence |
| 4.0 Review Progress | One person’s judgement; slow, awkward, inconsistent |
| 5.0 Declare Results | No deadline; late claims still count |

The solution DFD replaces step 4.0 with:

```text
3.1 screening → 3.2 AI → 3.3 peers → 3.4 admin
```

and replaces informal chat stores with structured tables D1–D5. That is the direct answer to “what did your project actually replace?”

---

## 10. Likely pipeline viva questions

**Q1. What is dual verification?**
AI review first; peers or an admin decide uncertain, fraudulent or split cases. Machine plus human.

**Q2. What are the three confidence bands?**
≥ 0.90 verified; 0.50–0.89 peers; < 0.50 admin.

**Q3. Who is eligible to peer-verify?**
A Level 3+ member who is not the submission’s author.

**Q4. How many peer votes are needed?**
Three agreeing votes. A split goes to admin.

**Q5. What if only two peers vote?**
The result stays `pending`; after 24 hours without quorum it escalates to admin.

**Q6. Can a verifier vote twice?**
No — the composite primary key `(submission_id, verifier_id)` prevents it.

**Q7. What happens to a fraud-flagged 0.97 submission?**
`pending_admin`. Fraud overrides confidence.

**Q8. What does the admin see?**
Evidence, AI explanation and confidence, peer votes, escalation reason.

**Q9. Is the admin’s decision final?**
Yes. It is recorded as the final verdict, with `decided_by = admin`, and the override is audited.

**Q10. Why is D3 the hand-off point?**
Each step writes a status and the next step reads submissions waiting for it. A slow human does not block the AI stage, and vice versa.

**Q11. What is the AI time target?**
≤ 30 seconds.

**Q12. What is the peer time target?**
≤ 24 hours.

**Q13. What is the admin time target?**
≤ 72 hours.

**Q14. What accuracy targets exist?**
Precision ≥ 95%, recall ≥ 90%.

**Q15. Why prefer recall over precision?**
A false negative wrongly punishes an honest member. It is better to send uncertain cases to humans than to reject valid proof (risk R2 mitigation).

**Q16. What is the cost ceiling?**
Below US $0.03 per AI check-in.

**Q17. What is stripped from media and why?**
EXIF/GPS metadata — privacy. Evidence is visible only inside its community.

**Q18. What is perceptual hashing for?**
Detecting duplicate/reused images even if bytes differ slightly.

**Q19. What are the three strikes?**
R1 management: reject with a clear reason, apply the three-strike rule, tighten the proof type of the affected challenge.

**Q20. Where does XP start?**
Only after a check-in is `verified`; 4.0 Award XP reads verified check-ins.

---

## 11. One-minute pipeline answer

> “A check-in is screened for liveness, deadline, proof type, the six-hour gap, EXIF/GPS and duplicate hashes. Clean evidence goes to the AI, which returns a verdict, confidence and explanation. My router sends ≥ 0.90 to verified, 0.50–0.89 to the peer queue, and below 0.50 or fraud to admin. Three Level 3+ peers who are not the author must agree; a split or a 24-hour timeout escalates to admin. The admin sees the evidence, AI explanation and votes, and their accept/reject is final and audited. Only verified check-ins earn XP, and all verdicts, votes and XP events are append-only.”

---

**Next:** [[03 Complete Report Map]] for the rest of the 59 pages.
