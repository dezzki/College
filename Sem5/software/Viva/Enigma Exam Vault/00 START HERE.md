---
title: START HERE — 3-Hour Viva
tags: [enigma, viva, start, 3-hour]
priority: 10
---

# START HERE — 3-Hour Viva

> **This vault is a 3-hour course.** Do not read `Reference/` during the three hours. It is backup only.

**Your exam:** tomorrow morning.
**Your report identity:** Vansh Garg, Roll no. 25821.
**Your module:** `routeSubmission` in `src/verification.ts` — **FR-4.4**.
**Your evidence:** 24/24 tests, V(G) = 6.

---

## The only timetable

| Time | Open this | Do this |
|---|---|---|
| **0:00–0:20** | [[01 Block 1 - Basics and Product]] | Learn what a function is, what Enigma is, the four rules |
| **0:20–1:05** | [[02 Block 2 - Your Module]] | Learn your code line by line; write it from memory |
| **1:05–1:30** | [[03 Block 3 - Testing]] | Flow graph, V(G), six paths, 24 tests |
| **1:30–2:00** | [[04 Block 4 - Script and Viva]] | Say the 2-minute script twice; answer questions |
| **2:00–2:25** | [[05 Block 5 - Drills and Rapid Revision]] | Active recall; numbers and traps |
| **2:25–2:40** | [[06 Backup - Whole Report]] | Only the broad facts, for examiner questions |
| **2:40–3:00** | [[04 Block 4 - Script and Viva#The 2-minute script]] | Final spoken run, no notes |

If you fall behind, **cut Block 6 first**. Never cut Block 2.

---

## Rules for the next three hours

1. **Phone face down.** One browser tab. No YouTube.
2. **Write by hand.** Reading is not studying.
3. **Say answers aloud.** The viva is spoken, not written.
4. **Do not reread a whole note after a stumble.** Reread only the matching section.
5. **Do not try to learn all 59 pages.** Learn your module deeply; learn the rest broadly.
6. **Stop at 3:00.** A clear 80% beats an exhausted 100%.

---

## The paragraph you must never forget

> “My module is `routeSubmission`, in `src/verification.ts`. It implements FR-4.4. After the AI reviews a check-in, it gives a confidence score from 0 to 1 and a fraud flag. My function first rejects a confidence outside 0–1 with a `RangeError`. A fraud-flagged submission always goes to `pending_admin`, even at 0.99. Otherwise confidence ≥ 0.90 is `verified`, 0.50 to below 0.90 is `pending_peer`, and below 0.50 is `pending_admin`. It is a pure function with cyclomatic complexity 6 — five predicates plus one — and I tested all six independent paths plus equivalence classes and boundary values: 24 of 24 passed.”

---

## The number line

```text
0.00        0.50              0.90          1.00
  |-----------|-----------------|-------------|
   pending_admin   pending_peer     verified

fraud = true  → pending_admin
outside 0..1  → RangeError
```

---

## The five sentences

1. “`routeSubmission` implements FR-4.4.”
2. “Fraud is checked before confidence, so a flagged 0.99 goes to admin.”
3. “0.90 is verified and 0.50 is peer because both comparisons are `>=`.”
4. “V(G) is 6: 16 edges, 12 nodes, 5 predicates, 6 regions.”
5. “24 of 24 of my tests pass; the project has 84 of 84.”

---

## If you have only 30 minutes

1. **15 min:** [[02 Block 2 - Your Module]] — code, number line, V(G).
2. **5 min:** [[03 Block 3 - Testing]] — six paths and 24 tests.
3. **5 min:** [[04 Block 4 - Script and Viva#The 2-minute script]] — say it once.
4. **5 min:** [[05 Block 5 - Drills and Rapid Revision#Rapid numbers]] — numbers.

## If you have only 10 minutes

Say this five times:

> “`routeSubmission` implements FR-4.4. It validates confidence 0 to 1, sends fraud to admin, auto-verifies at least 0.90, sends 0.50 to 0.89 to peers, and below 0.50 to admin. It is pure, V(G) is 6, and 24 of 24 tests pass.”

Then breathe. You are not expected to know everything. You are expected to explain your decision clearly.

---

## Final checklist

- [ ] I can write the function from memory.
- [ ] I can draw the number line.
- [ ] I can state V(G) = 6 three ways.
- [ ] I can list six paths.
- [ ] I can state 24/24 and 84/84.
- [ ] I can explain why fraud is before confidence.
- [ ] I can explain route vs verdict.
- [ ] I can give the 2-minute script without notes.
- [ ] I know one limitation to mention.
