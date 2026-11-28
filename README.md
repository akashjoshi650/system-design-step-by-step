# System Design, Step by Step

My HLD + LLD learning journey, one station at a time. I'm a full-stack developer (Angular, React, Node, Python) moving towards AI engineering on Azure, and this repo is where I prove to myself that I learned each topic, not just watched it.

- **HLD line:** follows *Software Architecture & Design of Modern Large Scale Systems* (Michael Pogrebinsky, Udemy), then topics the course skips, interview case studies and AI systems.
- **LLD line:** follows *Low Level System Design, Design Patterns & SOLID Principles* (Prateek Narang, Udemy): OOP, SOLID, design patterns, then LLD problems.

## The app

`app/` is **System Design Atlas**, an installable offline web app (PWA) with:
- a syllabus map of 42 topics with prerequisites and free resources,
- the HLD + LLD journey (tick stations, write takeaways and notes),
- the Udemy course comparison and a weekly plan.

Run it: double-click `app/serve.bat` (or `python app/serve.py`) and open http://localhost:8081. Click **Install app** to use it offline. Notes typed in the app live in that browser only; this repo is the permanent copy.

Host it for free on Azure Static Web Apps: `cd app && swa deploy . --env production` (`staticwebapp.config.json` is already set up).

## How I work through a station

1. Study the section (course video + workbook pages).
2. Close everything and fill in the station's note file from memory: takeaway, notes, a diagram, trade-offs.
3. Build or draw something small and link it under **Proof**.
4. Tick the station in the app and change ⬜ to ✅ in the table below and in the note's **Status** line.
5. Commit: `git commit -m "station: message brokers"`.

**Adding a new station** (something a course or video taught that isn't listed): copy `notes/_template.md` to `notes/hld/` or `notes/lld/` with the next number, add a row to the table below, and add it in the app with **Add** at the bottom of that line.

> Course workbooks and other paid PDFs stay on my machine. `.gitignore` blocks `*.pdf`; the notes only cite page numbers.

## HLD line (37 stations)

| # | Station | Zone | Workbook | Done |
|---|---|---|---|---|
| 01 | [Requirements & architectural drivers](notes/hld/01-requirements-and-architectural-drivers.md) | 1 · Requirements & architectural drivers | p. 1–4 | ⬜ |
| 02 | [Performance](notes/hld/02-performance.md) | 2 · Quality attributes | p. 5–6 | ⬜ |
| 03 | [Scalability](notes/hld/03-scalability.md) | 2 · Quality attributes | p. 7 | ⬜ |
| 04 | [Availability & fault tolerance](notes/hld/04-availability-and-fault-tolerance.md) | 2 · Quality attributes | p. 8–10 | ⬜ |
| 05 | [SLA, SLO, SLI](notes/hld/05-sla-slo-sli.md) | 2 · Quality attributes | p. 11 | ⬜ |
| 06 | [API design: RPC & REST](notes/hld/06-api-design-rpc-and-rest.md) | 3 · API design | p. 12–15 | ⬜ |
| 07 | [DNS, load balancing & GSLB](notes/hld/07-dns-load-balancing-and-gslb.md) | 4 · Architectural building blocks | p. 16–17 | ⬜ |
| 08 | [Message brokers](notes/hld/08-message-brokers.md) | 4 · Architectural building blocks | p. 18 | ⬜ |
| 09 | [API gateway](notes/hld/09-api-gateway.md) | 4 · Architectural building blocks | p. 19–20 | ⬜ |
| 10 | [CDN](notes/hld/10-cdn.md) | 4 · Architectural building blocks | p. 21 | ⬜ |
| 11 | [Relational databases & ACID](notes/hld/11-relational-databases-and-acid.md) | 5 · Data storage at global scale | p. 22 | ⬜ |
| 12 | [Non-relational databases](notes/hld/12-non-relational-databases.md) | 5 · Data storage at global scale | p. 23 | ⬜ |
| 13 | [Indexing, replication & sharding](notes/hld/13-indexing-replication-and-sharding.md) | 5 · Data storage at global scale | p. 24–25 | ⬜ |
| 14 | [CAP theorem](notes/hld/14-cap-theorem.md) | 5 · Data storage at global scale | p. 26 | ⬜ |
| 15 | [Unstructured data storage](notes/hld/15-unstructured-data-storage.md) | 5 · Data storage at global scale | p. 27 | ⬜ |
| 16 | [Multi-tier architecture](notes/hld/16-multi-tier-architecture.md) | 6 · Software architecture patterns | p. 28 | ⬜ |
| 17 | [Microservices](notes/hld/17-microservices.md) | 6 · Software architecture patterns | p. 29 | ⬜ |
| 18 | [Event-driven architecture](notes/hld/18-event-driven-architecture.md) | 6 · Software architecture patterns | p. 30–32 | ⬜ |
| 19 | [Tumbling & session windows](notes/hld/19-tumbling-and-session-windows.md) | 7 · Processing infinite event streams | p. 33–36 | ⬜ |
| 20 | [Batch, real-time & Lambda architecture](notes/hld/20-batch-real-time-and-lambda-architecture.md) | 8 · Big data patterns | p. 37–38 | ⬜ |
| 21 | [Discussion forum design](notes/hld/21-discussion-forum-design.md) | 9 · Course practice designs | p. 39–41 | ⬜ |
| 22 | [E-commerce marketplace design](notes/hld/22-e-commerce-marketplace-design.md) | 9 · Course practice designs | p. 42–45 | ⬜ |
| 23 | [Caching](notes/hld/23-caching.md) | Beyond the course (free resources) |  | ⬜ |
| 24 | [Consistency models](notes/hld/24-consistency-models.md) | Beyond the course (free resources) |  | ⬜ |
| 25 | [Consensus](notes/hld/25-consensus.md) | Beyond the course (free resources) |  | ⬜ |
| 26 | [Transactions & sagas](notes/hld/26-transactions-and-sagas.md) | Beyond the course (free resources) |  | ⬜ |
| 27 | [Rate limiting](notes/hld/27-rate-limiting.md) | Beyond the course (free resources) |  | ⬜ |
| 28 | [Observability](notes/hld/28-observability.md) | Beyond the course (free resources) |  | ⬜ |
| 29 | [Auth & security](notes/hld/29-auth-and-security.md) | Beyond the course (free resources) |  | ⬜ |
| 30 | [URL shortener](notes/hld/30-url-shortener.md) | Interview case studies |  | ⬜ |
| 31 | [Chat app](notes/hld/31-chat-app.md) | Interview case studies |  | ⬜ |
| 32 | [News feed](notes/hld/32-news-feed.md) | Interview case studies |  | ⬜ |
| 33 | [Video streaming](notes/hld/33-video-streaming.md) | Interview case studies |  | ⬜ |
| 34 | [Ride sharing](notes/hld/34-ride-sharing.md) | Interview case studies |  | ⬜ |
| 35 | [Ticketing & payments](notes/hld/35-ticketing-and-payments.md) | Interview case studies |  | ⬜ |
| 36 | [RAG system](notes/hld/36-rag-system.md) | AI systems |  | ⬜ |
| 37 | [LLM serving & cost](notes/hld/37-llm-serving-and-cost.md) | AI systems |  | ⬜ |

## LLD line (23 stations)

| # | Station | Zone | Workbook | Done |
|---|---|---|---|---|
| 01 | [OOP refresher](notes/lld/01-oop-refresher.md) | Foundations |  | ⬜ |
| 02 | [Class & sequence diagrams](notes/lld/02-class-and-sequence-diagrams.md) | Foundations |  | ⬜ |
| 03 | [S: Single responsibility](notes/lld/03-s-single-responsibility.md) | SOLID |  | ⬜ |
| 04 | [O: Open/closed](notes/lld/04-o-open-closed.md) | SOLID |  | ⬜ |
| 05 | [L: Liskov substitution](notes/lld/05-l-liskov-substitution.md) | SOLID |  | ⬜ |
| 06 | [I: Interface segregation](notes/lld/06-i-interface-segregation.md) | SOLID |  | ⬜ |
| 07 | [D: Dependency inversion](notes/lld/07-d-dependency-inversion.md) | SOLID |  | ⬜ |
| 08 | [Singleton](notes/lld/08-singleton.md) | Creational patterns |  | ⬜ |
| 09 | [Factory & Abstract Factory](notes/lld/09-factory-and-abstract-factory.md) | Creational patterns |  | ⬜ |
| 10 | [Builder](notes/lld/10-builder.md) | Creational patterns |  | ⬜ |
| 11 | [Adapter](notes/lld/11-adapter.md) | Structural patterns |  | ⬜ |
| 12 | [Decorator](notes/lld/12-decorator.md) | Structural patterns |  | ⬜ |
| 13 | [Facade & Proxy](notes/lld/13-facade-and-proxy.md) | Structural patterns |  | ⬜ |
| 14 | [Strategy](notes/lld/14-strategy.md) | Behavioural patterns |  | ⬜ |
| 15 | [Observer](notes/lld/15-observer.md) | Behavioural patterns |  | ⬜ |
| 16 | [State](notes/lld/16-state.md) | Behavioural patterns |  | ⬜ |
| 17 | [Command](notes/lld/17-command.md) | Behavioural patterns |  | ⬜ |
| 18 | [LRU cache](notes/lld/18-lru-cache.md) | LLD problems |  | ⬜ |
| 19 | [Parking lot](notes/lld/19-parking-lot.md) | LLD problems |  | ⬜ |
| 20 | [Elevator](notes/lld/20-elevator.md) | LLD problems |  | ⬜ |
| 21 | [BookMyShow](notes/lld/21-bookmyshow.md) | LLD problems |  | ⬜ |
| 22 | [Splitwise](notes/lld/22-splitwise.md) | LLD problems |  | ⬜ |
| 23 | [Rate limiter class](notes/lld/23-rate-limiter-class.md) | LLD problems |  | ⬜ |

## Structure

```
app/            System Design Atlas PWA (index.html, sw.js, manifest, icons, serve.py/.bat)
notes/hld/      one Markdown file per HLD station
notes/lld/      one Markdown file per LLD station
notes/img/      diagrams and screenshots used in notes
notes/_template.md
```
