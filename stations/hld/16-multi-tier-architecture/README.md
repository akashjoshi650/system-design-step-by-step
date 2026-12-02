🔵 **HLD line** › 6 · Software architecture patterns › Station 16 of 37 · Course workbook p. 28

… ─ [○ 14 CAP theorem](../14-cap-theorem/) ─ [○ 15 Unstructured data storage](../15-unstructured-data-storage/) ─ **● 16 Multi-tier architecture** ─ [○ 17 Microservices](../17-microservices/) ─ [○ 18 Event-driven architecture](../18-event-driven-architecture/) ─ …

# 16 · Multi-tier architecture

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Presentation, business and data tiers.

## Key takeaway
Multi-tier architecture splits a system into presentation, application (business logic) and data tiers; it fits most use cases and scales out easily, but the logic tier is still one monolith.

## Picture
![Three tiers, one request](picture.svg)

## My notes
**Multi-tier architecture**: the system is divided into **logical and physical tiers**, each with a clear responsibility. A tier talks only to the tier next to it. The classic is **three-tier**:

| Tier | What's in it | Examples |
|---|---|---|
| **Presentation tier** | What the user sees and interacts with. No business logic | Webpage, mobile app, desktop app |
| **Application tier** (logic / business tier) | Business logic: processes requests, applies rules | API servers / web services |
| **Data tier** | Stores and manages data | Database, files |

- Keep the application tier **stateless** so you can put a load balancer in front and add instances.
- Don't put business logic in the presentation tier (it can't be trusted and is hard to update) or in the data tier.

### Advantages
- Fits a **large variety of use cases**: most web apps start here.
- **Easy to scale horizontally**: add more stateless app servers behind a load balancer; scale the DB with replicas.
- Clear separation of concerns.

### Drawbacks
- The **logic tier is a monolith**: all business logic in one codebase. As the code and team grow, development slows down (see team scalability, station 03), and you must scale and deploy the whole thing together.
- → Solution for large systems: split the logic tier into **microservices** (station 17).

Variants: **two-tier** (client talks to DB directly; rarely good), **four-tier** (adds an API gateway / caching layer).

## Examples
### 1 · Result day on the college portal
5 lakh students check results in the first hour: 500,000 / 3,600 ≈ **140 requests/s** on average, maybe **10×** at 10:00 sharp ≈ 1,400/s.
- **Presentation:** static pages and JS from a CDN.
- **Application:** run 6 logic servers behind a load balancer instead of 1; they're stateless, so adding them is easy.
- **Data:** results don't change that day, so put them in a Redis cache; the database sees a small fraction of the reads.

Each tier scales on its own.

### 2 · What logic goes where
- Presentation: "roll number must be 10 digits" (instant feedback, but never trusted).
- Application: "only the student or the admin may see these marks", "CGPA = Σ(grade × credits) / Σ credits".
- Data: stores marks, enforces "marks between 0 and 100".

Rules in the UI only can be skipped by calling the API directly.

### 3 · Why not two tiers?
An old desktop app connected straight to the database, so the DB password lived on every lab computer. Anyone who copied it could change marks. A middle tier keeps the database private and puts the rules in one place.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  subgraph Presentation
    W[Webpage]
    M[Mobile app]
    D[Desktop app]
  end
  subgraph Application
    L[Logic / business tier]
  end
  subgraph Data
    DB[(Database)]
    F[Files]
  end
  W & M & D --> L --> DB & F
```

## Trade-offs and when NOT to use it
- Great default. Move to microservices only when the single logic tier becomes a bottleneck for the team or for scaling.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [microservices.io](https://microservices.io/)
- [Azure microservices guide](https://learn.microsoft.com/en-us/azure/architecture/microservices/)

---
[⬅ 15 Unstructured data storage](../15-unstructured-data-storage/) · [🗺 HLD line map](../) · [17 Microservices ➡](../17-microservices/)
