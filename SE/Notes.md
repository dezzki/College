# SOFTWARE ENGINEERING — EXAM-READY REVISION NOTES

## 1. Syllabus Classification & Priority Framework

To maximize score efficiency for university examinations in B.Sc. (Hons.) Computer Science (Semester V), syllabus topics are categorized based on historical examination weight, foundational dependency, and source emphasis.

|   |   |   |   |
|---|---|---|---|
|Topic / Unit|Category|Primary Focus Areas|Expected Exam Weightage|
|**Software Process & SDLC Models**|**Essential**|Layered Technology, Waterfall, Prototyping, Spiral Model, RAD Model|15–20 Marks (5/10 mark questions)|
|**Agile & Scrum Framework**|**Essential**|Empirical Pillars, Scrum Roles, Scrum Events, Scrum Artifacts|10–15 Marks (2/5/10 mark questions)|
|**Requirements Engineering & SRS**|**Essential**|IEEE 830 SRS Structure, 8 Quality Attributes, Functional vs Non-Functional, Use Cases|15–20 Marks (5/10 mark questions)|
|**Software Design & Architecture**|**Essential**|7 Cohesion Levels, 6 Coupling Levels, Modular Cost Trade-off, Function-Oriented vs Object-Oriented|15–20 Marks (5/10 mark numerical/theory)|
|**Software Testing & Structural Metrics**|**Essential**|Black-Box (EP & BVA), White-Box (Basis Path, Cyclomatic Complexity V(G) worked examples)|20–25 Marks (5/10 mark numericals)|
|**Process Improvement & CMMI**|**Important**|5 Staged Maturity Levels, 6 Continuous Capability Levels, Process Areas (PAs)|10–15 Marks (5/10 mark questions)|
|**Metrics, Estimation & Maintenance**|**Important**|LOC, Person-Months (PM), Productivity Formula, 4 Maintenance Types, Umbrella Activities|10–15 Marks (2/5 mark questions)|

## 2. Unit 1: Software Process Framework & SDLC Models

### 2.1 Software Engineering as a Layered Technology

Software Engineering is defined as a layered technology consisting of four foundational elements that build sequentially upon each other:

1. **A Quality Focus (Organizational Bedrock)**: Any engineering approach must rest on an organizational commitment to quality. Total Quality Management (TQM), Six Sigma, and continuous process improvement foster a culture of excellence.
2. **Process Layer (The Glue)**: The software engineering process forms the framework that connects technology layers. It defines the framework for timely delivery, milestones, deliverables, quality assurance, and change management.
3. **Methods Layer (The Technical How-To)**: Provides technical "how-to's" for building software. Methods encompass requirements analysis, architectural design, procedural modeling, coding, testing, and maintenance.
4. **Tools Layer (Automated Environment)**: Provides automated or semi-automated support for the process and methods (Computer-Aided Software Engineering - CASE tools).

### 2.2 Generic Process Framework & Umbrella Activities

A software process is defined as a framework for the tasks required to build high-quality software. The generic framework applicable to all software projects comprises five core activities:

- **Communication**: Heavy customer collaboration, requirements gathering, and project initiation.
- **Planning**: Estimating cost/effort, scheduling, risk analysis, and tracking mechanisms.
- **Modeling**: Requirements analysis and system design (architectural, interface, component-level).
- **Construction**: Code generation and testing (unit, integration, validation).
- **Deployment**: Software delivery, customer evaluation, support, and feedback collection.

#### Umbrella Activities

Umbrella activities apply throughout the entire software lifecycle and complement the framework activities:

- **Software Project Tracking and Control**: Assessing progress against the project schedule.
- **Risk Management**: Identifying, analyzing, and mitigating technical, cost, and schedule risks.
- **Software Quality Assurance (SQA)**: Executing activities to ensure product quality.
- **Software Configuration Management (SCM)**: Managing baseline changes across work products.
- **Formal Technical Reviews (FTR)**: Peer evaluations to uncover logic, design, or syntax errors early.
- **Measurement**: Collecting process, project, and product metrics.
- **Reusability Management**: Defining criteria for work product reusability.
- **Work Product Preparation and Production**: Generating documentation and user guides.

### 2.3 Software Process Flows

Processes execute via distinct structural flows:

1. **Linear Process Flow**: Executes each framework activity sequentially from Communication to Deployment (e.g., Classical Waterfall Model).
2. **Iterative Process Flow**: Loops through one or more activities before moving to the next, refining artifacts progressively.
3. **Evolutionary Process Flow**: Executes activities in a circular manner, releasing an increasingly complete version (increment) at each pass (e.g., Spiral Model).
4. **Parallel Process Flow**: Executes one or more activities concurrently with other activities (e.g., RAD component modeling by parallel teams).

### 2.4 Software Development Life Cycle (SDLC) Models

#### 1. The Classical Waterfall Model (Linear Sequential)

- **Working Mechanism**: A systematic, sequential approach to software development. Each phase produces formal deliverables and must be completely validated before the next phase begins.
- **Ordered Phases**: Communication \rightarrow Planning \rightarrow Modeling (Analysis & Design) \rightarrow Construction (Coding & Testing) \rightarrow Deployment (Maintenance).
- **Advantages**: Simple to understand and implement; disciplined with clear milestones and documentation.
- **Disadvantages & Limitations**: Inflexible to changing requirements; working software delivered late in the cycle ("blocking states"); high risk of undetected errors until testing phase.
- **Best Suited For**: Projects with well-understood, fixed, and stable requirements.

#### 2. Prototyping Model

- **Working Mechanism**: A preliminary working model (prototype) is built rapidly to clarify ambiguous requirements, evaluate user interactions, and refine requirements through user feedback before full system construction.
- **Ordered Steps**:
    1. Requirements Communication & Gathering
    2. Quick Plan formulation
    3. Modeling & Quick Design
    4. Prototype Construction
    5. Deployment, Customer Evaluation, and Feedback
    6. Iterative Refinement or Discarding (Throwaway Prototype) followed by full Waterfall production.
- **Advantages**: Reduces requirement ambiguity; high customer satisfaction and early risk reduction.
- **Disadvantages**: Customer may mistake prototype for final product; developers may make poor implementation compromises to make prototype work fast.

#### 3. Iterative Enhancement Model

- **Working Mechanism**: Releases a usable, operational product at the end of each cycle. The first release satisfies a core subset of requirements; subsequent releases add functionality incrementally based on requirement priorities.
- **Characteristics**: Combines linear waterfall phases with iterative cycle repetition.
- **Advantages**: Early delivery of core functional software; lower initial investment cost.

#### 4. Evolutionary Development Model

- **Working Mechanism**: Requirements are implemented by category or architectural layer rather than strict functional priority. It differs from iterative enhancement because it does not require a fully usable product at the end of early cycles.
- **Best Suited For**: Projects utilizing new technology that is not well understood.

#### 5. The Spiral Model (Risk-Driven)

- **Working Mechanism**: Formulated by Barry Boehm, the Spiral Model combines the iterative nature of prototyping with the systematic aspects of the Waterfall model, adding explicit **Risk Analysis** at every iteration.
- **Four Quadrants (Sectors)**:
    1. **Quadrant I (Determine Objectives)**: Identify objectives, alternatives, and constraints.
    2. **Quadrant II (Identify & Resolve Risks)**: Evaluate alternatives, perform risk analysis, construct prototypes.
    3. **Quadrant III (Development & Validation)**: Build, test, and verify the next-level product release.
    4. **Quadrant IV (Planning Next Phase)**: Review progress, commit resources, and plan next iteration.
- **Radial & Angular Dimensions**:
    - **Radial Dimension**: Represents cumulative cost incurred.
    - **Angular Dimension**: Represents progress made in completing each spiral cycle.
- **Advantages**: Exceptional risk management; handles large, complex, mission-critical systems.
- **Disadvantages**: Requires deep risk assessment expertise; expensive and complex to manage.

#### 6. Rapid Application Development (RAD) Model

- **Working Mechanism**: An incremental software process model emphasizing a short development cycle (typically 60 to 90 days) utilizing component-based construction and parallel execution by multiple specialized teams.
- **Phases**:
    1. Business Modeling
    2. Data Modeling
    3. Process Modeling
    4. Application Generation (Component Reuse & Automated Code Generators)
    5. Testing and Turnover
- **Limitations**: Requires high human resources (multiple parallel teams); demands strong customer/developer commitment for rapid delivery.

### 2.5 SDLC Models Comparison Matrix

|   |   |   |   |   |   |
|---|---|---|---|---|---|
|Parameter / Feature|Waterfall Model|Prototyping Model|Spiral Model|RAD Model|Scrum / Agile|
|**Requirement Stability**|Fixed & Clear|Unclear / Evolving|Complex / Unclear|Clear & Modular|Dynamic / Changing|
|**Risk Management**|Very Low|Low|**Extremely High (Core)**|Low|Medium–High|
|**User Involvement**|Initial & End|High Throughout|High at Reviews|High Throughout|Continuous (Product Owner)|
|**Delivery Timeframe**|End of Lifecycle|Early (Prototype)|Incremental Releases|Fast (60–90 Days)|Short Sprints (1–4 Weeks)|
|**Flexibility to Change**|Poor|High|High|Medium|Very High|
|**Primary Cost Factor**|Documentation|Prototyping Overhead|Risk Experts / Cycles|High Resource Teams|Team Sprints / Velocity|

## 3. Unit 2: Agile Development & Scrum Framework

### 3.1 The Agile Philosophy & Empirical Process Control

Agile software development is an iterative, incremental approach focused on customer collaboration, rapid release cycles, and adaptability to changing requirements. Scrum is a lightweight framework within Agile designed for complex problems.

Scrum rests on **Empiricism**, which asserts that knowledge comes from experience and decision-making based on observed facts.

#### The Three Empirical Pillars of Scrum

1. **Transparency**: The emergent process and work must be visible to those performing the work and those receiving it. Artifacts must be unambiguous.
2. **Inspection**: Scrum artifacts and progress against goals must be inspected frequently and diligently to detect undesirable variances.
3. **Adaptation**: If an inspection reveals process deviations outside acceptable limits, the process or material being processed must be adjusted immediately.

### 3.2 Scrum Team Roles

The fundamental unit in Scrum is a small, cross-functional, self-managing team (typically 10 or fewer individuals) with no hierarchies or sub-teams:

- **Product Owner (PO)**:
    - Single person responsible for maximizing product value.
    - Solely responsible for effective **Product Backlog Management** (developing Product Goal, creating/ordering backlog items, ensuring clarity).
- **Scrum Master (SM)**:
    - Accountable for establishing Scrum as defined in the Scrum Guide and team effectiveness.
    - Serves the team by coaching in self-management, removing **impediments** (barriers), and facilitating events.
- **Developers**:
    - Professionals committed to creating any aspect of a usable Increment each Sprint.
    - Responsible for creating the **Sprint Backlog**, instilling quality via the **Definition of Done (DoD)**, and adapting their plan daily toward the Sprint Goal.

### 3.3 Scrum Events

All events are time-boxed containers designed to enable transparency, inspection, and adaptation:

1. **The Sprint**: Heart of Scrum; time-boxed duration of 1 to 4 weeks where a usable, valuable Increment is created.
2. **Sprint Planning**: Time-boxed (max 8 hours for a 1-month Sprint). Establishes _Why_ the Sprint is valuable (Sprint Goal), _What_ items can be Done, and _How_ the chosen work will get done.
3. **Daily Scrum**: 15-minute event held daily for Developers to inspect progress toward the Sprint Goal and adapt the daily plan.
4. **Sprint Review**: Time-boxed (max 4 hours for a 1-month Sprint). Inspection of Sprint outcome with stakeholders to determine future product backlog adaptations.
5. **Sprint Retrospective**: Time-boxed (max 3 hours for a 1-month Sprint). Internal inspection of team performance (people, interactions, processes, tools) to plan quality and effectiveness improvements.

### 3.4 Scrum Artifacts & Commitments

Scrum artifacts represent value or work. Each artifact contains a formal **Commitment** to enhance transparency and measure progress:

|   |   |   |
|---|---|---|
|Artifact|Definition & Description|Associated Formal Commitment|
|**Product Backlog**|An emergent, ordered list of what is needed to improve the product. Single source of work.|**Product Goal**: Long-term objective for the Scrum Team.|
|**Sprint Backlog**|Set of Product Backlog items selected for the Sprint + actionable plan for delivery.|**Sprint Goal**: Single objective for the Sprint, providing flexibility.|
|**Increment**|Concrete stepping stone toward the Product Goal. Must be fully usable and verified.|**Definition of Done (DoD)**: Formal quality state required for an artifact.|

## 4. Unit 3: Capability Maturity Model Integration (CMMI)

### 4.1 CMMI Overview & Representation Meta-Model

Developed by the Software Engineering Institute (SEI), CMMI evaluates an organization's software process maturity and process capability. CMMI provides two representations:

1. **Staged Model**: Measures organizational maturity using 5 defined **Maturity Levels**. It specifies a fixed sequence of Process Areas (PAs) an organization must achieve at each level.
2. **Continuous Model**: Measures individual process capability using 6 **Capability Levels** (Level 0 to Level 5) for specific Process Areas (PAs). Allows organizations to customize process improvements.

### 4.2 CMMI Staged Maturity Levels

#### Level 1: Initial (Ad-hoc)

- **Characteristics**: Unpredictable, poorly controlled, reactive environment. Processes are ad-hoc; success depends on individual heroics.
- **Process Areas**: None.

#### Level 2: Managed (Basic Project Management)

- **Characteristics**: Projects establish basic discipline. Requirements are managed; processes are planned, performed, measured, and controlled at the project level.
- **Key Process Areas (PAs)**:
    - Requirements Management (REQM)
    - Project Planning (PP)
    - Project Monitoring and Control (PMC)
    - Supplier Agreement Management (SAM)
    - Measurement and Analysis (MA)
    - Process and Product Quality Assurance (PPQA)
    - Configuration Management (CM)

#### Level 3: Defined (Process Standardization)

- **Characteristics**: Processes are well characterized, understood, and standardized across the entire organization (Organizational Process Standard).
- **Key Process Areas (PAs)**:
    - Requirements Development (RD)
    - Technical Solution (TS)
    - Product Integration (PI)
    - Verification (VER) & Validation (VAL)
    - Organizational Process Focus (OPF) & Definition (OPD)
    - Risk Management (RSKM)
    - Decision Analysis and Resolution (DAR)

#### Level 4: Quantitatively Managed (Quantitative Control)

- **Characteristics**: Quantitative objectives for quality and process performance are established and used as criteria in managing processes. Statistical control techniques are applied.
- **Key Process Areas (PAs)**:
    - Organizational Process Performance (OPP)
    - Quantitative Project Management (QPM)

#### Level 5: Optimizing (Continuous Process Improvement)

- **Characteristics**: Organization focuses on continuous process performance improvement through innovative technological changes and resolving root causes of defects.
- **Key Process Areas (PAs)**:
    - Organizational Innovation and Deployment (OID) / Organizational Performance Management (OPM)
    - Causal Analysis and Resolution (CAR)

### 4.3 CMMI Continuous Capability Levels

Continuous capability levels rate an organization's maturity within a specific Process Area:

- **Level 0 (Incomplete)**: Process is either not performed or does not achieve all specific goals.
- **Level 1 (Performed)**: Specific goals of the process area are satisfied; work tasks are executed.
- **Level 2 (Managed)**: Process is planned, monitored, controlled, and evaluated against process descriptions.
- **Level 3 (Defined)**: Process is tailored from the organization's set of standard processes.
- **Level 4 (Quantitatively Managed)**: Process is controlled using quantitative and statistical metrics.
- **Level 5 (Optimizing)**: Process is adapted and improved continuously to address changing business needs.

## 5. Unit 4: Software Requirements Specification (SRS)

### 5.1 Requirement Engineering Process

Requirements engineering transforms informal customer needs into a formal specification through four major steps:

1. **Requirements Elicitation**: Gathering requirements via stakeholder interviews, surveys, workshops, Brainstorming, and FAST (Facilitated Application Specification Techniques).
2. **Requirements Analysis**: Analyzing relationships, resolving conflicting requirements, partitioning system boundaries, and establishing data flow models.
3. **Requirements Specification (SRS Document Production)**: Documenting software requirements in a precise, structured specification document.
4. **Requirements Validation**: Reviews and audits (Formal Technical Reviews) to ensure the SRS accurately reflects user needs and satisfies quality criteria.

### 5.2 Need and Purpose of SRS

An SRS serves as:

- **Contract Document**: Establishing the formal agreement between client and developer regarding system behavior.
- **Communication Bridge**: Creating a shared vision across technical and non-technical stakeholders.
- **Validation Baseline**: Serving as the reference standard against which the final product is validated.
- **Cost Reduction Mechanism**: Catching requirements errors early prevents exponential cost escalation in later phases.

### 5.3 Characteristics of a Good SRS (IEEE 830 Standard)

An exam-ready explanation of the 8 mandatory characteristics of a quality SRS:

1. **Correct**: Every requirement stated within the SRS is one that the final software shall actually satisfy.
2. **Unambiguous**: Every stated requirement has exactly **one** interpretation. Terms must be defined in a glossary.
3. **Complete**: Includes all significant requirements (functional, performance, constraints, interfaces) and defines responses to invalid inputs.
4. **Consistent**: Requirements do not conflict with each other (e.g., conflicting delivery formats or contradictory operational speeds).
5. **Verifiable**: A cost-effective, finite process exists by which a person or machine can verify that the software product meets the requirement.
6. **Modifiable**: The structure and style of the SRS permit changes to be made easily, completely, and consistently.
7. **Traceable**: The origin of each requirement is clear, and each requirement can be referenced in future development and testing phases (Backward & Forward Traceability).
8. **Ranked for Importance/Stability**: Requirements are categorized by priority (e.g., essential, conditional, optional) to assist release planning.

### 5.4 Components of an SRS

An SRS addresses four core technical areas:

|   |   |   |
|---|---|---|
|Core Component|Scope & Description|Key Sub-Elements|
|**1. Functionality**|Expected behavioral input-to-output mapping|Data inputs, outputs, exact operation sequences, error recovery|
|**2. Performance Constraints**|Execution behavior limits placed on system|**Static**: Capacity (# terminals, record limits). **Dynamic**: Response time, throughput|
|**3. Design Constraints**|Directives restricting design choices|Standards compliance, hardware limits, security/fault-tolerance policies|
|**4. External Interfaces**|Interactions with users, hardware, & software|User Interface (UI) formats, hardware protocols, software API specs|

### 5.5 IEEE 830 Standard SRS Outline Structure

```
1. Introduction
   1.1 Purpose
   1.2 Scope
   1.3 Definitions, Acronyms, and Abbreviations
   1.4 References
   1.5 Overview
2. Overall Description
   2.1 Product Perspective
   2.2 Product Functions
   2.3 User Characteristics
   2.4 General Constraints
   2.5 Assumptions and Dependencies
3. Specific Requirements
   3.1 External Interface Requirements
       3.1.1 User Interfaces
       3.1.2 Hardware Interfaces
       3.1.3 Software Interfaces
       3.1.4 Communication Interfaces
   3.2 Functional Requirements
   3.3 Performance Requirements
   3.4 Design Constraints
   3.5 Software System Attributes
   3.6 Other Requirements
```

### 5.6 Use Cases

A **Use Case** captures a sequence of interactions between an external actor and the system to accomplish a specific goal:

- **Actor**: A person or external system interacting with the software.
- **Primary Actor**: The main entity initiating the use case.
- **Preconditions**: States the system must satisfy before the use case executes.
- **Main Success Scenario**: The default, error-free path of execution.
- **Extensions / Exception Scenarios**: Alternative execution branches handling error conditions.

## 6. Unit 5: Software Design, Architecture & Modularization

### 6.1 Fundamental Design Concepts & Modularity

Software design translates requirement models into technical structures (data, architecture, interface, and component design).

- **Abstraction**: Hiding lower-level detail to focus on high-level system functions (Procedural and Data Abstraction).
- **Modularity**: Dividing software into separately named and addressable components (modules) that are integrated to satisfy requirements.

#### Modularity Cost Trade-off Mechanism

As module size decreases, the number of modules M increases.

- **Cost of Individual Module Development**: Decreases as module complexity drops.
- **Cost of Module Integration**: Increases exponentially with the number of inter-module interfaces.
- **Total Software Cost**: Sum of individual development cost and integration cost. Optimal modularity occurs at the minimum point of the total cost curve.

### 6.2 Module Cohesion (Intra-Module Strength)

**Cohesion** measures the relative functional strength of elements within a single module. High cohesion is desirable.

#### The 7 Levels of Cohesion (Ordered from Worst to Best)

|   |   |   |   |
|---|---|---|---|
|Cohesion Level|Quality Grade|Definition & Mechanism|Example|
|**Coincidental (Accidental)**|**1 (Worst)**|Elements are grouped arbitrarily with no meaningful relationship.|A module containing `Read_Record`, `Calculate_Tax`, and `Display_Menu`.|
|**Logical**|**2**|Elements perform logically similar activities selected by an control flag passed into the module.|A module that prints reports, where a parameter determines if it's payroll, inventory, or sales.|
|**Temporal**|**3**|Elements are executed within the same time span (e.g., during initialization).|A startup module initializing flags, opening files, and setting counters.|
|**Procedural**|**4**|Elements execute in a specific sequential order to accomplish a broader operational task.|A module executing step A, then step B, then step C based on a flowchart sequence.|
|**Communicational**|**5**|Elements operate on the same input data or produce the same output data structure.|A module operating on a student record that calculates GPA and prints transcript.|
|**Sequential**|**6**|Output of one processing element serves as the direct input to the next element.|A module that reads raw data, transforms it, and formats the output string.|
|**Functional**|**7 (Best)**|Every element contributes directly to executing a single, well-defined task.|A mathematical module computing `Square_Root(x)` or `Calculate_Net_Pay(Emp_ID)`.|

### 6.3 Module Coupling (Inter-Module Interdependence)

**Coupling** measures the degree of interdependence between different software modules. Low coupling is desirable.

#### The 6 Levels of Coupling (Ordered from Best to Worst)

|   |   |   |   |
|---|---|---|---|
|Coupling Level|Quality Grade|Definition & Mechanism|Example|
|**Data Coupling**|**1 (Best)**|Modules communicate strictly by passing simple, atomic data parameters.|`Calculate_Tax(salary, rate)` returning tax amount.|
|**Stamp Coupling**|**2**|Modules pass composite data structures (records, arrays) when only parts are needed.|Passing a full `Student_Record` struct when a function only requires `Student_Age`.|
|**Control Coupling**|**3**|One module passes a control flag or signal to dictate the internal execution logic of another.|Module A passes `Flag=1` to Module B to execute Branch X instead of Branch Y.|
|**External Coupling**|**4**|Modules depend on external hardware interfaces, protocols, or external data formats.|Multiple modules tied to a specific I/O device controller format.|
|**Common Coupling**|**5**|Multiple modules share access to a global data area (global variables).|Modules A and B both reading/writing to global variables `V1` and `V2`.|
|**Content Coupling**|**6 (Worst)**|One module directly modifies or relies on the internal data, control flow, or memory of another module.|Module A jumps directly into code inside Module B via line numbers/pointers.|

### 6.4 Function-Oriented Design vs Object-Oriented Design

|   |   |   |
|---|---|---|
|Dimension|Function-Oriented Design (FOD)|Object-Oriented Design (OOD)|
|**Primary Focus**|Functions and procedural decomposition|Objects encapsulating state (data) and behavior (methods)|
|**Data Handling**|Data is separated from functions; flows via DFDs|Data is encapsulated within objects; accessed via interfaces|
|**Central Artifacts**|Data Flow Diagrams (DFDs), Structure Charts|UML Diagrams (Class, Use Case, Sequence, Activity Diagrams)|
|**Decomposition**|Top-down functional decomposition|Object/Class hierarchy decomposition|
|**Reusability**|Low to moderate reusability|High reusability through Inheritance, Polymorphism, Encapsulation|
|**Maintenance**|Difficult when data structures change|Easier due to localized encapsulation|

## 7. Unit 6: Software Testing Techniques & Structural Metrics

### 7.1 Testing Definitions: Verification vs Validation

- **Verification**: Evaluating work products to determine whether products of a given development phase satisfy conditions imposed at the start of that phase ("Are we building the product right?").
- **Validation**: Evaluating software at the end of development to ensure compliance with specified requirements ("Are we building the right product?").

### 7.2 Black-Box Testing (Functional Testing)

Focuses on software behavioral requirements without knowledge of internal code structure.

#### 1. Equivalence Partitioning (EP)

Divides the input domain into valid and invalid classes of data. Testing a single representative value from a partition assumes all values in that partition will behave identically.

- **Partition Guidelines**:
    - If an input specifies a range [a, b], construct **1 valid class** (a \le x \le b) and **2 invalid classes** (x < a, x > b).
    - If an input specifies a set of enumerated values, construct **1 valid class** and **1 invalid class**.

#### Worked Numerical Example: EP for Quadratic Equation Roots

Identify equivalence classes for evaluating the nature of roots of ax^2 + bx + c = 0 where input coefficients a, b, c \in [1, 100].

- **Output Domain Classes**:
    - O_1 = \{<a,b,c>: \text{Not a quadratic equation if } a = 0\}
    - O_2 = \{<a,b,c>: \text{Real roots if } b^2 - 4ac > 0\}
    - O_3 = \{<a,b,c>: \text{Imaginary roots if } b^2 - 4ac < 0\}
    - O_4 = \{<a,b,c>: \text{Equal roots if } b^2 - 4ac = 0\}
- **Input Domain Classes**:
    - I_1: a=0, I_2: a<0, I_3: 1 \le a \le 100, I_4: a>100
    - I_5: 0 \le b \le 100, I_6: b<0, I_7: b>100
    - I_8: 0 \le c \le 100, I_9: c<0, I_{10}: c>100

Eliminating redundant test cases yields **14 test cases** for comprehensive input/output coverage.

#### 2. Boundary Value Analysis (BVA)

Complements Equivalence Partitioning by testing values at the boundaries ("edges") of input partitions.

- **BVA Guidelines**: For a range [a, b], test values: a, a+1, a-1, b, b+1, b-1, and nominal interior value.

### 7.3 White-Box Testing & Basis Path Testing

Focuses on internal procedural details and logical execution paths.

#### Basis Path Testing (McCabe's Technique)

Guarantees execution of every program statement at least once by deriving a basis set of linearly independent execution paths.

#### Flow Graph Notation

Translates procedural code into graph constructs containing **Nodes** (sequential processing blocks) and **Edges** (control flow transfers).

- **Predicate Nodes**: Nodes containing conditional expressions (outdegree \ge 2).
- **Regions**: Bounded areas enclosed by edges and nodes, including the exterior area.

### 7.4 Cyclomatic Complexity V(G)

Cyclomatic complexity measures the logical complexity of a program and establishes an upper bound on the number of linearly independent paths.

#### Three Equivalent Mathematical Formulas for V(G)

1. **Formula 1 (Edges & Nodes)**: V(G) = E - N + 2P _(Where_ _E = \text{Edges}__,_ _N = \text{Nodes}__,_ _P = \text{Connected Components}__, usually_ _P=1_ _for a single program)._
2. **Formula 2 (Predicate Nodes)**: V(G) = P_{pred} + 1 _(Where_ _P_{pred} = \text{Number of predicate nodes})__._
3. **Formula 3 (Regions)**: V(G) = \text{Number of enclosed regions } R \text{ in flow graph } G.

#### Worked Numerical Example 1: Standard Control Flow Graph

A flow graph G has 11 edges and 9 nodes, with 3 predicate nodes.

- **Calculation Method 1**: V(G) = E - N + 2 = 11 - 9 + 2 = 4.
- **Calculation Method 2**: V(G) = P_{pred} + 1 = 3 + 1 = 4.
- **Calculation Method 3**: Number of regions R = 4.
- **Result**: Cyclomatic Complexity V(G) = 4. Exactly 4 test cases are required to cover the basis set.

#### Worked Numerical Example 2: Procedure `Avg`

A control flow graph for procedure `Avg` contains 17 edges, 13 nodes, and 5 predicate nodes.

- **Calculation Method 1**: V(G) = E - N + 2 = 17 - 13 + 2 = 6.
- **Calculation Method 2**: V(G) = P_{pred} + 1 = 5 + 1 = 6.
- **Calculation Method 3**: Number of regions R = 6.
- **Linearly Independent Paths**:
    - **Path 1**: 1-2-10-11-13
    - **Path 2**: 1-2-10-12-13
    - **Path 3**: 1-2-3-10-11-13
    - **Path 4**: 1-2-3-4-5-8-9-2-...
    - **Path 5**: 1-2-3-4-5-6-8-9-2-...
    - **Path 6**: 1-2-3-4-5-6-7-8-9-2-...

## 8. Unit 7: Software Metrics, Estimation & Maintenance

### 8.1 Software Process vs Product Metrics

- **Process Metrics**: Quantify attributes of the software development process and environment (e.g., defect removal efficiency, productivity rate).
- **Product Metrics**: Quantify attributes of the software product itself (e.g., LOC, complexity V(G), size, maintainability).

### 8.2 Productivity and Effort Metrics

Productivity measures output per unit effort:

\text{Productivity} = \frac{\text{LOC}}{\text{PM}}

_(Where_ _\text{LOC} = \text{Lines of Code}__,_ _\text{PM} = \text{Person-Months}__)._

### 8.3 Software Maintenance

Modifications made to software after delivery are categorized into four types:

1. **Corrective Maintenance**: Correcting residual software defects (bugs).
2. **Adaptive Maintenance**: Modifying software to accommodate changes in its external operational environment (e.g., new OS, updated database).
3. **Perfective Maintenance**: Extending functional enhancements beyond original software requirements.
4. **Preventive Maintenance (Software Reengineering)**: Modifying software to improve maintainability and performance to prevent future failures.

## 9. Answer-Writing Standards & Model Exam Answers

### 9.1 Answer Structure Rules

- **2 Marks**: Definition (1–2 sentences) + 2 key technical points.
- **5 Marks**: Definition + Explanation + Bulleted Details (4–5 points) + Diagram / Worked Example.
- **10 Marks**: Introduction + Detailed Conceptual Explanation + Labelled Diagram / Equations + Categorized Analysis + Advantages/Disadvantages + Conclusion.

### 9.2 Model 10-Mark Answer: The Spiral Model

#### Question

_Explain the Spiral Model of software development in detail. Highlight its working mechanism, quadrants, advantages, disadvantages, and how it incorporates risk management._

#### Model Answer

**1. Introduction** Proposed by Barry Boehm in 1986, the **Spiral Model** is an evolutionary, risk-driven Software Development Life Cycle (SDLC) process model. It combines the iterative nature of prototyping with the systematic aspects of the Waterfall model.

**2. Working Mechanism & Four Quadrants** Development proceeds spirally through repeated iterations. Each loop represents one phase of the software process, divided across four core quadrants:

- **Quadrant I (Determine Objectives, Alternatives, Constraints)**: Project goals are defined, specific performance requirements are established, and alternative strategies are identified.
- **Quadrant II (Evaluate Alternatives & Resolve Risks)**: Technical and management risks are evaluated. Detailed risk analysis, simulation, and prototyping are executed to eliminate high-risk items.
- **Quadrant III (Develop & Validate Next-Level Product)**: The system is designed, coded, and tested according to traditional software engineering phases.
- **Quadrant IV (Plan Next Phase)**: Progress is reviewed with stakeholders, decisions are made to proceed or terminate, and the next iteration is planned.

**3. Graphical Dimensions**

- **Radial Dimension**: Measures cumulative cost incurred.
- **Angular Dimension**: Measures progress made along the spiral path.

**4. Advantages & Disadvantages**

|   |   |
|---|---|
|Advantages|Disadvantages|
|**Superior Risk Management**: Explicit risk analysis at every spiral loop prevents early failure.|**High Expertise Required**: Depends heavily on experienced risk assessment specialists.|
|**Flexible to Changes**: Easily accommodates evolving requirements.|**High Cost**: Unsuited for small, low-budget projects.|
|**Early Prototyping**: User receives operational prototypes early.|**Complex Management**: Difficult to assess milestone completion times.|

**5. Conclusion** The Spiral Model is the industry standard for large, complex, mission-critical systems where project risk is paramount.

### 9.3 Model 5-Mark Answer: CMMI Maturity Levels

#### Question

_Explain the 5 Staged Maturity Levels of CMMI along with their Key Process Areas (PAs)._

#### Model Answer

The Capability Maturity Model Integration (CMMI) Staged representation measures organizational process maturity across 5 defined levels:

1. **Level 1: Initial**: Process is ad-hoc, chaotic, and reactive. Success depends on individual heroism.
2. **Level 2: Managed**: Basic project management discipline is established. Key PAs include **Requirements Management (REQM)**, **Software Project Planning (PP)**, and **Process & Product Quality Assurance (PPQA)**.
3. **Level 3: Defined**: Processes are standardized across the organization. Key PAs include **Requirements Development (RD)**, **Technical Solution (TS)**, and **Risk Management (RSKM)**.
4. **Level 4: Quantitatively Managed**: Statistical control techniques manage processes. Key PAs include **Organizational Process Performance (OPP)** and **Quantitative Project Management (QPM)**.
5. **Level 5: Optimizing**: Continuous process improvement. Key PAs include **Organizational Innovation and Deployment (OID)** and **Causal Analysis and Resolution (CAR)**.

### 9.4 Model 2-Mark Answers

#### Question 1

_Define Cyclomatic Complexity and state its formulas._

#### Model Answer

**Cyclomatic Complexity** V(G) is a quantitative measure of the logical complexity of procedural code that defines the number of linearly independent execution paths.

- **Formulas**: V(G) = E - N + 2P, V(G) = P_{pred} + 1, or V(G) = \text{Number of regions}.

#### Question 2

_Distinguish between Verification and Validation._

#### Model Answer

- **Verification**: Evaluates work products to ensure conditions set at phase start are met ("Are we building the product right?").
- **Validation**: Evaluates final software to ensure it satisfies user requirements ("Are we building the right product?").

## 10. Easily Confused Concepts & Common Exam Errors

1. **Confusing Iterative Enhancement and Evolutionary Models**:
    - _Correction_: Iterative enhancement releases a usable operational product at the end of every cycle. Evolutionary development implements features by category or layer without requiring a fully usable product in early cycles.
2. **Confusing Functional Cohesion with Logical Cohesion**:
    - _Correction_: Functional cohesion is the **best** level (a single function executing one task). Logical cohesion is the **second worst** level (grouping functions selected by an external flag parameter).
3. **Confusing Common Coupling and Content Coupling**:
    - _Correction_: Common coupling shares global variables. Content coupling occurs when one module directly modifies internal data/code of another module.
4. **Misinterpreting** **V(G)** **Calculation**:
    - _Correction_: When using V(G) = P_{pred} + 1, count only **predicate nodes** (nodes with outdegree \ge 2), not total nodes or sequential nodes.

## 11. Last-Minute 5-Minute Revision Sheet

- **Layered Technology**: Quality Focus \rightarrow Process \rightarrow Methods \rightarrow Tools.
- **Generic Process Activities**: Communication \rightarrow Planning \rightarrow Modeling \rightarrow Construction \rightarrow Deployment.
- **Scrum Pillars**: Transparency, Inspection, Adaptation.
- **Scrum Roles**: Product Owner, Scrum Master, Developers.
- **CMMI Levels**: Level 1 Initial \rightarrow Level 2 Managed \rightarrow Level 3 Defined \rightarrow Level 4 Quantitatively Managed \rightarrow Level 5 Optimizing.
- **Good SRS Attributes**: Correct, Unambiguous, Complete, Consistent, Verifiable, Modifiable, Traceable, Ranked.
- **Cohesion Scale (Worst to Best)**: Coincidental \rightarrow Logical \rightarrow Temporal \rightarrow Procedural \rightarrow Communicational \rightarrow Sequential \rightarrow Functional.
- **Coupling Scale (Best to Worst)**: Data \rightarrow Stamp \rightarrow Control \rightarrow External \rightarrow Common \rightarrow Content.
- **Cyclomatic Complexity Formulas**: V(G) = E - N + 2P = P_{pred} + 1 = \text{Regions}.
- **Productivity Formula**: \text{Productivity} = \frac{\text{LOC}}{\text{PM}}.
- **Maintenance Types**: Corrective (bugs), Adaptive (environment), Perfective (enhancements), Preventive (reengineering).

## 12. Active-Recall Self-Test & Answer Key

### Questions

1. What are the four layers of Software Engineering technology?
2. Which SDLC model is explicitly risk-driven?
3. What are the three empirical pillars of Scrum?
4. State the difference between CMMI Staged and Continuous models.
5. Name the 8 quality characteristics of a good SRS according to IEEE 830.
6. What is the best level of cohesion and worst level of coupling?
7. Write the three mathematical formulas for calculating Cyclomatic Complexity V(G).
8. Calculate V(G) for a flow graph with 14 edges and 10 nodes (P=1).
9. What are the four types of software maintenance?
10. Differentiate between Static and Dynamic performance requirements in an SRS.

### Answer Key

1. **Quality Focus, Process, Methods, Tools.**
2. **The Spiral Model** (Boehm).
3. **Transparency, Inspection, Adaptation.**
4. **Staged** uses 5 Maturity Levels measuring organizational maturity; **Continuous** uses 6 Capability Levels measuring process area capability.
5. **Correct, Unambiguous, Complete, Consistent, Verifiable, Modifiable, Traceable, Ranked for importance/stability.**
6. Best Cohesion: **Functional Cohesion**. Worst Coupling: **Content Coupling**.
7. V(G) = E - N + 2P, V(G) = P_{pred} + 1, and V(G) = \text{Number of Regions}.
8. V(G) = 14 - 10 + 2 = 6.
9. **Corrective, Adaptive, Perfective, Preventive Maintenance.**
10. **Static**: Capacity requirements (e.g., number of terminals/records). **Dynamic**: Operational constraints (e.g., response time, throughput).