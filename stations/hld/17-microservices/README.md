🔵 **HLD line** › 6 · Software architecture patterns › Station 17 of 37 · Course workbook p. 29

… ─ [○ 15 Unstructured data storage](../15-unstructured-data-storage/) ─ [○ 16 Multi-tier architecture](../16-multi-tier-architecture/) ─ **● 17 Microservices** ─ [○ 18 Event-driven architecture](../18-event-driven-architecture/) ─ [○ 19 Tumbling & session windows](../19-tumbling-and-session-windows/) ─ …

# 17 · Microservices

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Benefits, costs and boundaries of microservices.

## Key takeaway
Microservices split the business logic into loosely coupled, independently deployed services, each with one responsibility and its own database, so teams and parts of the system can scale on their own.

## Picture
![Monolith vs microservices](picture.svg)

## My notes
**Microservices architecture**: the business logic is organised as a **collection of loosely coupled, independently deployed services**. Each service is small, owned by one team, and talks to others over APIs or messages. Clients usually enter through an **API gateway** (station 09).

Example (dating app in the workbook): API gateway → Image service, User Profile service, Matching service, Billing service. The Matching service can call User Profile.

### Best practices
- **Single Responsibility Principle**: each service does **one** business capability (billing, matching…), not a random slice.
- **Separate database per service**: a service owns its data; others get it only through its API. Sharing one DB couples services back together.

### Advantages
- **Team scalability**: small teams own services and ship independently.
- **Independent deploys**: smaller, faster, safer releases.
- **Independent scaling**: scale only the hot service; each can use the best tech for its job.
- **Fault isolation**: one failing service doesn't have to take down everything.

### Drawbacks / when NOT to use
- Much more complexity: networking, monitoring, tracing, deployment.
- Distributed data: no simple cross-service transactions or joins (needs sagas, events).
- Bad boundaries create a "distributed monolith": services that must change and deploy together.
- Small teams and new products are usually better with a (modular) monolith first.

## Examples
### 1 · Scaling just the busy part
Saturday 10 pm: swipes jump 8×. In the microservice version only **Matching** autoscales from 2 to 16 instances; Billing stays at 2. In the monolith you'd copy the whole app 8× just to get more matching.

### 2 · When a dependency fails
Matching calls Profiles for photos and age. Profiles is down.
- Naive: Matching waits, times out, and fails too (cascading failure).
- Better: a **timeout + circuit breaker**: after 5 failures Matching stops calling for 30 s and uses a cached copy of the profile. Users still swipe, maybe with slightly old data.

### 3 · No shared database means no JOIN
Billing wants the user's name on invoices but can't query the Profiles database. Options: call `GET /profiles/42`, or keep its own copy updated by `ProfileUpdated` events. More work than a JOIN; that's the price of independent services.

### 4 · Not always worth it
Prime Video's team wrote in 2023 that moving one of their monitoring tools from many small services into a single process cut its cost by about 90%. Split when the benefits (team independence, separate scaling) are real, not by default.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  U[User] --> G[API gateway]
  G --> IMG[Image service] --> DB1[(DB)]
  G --> PROF[User profile service] --> DB2[(DB)]
  G --> MATCH[Matching service] --> DB3[(DB)]
  G --> BILL[Billing service] --> DB4[(DB)]
  MATCH --> PROF
```

## Trade-offs and when NOT to use it
- Monolith: simple, fast at the start, slow for big teams. Microservices: scale people and parts, but you pay in operations and distributed-systems problems.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [microservices.io](https://microservices.io/)
- [Azure microservices guide](https://learn.microsoft.com/en-us/azure/architecture/microservices/)

---
[⬅ 16 Multi-tier architecture](../16-multi-tier-architecture/) · [🗺 HLD line map](../) · [18 Event-driven architecture ➡](../18-event-driven-architecture/)
