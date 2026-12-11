# Software Engineering (DSC) — PYQ Analysis & Syllabus-Based Question Bank

**Syllabus authority:** NEP B.Sc. (Hons.) Computer Science — Guidelines for DSC-15 *Software Engineering*, Sem V (July 2024 onwards), dated 30th July 2024.
**Papers analysed (4):**

| Year | Paper Sr. No. | Unique Paper Code | Semester | Marks |
|---|---|---|---|---|
| 2022 | 1370 A | 32341402 | IV | 75 |
| 2023 | 4679 E | 32341402 | IV | 75 |
| 2024 | 2998 H | 32341402 | IV | 75 |
| 2025 | 4271 H | 2343012010 (DSE/GE) | IV | 90 |

**Method notes (transparency):**
- The four question papers are scanned images; text was recovered via OCR (300 dpi + Tesseract). Obvious OCR character errors were normalized (e.g. `ts` → `is`, `Vicw` → `View`, `(1-3)` → `(1+3)`); wording is otherwise preserved as printed. One question is marked **[OCR reconstructed]** where OCR damage required light reconstruction (2025 · Q5 (b)); the 2025 · Q6 (a) code segment and the 2025 · Q3 (a) FP table are flagged inline as low-confidence OCR; the 2024 · Q4 mark allocation was unreadable in OCR and is flagged inline.
- 2022 **Q4** refers to a flow graph supplied as an image in the paper; 2023 **Q2** likewise.
- **Counting convention** (for all tallies): every independently answerable question part (roman numeral / lettered subpart) = 1 item. A single question whose five terms all belong to one topic is counted as 1 item (2022 Q2). A "differentiate" question whose parts span different units is counted part-by-part (2023 Q7). A choose-any-four question is counted option-by-option (2024 Q7, options a–e). A question spanning two topics is counted **once** at its primary topic and cross-referenced elsewhere — never double-counted.
- Original question numbering is preserved exactly as printed (including Q1 sub-parts (i), (ii)… and Section B numbering 2–8).

**Final tally (audit):** 2022 = 20 items · 2023 = 24 items · 2024 = 26 items · 2025 = 22 items → **92 total** = **88 In-Syllabus** (Part 1) + **2 Out-of-Syllabus** (Part 2) + **2 Ambiguous** (Part 3). ✔ Every extracted item appears in exactly one part.

---

# PART 1: SYLLABUS-BASED QUESTION BANK

## Unit 1: Introduction

> Syllabus topics: SE – A Layered Approach (Ch 1-1.2); Software Process – Process Framework, Umbrella Activities (Ch 1-1.3, excl. 1.3.3); Process Models – Waterfall, Evolutionary process Models (Prototyping, Spiral) (Ch 2-2.1, 2.5.1–2.5.3); Introduction to Agile, Agile Model – Scrum (Ch 3-3.1, 3.4); Incremental Model (Ch 2-2.3.1 [2]).

### Topic 1.1 — Software Engineering: A Layered Technology / Introduction

**🔁 Repeated group (2× — 2022, 2024):**
- "Software Engineering is a layered technology". Justify the given statement. *(5)* — **2022 · Q1 (vii)**
- "Software Engineering is layered technology". Justify the statement. *(3)* — **2024 · Q1 (i)**

**Asked once:**
- Describe any three software characteristics. *(3)* — **2025 · Q1 (iii)**
  *(Mapping note: general introductory chapter content — placed under the Unit 1 introductory topic, Ch 1.)*

**Frequency: 3 items (2 items in repeated group).**

### Topic 1.2 — Software Process: Process Framework & Umbrella Activities

- What are umbrella activities? Are they applied evenly across the software development life cycle? Justify your answer. *(4)* — **2023 · Q1 (i)**
- Briefly explain the generic process framework activities. *(4)* — **2024 · Q2 (b)**
- Discuss any three Process flows for software development. *(3)* — **2024 · Q1 (v)**
  *(Mapping note: "process flow" is Pressman's Ch 1.3 discussion of how framework activities are organized — linear/iterative/evolutionary/parallel.)*

**Frequency: 3 items.**

### Topic 1.3 — Process Models: Waterfall

- Draw the Waterfall Model of software development and describe its phases. Also, discuss any three problems with Waterfall Model. *(8)* — **2025 · Q2 (a)**

**Frequency: 1 item.**

### Topic 1.4 — Evolutionary Process Models: Prototyping

- What is a prototyping model? When is it most appropriate to use prototyping model? *(1+2)* — **2022 · Q1 (i)**

**Frequency: 1 item.**

### Topic 1.5 — Evolutionary Process Models: Spiral Model

- Explain the spiral model for software development with the help of diagram. How does "project risk" factor affect this model. *(7)* — **2023 · Q3 (a)**
  *(Primary topic: Spiral Model; cross-reference: Unit 5 — Software Risks, via the "project risk" part of the question.)*

**Frequency: 1 item.**

### Topic 1.6 — Incremental Model

**🔁 Repeated group (2× — 2023, 2024):**
- What are Incremental Process Models? Explain the use of incremental process model with the help of an example. *(4)* — **2023 · Q1 (iii)**
- A Company is developing a mobile application having 3 modules named A, B and C. Due to the urgency of launching the application, the customer wants the C module to be delivered and deployed first and then other modules may be required in successive versions. Which process model would be appropriate for this application and why? *(3)* — **2024 · Q1 (iii)**
  *(Scenario-application of the incremental model.)*

**Frequency: 2 items.**

### Topic 1.7 — Introduction to Agile / Agile Process

**🔁 Agile basic assumptions (2× — 2022, 2023):**
- State three basic assumptions which an agile process is expected to handle. *(3)* — **2022 · Q1 (iv)**
- Give three basic assumptions that an agile process is expected to handle. *(3)* — **2023 · Q3 (b)**
  *(Essentially the same question two years running.)*

**🔁 Agility principles (2× — 2023, 2024):**
- Explain any three agility principles. *(3)* — **2023 · Q1 (iv)**
- What is an Agile process? List any two agility principles. *(3)* — **2024 · Q1 (ix)**

**Frequency: 4 items.**

### Topic 1.8 — Agile Model: Scrum

**🔁 Repeated group (2× — 2022, 2025):**
- Explain any two development activities defined by the process patterns used in Scrum. *(4)* — **2022 · Q1 (viii)**
- Illustrate the Scrum process flow with a suitable diagram and describe any two activities. *(7)* — **2025 · Q2 (b)**

**Frequency: 2 items.**

---

## Unit 2: Software Requirements Analysis and Specifications

> Syllabus topics: Use Case Approach (Ch 3-3.4.1, 3.4.2); SRS Document (Ch 3-3.1, 3.3.1, 3.3.2, 3.3.4*); Flow-oriented Modeling — Data Flow Modeling (Ch 3-3.2.2, excluding The Structured Analysis Method). [* 3.3.4 to be covered in Practical only.]

### Topic 2.1 — Use Case Approach (Use Case Diagrams)

- Draw a use case diagram for an online shopping portal "ESHOP". The functional requirements are as given below: (users log in; Admin authenticates login details; after successful login users select products and keep them in cart; view and edit cart items; place order by calculating total amount, verified by the admin; payment through credit card after verification; payment receipt sent on mail to user). *(6)* — **2022 · Q7 (a)**
- A restaurant provides food services to the customers and generates the receipt for payment. [Functional requirements: ordered items are basic input and payment receipt the output; source/sink is the customer; customer's order placed using order id, stored in Order database; ordered items obtained from Order database and payment receipt generated; amount paid recorded in Payment database.] **(b) Draw Use Case Diagram also.** — **2024 · Q4 (b)** *[mark allocation garbled in OCR ("24414"); not recoverable]*
  *(Cross-reference: this is part of 2024 Q4, whose primary item 4(a) — the DFD — is listed under Topic 2.3.)*
- A store is in the business of selling paints and hardware items. A number of reputed companies supply items to the store. [(i) New customers register after providing necessary details. (ii) Registration details stored in company's database. (iii) Ordered item details — item code, quantity, unit price — stored in customer's database. (iv) From customer's database, ordered items obtained and payment receipt issued.] **Draw a Context Level Data Flow Diagram (DFD) and use case diagram for the above requirements.** *(7)* — **2025 · Q3 (b)**
  *(Primary topic: Flow-oriented Modeling (DFD) — counted once under Topic 2.3; cross-reference: Use Case Approach, since the same question also asks for a use case diagram.)*

**Frequency: 3 appearances (2 standalone + 1 shared item cross-referenced).**

### Topic 2.2 — SRS Document & Requirements (Types, Characteristics)

**🔁 SRS definition/characteristics (3× — every year: 2022, 2023, 2025):**
- What is an SRS? List any 3 characteristics of SRS. *(1+3)* — **2022 · Q1 (iii)**
- What is software requirement specification (SRS)? How is it used to bridge the communication gap between the developer and the customer? *(5)* — **2023 · Q8 (a)**
- Discuss the characteristics of Good Software Requirements Specification (SRS). *(7)* — **2025 · Q7 (b)**

**🔁 Known / unknown / undreamt requirements (2× — 2022, 2024):**
- Explain the following terms: (10) (i) Known requirements (ii) Unknown requirements (iii) Undreamt requirements (iv) Functional requirements (v) Non-functional requirements — **2022 · Q2**
  *(Counted as 1 item; all five terms belong to the requirements-types topic.)*
- What do you understand by known, unknown and undreamt requirements? *(3)* — **2024 · Q1 (ii)**
  *(⚠ Mapping note: only "functional/non-functional requirements" is explicitly named in the syllabus's SRS topic; the known/unknown/undreamt triad is placed here as requirements-classification content — flagged as a judgment call.)*

**🔁 Functional vs non-functional requirements (in the same topic):**
- What is the significance of functional and non-functional requirements? Explain with the help of suitable examples. *(4)* — **2023 · Q1 (v)**
  *(Also covered by 2022 · Q2 (iv)–(v) above.)*

**🔁 Requirement engineering steps (2× — 2024, 2025):**
- Explain the crucial steps of requirement engineering using a diagram. *(6)* — **2024 · Q2 (a)**
- Describe the crucial process steps of requirements engineering in brief. *(3)* — **2025 · Q1 (i)**
  *(⚠ Mapping note: "requirement engineering" is not a named syllabus heading; mapped to the SRS Document topic (Jalote Ch 3, whose §3.1/3.3 covers requirement analysis & specification). Flagged as a judgment call.)*

**Frequency: 8 items.**

### Topic 2.3 — Flow-Oriented Modeling: Data Flow Diagrams (DFD) & Data Dictionary

**🔁 Context-level + Level-1 DFD from a given scenario (4× — every year: 2022, 2023, 2024, 2025):**
- The given system computes the salary of the employees and generates the salary slip. Create context level and level 1 DFD (Data Flow Diagram) of the given system. Also draw the data dictionary of the system. *(10)* [Procedure given: basic input is the weekly timesheet; source is a worker; basic output is the pay-check; sink is a worker; employee record retrieved using employee ID contained in the timesheet; rate of payment and overtime obtained from the record; rates and regular/overtime hours used to compute pay; taxes deducted after total pay determined; tax deduction computed using tax rate file; tax deducted recorded in employee and company records; pay-check issued for net pay; amount paid recorded in company records.] — **2022 · Q3**
  *(⚠ Mapping note: "data dictionary" is not named in the syllabus topic line; it is asked alongside DFDs and belongs to Jalote's flow-oriented modeling discussion. Flagged as a judgment call.)*
- Assume that you are asked to build a software system that: [(i) allows candidates to submit their online admission form to seek admission in a listed course and college; (ii) automatically verifies the eligibility of a candidate; (iii) provides an environment to teachers and administrators to verify the records; (iv) allows an eligible candidate to submit fee online; (v) generates acknowledgement slip for candidates; (vi) generates course-wise students' report for college authority.] Draw the following: (i) Context level diagram (0 Level DFD) (ii) Level 1 DFD (iii) Data Dictionary for the above system. *(3+4+4+3)* — **2023 · Q4**
- A restaurant provides food services to the customers and generates the receipt for payment. [Functional requirements listed — see Topic 2.1.] **(a) Create a context level diagram and a level-1 Data Flow Diagram (DFD) for the system described above.** — **2024 · Q4 (a)**
- A store is in the business of selling paints and hardware items... [see Topic 2.1] Draw a Context Level Data Flow Diagram (DFD) and use case diagram for the above requirements. *(7)* — **2025 · Q3 (b)**
  *(Counted once here as primary; cross-reference: Use Case Approach, Topic 2.1.)*

**Frequency: 4 items.**

---

## Unit 3: Design Modeling

> Syllabus topics: Translating Requirements model into Design Model, The Design Process (Ch 5-5.1 to 5.4.1); Design Concepts — Abstraction, Modularity, Functional Independence; Structure Charts.

### Topic 3.1 — The Design Process (Design objectives; conceptual vs technical design; top-down/bottom-up strategies)

**🔁 Conceptual vs technical design (2× — 2024, 2025):**
- Explain the difference between technical and conceptual design. *(3)* — **2024 · Q1 (vii)**
- What is the difference between Conceptual Design and Technical Design? *(3)* — **2025 · Q1 (ii)**

**Asked once:**
- What are the objectives of a Software Design? Differentiate between Top-Down and Bottom-up Strategies of design. *(8)* — **2025 · Q4 (a)**
  *(⚠ Mapping note: "top-down/bottom-up" here refers to design strategy (Unit 3), distinct from the identically named integration-testing approaches (Unit 6, 2022 · Q8 (a)).)*

**Frequency: 3 items.**

### Topic 3.2 — Design Concepts: Functional Independence (Cohesion & Coupling)

**🔁 Cohesion types (2× — 2022, 2025):**
- What is Cohesion? Explain any three different types of cohesion. *(2+3)* — **2022 · Q1 (ix)**
- Discuss any three types of Module Cohesion. *(3)* — **2025 · Q1 (vii)**

**🔁 Coupling types (2× — 2024, 2025):**
- What is coupling? Explain briefly any two types of coupling. *(3)* — **2024 · Q1 (viii)**
- What do you understand by Module Coupling? Discuss any five types of coupling. *(7)* — **2025 · Q4 (b)**

**🔁 Cohesion/coupling design goal (asked once each form):**
- "A software engineer must design the modules with the goal of high cohesion and low coupling". Justify this statement. *(4)* — **2023 · Q1 (vi)**
- Differentiate between the following: (10) **(i) Coupling and Cohesion** — **2023 · Q7 (i)**
  *(2023 Q7 was a single 10-mark question with five parts spanning different units; this part is placed here, counted once.)*

**Frequency: 6 items.**

### Topic 3.3 — Structure Charts

**🔁 Repeated group (2× — 2024, 2025):**
- What do you understand by a structure chart? Prepare a structure chart for handling email server. The email server contains following modules: [Enter login details; Verify login details from a database; View mailbox module with conditional call of View messages and Compose messages submodules; Compose messages module repetitively calls to Send messages submodule.] *(6)* — **2024 · Q3 (a)**
- Describe any three notations used in a Structure Chart. *(3)* — **2025 · Q1 (v)**

**Frequency: 2 items.**

### Topic 3.4 — Design Concepts: Abstraction & Modularity

**❌ No questions in the four PYQs.** (Explicitly named syllabus topic with zero coverage.)

---

## Unit 4: Software Metrics and Project Estimations

> Syllabus topics: Software Measurement (Ch 23-23.1.1); Metrics for Software Quality (Ch 23-23.8); Software Project Estimation (FP based estimation), Function based Metrics (Ch 25-25.6.1, 25.6.4); Project Scheduling (Timeline charts, tracking the schedule) (Ch 25-25.10).

### Topic 4.1 — Metrics for Software Quality (quality measures, DRE, ISO 9126, integrity, McCall)

**🔁 Defect Removal Efficiency (DRE) (3× — 2022, 2023, 2024):**
- At the conclusion of a project, it has been determined that 30 errors were found during the modelling activity and 12 errors were found during the construction activity that were traceable to errors that were not discovered in the modelling activity. What is the DRE for the modelling activity? *(5)* — **2022 · Q6 (b)**
- At the end of a project, it has been determined that 20 errors were found during the analysis phase and 10 errors were found during the design phase that were traceable to errors that were not discovered in the analysis phase. What is the DRE for the analysis phase? *(5)* — **2023 · Q5 (b)**
- Briefly explain any four of following: (2.5×4) **(d) Defect Removal Efficiency** — **2024 · Q7 (d)**
  *(2024 Q7 was a choose-any-four question; each option placed in its unit, counted once.)*

**🔁 ISO 9126 quality factors (2× — 2022, 2024):**
- Explain any FOUR key quality attributes as identified by ISO 9126 standards. *(4)* — **2022 · Q8 (b)**
- Describe any four of the ISO 9126 Quality Factors. *(4)* — **2024 · Q1 (x)**

**🔁 Software integrity (2× — 2022, 2024):**
- How are maintainability and integrity of the software used as a measure of software quality? *(6)* — **2022 · Q5 (a)**
- Define Software Integrity. What will be the integrity of a software if the probability of threat is 0.30 and probability of security is 0.95? *(2+2)* — **2024 · Q1 (xi)**
  *(The 2024 question adds the integrity computation: Σ(1 − (1 − x)(1 − y)) form.)*

**Asked once:**
- Define Software Reliability? Discuss the three product quality factors introduced by McCall's Software Quality Model. *(8)* — **2025 · Q5 (a)**
  *(Mapping note: McCall's quality factors/measures sit inside the "Metrics for Software Quality" topic.)*

**Frequency: 8 items.**

### Topic 4.2 — Function-Point (FP) Based Estimation

**🔁 Computation question (3× — 2022, 2023, 2025; same format each year):**
- Compute the Function Point value for a project with the following information domain characteristics: Assume the measurement parameters are equally divided among low, average and high complexity. Further, assume that the complexity adjustment value is 1.05. *(5)* [Counts: user inputs 12, user outputs 21, user inquiries 6, files 6, external interfaces 9; weights Low/Avg/High: inputs 3/4/6, outputs 4/5/7, inquiries 3/4/6, files 7/10/15, interfaces 5/7/10] — **2022 · Q6 (a)**
- Compute the Function Point value for a project with the following information domain characteristics: Assume the measurement parameters equally divided among low, average and high complexity. Further, assume that the complexity adjustment value is 1.5. *(5)* [Counts: user inputs 12, user outputs 30, user inquiries 6, files 19, external interfaces 3] — **2023 · Q5 (a)**
- Compute the Function Point value for a project with the following information domain characteristics: Assuming all complexity values as average and the complexity adjustment value is 1.75. *(8)* [table garbled in OCR — counts partially recovered: inputs 20, inquiries 8, internal files 7, external interfaces 5] — **2025 · Q3 (a)**

**Frequency: 3 items.**

### Topic 4.3 — Project Scheduling (Gantt chart, Timeline chart, tracking)

**🔁 Gantt chart / Timeline chart (4× — every year: 2022, 2023, 2024, 2025):**
- What is Gantt chart? How is it used for project scheduling? *(1+2)* — **2022 · Q1 (ii)**
- What do you understand by Time-Line Chart? How is it used in project scheduling? *(4)* — **2023 · Q1 (ii)**
- How project scheduling facilitates the software development team? Draw Timeline Chart to illustrate project scheduling with an example. *(4)* — **2024 · Q3 (b)**
- How does Gantt chart help in scheduling and monitoring the progress of a software development project? State with an example? *(7)* — **2025 · Q5 (b)** **[OCR reconstructed — original line was partially garbled]**

**Asked once:**
- Differentiate between the following: (10) **(iv) Milestone and Deliverable** — **2023 · Q7 (iv)**
  *(Mapping note: milestone/deliverable vocabulary belongs to the scheduling topic (Ch 25-25.10).)*

**Frequency: 5 items.**

### Topic 4.4 — Software Measurement (Ch 23-23.1.1)

**❌ No questions in the four PYQs.** (2022 · Q5 (b) on specification-quality metrics is the closest but is classified as Ambiguous — see Part 3.)

---

## Unit 5: Quality Control and Risk Management

> Syllabus topics: Quality Control and Quality Assurance (Ch 15-15.4; Ch 17-17.2); Software Process Assessment and Improvement (Ch 28-28.3); Software Risks, Risk Identification, Risk Projection, Risk Mitigation, Monitoring and Management (Ch 26-26.1, 26.2, 26.3.1, 26.4.1, 26.6).

### Topic 5.1 — Quality Control and Quality Assurance

- Describe any five activities of software quality assurance that focuses on the management of the software quality. *(5)* — **2023 · Q6 (a)**
- Briefly explain any four of following: (2.5×4) **(a) Quality Assurance & Quality Control** — **2024 · Q7 (a)**
  *(Part of the choose-any-four question; counted once.)*

**Frequency: 2 items.**

### Topic 5.2 — Software Process Assessment and Improvement (CMMI)

**🔁 CMMI (3× — 2022, 2023, 2024):**
- What do you understand by CMMI? Explain the various levels of CMMI. *(5)* — **2022 · Q1 (vi)**
- Define the five capability levels of CMMI. *(4)* — **2023 · Q1 (ix)**
- Briefly explain any four of following: (2.5×4) **(e) Capability Maturity Model Integration (CMMI)** — **2024 · Q7 (e)**
  *(✔ User-confirmed classification: mapped to "Software Process Assessment and Improvement (Ch 28-28.3)" even though "CMMI" is not named verbatim in the syllabus.)*

**Frequency: 3 items.**

### Topic 5.3 — Software Risks (Identification, Projection, Mitigation/Monitoring/Management)

**🔁 Risk types / characteristics (3× — 2023, 2024, 2025):**
- What are the characteristics of Risk? Explain different type of risks considered during the software project. *(5)* — **2023 · Q6 (b)**
- What types of risk are you likely to encounter as software is built? *(3)* — **2024 · Q1 (iv)**
- What is Risk? Discuss any two typical software risks. *(3)* — **2025 · Q1 (vi)**
  *(Primary topic: Software Risks / Risk Identification; cross-reference: Risk Projection.)*

**🔁 Risk exposure / projection (2× — 2022, 2023):**
- What is risk exposure? How is Risk Exposure determined? *(1+2)* — **2022 · Q1 (v)**
- How do you assess Impact of the Risk? Give the formula for determining the overall Risk Exposure (RE). *(4)* — **2023 · Q1 (viii)**
  *(Primary topic: Risk Projection.)*

**Asked once:**
- Differentiate between the following: (10) **(iii) Reactive Risk Strategy and Proactive Risk Strategy** — **2023 · Q7 (iii)**
- Briefly explain any four of following: (2.5×4) **(c) Risk mitigation, monitoring and management (RMMM)** — **2024 · Q7 (c)**
  *(Part of the choose-any-four question; counted once.)*

**Frequency: 7 items.**

---

## Unit 6: Software Testing

> Syllabus topics: Strategic Approach to Software Testing (Ch 8-8.1, 8.2, 8.5); Unit Testing, Integration Testing, System Testing (Ch 8-8.3-8.3.2, 8.4 up to p.408, 8.4.2, 8.6); Black-Box and White Box Testing, Basis Path Testing; Validation Testing.

### Topic 6.1 — Strategic Approach to Software Testing

- Illustrate the importance of testing. Explain why software fails after it has passed the acceptance testing? *(4)* — **2023 · Q1 (vii)**
  *(Primary topic: Strategic Approach (8.1/8.5); cross-reference: System Testing (acceptance testing), Topic 6.2.)*

**Frequency: 1 item.**

### Topic 6.2 — Integration Testing & System Testing (incl. stubs/drivers; alpha vs beta)

**🔁 Integration testing (2× — 2022, 2024):**
- What is top down and bottom approach for integration testing? Explain the use of Stubs and Drivers in the context of Integration Testing. Illustrate with an example. *(6)* — **2022 · Q8 (a)**
- What do you understand by Integration testing? Briefly describe various types of Integration testing. *(4)* — **2024 · Q6 (b)**

**🔁 Alpha vs beta testing (3× — 2023, 2024, 2025):**
- Differentiate between the following: (10) **(v) Alpha Testing and Beta Testing** — **2023 · Q7 (v)**
- Differentiate between alpha and beta testing. *(3)* — **2024 · Q1 (vi)**
- Differentiate between Alpha and beta testing. *(3)* — **2025 · Q1 (x)**
  *(Primary topic: System Testing.)*

**Frequency: 5 items.**

### Topic 6.3 — Black-Box Testing & Boundary Value Testing

**🔁 Boundary value test cases (4× — every year: 2022, 2023, 2024, 2025; same format):**
- Consider a program for computing the function f(x,y), where the input boundaries of x and y are given below: 1<=x<=10, 10<=y<=20. Design the boundary value test cases for the above program. *(4)* — **2022 · Q7 (b)**
- Consider a program for computing the function f(a,b) where the input variables a and b are in the range 2<=a<=5, 1<=b<=10. Design the boundary value test cases for the program. *(5)* — **2023 · Q8 (b)** **[ranges normalized from OCR]**
- Consider a program for computing the function f(a, b), where the input boundaries of a and b are given below: 5 <= a <= 15, 15 <= b <= 30. Design the boundary value testcases for the above program. — **2024 · Q5** *(third part of the 2+4+4 question; cross-reference: black-box approaches part below)*
- Consider a program for computing the function f(a,b) where the input variables a and b are in the range 10<=a<=25, 5<=b<=50. Design the Boundary Value Test cases for the program. *(7)* — **2025 · Q6 (b)**

**Asked once:**
- What do you understand by Black Box testing? Briefly explain any two approaches of black box testing. *(part of 2+4+4)* — **2024 · Q5**
  *(2024 Q5 asked black-box definition + two approaches + a BVT exercise; counted once here as the black-box item, with its BVT part cross-referenced above.)*

**Frequency: 5 items (4 BVT + 1 black-box approaches).**

### Topic 6.4 — Basis Path Testing (Cyclomatic Complexity)

**🔁 Computation question (4× — every year: 2022, 2023, 2024, 2025):**
- Compute the Cyclomatic Complexity of the given flow graph using three different methods. Identify all the regions and list all the independent paths of the flow graph. *(10)* [flow graph given as image] — **2022 · Q4**
- What is the purpose of computing cyclomatic complexity? Compute cyclomatic complexity using 3 different methods. List all the independent paths in the given graph. *(3+3+4)* [flow graph given as image] — **2023 · Q2**
- Create a flow graph to find the cyclomatic complexity of the following code using three different methods, also show the number of independent paths and regions. *(3+3)* [Code: `void sum()` — input array of n integers; output Count Even and Count Odd; `i=1, count_even=0, count_odd=0; while (i <= n){ if (a[i] % 2 == 0) count_even = count_even + 1; else count_odd = count_odd + 1; endif } end while`] — **2024 · Q6 (a)**
- For the code segment given below, draw control flow graph and mark the regions. Compute the Cyclomatic Complexity from the flow graph using three different methods. Also, list the independent paths. *(8)* [Code: binary search loop — `while (first <= last){ if (array[middle] < search) first = middle + 1; else if (array[middle] == search) found = True; else last = middle - 1; middle = (first + last)/2; } if (first < last) notFound = True;`] — **2025 · Q6 (a)** *[code reconstructed from garbled OCR — low confidence: e.g. the final condition may read differently (such as `first > last`) in the original paper; verify against the physical paper when solving]*

**Frequency: 4 items.**

### Topic 6.5 — Verification & Validation / Validation Testing

**🔁 V&V differentiation (3× — 2023, 2024, 2025):**
- Differentiate between the following: (10) **(ii) Verification and Validation** — **2023 · Q7 (ii)**
- Briefly explain any four of following: (2.5×4) **(b) Verification & Validation** — **2024 · Q7 (b)**
- What is the difference between verification and validation? *(3)* — **2025 · Q1 (iv)**
  *(Primary topic: Validation Testing / V&V.)*

**Frequency: 3 items.**

### Topic 6.6 — Unit Testing & White-Box Testing (general, beyond basis path)

**❌ No standalone questions in the four PYQs.** (Unit testing appears only implicitly within strategy/integration questions; white-box technique questions appear solely as basis-path/cyclomatic questions under Topic 6.4.)

---

# PART 2: OUT-OF-SYLLABUS QUESTIONS

| # | Question (original wording) | Year & Q. No. | Reason for exclusion | Superficially related syllabus topic |
|---|---|---|---|---|
| 1 | Compare the Organic, Semidetached, and Embedded modes of the Basic Constructive Cost Model (COCOMO). Also, discuss the basic equation for computing the effort and development time for a software project. *(8)* | **2025 · Q7 (a)** | Unit 4 prescribes **only** "Software Project Estimation (FP based estimation), Function based Metrics (Ch 25-25.6.1, 25.6.4)". COCOMO is a separate effort-estimation model and is not named in any unit. *(✔ User-confirmed exclusion.)* | Unit 4 — Software Project Estimation (FP-based estimation) |
| 2 | Discuss the disadvantages of counting Lines of Code (LOC) for size estimation. *(3)* | **2025 · Q1 (ix)** | LOC/size-oriented metrics are **not** among the named estimation/metrics topics (only FP-based estimation, function-based metrics, software measurement 23.1.1, metrics for software quality 23.8). *(✔ User-confirmed exclusion.)* | Unit 4 — Software Project Estimation |

**Total: 2 items.**

---

# PART 3: AMBIGUOUS / PARTIALLY COVERED QUESTIONS

| # | Question (original wording) | Year & Q. No. | Why ambiguous | Closest syllabus anchor |
|---|---|---|---|---|
| 1 | Illustrate various phases of the Rapid Application Development (RAD) Model using a diagram. *(3)* | **2025 · Q1 (viii)** | The syllabus topic line reads "Evolutionary process Model (Prototyping, Spiral Model)" — RAD is **not named** in the topic text. However, the cited sections (Ch 2-2.5.1, 2.5.2, 2.5.3) in Pressman 9e include §2.5.2 = The RAD Model. Whether RAD is intended depends on whether the section numbers or the topic names are taken as authoritative. *(✔ User decision: keep in Part 3.)* | Unit 1 — Evolutionary Process Models (Ch 2-2.5.x) |
| 2 | Explain the following metric to determine the specification quality: (i) Specificity (ii) Completeness of the functional requirement *(4)* | **2022 · Q5 (b)** | "Metrics for specification quality" (specificity/completeness) is not a named syllabus topic. It is requirements-quality content (→ Unit 2 SRS) and metrics content (→ Unit 4 Software Measurement), but neither topic line explicitly covers it. Placed here rather than force-fit. | Unit 2 — SRS Document / Unit 4 — Software Measurement |

**Additional judgment-call notes (questions ARE in Part 1, flagged there):** known/unknown/undreamt requirements (2022 Q2, 2024 Q1-ii); requirement engineering steps (2024 Q2-a, 2025 Q1-i); data dictionary (2022 Q3, 2023 Q4); milestone & deliverable (2023 Q7-iv). These were mapped to their nearest named topic rather than excluded, per the "can reasonably be mapped" rule — but they are worth a second look while studying.

**Total: 2 items.**

---

# PART 4: PYQ FREQUENCY ANALYSIS

## A. Most frequently tested topics (appeared in ALL 4 years)

| Topic | Unit | Years | Question numbers |
|---|---|---|---|
| Cyclomatic complexity / basis path testing | 6 | 2022, 2023, 2024, 2025 | Q4 · Q2 · Q6(a) · Q6(a) |
| Boundary value test cases (black-box) | 6 | 2022, 2023, 2024, 2025 | Q7(b) · Q8(b) · Q5 · Q6(b) |
| Context + Level-1 DFD from scenario | 2 | 2022, 2023, 2024, 2025 | Q3 · Q4 · Q4(a) · Q3(b) |
| Gantt chart / Timeline chart (scheduling) | 4 | 2022, 2023, 2024, 2025 | Q1(ii) · Q1(ii) · Q3(b) · Q5(b) |

**These four topics are effectively guaranteed questions — prepare them thoroughly.**

## B. Topics appearing in multiple years (2–3 years)

| Topic | Unit | Years | Count |
|---|---|---|---|
| SRS characteristics / purpose | 2 | 2022, 2023, 2025 | 3× |
| Function Point computation | 4 | 2022, 2023, 2025 | 3× |
| Defect Removal Efficiency (DRE) | 4 | 2022, 2023, 2024 | 3× |
| CMMI / capability levels | 5 | 2022, 2023, 2024 | 3× |
| Risk types & characteristics | 5 | 2023, 2024, 2025 | 3× |
| Use case diagram | 2 | 2022, 2024, 2025 | 3× (1 shared) |
| Alpha vs beta testing | 6 | 2023, 2024, 2025 | 3× |
| Verification vs Validation | 6 | 2023, 2024, 2025 | 3× |
| "Software Engineering is a layered technology" | 1 | 2022, 2024 | 2× |
| Agile basic assumptions | 1 | 2022, 2023 | 2× |
| Agility principles | 1 | 2023, 2024 | 2× |
| Scrum activities/process flow | 1 | 2022, 2025 | 2× |
| Incremental model (direct + scenario) | 1 | 2023, 2024 | 2× |
| Cohesion types | 3 | 2022, 2025 | 2× |
| Coupling types | 3 | 2024, 2025 | 2× |
| High cohesion & low coupling / coupling vs cohesion | 3 | 2023 (×2 forms) | 2× |
| Structure charts | 3 | 2024, 2025 | 2× |
| Conceptual vs technical design | 3 | 2024, 2025 | 2× |
| Known/unknown/undreamt requirements | 2 | 2022, 2024 | 2× |
| Requirement engineering steps | 2 | 2024, 2025 | 2× |
| ISO 9126 quality factors | 4 | 2022, 2024 | 2× |
| Software integrity (definition/computation) | 4 | 2022, 2024 | 2× |
| Integration testing (+ stubs/drivers) | 6 | 2022, 2024 | 2× |
| Quality Assurance vs Quality Control | 5 | 2023, 2024 | 2× |
| Risk exposure (RE formula) | 5 | 2022, 2023 | 2× |

## C. Topics appearing only once

- Prototyping model — 2022 Q1(i) (Unit 1)
- Spiral model — 2023 Q3(a) (Unit 1)
- Waterfall model — 2025 Q2(a) (Unit 1)
- Umbrella activities — 2023 Q1(i) (Unit 1)
- Generic process framework activities — 2024 Q2(b) (Unit 1)
- Process flows — 2024 Q1(v) (Unit 1)
- Software characteristics — 2025 Q1(iii) (Unit 1)
- Functional vs non-functional requirements significance — 2023 Q1(v) (Unit 2)
- Design objectives + top-down/bottom-up design — 2025 Q4(a) (Unit 3)
- Software Reliability + McCall's quality model — 2025 Q5(a) (Unit 4)
- Milestone vs Deliverable — 2023 Q7(iv) (Unit 4)
- Importance of testing / failure after acceptance testing — 2023 Q1(vii) (Unit 6)
- Black-box testing approaches — 2024 Q5 (Unit 6)
- Reactive vs Proactive risk strategies — 2023 Q7(iii) (Unit 5)
- RMMM — 2024 Q7(c) (Unit 5)

## D. Units ranked by question count (in-syllabus items)

| Rank | Unit | Items | Share |
|---|---|---|---|
| 1 | Unit 6 — Software Testing | **18** | 20.5% |
| 2 | Unit 1 — Introduction | 17 | 19.3% |
| 3 | Unit 4 — Software Metrics & Project Estimations | 16 | 18.2% |
| 4 | Unit 2 — Software Requirements Analysis & Specifications | 14 | 15.9% |
| 5 | Unit 5 — Quality Control and Risk Management | 12 | 13.6% |
| 6 | Unit 3 — Design Modeling | 11 | 12.5% |
| | **Total** | **88** | 100% |

**Structural note:** Section A (short compulsory parts) draws evenly from all units, but Section B is dominated by Unit 6 computation questions (cyclomatic + BVT, ~20 marks together every year), one Unit 2 DFD/use-case question, and one Unit 4 FP/quality-metrics question — i.e., the *applied/computational* questions are the highest-yield preparation.

## E. Topics with NO questions in the provided PYQs

| Unit | Un-asked syllabus topic |
|---|---|
| Unit 1 | *(none — every listed topic area was touched at least once)* |
| Unit 2 | *(none of the three topics — Use Case, SRS, DFD all heavily asked; note 3.3.4 is practical-only anyway)* |
| Unit 3 | **Abstraction** and **Modularity** (explicitly named design concepts — zero questions) |
| Unit 4 | **Software Measurement (Ch 23-23.1.1)** — zero direct questions |
| Unit 5 | *(none — QC/QA, process assessment/CMMI, and risk all asked; risk projection asked only via the RE formula)* |
| Unit 6 | **Unit Testing (standalone)**, **Validation Testing (standalone)**, **White-box testing (general, beyond basis path)** |

## F. Paper-pattern observations

1. **Repetition is very high:** 4 topics recur in all four years; ~25 topics recur across 2–3 years. Roughly 60% of each paper is recognizably recycled material.
2. **Computation bank:** cyclomatic complexity (3-method computation), boundary value cases, FP computation, DRE, and integrity computation recur with only the numbers/scenarios changed.
3. **Scenario-drawing bank:** DFD (+ data dictionary) and use case diagrams always come from a given scenario (salary → admission → restaurant → paint store).
4. **Comparison bank:** a 5-part "differentiate between" question appeared in 2023 and (choose-4 "briefly explain") in 2024; alpha/beta and V&V are the two most repeated pairs.
5. **2025 is the outlier year:** different paper code (DSE/GE), 90 marks, and introduced two questions outside the DSC-15 syllabus (COCOMO, LOC) plus RAD — worth noting if your exam follows the 2026 DSC guidelines, these may not repeat.
6. **Process models:** waterfall, prototyping, spiral and incremental have each been asked once each (except incremental twice) — a process-model question of some form appears every year.

---

*End of question bank. Sources: OCR-extracted text of the four papers and the official DSC-15 guidelines PDF; classification decisions confirmed with the user (CMMI → Unit 5 in-syllabus; COCOMO/LOC → out-of-syllabus; RAD → ambiguous).*
