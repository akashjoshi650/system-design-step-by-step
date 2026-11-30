🔵 **HLD line** › 9 · Course practice designs › Station 21 of 37 · Course workbook p. 39–41

… ─ [○ 19 Tumbling & session windows](../19-tumbling-and-session-windows/) ─ [○ 20 Batch, real-time & Lambda architecture](../20-batch-real-time-and-lambda-architecture/) ─ **● 21 Discussion forum design** ─ [○ 22 E-commerce marketplace design](../22-e-commerce-marketplace-design/) ─ [○ 23 Caching](../23-caching/) ─ …

# 21 · Discussion forum design

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Requirements and API, functional diagram, final architecture.

## Key takeaway
Forum design: define entities and REST URLs, draw one service per capability (users, posts & comments, votes, ranking, web app) with the right DB for each, then make it scale with an API gateway, CDN, cache, broker, replicas and AP databases.

## My notes
A practice design (like Reddit) done in the course's three steps.

### Step 1: requirements and API (p. 39)
**Features**: users sign up and log in; create, view and delete posts (with images); comment on posts and on comments; upvote/downvote posts and comments; a home page with the **top popular posts**.

**Entities → REST URLs**

| Entity | URLs |
|---|---|
| Users | `/users`, `/users/{user-id}` |
| Posts | `/posts`, `/posts/{post-id}` |
| Comments | `/posts/{post-id}/comments`, `/posts/{post-id}/comments/{comment-id}` |
| Images | `/posts/{post-id}/images`, `/posts/{post-id}/images/{image-id}` |
| Votes | `/posts/{post-id}/vote`, `/posts/{post-id}/comments/{comment-id}/vote` |

Quality attributes: highly scalable (millions of users), highly available, fast page loads. Reads far outnumber writes.

### Step 2: functional architecture diagram (p. 40)
One service per capability, each with its own DB:
- **Users service** → **SQL DB** (create user, login: structured data that must be correct).
- **Posts & comments service** → **NoSQL DB** (create/view/delete posts, add/get/delete comments).
- **Votes service** → **NoSQL DB** (upvote/downvote posts and comments).
- **Ranking service** → **NoSQL DB**: receives posts and votes and keeps the list of **top popular posts**.
- **Web app service** → serves web pages; images are stored in a **blob store**.

### Step 3: final architecture for scale (p. 41)
- **API gateway** as the single entry point, with a **cache** for popular responses (e.g. top posts).
- **CDN** for web pages, JS/CSS and images.
- Every service runs as **several instances behind a load balancer**.
- Votes go through a **message broker** ("votes topic"): the Votes service publishes vote events, the Ranking service consumes them asynchronously. Voting stays fast even under huge load, and ranking catches up.
- Each DB is **replicated** (and sharded where needed). The NoSQL DBs are configured **AP** (available over consistent): a slightly old vote count is fine. Users stay in SQL.

## Diagram
```mermaid
flowchart LR
  U[User] --> CDN[CDN]
  U --> G[API gateway + cache]
  CDN --> WEB[Web app service] --> BLOB[(Blob store)]
  G --> US[Users service] --> SQL[(SQL DB)]
  G --> PC[Posts & comments service] --> N1[(NoSQL, AP)]
  G --> RK[Ranking service] --> N2[(NoSQL, AP)]
  G --> VT[Votes service] --> N3[(NoSQL, AP)]
  VT -- votes topic --> MB[[Message broker]] --> RK
```

## Trade-offs and when NOT to use it
- AP stores mean vote counts and rankings may lag by seconds: acceptable for a forum, not for payments.
- The broker makes ranking eventually consistent but protects the system from vote spikes.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Hello Interview: news feed](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-news-feed)

---
[⬅ 20 Batch, real-time & Lambda architecture](../20-batch-real-time-and-lambda-architecture/) · [🗺 HLD line map](../) · [22 E-commerce marketplace design ➡](../22-e-commerce-marketplace-design/)
