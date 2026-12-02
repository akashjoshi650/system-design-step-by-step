🔵 **HLD line** › 1 · Requirements & architectural drivers › Station 01 of 37 · Course workbook p. 1–4

**● 01 Requirements & architectural drivers** ─ [○ 02 Performance](../02-performance/) ─ [○ 03 Scalability](../03-scalability/) ─ …

# 01 · Requirements & architectural drivers

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Feature requirements, use cases and sequence diagrams, quality attributes, system constraints.

## Key takeaway
Requirements are the formal description of what we build; the three architectural drivers are features, quality attributes and constraints, and the non-functional ones decide the architecture.

## Picture
![Three architectural drivers](picture.svg)

## My notes
**Requirements** = a formal description of *what* we need to build. In system design they are called **architectural drivers**, and there are three kinds:

| Driver | Also called | What it describes | Example |
|---|---|---|---|
| **Features of the system** | Functional requirements | What the system *does*: inputs (user actions, events) → output (result / outcome) | "A user can post a comment" |
| **Quality attributes** | Non-functional requirements | *How well* it does it | Scalability, availability, reliability, security, performance |
| **System constraints** | Limitations and boundaries | Decisions already made for us | Deadline, team size, budget, must run on Azure |

- Functional requirements alone say almost nothing about the architecture: you could build the same feature as one script or as 50 services.
- **Quality attributes dictate the architecture.** "Handle 1 million users with 99.99% uptime" is what forces load balancers, replicas, queues, etc.

### Feature requirements, step by step (p. 2)
1. **Identify all the actors / users** of the system (buyer, seller, admin, an external payment system…).
2. **Capture every use case**: each situation or scenario in which the system is used.
3. **Expand each use case into a user flow**: the step-by-step flow of events. Each event has an **action** and some **data**.
4. Draw the flow as a **UML sequence diagram**: actors and objects across the top, time flowing down, arrows for actions, dashed arrows for responses.

- **Use case** = one scenario ("user buys a product").
- **User flow** = the step-by-step / graphical version of that use case.

### Quality attributes (p. 3)
- They measure **how well the system performs on one dimension** (speed, uptime, scale…) and map directly onto architecture choices.
- Three things to watch:
  - **Testable and measurable.** "Fast" is useless; "p99 response time under 200 ms" can be tested.
  - **Trade-offs.** No single architecture gives every quality attribute. Some contradict each other (strong consistency vs availability; security vs performance), and some combinations are very hard or impossible. Pick the ones that matter most.
  - **Feasibility.** Make sure we can actually deliver what the client asks for (e.g. "zero latency" or "100% uptime" is not possible).

### System constraints (p. 4)
- A constraint is a **decision already made for us**, fully or partly, which takes away some freedom.
- Three types:
  - **Technical**: must use a certain cloud, language, database, legacy system or hardware.
  - **Business**: budget, deadline, team size and skills. These force sacrifices in both the **architecture** and the **implementation**.
  - **Regulatory / legal**: **global** rules (e.g. privacy laws) or rules **specific to a region** (e.g. data residency in one country).
- Don't accept a constraint without questioning it: check whether it is real or just someone's assumption.
- Use a **loosely coupled architecture** so that if a constraint changes later (new DB, new cloud), only one part has to change.

## Examples
### 1 · Sort a messy wish list into drivers
A client says: *"Users order food, it must be fast, never go down at dinner, we have 4 months and 6 devs, and it must run on Azure."*

| Sentence | Driver |
|---|---|
| Users search, order, pay, track the rider | Feature (functional) |
| "Fast", "never down at dinner" | Quality attributes |
| 4 months, 6 devs, Azure | Constraints |

### 2 · Turn a vague quality into a number you can test
- Vague: "search must be fast".
- Testable: "p95 search response < 300 ms at 5,000 searches per second, measured at the API".
- Vague: "always available". Testable: "99.95% of minutes in a month the order API answers, from 7 pm to 11 pm".

If you can't write a load test for it, it isn't a requirement yet.

### 3 · A constraint changes the architecture
Same app, two teams:
- **6 devs, 4 months:** one well-structured service (modular monolith) on a managed database. Microservices would eat the whole timeline in plumbing.
- **80 devs, 2 years:** split by capability (search, orders, payments, delivery) so teams ship on their own.

The features are identical; the constraints pick the design.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  A[User actions] --> S[System]
  E[Events] --> S
  S --> R[Result / outcome]
  Q[Quality attributes] -. shape .-> ARCH[Software architecture]
  C[System constraints] -. limit .-> ARCH
  S -. built with .-> ARCH
```

## Trade-offs and when NOT to use it
- More requirements gathered up front = slower start, but fewer rewrites. In an interview spend about 5 minutes here, not 20.
- Chasing every quality attribute at once is impossible: rank them (e.g. availability > consistency for a social feed, the reverse for payments).

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Interactive latency numbers](https://colin-scott.github.io/personal_website/research/interactive_latency.html)
- [System Design Primer: estimation](https://github.com/donnemartin/system-design-primer#back-of-the-envelope-calculations)

---
⬅ Start of the line · [🗺 HLD line map](../) · [02 Performance ➡](../02-performance/)
