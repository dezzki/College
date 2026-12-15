# Artificial Intelligence — PYQ Question Bank (Syllabus-Based)

**Course:** Artificial Intelligence — DSC-16 / DSE / GE-6c (NEP UGCF 2022)
**Syllabus authority:** `Guidelines_AI.pdf` (effective AY 2024–25, revised 05‑02‑2025)
**Textbooks cited by the syllabus:**

| Ref | Book |
|---|---|
| [1] | Russell & Norvig, *AI: A Modern Approach*, Pearson, **4th ed., 2020** |
| [2] | Bratko, *Prolog Programming for Artificial Intelligence*, **4th ed.** |
| [3] | Patterson, *Introduction to AI and Expert Systems*, PHI, **2007** |

**Papers analysed (exam years are not printed on any paper — labelled by paper number only):**

| Paper | Unique Code | Semester | Section A | Section B |
|---|---|---|---|---|
| **1726** | 2342013601 | VI | Q1 (a–f), 5 marks each — compulsory | any 4 of Q2–Q7 (15 each) |
| **5507** | 2342013601 | VI | Q1 (a–j) — compulsory | any 4 of Q2–Q6 (15 each) |
| **5961** | 2342012305 | III | Q1 (a–j) — compulsory | any 4 of **Q4–Q7** (15 each) |

> ⚠️ **Three distinct papers, not four.** `29-32 pyq.pdf` is a 185‑page library compilation of *many subjects*; only its pages 29–32 are AI, and they are the **same Paper 5961** as `NO-CODE ... Sem III - 2025-26.pdf`. The cleaner scan was used to cross-check OCR. Repetition analysis below is therefore across **3** distinct papers.

> ⚠️ **Paper 5961 numbering anomaly:** its Section B is printed as **Q4, Q5, Q6, Q7** (no Q2/Q3 exist in either scan). Numbering is preserved exactly as printed.

> 📌 **Scope note (semester):** the guideline document is labelled DSC‑16 (Sem VI); Paper 5961 is a Sem III paper (different course code). Per instruction, this guideline was used as the final syllabus authority for all three papers; the content of all three papers maps cleanly onto its units.

> 📌 **How topics are named:** the guideline defines units only via textbook chapter/section references. Topic names below are the **exact section titles** of the cited editions (verified against AIMA 4th‑ed. TOC, Bratko 4th‑ed. TOC, and Patterson's TOC). Nothing outside the cited chapters/sections has been added.

---

# PART 1: SYLLABUS-BASED QUESTION BANK

**Legend:** (Paper 1726 / Q number) • marks in brackets • 🔁 = repeated topic (group name) • *cross-ref* = question primarily listed elsewhere. Category counts are at the lettered sub-question level.

---

## UNIT I: Introduction *(4 hrs)*

### Topic 1.1 — [1] Ch1 §1.1 "What Is AI?" (§1.1.1 Turing test approach; §1.1.4 rational agent approach)

- **Explain Turing Test approach to AI. How is Turing Test approach different from the rational Agent approach?** — (1726, Q3(b)) [8]

### Topic 1.2 — [1] Ch1 §1.4 "The State of the Art"

- *No questions asked in any of the three papers.* (See Part 4 — untouched.)

### Topic 1.3 — [1] Ch2 §2.2 "Good Behavior: The Concept of Rationality"

- **What is a rational agent? Differentiate between a partially observable and fully observable environment.** — (5507, Q2(a)) [5] 🔁 *environment types (G19)*
  - *cross-ref:* the environment-comparison part also maps to Topic 1.4 (§2.3.2).

### Topic 1.4 — [1] Ch2 §2.3 "The Nature of Environments" (§2.3.1 Specifying the task environment / PEAS; §2.3.2 Properties of task environments)

- **Differentiate between the following: (i) Fully observable vs. partially observable environment (ii) Deterministic vs. stochastic environment (iii) Model-based agent and Goal-based agent (iv) Goal-based agent and Utility-based agent** — (1726, Q4(a)) [8] 🔁 *environment types (G19)*
  - *cross-ref:* parts (iii)–(iv) also map to Topic 1.5 (§2.4).
- **Write the PEAS for vacuum cleaner agent.** — (5507, Q1(j)) [4] 🔁 *PEAS (G15)*
- **Give PEAS for Auto Driver Agent.** — (5961, Q1(i)) [4] 🔁 *PEAS (G15)*

### Topic 1.5 — [1] Ch2 §2.4 "The Structure of Agents" (§2.4.3 Model-based; §2.4.4 Goal-based; §2.4.5 Utility-based; §2.4.6 Learning agents)

- **Explain the architecture of a learning agent with its components.** — (1726, Q1(a)) [5]
- **A company is developing an intelligent self-driving car system…** — (1726, Q2(b)) [8] 🔁 *Weak vs Strong AI (G17)*
  1. Identify the components of an intelligent agent in this system by specifying: Sensors, Actuators, Environment, Performance.
  2. Draw a diagram of the agent structure showing the interaction between the agent and its environment.
  3. Is the self-driving car an example of Weak AI, Strong AI, or Narrow AI? Justify your answer.
  - *cross-ref:* part (iii) maps to Unit V Topic 5.1 (§27.2).
- **Define agent and differentiate between goal-based and utility-based agent.** — (5507, Q6(c)) [5] 🔁 *goal- vs utility-based (G16)*

---

## UNIT II: Problem Solving and Searching Techniques *(15 hrs)*

### Topic 2.1 — [1] Ch3 §3.1 "Problem-Solving Agents" (§3.1.1 Search problems and solutions)

- **Define the terms: state space, initial state, and goal state.** — (5961, Q1(e)) [3]

### Topic 2.2 — [1] Ch3 §3.2 "Example Problems"

- *No questions asked directly.* (Cryptarithmetic appears only as a CSP question — Topic 2.3.)

### Topic 2.3 — [1] Ch6 §6.1 "Defining Constraint Satisfaction Problems" & §6.2 "Constraint Propagation: Inference in CSPs"

- **Using the Constraint Satisfaction approach, solve the following crypt-arithmetic problem (SEND + MORE = MONEY). Show all the steps.** — (1726, Q6(a)) [7] 🔁 *cryptarithmetic (G1) — all 3 papers*
- **Solve the following crypto arithmetic problem using constraint satisfaction: TWO + TWO = FOUR.** — (5507, Q3(a)) [6] 🔁 *cryptarithmetic (G1) — all 3 papers*
- **Solve the following cryptarithmetic problem using constraint satisfaction: TWO + TWO = FOUR.** — (5961, Q7(c)) [6] 🔁 *cryptarithmetic (G1) — all 3 papers*

### Topic 2.4 — [1] Ch5 §5.1 "Game Theory"

- *No in-syllabus question landed here.* The minimax / alpha‑beta game-tree questions asked in all three papers strictly fall in AIMA §5.2.1 / §5.2.3 — **flagged in Part 3.**

### Topic 2.5 — [3] Ch9 §9.4 "Uninformed or Blind Search" (Breadth-First Search, Depth-First Search; excludes DFS Iterative Deepening & Bidirectional Search)

- **Mention any two differences between Breadth First Search (BFS) and Depth First Search (DFS). Illustrate the result of BFS and DFS on the following tree.** — (1726, Q1(b)) [5] 🔁 *BFS/DFS (G3)*
  - Diagram: root **1**; level 1: **2, 7, 8**; level 2: **3, 6** (under 2), **9, 12** (under 8); level 3: **4, 5** (under 3), **10, 11** (under 9); node 7 has no children.
- **Differentiate between breadth first search and depth first search algorithms.** — (5507, Q1(i)) [4] 🔁 *BFS/DFS (G3)*
- **Compare and contrast between Best First Search and Depth First Search algorithms.** — (5961, Q1(h)) [4] 🔁 *BFS/DFS family (G3)*
  - *cross-ref:* the Best-First half maps to Topic 2.6 (§9.5).

### Topic 2.6 — [3] Ch9 §9.5 "Informed Search" (Heuristic Information, Hill Climbing Methods, Best-First Search, Optimal Search and A*; excludes Branch-and-Bound & IDA*)

- **Define Heuristic Search technique. Why should a heuristic function of A* underestimate?** — (1726, Q5(a)) [7] 🔁 *A* admissibility (G2) — all 3 papers*
- **Define A* search algorithm and write its evaluation function.** — (5507, Q1(d)) [3] 🔁 *A* admissibility (G2)*
- **Define a heuristic function? Why should the heuristic function of A* algorithm never overestimate the actual cost?** — (5507, Q5(c)) [5] 🔁 *A* admissibility (G2) — all 3 papers*
- **What are the limitations of hill climbing search algorithm?** — (5507, Q1(c)) [3] 🔁 *hill climbing (G10)*
- **Write any two limitations of Hill Climbing search method?** — (5961, Q1(a)) [2] 🔁 *hill climbing (G10)*
- **(i) Distinguish between uninformed search and informed search. (ii) Let h′ denote the estimate of h (the actual cost of getting from the current node to a final state node). Explain in what way the efficiency of A* algorithm and reaching of a goal state is affected if h′ always overestimates h.** — (5961, Q6(b)) [5] 🔁 *A* admissibility (G2)*
  - *cross-ref:* part (i) also maps to Topic 2.5 (§9.4).

---

## UNIT III: Knowledge Representation *(17 hrs)*

### Topic 3.1 — [3] Ch4 §4.2 "Syntax and Semantics for Propositional Logic"

- **Give two limitations of propositional logic.** — (5507, Q1(a)) [2]

### Topic 3.2 — [3] Ch4 §4.3 "Syntax and Semantics for FOPL"

- **What are the universal and existential quantifiers? Translate the sentence "All employees of the AI-Software Company are programmers" into First Order Predicate Logic (FOPL).** — (5961, Q1(j)) [4]

### Topic 3.3 — [3] Ch4 §4.4 "Properties of Wffs" (satisfiable / contradictory / valid)

- **Define any three properties of a sentence. Determine whether the following sentence is satisfiable, contradictory or valid: S: P → Q → ~P.** — (5507, Q4(c)) [5]

### Topic 3.4 — [3] Ch4 §4.5 "Conversion to Clausal Form" (incl. normal forms) — 🔁 *MOST repeated topic: 7 occurrences across all 3 papers (G9)*

- **Convert the following into clausal form: A1: If x is a student, then x studies. A2: Rahul is a student. A3: If someone studies, they pass.** — (1726, Q2(a)) [7]
  - *cross-ref:* the same sub-question also asks CD structures (Topic 3.10).
- **Transform the following sentence into disjunctive normal form: ~(P ∨ ~Q) & (R → S).** — (5507, Q1(e)) [3]
- **Transform the following into clausal form: ∀x[Brick(x) → (∃y[On(x, y) & ~Pyramid(y)] & ~∃y[On(x, y) & On(y, x)] & ∀y[~Brick(y) → ~Equal(x, y)])].** — (5507, Q5(b)) [5]
- **Transform the logical statement ∀x (P(x) ↔ Q(x)) into clausal form.** — (5961, Q1(d)) [2]
- **Transform the following into Conjunctive Normal Form (CNF): (1) P ∨ (P ∧ Q) (2) P ∨ Q ∨ (P ∧ Q ∧ S).** — (5961, Q4(a)) [4]
- *Plus the clausal-form halves of (5507, Q3(b)) and (1726, Q7) — listed under Topic 3.6.*

### Topic 3.5 — [3] Ch4 §4.6 "Inference Rules" (Modus ponens, chain rule)

- **Define Modus ponens rule. Explain using an example.** — (5507, Q1(h)) [3] 🔁 *modus ponens (G11)*
- **Define Modus ponen and Chain rule. Give an example for each.** — (5961, Q6(a)) [4] 🔁 *modus ponens (G11)*

### Topic 3.6 — [3] Ch4 §4.7 "The Resolution Principle" 🔁 *resolution proofs (G21)*

- **Consider the following axioms: A1: Sneha likes all easy subjects. A2: Mathematics and Physics are easy subjects. A3: Anything that anyone studies and passes without extra help is an easy subject. A4: Rohan studies Chemistry and passes without extra help. A5: Anyone who takes extra help does not pass without extra help. A6: Meera studies every subject Rohan studies. Express the above axioms into First Order Predicate Logic (FOPL) statements and convert them into clausal form. Using resolution principle, prove the statement "Sneha likes Chemistry."** — (1726, Q7) [15]
  - *cross-ref:* FOPL translation (§4.3) and clausal conversion (§4.5).
- **Consider the following Knowledge Base: A1. If x is on top of y, y supports x. A2. If x is above y and they are touching each other, x is on top of y. A3. A cup is above a book. A4. A cup is touching a book. (1) Translate statements A1 through A4 into clausal form. (2) Show that the predicate supports(book, cup) is true.** — (5507, Q3(b)) [9]
  - *cross-ref:* clausal conversion (§4.5).

### Topic 3.7 — [2] Bratko Ch2 §2.2 "Matching" (term unification / MGU)

- **Consider the following predicates: P(f(x),g(x)) and P(y,y). (i) Determine whether the above expressions can be unified. (ii) If unification is possible, find the most general unifier (MGU). If not, clearly explain the reason.** — (1726, Q1(c)) [5]
  - *cross-ref:* [3] §4.7 (resolution's unification rule).

### Topic 3.8 — [3] Ch7 §7.2 "Associative Networks" 🔁 *associative networks (G18)*

- **Express the following concepts as an associative network structure with interconnected nodes and labeled arcs: "TechSolutions Inc. is a hardware manufacturing company. The company has three main departments: Production, Marketing, and Finance. Alice is the head of the Production department. Bob and Carol are production engineers. Carol is married to Dave, who works as a journalist for The Daily Times. They have two children and reside on Maple Avenue. Carol has brown hair and is five feet six inches tall."** — (5507, Q2(b)) [5]
- **Draw an associative network for the following sentences: (i) "The bus is blue and has a powerful engine." (ii) "The cake is delicious and has a creamy frosting."** — (5961, Q5(a)) [4]

### Topic 3.9 — [3] Ch7 §7.3 "Frame Structures"

- Asked inside **(5961, Q7(a)(ii))** — *"Write short notes on: (i) Robot rights (ii) Frames."* The question's primary placement is Unit V Topic 5.2 (Robot rights, listed first in the paper); **Frames** maps here. [4]

### Topic 3.10 — [3] Ch7 §7.4 "Conceptual Dependencies and Scripts" 🔁 *CD structures (G8)* 🔁 *scripts (G7)*

- **What are Conceptual Dependency (CD) primitives? Explain any two of the following: ATRANS, PTRANS, MTRANS, PROPEL, INGEST. Represent the following sentences using appropriate CD primitives: (i) The boy threw the ball. (ii) She ate an apple.** — (1726, Q1(f)) [5] 🔁 G8
- **Express the following sentences as conceptual dependency structures: (i) Charlie drove the pickup fast. (ii) Ram is a programmer.** — (1726, Q2(a) part 2) [with Q2(a) = 7] 🔁 G8
- **Express the following sentences as conceptual dependency structure: (1) Joe is a professor. (2) Rohan gave Tina a box of chocolates. (3) John pushed the wall.** — (5507, Q6(b)) [5] 🔁 G8
- **Prepare a script for "Online shopping" using appropriate script elements (roles, props, places, scenes, entry conditions and post conditions etc.).** — (1726, Q3(a)) [7] 🔁 *scripts (G7) — all 3 papers*
- **Write a script for watching a movie in a cinema hall.** — (5507, Q5(a)) [5] 🔁 *scripts (G7) — all 3 papers*
- **Write a script for going to a Museum.** — (5961, Q7(b)) [5] 🔁 *scripts (G7) — all 3 papers*

### Topic 3.11 — [2] Bratko Ch1 §1.3 "Recursive rules" & Ch3 §3.4 "Arithmetic" (also §1.4/§1.5 running programs) 🔁 *factorial (G12)* 🔁 *Fibonacci (G13)*

- **Write a PROLOG program to generate the nth term of the Fibonacci series.** — (5507, Q1(f)) [3] 🔁 G13
- **Write a program in Prolog to implement fact(N, F), where F is the factorial of a number N.** — (5961, Q1(f)) [3] 🔁 *factorial (G12)*
- **What would be the output of the following statement in Prolog? (?- A is 6*9, B = 54, A == B)** — (5961, Q1(b)) [2]

### Topic 3.12 — [2] Bratko Ch3 §3.1 "Representation of lists" & §3.2 "Some operations on lists"

- **Write a Prolog program to perform the following list operations: 1. Check whether an element is a member of a list. 2. Find the length of a list using recursion. 3. Concatenate two lists. 4. Find the sum of elements in a list.** — (1726, Q4(b)) [7]

### Topic 3.13 — [2] Bratko Ch5 §5.1 "Preventing backtracking" / §5.2 "Examples of using cut" / §5.3 "Negation as failure" 🔁 *cut & fail (G14)*

- **How do the cut (!) operator and fail predicate affect backtracking? Write a Prolog program to implement fact(N, F) that computes the factorial of a number N, storing the result in F.** — (1726, Q1(e)) [5] 🔁 G14
  - *cross-ref:* factorial program → Topic 3.11.
- **What is cut and fail in PROLOG? Give an example. Write a PROLOG program to generate the nth term of the Fibonacci series.** — (5961, Q4(b)) [5] 🔁 G14
  - *cross-ref:* Fibonacci program → Topic 3.11.

---

## UNIT IV: Understanding Natural Languages *(5 hrs)*

### Topic 4.1 — [3] Ch12 §12.3 "Grammars and Languages" (Chomsky hierarchy) 🔁 *Chomsky hierarchy (G4) — all 3 papers*

- **What is the Chomsky Hierarchy of Grammars? Write the properties of Type 0, Type 1, Type 2, and Type 3 grammars with examples.** — (1726, Q1(d)) [5]
- **What is Chomsky hierarchy of grammars? Give the properties of Type 1 and Type 2 grammars.** — (5507, Q2(c)) [5]
- **What is Chomsky Hierarchy of grammars? Give the properties of Type 0, Type 1, Type 2 and Type 3 grammar.** — (5961, Q4(c)) [6]

### Topic 4.2 — [3] Ch12 §12.4 "Basic Parsing Techniques" (parse trees; deterministic vs non-deterministic parsing; RTN — up to Recursive Transition Network, page 247) 🔁 *parse trees (G6)* 🔁 *RTN (G5)* 🔁 *parser types (G20)*

- **Derive a parse tree for the sentence "Mary slept on the chair" using the following grammar: S → NP VP; NP → N; NP → DET N; VP → V PP; PP → PREP NP; N → Mary | Chair; V → Slept; DET → the; PREP → on.** — (5507, Q4(a)) [5] 🔁 G6
- **Given the grammar: S → NP VP; NP → DET N; VP → V PP; PP → PREP NP; N → cat | mat; V → sat; DET → The | the; PREP → on. Derive a parse tree for the sentence "The cat sat on the mat".** — (5961, Q5(b)) [5] 🔁 G6
- **Differentiate between deterministic and non-deterministic parser.** — (5507, Q1(g)) [3] 🔁 G20
- **Differentiate between deterministic and non-deterministic parser with the help of suitable diagrams.** — (5961, Q5(c)) [6] 🔁 G20
- **What is a Recursive Transition Network (RTN)? Give an example.** — (5507, Q4(b)) [5] 🔁 G5
- **Describe Recursive Transition Network (RTN). Give an example.** — (5961, Q1(g)) [4] 🔁 G5

---

## UNIT V: AI — The Present and the Future *(4 hrs)*

### Topic 5.1 — [1] Ch27 §27.2 "Can Machines Really Think?" (weak vs strong AI) 🔁 *Weak vs Strong AI (G17)*

- **Differentiate between Weak AI and Strong AI.** — (5961, Q1(c)) [2]
- *(cross-ref)* **Is the self-driving car an example of Weak AI, Strong AI, or Narrow AI?** — part (iii) of (1726, Q2(b)) [8], listed under Unit I Topic 1.5.

### Topic 5.2 — [1] Ch27 §27.3.6 "Robot Rights"

- **Write short notes on the following terms: (i) Robot rights (ii) Frames.** — (5961, Q7(a)) [4]
  - *cross-ref:* part (ii) "Frames" maps to Unit III Topic 3.9.

### Topic 5.3 — [1] Ch27 §27.1, §27.3.1–27.3.5, §27.3.7; Ch28 §28.1/§28.2

- *No questions asked in any of the three papers.* (See Part 4 — untouched.)

---

# PART 2: OUT-OF-SYLLABUS QUESTIONS

Complete list of excluded questions. Only **one** excluded sub-question exists across all three papers.

| # | Question (verbatim) | Paper & No. | Marks | Reason for exclusion | Superficially related topic |
|---|---|---|---|---|---|
| 1 | **What is weakly supervised learning?** | 5507, Q1(b) | 2 | No machine-learning chapter/section is cited anywhere in the syllabus (AIMA Chs 19–22 and Patterson's ML chapters are not referenced). The concept cannot be mapped to any prescribed unit or topic without inventing a mapping. | Nearest superficial relation: Unit I §2.4.6 "Learning agents" (agent *architecture*, not supervised-learning concepts). Also thematically near Unit II heuristics. |

**Note:** No *whole* question is out-of-syllabus; the exclusion is at sub-question level, and 5507 Q1's remaining nine parts are in-syllabus.

---

# PART 3: AMBIGUOUS / PARTIALLY COVERED QUESTIONS

Four sub-questions cannot be classified confidently against the cited syllabus text. They are **not** counted in the Part 1 bank or the in-syllabus statistics.

| # | Question (verbatim) | Paper & No. | Marks | Nature of the problem |
|---|---|---|---|---|
| 1 | **Consider the following game tree with ply depth 2 where the indicated scores are from the MIN player's point of view. Which move A should choose and why? Which nodes will be pruned according to the α-β pruning procedure? Give justifications of each.** — Diagram: root A (MIN ply); children B, C, D (MAX ply); leaves E(7), F(2) / G(−3), H(6), I(1) / J(8), K(0), L(−4). | 1726, Q5(b) | 8 | Unit II cites only [1] Ch5 **§5.1 "Game Theory"**. In AIMA 4th ed., minimax is §5.2.1 and alpha-beta pruning is §5.2.3 — outside the cited section. No other cited chapter covers adversarial search. |
| 2 | **What is MiniMax algorithm? Consider the following game tree with ply depth 3, in which the indicated scores are from the MAX player's point of view. What move should MAX(A) choose and why?** — Diagram: A(MAX) → B, C (MIN) → D, E | F, G (MAX) → shaded leaves: D→3, 5; E→6, 9; F→1, 2; G→0, 1. | 5507, Q6(a) | 5 | Same as #1 (minimax = AIMA §5.2.1). |
| 3 | **Consider the following game tree in which the below given scores are all from the first player's point of view. What move should be chosen by the first player and why? Which nodes will be pruned according to alpha-beta pruning procedure? Give justification.** — Diagram: A(MAX) → B, C, D (MIN) → E, F | G, H | I, J (MAX) → leaves K(2), L(3); M(5), N(9); O(0); P(7), Q(4); R(2), S(1); T(5), U(6). | 5961, Q6(c) | 6 | Same as #1 (alpha-beta = AIMA §5.2.3). |
- **What are the differences between Recursive Transition Network (RTN) and Augmented Transition Network (ATN)? Given a grammar G = (VT, VN, S, P): S → NP VP; NP → DET N; VP → V PP; PP → PREP NP; N → bird / tree; V → flew; DET → The / a; PREP → over. Construct the parse tree for "The bird flew over the tree."** | 1726, Q6(b) | 8 | **Partially covered:** RTN and parse-tree construction fall inside [3] §12.4 (RTN is the *last included* topic — the syllabus cuts "up to recursive transition network on Page 247"), but **ATN lies beyond that cutoff**, so the ATN half is outside the cited syllabus. |

> 💡 **Reviewer's note (for your decision):** the game-tree questions (#1–#3) are asked in **all three papers** and examiners almost certainly intend them as syllabus material (the "Ch5: 5.1" citation is likely a syllabus-drafting shorthand for the whole Games chapter). If you accept that reading, move these three into Unit II Topic 2.4 and they become the single most-repeated ambiguous group (3 papers). They are kept out of Part 1 only because the instruction is to follow the syllabus text literally.

---

# PART 4: PYQ FREQUENCY ANALYSIS

*Analysis is across 3 distinct papers (1726, 5507, 5961); Paper 5961's duplicate copy was used only for OCR cross-checking. Counts are at lettered sub-question level (63 units total: **58 in-syllabus, 1 out-of-syllabus, 4 ambiguous**).*

## 4.1 Most frequently tested topics

| Rank | Topic (syllabus mapping) | Occurrences | Papers | Question refs |
|---|---|---|---|---|
| 1 | **Conversion to clausal/normal form (CNF/DNF)** — [3] §4.5 | **7** | all 3 | 1726 Q2(a), Q7 · 5507 Q1(e), Q3(b), Q5(b) · 5961 Q1(d), Q4(a) |
| 2 | **A* algorithm & heuristic admissibility** — [3] §9.5 | 4 | all 3 | 1726 Q5(a) · 5507 Q1(d), Q5(c) · 5961 Q6(b) |
| 3 | **BFS vs DFS (incl. Best-First vs DFS)** — [3] §9.4/§9.5 | 3 | all 3 | 1726 Q1(b) · 5507 Q1(i) · 5961 Q1(h) |
| 4 | **Cryptarithmetic CSP** — [1] §6.1/6.2 | 3 | all 3 | 1726 Q6(a) · 5507 Q3(a) · 5961 Q7(c) |
| 5 | **Chomsky Hierarchy** — [3] §12.3 | 3 | all 3 | 1726 Q1(d) · 5507 Q2(c) · 5961 Q4(c) |
| 6 | **Scripts** — [3] §7.4 | 3 | all 3 | 1726 Q3(a) · 5507 Q5(a) · 5961 Q7(b) |
| 7 | **RTN** — [3] §12.4 | 3 | all 3 | 1726 Q6(b)* · 5507 Q4(b) · 5961 Q1(g) |
| 8 | **Parse tree construction** — [3] §12.4 | 3 | all 3 | 1726 Q6(b)* · 5507 Q4(a) · 5961 Q5(b) |
| 9 | **CD structures** — [3] §7.4 | 3 | 2 | 1726 Q1(f), Q2(a) · 5507 Q6(b) |
| 10 | **Minimax / alpha-beta game trees** — ⚠️ ambiguous (Part 3) | 3 | all 3 | 1726 Q5(b) · 5507 Q6(a) · 5961 Q6(c) |

\* partially covered (ATN half).

## 4.2 Topics appearing in multiple years (exactly 2 papers)

- **Hill climbing limitations** — [3] §9.5 — 5507 Q1(c), 5961 Q1(a)
- **Modus ponens** (± chain rule) — [3] §4.6 — 5507 Q1(h), 5961 Q6(a)
- **Prolog factorial program** — 1726 Q1(e), 5961 Q1(f)
- **Prolog Fibonacci program** — 5507 Q1(f), 5961 Q4(b)
- **Cut & fail in Prolog** — 1726 Q1(e), 5961 Q4(b)
- **PEAS specification** — 5507 Q1(j), 5961 Q1(i) (+ 1726 Q2(b)(i) agent components)
- **Goal-based vs utility-based agents** — 1726 Q4(a)(iv), 5507 Q6(c)
- **Weak AI vs Strong AI** — 1726 Q2(b)(iii), 5961 Q1(c)
- **Associative networks** — 5507 Q2(b), 5961 Q5(a)
- **Environment types** (partial/full observability; deterministic/stochastic) — 1726 Q4(a), 5507 Q2(a)
- **Deterministic vs non-deterministic parser** — 5507 Q1(g), 5961 Q5(c)
- **Resolution proofs (FOPL → clausal → resolve)** — 1726 Q7, 5507 Q3(b)

## 4.3 Topics appearing only once

- Learning-agent architecture (1726 Q1(a))
- Turing test vs rational-agent approach (1726 Q3(b))
- Unification / MGU (1726 Q1(c))
- Prolog list operations (1726 Q4(b))
- Limitations of propositional logic (5507 Q1(a))
- Properties of wffs — satisfiability (5507 Q4(c))
- State space / initial state / goal state (5961 Q1(e))
- Prolog statement output trace (5961 Q1(b))
- Quantifiers + FOPL translation (5961 Q1(j))
- Frames (5961 Q7(a)(ii))
- Robot rights (5961 Q7(a)(i))
- Uninformed vs informed search as a standalone part (5961 Q6(b)(i))
- Rational agent definition (5507 Q2(a))

## 4.4 Units with the highest number of questions (primary placement, lettered sub-question units)

| Rank | Unit | In-syllabus units | Share |
|---|---|---|---|
| 1 | **Unit III: Knowledge Representation** | **26** | 45% |
| 2 | Unit II: Problem Solving & Searching | 13 | 22% |
| 3 | Unit IV: Understanding Natural Languages | 9 | 16% |
| 4 | Unit I: Introduction | 8 | 14% |
| 5 | Unit V: AI — Present & Future | 2 | 3% |

*If the ambiguous game-tree questions are accepted as in-syllabus, Unit II rises to 16 and Unit IV to 10.*

Per-paper totals: 1726 → 17 units (15 in / 0 out / 2 ambiguous) · 5507 → 24 units (22 in / 1 out / 1 ambiguous) · 5961 → 22 units (21 in / 0 out / 1 ambiguous).

## 4.5 Topics with NO questions in the provided PYQs

- **Unit I:** [1] §1.4 *The State of the Art*; §1.1.2 cognitive-modeling approach; §1.1.3 laws-of-thought approach; §2.4.1 agent programs; §2.4.2 simple reflex agents.
- **Unit II:** [1] §3.2 *Example Problems* (as direct questions); §5.1 *Game Theory* (only ambiguous game-tree questions exist); §6.2 constraint-propagation methods (node/arc/path consistency) as such; [3] §9.1, §9.2, §9.3 — classic textbook search problems (e.g., water jug) were never asked.
- **Unit III:** [3] §4.8 *Nondeductive Inference Methods*; §4.9 *Representations Using Rules*; §7.1; [2] §1.1/§1.2 as standalone theory questions; §5.3 *Negation as failure*; **§6.7.2 *Processing files of terms*** — never touched.
- **Unit IV:** [3] §12.1 *Introduction*; §12.2 *Overview of Linguistics*.
- **Unit V:** [1] §27.1 *The Limits of AI*; §27.3.1–27.3.5 & §27.3.7 (lethal autonomous weapons, surveillance, fairness/bias, trust, future of work, AI safety); §27.2.1 Chinese room / §27.2.2 consciousness as direct questions; **Chapter 28 (*The Future of AI*) entirely**.

---

## Appendix — verification record

- Every one of the 63 lettered sub-question units across the 3 papers is classified: **58 in-syllabus (Part 1), 1 out-of-syllabus (Part 2), 4 ambiguous (Part 3).**
- Question texts were re-OCR'd from page images (tesseract) and cross-checked visually, including all diagrams, marks, grammars, knowledge bases, and game-tree leaf scores; unreadable items are marked "[see original paper]" rather than invented.
- Both 5961 scans (dupyq.online PDF and library-compilation pages 29–32) agree question-by-question; Section B genuinely starts at Q4 in both.
- Mark totals reconcile with each paper's printed Maximum Marks (90) — Section A 30 + Section B 4 × 15.
- **Verbatim normalizations (disclosed):** a handful of obvious OCR typos were silently normalized without changing meaning — e.g., 5507 Q2(a) "Differentiate the a partially observable…" → "Differentiate between a partially observable…"; 5507 Q5(c) "should never overerestimate" → "should never overestimate" (the paper's duplicated "should" dropped). The full verbatim transcriptions are preserved in the working extraction files.
- **One inferred mapping caveat:** 5507 Q1(e) (DNF conversion) is placed under [3] §4.5 "Conversion to Clausal Form" — the "(incl. normal forms)" qualifier is an added reading of the cited span, not a verified Patterson section title. If you want to be strict, treat DNF as a *review-needed* placement.
- Companion interactive checklist: `question_bank.html` (dark mode, progress tracking, filters); structured data: `question_bank_data.json`.
