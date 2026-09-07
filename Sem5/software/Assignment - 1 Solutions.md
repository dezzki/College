# Assignment – 1 Solutions: Software Process Models

---

## 1. Waterfall Model

**Explanation:**

The waterfall model is one of the oldest process models. Work moves through fixed phases in order: requirements, design, coding, testing, deployment and maintenance. Each phase has to finish before the next one starts, so there is basically no going back once a stage is over.

**Advantages:**
- Very simple to understand and follow.
- Each phase produces clear documentation, which helps later when someone new joins the project.
- Easy to plan and track progress because the stages are well defined.
- Works well when requirements are clear from the start.

**Disadvantages:**
- Once a phase is over, you cannot easily go back and change things.
- If the client changes a requirement, it becomes very costly.
- Testing happens only at the very end, so serious bugs are found quite late.
- The user does not get to see anything working until the whole project is done.

**Example Scenario:** It is best for small projects where the requirements are very clear and will not change, like a simple payroll system or a library management system for a small college.

---

## 2. Incremental Model

**Explanation:**

The incremental model builds software in small pieces called increments, each adding new functionality to the previous part. The first increment holds the core features, so users get a working version early, and the rest get added later till the system is complete.

**Advantages:**
- The user gets working software early, even if it has only the basic features.
- Feedback comes after every increment, so mistakes get caught sooner.
- Testing each small part is easier than testing one big system at the end.
- If one module fails, the rest of the system still keeps working.
- Big projects become more manageable when broken into parts.

**Disadvantages:**
- The overall design needs to be thought through properly in the beginning.
- Fixing or changing something becomes more expensive as more increments get added.
- It does not work well if the requirements themselves are not clear.
- The interfaces between modules have to be fixed early, which is tough.

**Example Scenario:** Good for large systems that can be split into independent modules, like a banking application or an ERP system, where modules get delivered in versions over time.

---

## 3. Rapid Application Development (RAD) Model

**Explanation:**

RAD, or Rapid Application Development, focuses on building software as fast as possible. Instead of spending a lot of time on planning, the team makes working prototypes with reusable components and automated tools, and improves them with constant user feedback.

**Advantages:**
- Delivery is very fast, which is the main reason to pick RAD.
- The user is involved throughout, so the final product is close to what they actually wanted.
- Components can be reused, which saves time and effort.
- Constant feedback reduces the chance of building something wrong.

**Disadvantages:**
- Needs a highly skilled team; it is not for beginners.
- Does not suit large or technically complicated projects.
- Requires a clear modular design, otherwise things get messy.
- If the user is not available for feedback regularly, the whole approach fails.

**Example Scenario:** Best for small or medium projects with tight deadlines, like a hotel booking website or a school management system, where the main priority is quick delivery and the modules are fairly independent.

---

## 4. Prototyping Model

**Explanation:**

In this model, the developer first builds a rough working version of the software called a prototype, and keeps improving it based on user feedback until the user is satisfied. Only then is the final system developed. This approach helps when the user does not really know what they want.

**Advantages:**
- Since the user sees the prototype, requirements become much clearer.
- The chances of building the wrong system are very low.
- Users can point out missing features or problems at an early stage.
- A simple prototype can be made quickly and cheaply.

**Disadvantages:**
- Users often think the prototype is the final product and start judging it too early.
- If the prototype is not thrown away and its design is used directly, the final software can end up with poor quality.
- Too many rounds of changes can increase the cost.
- Extra time and effort go into making prototypes in the first place.

**Example Scenario:** Used when requirements are unclear, for example when building a new kind of user interface that the client cannot describe, or for systems like airline reservation software where users need to see something working before they can confirm what they need.

---

## 5. Spiral Model

**Explanation:**

The spiral model is a risk-driven model that combines the waterfall model, prototyping and iteration. Work is drawn as a spiral, and every loop is one phase with four steps: deciding the objectives, resolving the risks, developing and testing, and getting the customer to review the result before the next loop.

**Advantages:**
- Risks are examined in every iteration, so big problems are caught before they become disasters.
- Changing requirements can be handled across different loops.
- Good for large, complicated projects.
- The customer sees working progress after every loop.

**Disadvantages:**
- It is costly and takes more time than simpler models.
- The team needs real experience in risk analysis.
- Completely unnecessary for small, low-risk projects.
- Requires a lot of documentation and management effort.

**Example Scenario:** Meant for big, critical projects where failure is not acceptable, like defence and aerospace software or medical equipment, where every possible risk has to be analysed before moving ahead.

---

## 6. Concurrent Development Model

**Explanation:**

The concurrent development model lets activities like designing, coding and testing progress at the same time by different teams. Every activity stays in some state, like awaiting change, under development, or done, and a change in one activity triggers changes in the others, so the project moves forward in parallel.

**Advantages:**
- Since tasks overlap, the total development time comes down a lot.
- Better communication and coordination between the teams working on different parts.
- Suits agile practices and client-server type projects.
- Handles complex projects with many parallel work streams properly.

**Disadvantages:**
- Keeping track of the overall project status becomes difficult.
- Without strong management, the parallel teams can end up creating confusion.
- Too much for small or simple projects.
- Every activity needs to be modelled in states, which takes effort.

**Example Scenario:** Useful for large projects where different parts are built by separate teams at the same time, like communication software or big web platforms, where the front end and the back end modules are developed simultaneously.

---

## 7. Scrum Process Flow

**Explanation:**

Scrum is an agile framework that works in short cycles called sprints, usually lasting two to four weeks, and each sprint delivers a working part of the product. The team picks features from the product backlog during sprint planning, holds a short stand-up meeting every day, and ends each sprint with a review for the customer and a retrospective to improve the process.

**Advantages:**
- Changes in requirements can be taken in quickly, even mid-project.
- The customer gives feedback after every sprint, so the product stays on track.
- A working version of the product is delivered after every sprint.
- The team keeps improving its own process after each sprint.

**Disadvantages:**
- Needs a disciplined and experienced team; it does not work with casual members.
- Documentation is often weak if the team does not pay attention to it.
- If the product backlog is not managed well, the project can suffer from scope creep.
- Daily meetings and reviews can feel like extra overhead for a very small team.

**Example Scenario:** Good for projects where requirements keep changing and fast delivery matters, like a startup building a new app or a web product that needs frequent releases and constant user feedback.
