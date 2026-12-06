# System Design, Step by Step

### ▶ [Open the app: System Design Atlas](https://akashjoshi650.github.io/system-design-step-by-step/app/)

My HLD + LLD learning journey, ridden like two metro lines, one station at a time.

```text
 🔵 HLD LINE  ●━━━○━━━○━━━○━━━○━━ … ━━○  39 stations   (Pogrebinsky course order, workbook pages)
 🟠 LLD LINE  ●━━━○━━━○━━━○━━━○━━ … ━━○  23 stations   (OOP → SOLID → patterns → LLD problems)
```

**Start riding:** [🔵 HLD line](stations/hld/) · [🟠 LLD line](stations/lld/) · or jump to [HLD station 01](stations/hld/01-requirements-and-architectural-drivers/) / [LLD station 01](stations/lld/01-oop-refresher/)

## The app

The app opens on **Station by station**: pick a line, see the whole line as a strip of stations, and work through one station at a time (what to learn, free resources, the notes, proof, ✅ done, then **Next →**). Each station links to its folder here with **Notes on GitHub ↗**. Other tabs: all stations as a list, a syllabus map with prerequisites, Udemy course picks and a weekly plan.

**Install it** (works offline after the first visit):
- **Chrome / Edge on a laptop:** open the link, then click the install icon at the right of the address bar (or **⬇ Install app** in the page header).
- **Android:** Chrome menu ⋮ → **Install app** / **Add to Home screen**.
- **iPhone:** Safari → Share → **Add to Home Screen**.

Progress (done ticks, proof links) is saved in that browser only. The notes themselves live in this repo.

Run it locally instead: `app/serve.bat` (or `python app/serve.py`) → http://localhost:8081.

## How I ride a station

1. Open the station (in the app, or its folder below). The notes are already written in: takeaway, an explainer picture, notes, worked examples, diagram, trade-offs (HLD 01–22 are done from the course workbook).
2. Watch the course video, read the notes alongside it.
3. Build or draw something small. Put it in the station folder and link it under **Proof**.
4. Mark it ✅: in the app, in the station's **Status** line, in the line map and in the table below.
5. Commit: `git commit -m "station hld/08: message brokers"`, then follow **Next ➡** at the bottom of the station.

**Changing notes:** edit the station's `README.md` (pictures: edit `tools/draw_pictures.py` and run it, or drop your own image in the folder and link it under **Picture**), diagrams: after changing a ```mermaid block run `python tools/render_diagrams.py` (needs `npm i -g @mermaid-js/mermaid-cli`), then run `python tools/build_notes.py` to refresh `app/notes.js` (what the app shows), and bump `VERSION` in `app/sw.js`.

**New station** (something a course or video taught that isn't listed): copy [`stations/_new-station`](stations/_new-station/) to the line with the next number, link it from its neighbours and the tables, and add it in the app with **Add** under **All stations**.

> Course workbooks and other paid PDFs stay on my machine. `.gitignore` blocks `*.pdf`; stations only cite page numbers.

## 🔵 HLD line · 39 stations

| # | Station | Workbook | Done |
|---|---|---|---|
| | **1 · Requirements & architectural drivers** | | |
| 01 | [Requirements & architectural drivers](stations/hld/01-requirements-and-architectural-drivers/) | p. 1–4 | ⬜ |
| | **2 · Quality attributes** | | |
| 02 | [Performance](stations/hld/02-performance/) | p. 5–6 | ⬜ |
| 03 | [Scalability](stations/hld/03-scalability/) | p. 7 | ⬜ |
| 04 | [Availability & fault tolerance](stations/hld/04-availability-and-fault-tolerance/) | p. 8–10 | ⬜ |
| 05 | [SLA, SLO, SLI](stations/hld/05-sla-slo-sli/) | p. 11 | ⬜ |
| | **3 · API design** | | |
| 06 | [API design: RPC & REST](stations/hld/06-api-design-rpc-and-rest/) | p. 12–15 | ⬜ |
| | **4 · Architectural building blocks** | | |
| 07 | [DNS, load balancing & GSLB](stations/hld/07-dns-load-balancing-and-gslb/) | p. 16–17 | ⬜ |
| 08 | [Message brokers](stations/hld/08-message-brokers/) | p. 18 | ⬜ |
| 09 | [API gateway](stations/hld/09-api-gateway/) | p. 19–20 | ⬜ |
| 10 | [CDN](stations/hld/10-cdn/) | p. 21 | ⬜ |
| | **5 · Data storage at global scale** | | |
| 11 | [Relational databases & ACID](stations/hld/11-relational-databases-and-acid/) | p. 22 | ⬜ |
| 12 | [Non-relational databases](stations/hld/12-non-relational-databases/) | p. 23 | ⬜ |
| 13 | [Indexing, replication & sharding](stations/hld/13-indexing-replication-and-sharding/) | p. 24–25 | ⬜ |
| 14 | [CAP theorem](stations/hld/14-cap-theorem/) | p. 26 | ⬜ |
| 15 | [Unstructured data storage](stations/hld/15-unstructured-data-storage/) | p. 27 | ⬜ |
| | **6 · Software architecture patterns** | | |
| 16 | [Multi-tier architecture](stations/hld/16-multi-tier-architecture/) | p. 28 | ⬜ |
| 17 | [Microservices](stations/hld/17-microservices/) | p. 29 | ⬜ |
| 18 | [Event-driven architecture](stations/hld/18-event-driven-architecture/) | p. 30–32 | ⬜ |
| | **7 · Processing infinite event streams** | | |
| 19 | [Tumbling & session windows](stations/hld/19-tumbling-and-session-windows/) | p. 33–36 | ⬜ |
| | **8 · Big data patterns** | | |
| 20 | [Batch, real-time & Lambda architecture](stations/hld/20-batch-real-time-and-lambda-architecture/) | p. 37–38 | ⬜ |
| | **9 · Course practice designs** | | |
| 21 | [Discussion forum design](stations/hld/21-discussion-forum-design/) | p. 39–41 | ⬜ |
| 22 | [E-commerce marketplace design](stations/hld/22-e-commerce-marketplace-design/) | p. 42–45 | ⬜ |
| | **Beyond the course (free resources)** | | |
| 23 | [Caching](stations/hld/23-caching/) |  | ⬜ |
| 24 | [Redis](stations/hld/24-redis/) |  | ⬜ |
| 25 | [Kafka](stations/hld/25-kafka/) |  | ⬜ |
| 26 | [Consistency models](stations/hld/26-consistency-models/) |  | ⬜ |
| 27 | [Consensus](stations/hld/27-consensus/) |  | ⬜ |
| 28 | [Transactions & sagas](stations/hld/28-transactions-and-sagas/) |  | ⬜ |
| 29 | [Rate limiting](stations/hld/29-rate-limiting/) |  | ⬜ |
| 30 | [Observability](stations/hld/30-observability/) |  | ⬜ |
| 31 | [Auth & security](stations/hld/31-auth-and-security/) |  | ⬜ |
| | **Interview case studies** | | |
| 32 | [URL shortener](stations/hld/32-url-shortener/) |  | ⬜ |
| 33 | [Chat app](stations/hld/33-chat-app/) |  | ⬜ |
| 34 | [News feed](stations/hld/34-news-feed/) |  | ⬜ |
| 35 | [Video streaming](stations/hld/35-video-streaming/) |  | ⬜ |
| 36 | [Ride sharing](stations/hld/36-ride-sharing/) |  | ⬜ |
| 37 | [Ticketing & payments](stations/hld/37-ticketing-and-payments/) |  | ⬜ |
| | **AI systems** | | |
| 38 | [RAG system](stations/hld/38-rag-system/) |  | ⬜ |
| 39 | [LLM serving & cost](stations/hld/39-llm-serving-and-cost/) |  | ⬜ |

## 🟠 LLD line · 23 stations

| # | Station | Workbook | Done |
|---|---|---|---|
| | **Foundations** | | |
| 01 | [OOP refresher](stations/lld/01-oop-refresher/) |  | ⬜ |
| 02 | [Class & sequence diagrams](stations/lld/02-class-and-sequence-diagrams/) |  | ⬜ |
| | **SOLID** | | |
| 03 | [S: Single responsibility](stations/lld/03-s-single-responsibility/) |  | ⬜ |
| 04 | [O: Open/closed](stations/lld/04-o-open-closed/) |  | ⬜ |
| 05 | [L: Liskov substitution](stations/lld/05-l-liskov-substitution/) |  | ⬜ |
| 06 | [I: Interface segregation](stations/lld/06-i-interface-segregation/) |  | ⬜ |
| 07 | [D: Dependency inversion](stations/lld/07-d-dependency-inversion/) |  | ⬜ |
| | **Creational patterns** | | |
| 08 | [Singleton](stations/lld/08-singleton/) |  | ⬜ |
| 09 | [Factory & Abstract Factory](stations/lld/09-factory-and-abstract-factory/) |  | ⬜ |
| 10 | [Builder](stations/lld/10-builder/) |  | ⬜ |
| | **Structural patterns** | | |
| 11 | [Adapter](stations/lld/11-adapter/) |  | ⬜ |
| 12 | [Decorator](stations/lld/12-decorator/) |  | ⬜ |
| 13 | [Facade & Proxy](stations/lld/13-facade-and-proxy/) |  | ⬜ |
| | **Behavioural patterns** | | |
| 14 | [Strategy](stations/lld/14-strategy/) |  | ⬜ |
| 15 | [Observer](stations/lld/15-observer/) |  | ⬜ |
| 16 | [State](stations/lld/16-state/) |  | ⬜ |
| 17 | [Command](stations/lld/17-command/) |  | ⬜ |
| | **LLD problems** | | |
| 18 | [LRU cache](stations/lld/18-lru-cache/) |  | ⬜ |
| 19 | [Parking lot](stations/lld/19-parking-lot/) |  | ⬜ |
| 20 | [Elevator](stations/lld/20-elevator/) |  | ⬜ |
| 21 | [BookMyShow](stations/lld/21-bookmyshow/) |  | ⬜ |
| 22 | [Splitwise](stations/lld/22-splitwise/) |  | ⬜ |
| 23 | [Rate limiter class](stations/lld/23-rate-limiter-class/) |  | ⬜ |

## Repo layout

```text
index.html                 sends the GitHub Pages root to the app
app/                       System Design Atlas PWA (offline, installable); app/notes.js is built from the READMEs
tools/build_notes.py       rebuilds app/notes.js from the station READMEs
stations/hld/NN-name/      one folder per HLD station: README.md + your diagrams and code
stations/lld/NN-name/      one folder per LLD station
stations/_new-station/     template for a station you add yourself
```
