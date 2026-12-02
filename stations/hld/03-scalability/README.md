🔵 **HLD line** › 2 · Quality attributes › Station 03 of 37 · Course workbook p. 7

[○ 01 Requirements & architectural drivers](../01-requirements-and-architectural-drivers/) ─ [○ 02 Performance](../02-performance/) ─ **● 03 Scalability** ─ [○ 04 Availability & fault tolerance](../04-availability-and-fault-tolerance/) ─ [○ 05 SLA, SLO, SLI](../05-sla-slo-sli/) ─ …

# 03 · Scalability

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Vertical, horizontal and team (organisational) scalability.

## Key takeaway
Scalability is handling more work easily and cheaply by adding resources: scale up (bigger machine), scale out (more machines), or scale the team.

## Picture
![Three ways to scale](picture.svg)

## My notes
**Scalability**: the system's ability to handle a growing amount of work **easily and cost-effectively by adding resources**. Load can grow in users, requests, data size or complexity, and it changes by hour, season and events (e.g. a festival sale).

Three directions (think of them as three axes):

| Type | What you do | Pros | Cons |
|---|---|---|---|
| **Vertical** (scale up) | Add or upgrade resources on **one computer**: more CPU, RAM, faster disk/network | No code changes, simple, fast to do | Hard ceiling on machine size; cost grows faster than capacity; still a single point of failure |
| **Horizontal** (scale out) | Add **more instances on different machines** | Almost no limit; adds fault tolerance; can scale in when load drops | Needs a load balancer, stateless services and a distributed design (data consistency, coordination) |
| **Team / organisational** | Let more engineers work productively | More features per week | Needs an architecture split into independent parts |

### Team scalability
- With one big codebase, adding engineers slows things down: more merge conflicts, longer builds and tests, meetings, risky deploys.
- The **architecture decides engineering velocity**. Splitting the system into modules or services that teams own lets productivity grow as the team grows.

### Rules of thumb
- Make services **stateless** (keep sessions in a shared cache/DB) so any instance can serve any request; then horizontal scaling is "add a box".
- Scale **the bottleneck**, not everything.

## Examples
### 1 · Scale up a database
An Azure PostgreSQL server at 8 vCPU hits 90% CPU every evening. Moving to 32 vCPU takes a short restart and no code change, and costs roughly 4x per hour. Good quick fix; but there is still one machine, and there is a biggest size.

### 2 · Scale out for a sale
- One app server handles **1,500 req/s** before its knee.
- Sale peak: **10,000 req/s** → 10,000 / 1,500 = 6.7 → **7 servers**.
- Add ~30% headroom for a server failing or a sudden spike → 7 × 1.3 ≈ 9.1 → run **10**.
- Before this works, the servers must be **stateless**: move login sessions and carts from server memory to Redis, so any server can take any request.

### 3 · Scale the team
30 developers in one repo, one deploy a week, every release blocked by someone else's bug. Split by business area (search, cart, payments), give each team its own code and pipeline, and agree on the APIs between them. Now each team ships daily.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  subgraph Vertical
    S1[Small server] --> S2[Bigger server]
  end
  subgraph Horizontal
    LB[Load balancer] --> A[Server 1] & B[Server 2] & C[Server 3]
  end
```

## Trade-offs and when NOT to use it
- Vertical first is fine for small systems (simple); move to horizontal when you need more than one machine or need fault tolerance.
- Horizontal scaling moves the problem to the data layer: databases are much harder to scale out than stateless web servers.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [System Design Primer: load balancer](https://github.com/donnemartin/system-design-primer#load-balancer)
- [Azure load-balancing options](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/load-balancing-overview)

---
[⬅ 02 Performance](../02-performance/) · [🗺 HLD line map](../) · [04 Availability & fault tolerance ➡](../04-availability-and-fault-tolerance/)
