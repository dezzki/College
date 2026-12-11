---
title: Mock Viva
tags: [enigma, viva, mock, questions, priority-9]
priority: 9
---

# Mock Viva — 60 questions

> Cover the answers, answer aloud, then check. Mark any stumble and revisit that note.
> **Rule:** answer in 2–4 sentences. Stop. Let the examiner ask the next question.

---

## Part A — Your module (1–20)

**1. What is your module?**
`routeSubmission`, in `src/verification.ts`. It decides where a submission goes after AI review, per FR-4.4.

**2. What are its inputs and output?**
Confidence (number, 0–1) and a fraud flag (boolean). It returns `verified`, `pending_peer` or `pending_admin`; invalid confidence throws `RangeError`.

**3. Walk me through the code.**
Validate the 0–1 range; then if fraud, admin; else if ≥ 0.90 verified; else if ≥ 0.50 peer; else admin; return the route.

**4. Why is fraud checked before confidence?**
A fraud flag is a safety signal independent of the score. A duplicated or tampered image can score 0.99. A human must review it, so fraud overrides confidence.

**5. What happens for confidence 0.90 and fraud false?**
`verified`. The comparison is `>=`.

**6. What happens for confidence 0.50 and fraud false?**
`pending_peer`. The comparison is `>=`.

**7. What happens for 0.89?**
`pending_peer` — the peer band is 0.50 up to but not including 0.90.

**8. What happens for 1.01?**
`RangeError`; valid confidence cannot exceed 1.

**9. What happens for −0.5 and fraud true?**
`RangeError`. Validation runs before the fraud check.

**10. What is the type of the return value?**
A TypeScript string union `Route`: `"verified" | "pending_peer" | "pending_admin"`.

**11. What does the function not do?**
It does not call the AI, touch the database, read the clock, or decide the final verdict. It only routes.

**12. What is V(G) and how did you get it?**
6. Edges and nodes: 16 − 12 + 2 = 6. Predicates: 5 + 1 = 6. Regions: 6.

**13. Which nodes are predicates?**
1, 2, 4, 6 and 8 — the two halves of the range check, fraud, the auto-verify threshold, and the peer threshold.

**14. Why is the range condition two nodes?**
It is two simple conditions joined by `||`. Each is a separate decision for basis-path coverage, and short-circuit evaluation makes them distinct control points.

**15. List the six independent paths.**
P1 1–3–12; P2 1–2–3–12; P3 1–2–4–5–11–12; P4 1–2–4–6–7–11–12; P5 1–2–4–6–8–9–11–12; P6 1–2–4–6–8–10–11–12.

**16. Why does P1 skip node 2?**
If `confidence < 0` is true, `||` short-circuits, so `confidence > 1` is not evaluated; control goes to the throw.

**17. How many tests did you run and what kinds?**
24: 6 path, 6 equivalence-partition, 12 boundary-value. All passed.

**18. Which EP test proves fraud overrides confidence?**
EP-V6: confidence 0.70, fraud true → `pending_admin` (0.70 would otherwise be peer).

**19. Which boundary tests pin the thresholds?**
BV-V5 (0.50 → peer), BV-V8 (0.90 → verified), and BV-V12 (1.01 → error).

**20. What is one weakness?**
`NaN` compares false to everything, so it would fall through to `pending_admin`. A production hardening would add `Number.isFinite(confidence)`.

---

## Part B — Verification pipeline (21–32)

**21. What happens after your function returns `verified`?**
XP is awarded and the member is notified; the submission is terminal.

**22. What happens after `pending_peer`?**
Level 3+ verifiers who are not the author vote. Three agreeing votes decide; a split goes to admin.

**23. What does `tallyPeerVotes` return for fewer than three votes?**
`pending`.

**24. Two approvals, one rejection?**
`split` — any mix at quorum escalates.

**25. Four approvals?**
`verified` — 3+ votes, zero rejections.

**26. What if peers never reach quorum?**
After 24 hours the case escalates to admin.

**27. Who can be a peer verifier?**
A Level 3 or above member who is not the submission’s author.

**28. Can a verifier vote twice?**
No. The composite key `(submission_id, verifier_id)` prevents it, and eligibility is checked.

**29. What happens to a duplicate image at screening?**
It is flagged and stored as `pending_admin`; a human reviews it.

**30. What does the admin see?**
Evidence, AI verdict/confidence/explanation, peer votes, and the escalation reason. They accept or reject with a note.

**31. Is the admin decision auditable?**
Yes — final verdict, `decided_by`, `decided_at`, note; verdicts and votes are append-only.

**32. What is the difference between route and final verdict?**
Route is the next workflow destination; final verdict is `verified` or `rejected`, decided by AI, peers or admin.

---

## Part C — Report-wide (33–55)

**33. What is the project title?**
*Enigma — Social Challenges with Real Outcomes.*

**34. Who is on the team?**
Vansh Garg, Natya Vidhan Biswas, Sarthak Maurya, Sehej Arora; supervisor Prof. Anjali Thukral.

**35. What are the three problem failures?**
Self-report, no deadline, engagement without distraction.

**36. What are the four product rules?**
Deadlines, dual verification, liveness rule, progression.

**37. What are the pilot communities?**
Hackathon A (college hackathon group) and Anytime Fitness (gym).

**38. What are the MVP targets?**
At least two full challenge cycles, both verification paths, deadlines and liveness enforced, ≥ 45% completion, ≥ 25% day-7 retention.

**39. What is out of scope?**
Cash staking/payments, advertising, anonymous posting, dating, e-commerce. Chat, wearables and marketplace are deferred.

**40. What is the lifecycle?**
Draft → Announced → Live → Ending → Archived, enforced by server UTC.

**41. What is the liveness rule?**
Mission Posts and votes only while Live; comments, Stories and Notes always open. Notes ≤ 500 characters, Stories expire after 24 h.

**42. What are the five tabs?**
Home, Community, Verify, Discover, Profile.

**43. How many actors and use cases?**
Three human actors — Member, Peer Verifier, Community Admin — plus two system actors — Identity Provider and AI service. Nine use cases.

**44. What are the five functional requirement groups?**
FR-1 Accounts, FR-2 Communities and Challenges, FR-3 Content and Liveness, FR-4 Verification, FR-5 Progression and Notifications.

**45. What is P0 vs P1?**
P0 is required for the MVP; P1 is planned for v1. P1 features are cut first under pressure.

**46. What are the performance targets?**
App launch < 2.5 s; feed < 1 s p95; AI ≤ 30 s; peer ≤ 24 h; admin ≤ 72 h; 1,000 concurrent MVP; 99.9% availability; precision ≥ 95%, recall ≥ 90%; < $0.03/check-in.

**47. What are the five data stores?**
D1 Users, D2 Challenges, D3 Submissions, D4 Posts, D5 XP Ledger.

**48. What are the four Level 1 processes?**
Authenticate User; Run Challenges and Feed; Verify Check-in; Award XP and Notify.

**49. What are the four verification sub-processes?**
Screen Submission; AI Review; Peer Quorum; Admin Review.

**50. What does “balanced DFD” mean?**
The child diagram’s external inputs and outputs match the parent process exactly; no flow or entity appears or disappears.

**51. What is the difference between transaction and transform analysis?**
Transaction: a controller dispatches by request type. Transform: input → central transform → output. Level 1 uses transaction; process 3.0 uses transform.

**52. What are cohesion and coupling?**
Cohesion is how focused a module is; coupling is how dependent modules are. The design aims for high cohesion and low coupling.

**53. What is the critical path?**
1 → 3 → 4 → 5 → 6 → 7 → 8 → 9: requirements, DFDs, design, three coding phases, testing, MVP pilot. A slip there delays the pilot, so scope is cut rather than the date moved.

**54. What are the top risks?**
R1 cheating (70%, catastrophic), R2 AI false negatives (60%, catastrophic), R3 scope creep (60%, critical), R4 activity drop (55%), R5 verifier apathy (45%).

**55. Why is R9 managed despite being below the cut-off?**
R9, privacy breach, has catastrophic impact (1) even at 30% probability, so it gets a full RMMM plan anyway.

**56. How many tests in total?**
84: 81 from the four members plus 3 core lifecycle/posting tests. All pass.

**57. Which module has the highest complexity?**
`routeSubmission` and `tallyPeerVotes` tie at V(G) = 6. `canSubmitCheckIn` and `levelForXp` are 5.

**58. What is traceability?**
Mapping each requirement to the design module and the tests that verify it. E.g. FR-4.4 → `routeSubmission` → 24 tests.

**59. Why append-only data?**
Verdicts, votes and XP events must preserve history for audits, disputes and appeals; updates would destroy the trail.

**60. Name two references that shaped the testing chapter.**
McCabe’s “A Complexity Measure” for cyclomatic complexity, and Myers et al., *The Art of Software Testing*, for black-box methods. IEEE 830 shaped the SRS.

---

## Part D — Hard or unexpected questions

### “Why is your function only 15 lines but complexity 6?”

> “Complexity counts decisions, not lines. There are five independent predicates — two range checks, fraud, and two thresholds — so V(G) is 6. The function is small but decision-dense, which is exactly why it needs six basis paths.”

### “Why not just let the AI decide everything?”

> “Two reasons: false negatives and fraud. A valid but unusual photo can score low, and a duplicated image can score high. Dual verification uses humans for exactly the cases where the model is uncertain or suspicion is independent of confidence. It also gives the community an accountable decision for disputes.”

### “Why not send all uncertain cases to the admin?”

> “It doesn’t scale. Admins are scarce; Level 3+ peers are the community’s trusted reviewers. Peers handle the middle band, admins handle low confidence, fraud and splits.”

### “What is the difference between verification and validation?”

> “Verification asks ‘did we build the product right?’ — does it meet the SRS, e.g. FR-4.4. Validation asks ‘did we build the right product?’ — does it solve the user’s problem, e.g. the pilot’s completion and retention targets. Testing supports both: module tests verify requirements; pilots validate the product.”

### “What would you improve?”

> “Three things: reject `NaN` explicitly with `Number.isFinite`; record every route decision as an append-only event for observability; and load thresholds from configuration so they can be recalibrated without a code change. The current design is correct for the MVP contract.”

### “What if the AI service is down?”

> “The pipeline is asynchronous and D3 is the hand-off point. A submission can remain in `screening` and be retried by the queue; it should not be silently verified or rejected. Operationally, the AI service is a dependency and its failure is an availability risk.”

### “Why does `levelForXp` throw `TypeError` for 12.5 but `RangeError` for −10?”

> “12.5 is a number but not a whole number — the wrong kind of value, so `TypeError`. −10 is a whole number outside the valid domain, so `RangeError`.”

### “Why 0.90 and 0.50? Why not 0.80?”

> “The thresholds are product decisions from the SRS, balancing automation and risk. They are named constants precisely so they can be recalibrated as the AI’s precision and recall are measured in the pilot.”

### “What if a member submits at exactly the deadline?”

> “`canSubmitCheckIn` uses `now > endAt`, so `now = endAt` is allowed; one millisecond after is `DEADLINE_PASSED`. The cut-off is atomic and uses server time.”

### “Can a member verify their own submission?”

> “No — FR-4.6, and the peer quorum excludes the author. The database composite key also prevents a second vote by the same verifier.”

### “Why is `pending_peer` not a final verdict?”

> “It is a queue state. The evidence has not been accepted or rejected; three peers still have to agree. Only `verified` and `rejected` are terminal.”

### “What happens if all three peers reject?”

> “`tallyPeerVotes` returns `rejected`; the member is notified. A rejection can be appealed to an admin (FR-4.8, P1).”

### “What is the biggest risk to your module?”

> “Invalid AI output — a confidence outside 0–1 or `NaN`. The range check handles the first loudly; the second is the known hardening gap. Contract testing with the AI service would catch both.”

### “Why did you not use machine learning for routing?”

> “The routing rule is a business policy, not a prediction problem. A deterministic, auditable function is easier to test, explain and change than a model. The ML belongs in the evidence scoring, where the confidence comes from.”

---

## Part E — Rapid-fire numbers

| Prompt | Answer |
|---|---|
| Confidence for auto-verify | 0.90 |
| Confidence for peer | 0.50 |
| Check-in gap | 6 hours |
| Peer quorum | 3 votes |
| Peer level | 3+ |
| Peer timeout | 24 hours |
| Admin target | 72 hours |
| AI target | 30 seconds |
| V(G) yours | 6 |
| E, N yours | 16, 12 |
| Predicates yours | 5 |
| Your tests | 24 |
| Project tests | 84 |
| Lifecycle states | 5 |
| DFD stores | 5 |
| Level 1 processes | 4 |
| Verification sub-processes | 4 |
| Use cases | 9 |
| Human actors | 3 |
| System actors | 2 |
| MVP completion target | 45% |
| Day-7 retention | 25% |
| AI precision / recall | 95% / 90% |
| AI cost ceiling | $0.03 |
| Max level | 100 |
| Level 2 XP | 282 |
| Level 3 XP | 519 |
| Level 100 XP | 100,000 |
| XP: join / check-in / milestone / completion / vote | 10 / 25 / 50 / 200 / 5 |

---

## Part F — How to handle a question you cannot answer

Use one of these three, then reason from the four rules:

1. **Reframe:** “That’s not a detail I memorised, but the design rationale is…”
2. **Narrow:** “I can answer for my module: …”
3. **Reason:** “Given the SRS constraint that deadlines use server time, the consistent answer would be…”

Never invent a number. Never say “I don’t know” and stop. Always add one sentence of reasoning.

---

## Scoring yourself

- **18–20 on Part A:** you are ready. Focus on Parts C–D.
- **14–17 on Part A:** re-read [[01 Your Module - routeSubmission]] and redraw the flow graph.
- **Below 14:** stop reading and write the code, node table, and six paths from memory. Repeat tomorrow morning.
- **Part C below 70%:** read [[03 Complete Report Map]] and the rapid numbers.
- **Any “deer in headlights” moment:** go back to the number line `0 — 0.50 — 0.90 — 1`.

---

**Next:** [[11 Rapid Revision]].
