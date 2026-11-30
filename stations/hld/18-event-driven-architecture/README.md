🔵 **HLD line** › 6 · Software architecture patterns › Station 18 of 37 · Course workbook p. 30–32

… ─ [○ 16 Multi-tier architecture](../16-multi-tier-architecture/) ─ [○ 17 Microservices](../17-microservices/) ─ **● 18 Event-driven architecture** ─ [○ 19 Tumbling & session windows](../19-tumbling-and-session-windows/) ─ [○ 20 Batch, real-time & Lambda architecture](../20-batch-real-time-and-lambda-architecture/) ─ …

# 18 · Event-driven architecture

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Events, event sourcing and CQRS.

## Key takeaway
In event-driven architecture services publish immutable events to a broker instead of calling each other; this removes direct dependencies and enables event sourcing (state = replay of events) and CQRS (separate write and read models).

## My notes
**Event**: an **immutable statement of a fact or a change** ("Deposit $1000 happened", "user clicked", "order placed"). Compare with a **command/message** that asks someone to do something.

### Event-driven architecture
- Services communicate by **publishing events to a message broker**; other services subscribe and react.
- Microservice A doesn't call B directly, so there is **no direct dependency** between them: A doesn't know who consumes its events.
- ✅ Decoupling, easy to add new consumers, better scalability and availability, and real-time reactions. ✅ Events can be stored and **replayed**.

### Pattern 1: Event sourcing (p. 30–31)
- Instead of storing only the **current state**, store **every event in order** in an **event log**:

```text
Event 1    Deposit  $1000
Event 2    Withdraw $100
Event 3    Transfer $10 to account 3476
Event 4    Deposit  $520
…
Event 1004 Transfer $520 to account 12357
Event 1005 Withdraw $250
→ Current account balance = result of replaying all events
```
- The current state is found by **replaying** the events (with snapshots so you don't replay millions every time).
- ✅ Full history and audit trail; you can rebuild state, find bugs or answer new questions from old events; writes are fast appends.
- Example: Frontend publishes events → Account service (current state) + Fraud detection + Notifications consume the same events. If the Account service's DB is lost, rebuild it by replaying the events.

### Pattern 2: CQRS – Command Query Responsibility Segregation (p. 31–32)
- **Split the update (command) side from the read (query) side.**
- Service A handles **updates** and stores them in a **write-optimised DB**; it publishes change events through the broker; Service B keeps a **read-optimised DB** (denormalised, indexed for the queries) and serves **reads**.
- ✅ Each side uses the best DB and scales on its own (reads usually far outnumber writes).

**CQRS + materialized view** (p. 32): to join data owned by two services (A with Database1, B with Database2) without calling both on every request, Service C listens to both services' events and keeps a **read-only materialized view** with the joined data. Users ask Service C for the joined data.

❌ Costs: **eventual consistency** (the read side lags a little), more moving parts, harder debugging, events must be versioned.

## Diagram
```mermaid
flowchart LR
  U[User] -- update --> A[Service A]
  A --> WDB[(Write-optimised DB)]
  A -- events --> MB[[Message broker]]
  MB --> B[Service B]
  B --> RDB[(Read-optimised DB)]
  U -- read --> B
```

## Trade-offs and when NOT to use it
- Use event sourcing / CQRS only where history, audit or very different read/write loads justify them; they're overkill for simple CRUD.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [CQRS (Azure patterns)](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs)
- [Event sourcing (Azure patterns)](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing)

---
[⬅ 17 Microservices](../17-microservices/) · [🗺 HLD line map](../) · [19 Tumbling & session windows ➡](../19-tumbling-and-session-windows/)
