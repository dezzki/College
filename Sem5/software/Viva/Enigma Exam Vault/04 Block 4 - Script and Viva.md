---
title: Block 4 — Script and Viva
tags: [enigma, viva, 3-hour, script]
priority: 10
---

# Block 4 — Script and Viva

> **Time: 30 minutes.** Read the script, then say it aloud twice. Do not memorise every word; memorise the sequence.

---

## The 30-second version

> “Enigma is a mobile-first platform for time-boxed community challenges where progress is proved with evidence, not self-reported. An AI reviews each check-in, and my module routes it: at least 0.90 is verified, 0.50 to 0.89 goes to peers, and below 0.50 or fraud goes to an admin. It’s pure, V(G) is 6, and all 24 of my tests pass.”

---

## The 2-minute script

> “Our problem was that social platforms reward attention, not achievement. Goal groups on WhatsApp have no deadlines, no proof and no structure — progress is just a claim in a chat.
>
> Enigma fixes that with four rules: server-enforced deadlines, dual verification, a liveness rule, and progression. A challenge moves through Draft, Announced, Live, Ending and Archived. Members submit evidence at check-ins. The AI returns a confidence score from 0 to 1 and a fraud flag.
>
> My module is `routeSubmission` in `src/verification.ts`, implementing FR-4.4. It first rejects a confidence outside 0 to 1 with a `RangeError`. Then fraud is checked first: any flagged submission goes to `pending_admin`, even at 0.99, because anti-cheat needs a human. Otherwise, at least 0.90 is verified; 0.50 up to but not including 0.90 goes to the peer queue; below 0.50 goes to admin.
>
> It’s a pure function — no database, clock or network — so it’s fully testable. Its cyclomatic complexity is 6: five predicates plus one. I drew the flow graph, found six independent paths, and tested them. Then equivalence partitioning and boundary value analysis around 0, 0.50, 0.90 and 1. That gave 24 tests, all passing. Across the team, 84 tests pass.”

### Delivery notes

- Pause after “even at 0.99”.
- Use your hand for the three bands.
- Say “24 of 24” and “84 of 84” clearly.

---

## The 5-minute outline

If they give you more time, expand in this order:

1. **Problem** — self-report, no deadline, distraction.
2. **Product** — four rules, lifecycle, pilots.
3. **Architecture** — DFD, four processes, five stores, structured design.
4. **Your module** — code, order, boundaries.
5. **Testing** — V(G), paths, 24/84.
6. **Close** — route → peers/admin → XP.

---

## First-person ownership lines

Use these if asked “how did you build it?”:

- “I started from the AI contract — confidence is 0 to 1 — so the first guard is the range check.”
- “I put fraud before confidence because a duplicate can score 0.99; safety must override the score.”
- “I used named constants so the code reads like FR-4.4.”
- “I kept it pure so I could test every path without a database.”
- “I tested the boundaries explicitly because off-by-one is the likely bug in a threshold function.”
- “I chose a string union for the route so the compiler rejects any other value.”

---

## Whiteboard

Draw this and narrate:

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

Only draw the 12-node graph if asked.

---

## 25 questions — answer aloud

**1. What is Enigma?**
A mobile-first app for time-boxed community challenges with verified proof.

**2. What problem does it solve?**
Self-report, no deadlines, distraction.

**3. Four rules?**
Deadlines, dual verification, liveness, progression.

**4. Lifecycle?**
Draft → Announced → Live → Ending → Archived.

**5. Liveness rule?**
Posts/votes only Live; comments, Stories, Notes always.

**6. Actors?**
Member, Peer Verifier, Admin; plus Identity Provider and AI.

**7. Your module?**
`routeSubmission` in `src/verification.ts`.

**8. Requirement?**
FR-4.4.

**9. Inputs and output?**
Confidence, fraud flag → `verified`, `pending_peer`, `pending_admin`; invalid → `RangeError`.

**10. At 0.90?**
Verified, because `>=`.

**11. At 0.50?**
Peer, because `>=`.

**12. At 0.89?**
Peer.

**13. At 1.01?**
`RangeError`.

**14. Fraud at 0.99?**
`pending_admin`.

**15. Why fraud first?**
Fraud is independent of confidence; a high score must not clear a fraud alarm.

**16. Why validate first?**
Invalid data should fail loudly, not be routed.

**17. V(G)?**
6.

**18. How calculated?**
`16 − 12 + 2`, `5 + 1`, six regions.

**19. Predicates?**
1, 2, 4, 6, 8.

**20. Paths?**
Six.

**21. Tests?**
24: 6 path, 6 EP, 12 BVA.

**22. Project tests?**
84, all pass.

**23. Route vs verdict?**
Route is the next queue; verdict is the final accept/reject.

**24. After `pending_peer`?**
Three Level 3+ peers vote; split or 24-hour timeout → admin.

**25. After `pending_admin`?**
Admin reviews evidence, AI explanation and votes; accepts or rejects with a note.

---

## If you blank

1. Stop. Breathe.
2. Picture the number line: `0 — 0.50 — 0.90 — 1`.
3. Say:

> “It validates confidence, sends fraud to admin, auto-verifies at least 0.90, sends 0.50 to 0.89 to peers, and the rest to admin.”

4. Add: “V(G) is 6, and 24 of 24 tests pass.”

---

## If you do not know

Do not invent a number. Say:

> “I don’t have that detail memorised, but I can reason from the design. The SRS requires X, so the consistent answer would be Y.”

Then give one sentence from the four rules or the pipeline.

---

## Final spoken run

Set a timer for 2 minutes. Say the script without looking. If you finish early, add the testing detail. If you run over, cut the problem background, not your module.

**Next:** [[05 Block 5 - Drills and Rapid Revision]].
