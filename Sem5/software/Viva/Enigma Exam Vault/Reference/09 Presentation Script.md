---
title: Presentation Script
tags: [enigma, viva, presentation, script, priority-9]
priority: 9
---

# Presentation Script

> Say these out loud. Do not read them for the first time in the exam.
> Your voice should sound like explanation, not recitation.

---

## 1. The 20-second opener

> “Enigma is a mobile-first social platform where communities run time-boxed challenges and progress is proved with evidence, not self-reported. An AI reviews every check-in, and uncertain or suspicious cases go to peers or an admin. I built the routing module that makes that decision.”

---

## 2. The 2-minute presentation

> “Our problem was that social platforms reward attention, not achievement. Goal groups on WhatsApp or Discord have no deadlines, no proof, and no structure — progress is just a claim in a chat.
>
> Enigma fixes that with four rules: server-enforced deadlines, dual verification, a liveness rule, and progression. A challenge moves through Draft, Announced, Live, Ending and Archived. Members submit evidence at check-ins. An AI reviews each one and returns a confidence score between 0 and 1, plus a fraud flag.
>
> My module is `routeSubmission`, in `src/verification.ts`, and it implements FR-4.4. It first rejects a confidence outside 0 to 1 with a `RangeError`. Then fraud is checked first: any flagged submission goes to `pending_admin`, even at 0.99, because anti-cheat needs a human. Otherwise, confidence of at least 0.90 is verified automatically; 0.50 up to but not including 0.90 goes to the peer queue; below 0.50 goes to admin.
>
> It’s a pure function — no database, no clock, no network — so it’s fully testable. Its cyclomatic complexity is 6: five predicates plus one. I drew the flow graph, found six independent paths, and tested them. Then I used equivalence partitioning and boundary value analysis around 0, 0.50, 0.90 and 1. That gave 24 tests, and all 24 passed. Across the team, 84 automated tests pass.
>
> The route feeds the rest of the pipeline: peer cases need three agreeing Level 3+ votes, a split or a 24-hour timeout goes to admin, and only verified check-ins earn XP.”

**Delivery notes**

- Pause after “even at 0.99”.
- Slow down on the three bands; use your hand to show the number line.
- “24 of 24” and “84 of 84” are your evidence — say them clearly.

---

## 3. The 5-minute presentation

### 0:00–0:40 — Problem

> “Modern social platforms are excellent at keeping us scrolling and bad at helping us achieve anything. A gym group on WhatsApp can announce ‘lose 5 kg in 30 days’, but progress is a text message. There’s no deadline that actually closes, no proof, and no fair way to challenge a claim. We identified three failures: self-report, no deadline, and engagement without distraction. Duolingo and Habitica are single-player; Strava verifies only fitness; Reddit and Discord reward activity, not outcomes.”

### 0:40–1:20 — Product

> “Enigma is a mobile-first platform for time-boxed community challenges. A challenge has a target, milestones, a proof type, and a server-enforced lifecycle: Draft, Announced, Live, Ending, Archived. Members join, submit evidence at check-ins, and receive a verdict. Four rules define the product: deadlines, dual verification, the liveness rule — mission posts only while Live, while Stories and Notes stay open — and progression through XP, levels, streaks and badges.”

### 1:20–2:10 — Architecture

> “The SRS follows IEEE 830. The DFDs move from the manual problem domain to a solution domain with four processes and five stores. Level 1 is Authenticate, Run Challenges and Feed, Verify Check-in, and Award XP and Notify. Verify Check-in decomposes into screening, AI review, peer quorum and admin review. D3 Submissions is the hand-off point, so a slow human never blocks the AI. The design is structured: transaction analysis at Level 1, transform analysis for verification, and small pure functions at the leaves.”

### 2:10–3:30 — Your module

> “I own the confidence router. After the AI reviews evidence, it returns a verdict, a confidence from 0 to 1, and an explanation. Screening may also raise a fraud flag.
>
> `routeSubmission` takes confidence and fraudFlag. The first check validates the range — anything outside 0 to 1 throws a `RangeError`, because the AI contract is 0 to 1 and routing corrupt data would hide a bug. The second check is fraud, and it comes before confidence deliberately: a duplicate or tampered image can look perfectly valid to the model, so a fraud flag always goes to `pending_admin`, even at 0.99.
>
> Otherwise the bands are: at least 0.90 verified, 0.50 to below 0.90 peer, below 0.50 admin. The boundaries are inclusive at the bottom of each band: 0.90 is verified, 0.50 is peer. One weakness worth noting is that `NaN` would fall through to admin; a production hardening would add `Number.isFinite`.”

### 3:30–4:30 — Testing

> “For white-box testing I drew a flow graph with 12 nodes and 16 edges. Five predicate nodes — the two halves of the range check, fraud, and the two thresholds — give V(G) = 6. Edges give 16 minus 12 plus 2, also 6; the graph has six regions. I listed six independent paths and ran one test per path. Then black-box: five confidence equivalence classes plus two fraud classes, and twelve boundary tests around 0, 0.50, 0.90 and 1. That is 24 tests, all passing. The important rows are 0.50 going to peer, 0.90 going to verified, and 1.01 throwing. The project total is 84 tests, all green.”

### 4:30–5:00 — Close

> “After my route, three Level 3+ peers decide a peer case; a split or a 24-hour timeout escalates to admin; the admin’s decision is final and audited. Only verified check-ins earn XP. The result is a system where a claim is not accepted because someone typed it — it is accepted because evidence survived verification. Thank you.”

---

## 4. Whiteboard version

If asked to explain at the board, draw this — it takes 30 seconds and looks confident.

```text
confidence
0.00        0.50              0.90          1.00
  |-----------|-----------------|-------------|
   pending_admin   pending_peer     verified

fraud = true  →  pending_admin  (overrides everything)
outside 0..1  →  RangeError
```

Then add the code skeleton:

```text
validate → fraud? → >=0.90? → >=0.50? → else
```

Then the flow graph if asked.

---

## 5. Demo script (if you show the prototype)

### Screen 1 — Home

> “This is the member’s Home tab: Live challenges with a server-driven countdown and progress. Time is always visible because deadlines are the product.”

### Screen 2 — Check-in

> “Here the evidence has been screened, and the AI returned confidence 0.93. That is at least 0.90, so the route is verified — my function returns `verified` — and XP is awarded.”

### Screen 3 — Verify tab

> “This case scored 0.72, so it is in the peer queue. A Level 3+ member who is not the author can approve or reject. Three agreeing votes decide; a split goes to admin.”

### Screen 4 — Community

> “This challenge is only Announced, so the liveness rule locks mission posting — but Stories and Notes remain open, so the community doesn’t go silent.”

### Screen 5 — Admin dashboard

> “The admin sees the challenge wizard, the review queue for low-confidence, split or duplicate cases, and completion rates.”

### If the demo fails

Do not debug live for more than 15 seconds. Say:

> “The prototype is a set of pure functions tested with `npm test`; I can show the test output instead.”

Then show the 84-pass result or explain the module. Have a screenshot ready if possible.

---

## 6. Transition lines

Use these to move between sections without “um”:

- Problem → product: *“So the question was: how do you make a claim prove itself?”*
- Product → architecture: *“To enforce that, the system needs a pipeline, not a timeline.”*
- Architecture → your module: *“The decision point in that pipeline is mine.”*
- Module → testing: *“Because it’s pure, I can prove the decision exhaustively.”*
- Testing → close: *“That evidence is what the project is about.”*

---

## 7. If you blank

1. **Stop talking.** Take one breath.
2. Look at the number line in your head: `0 — 0.50 — 0.90 — 1`.
3. Say the next sentence from the one-paragraph summary:

> “It validates confidence, sends fraud to admin, auto-verifies at least 0.90, sends 0.50 to 0.89 to peers, and the rest to admin.”

4. Then add the evidence: “V(G) is 6, and 24 of 24 tests pass.”

You cannot be silent for more than three seconds; the number line always restarts you.

---

## 8. Body language and delivery

- Stand still, feet planted; use hands only for the three bands.
- Make eye contact with each examiner once per section.
- Speak 10% slower than you think you need to.
- When you state a number, pause for half a second after it.
- If interrupted, finish the current sentence, then answer. Do not argue.
- If you don’t know: *“I don’t have that detail memorised, but the design rationale is…”* — then reason from the four rules.

---

## 9. The five sentences that must be automatic

1. “`routeSubmission` implements FR-4.4.”
2. “Fraud is checked before confidence, so a flagged 0.99 goes to admin.”
3. “0.90 is verified and 0.50 is peer, because both comparisons are greater-than-or-equal.”
4. “V(G) is 6: 16 edges, 12 nodes, 5 predicates, 6 regions.”
5. “24 of 24 tests pass; the project has 84 of 84.”

---

## 10. Closing line

> “Enigma doesn’t ask people to trust a claim. It asks the claim to survive verification — first by AI, then by peers or an admin. My module is the point where that decision becomes a route.”

---

**Next:** [[10 Mock Viva]].
