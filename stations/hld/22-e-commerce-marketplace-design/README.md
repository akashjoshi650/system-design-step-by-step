🔵 **HLD line** › 9 · Course practice designs › Station 22 of 37 · Course workbook p. 42–45

… ─ [○ 20 Batch, real-time & Lambda architecture](../20-batch-real-time-and-lambda-architecture/) ─ [○ 21 Discussion forum design](../21-discussion-forum-design/) ─ **● 22 E-commerce marketplace design** ─ [○ 23 Caching](../23-caching/) ─ [○ 24 Consistency models](../24-consistency-models/) ─ …

# 22 · E-commerce marketplace design

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Requirements and sequence diagram, functional diagram, final architecture.

## Key takeaway
Marketplace design: map merchant and buyer flows with sequence diagrams, give each capability its own service and best-fit DB, process orders asynchronously through a broker, and scale with gateway, CDN, load-balanced instances and Lambda-style analytics.

## Picture
![The journey of one order](picture.svg)

## My notes
A practice design (like Amazon / Flipkart) with two kinds of users: **merchants** (sell) and **buyers** (shop), plus external **payment** and **shipping** systems.

### Step 1: requirements and sequence diagrams (p. 42–43)
**Merchant flows**: sign up (register merchant → confirmation); log in (create auth token); create a product (save → confirmation); update product / inventory; view analytics (load analytics → graphs).

**Buyer flows**: browse products (get a subset of products); search (product search query → relevant products); open a product (product + info + images); add products to the cart (kept on the client).

**Checkout flow**: checkout with products → system **calculates cost + taxes** → returns the cost breakdown → buyer fills in shipping and billing info → **purchase** → system **records the order and updates inventory** → confirmation → **bill the user** via the payment system → **schedule shipping** → shipping updates → **notifications** to the buyer.

### Step 2: functional diagram (p. 44)
| Service | Job | Storage |
|---|---|---|
| Product management system (merchants) | Sign up, products, inventory updates | **SQL DB** |
| Products | Product details | **Document store** (each product has different attributes) |
| Products search | Search | **Search DB** |
| Inventory | Stock counts | **Key/value store** |
| Taxes | Tax calculation | **NoSQL DB** |
| Orders | Record orders | (own DB) |
| Order recovery | Retries orders that failed or got stuck | — |
| Payments | Talks to the external payment system | — |
| Shipping | Talks to the external shipping provider | — |
| Notifications | Email/SMS/push to buyers | — |
| Web app service | Pages for buyers | **Object store** for images |
| Analytics | Merchant analytics | **Speed + batch** layers (Lambda, station 20) |

- **API gateway** in front; product changes flow to search through a broker so search stays in sync.
- **Orders → message broker → payments, shipping, notifications**: checkout is processed asynchronously, so a slow payment or shipping provider doesn't block the buyer, and **order recovery** retries anything that failed.

### Step 3: final architecture (p. 45)
- **CDN** for pages and product images; **API gateway** for all users.
- **Every service has several instances behind a load balancer**; DBs are **replicated** and sharded.
- **Cache** in front of the product catalogue (read-heavy).
- Notifications on order and shipping events.

## Examples
### 1 · Merchant uploads 5,000 products
CSV → Product management system → SQL (source of truth) → `ProductUpdated` events → Products document store (for product pages) and the Search index (for "phone under 20000"). Buyers never query the merchant's SQL directly.

### 2 · Don't sell the last unit twice
Big sale, 1 unit left, 50 buyers click at once:
```
UPDATE inventory SET qty = qty - 1 WHERE sku = 'PHN-128' AND qty > 0;
```
Only one update finds `qty > 0` and changes a row; the other 49 get "0 rows updated" → "sold out". No lock held across the whole checkout.

### 3 · Payment fails after the order is placed (saga)
1. Orders saves the order as `PENDING`, Inventory reserves 1 unit (expires in 15 min).
2. Payments tries the card: declined → publishes `PaymentFailed`.
3. Order recovery marks the order `CANCELLED`; Inventory releases the unit; Notifications sends "payment failed, try again".

No single transaction spans 4 services; each step has an **undo** step instead.

### 4 · Why the order call is fast
The buyer waits only for: save order + reserve stock ≈ 300 ms. Payment, courier booking, emails and analytics all happen after the reply, from the broker, and each one retries on its own.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  B[Buyer] --> CDN[CDN] & G[API gateway]
  M[Merchant] --> PMS[Product mgmt system] --> SQL[(SQL)]
  CDN --> WEB[Web app service] --> OBJ[(Object store)]
  G --> P[Products] --> DOC[(Document store)]
  G --> PS[Products search] --> SRCH[(Search DB)]
  G --> INV[Inventory] --> KV[(Key/value)]
  G --> TAX[Taxes] --> NOSQL[(NoSQL)]
  G --> O[Orders] --> MB[[Message broker]]
  MB --> PAY[Payments] & SHIP[Shipping] & N[Notifications]
  MB --> OR[Order recovery]
```

## Trade-offs and when NOT to use it
- Inventory must be consistent (don't oversell), while catalogue and search can be eventually consistent.
- Async checkout means the buyer gets "order received" first and the payment result a moment later.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Hello Interview: Ticketmaster](https://www.hellointerview.com/learn/system-design/problem-breakdowns/ticketmaster)

---
[⬅ 21 Discussion forum design](../21-discussion-forum-design/) · [🗺 HLD line map](../) · [23 Caching ➡](../23-caching/)
