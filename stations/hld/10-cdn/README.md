🔵 **HLD line** › 4 · Architectural building blocks › Station 10 of 37 · Course workbook p. 21

… ─ [○ 08 Message brokers](../08-message-brokers/) ─ [○ 09 API gateway](../09-api-gateway/) ─ **● 10 CDN** ─ [○ 11 Relational databases & ACID](../11-relational-databases-and-acid/) ─ [○ 12 Non-relational databases](../12-non-relational-databases/) ─ …

# 10 · CDN

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Edge caching of static and dynamic content, push vs pull.

## Key takeaway
A CDN is a global network of servers in strategic places that keeps content close to users to speed up delivery; content gets there by pull (on first request) or push (published ahead of time).

## My notes
**CDN (Content Delivery Network)**: a globally distributed network of servers placed in strategic locations (edge / points of presence).

**Main purpose: deliver content to end users faster.**
- Fewer network hops and less physical distance between the user and the content → lower latency.
- Faster TLS handshakes at the edge, better routes, compression.
- Also: less load on our servers, lower bandwidth bills, protection against traffic spikes and DDoS attacks, higher availability (copies in many places).
- Content: images, video, CSS/JS, HTML pages, downloads, sometimes dynamic content.

### Content publishing strategies
**Pull strategy**
- The first user who asks for an asset at an edge server gets a **cache miss**; the CDN fetches it from our origin server, returns it and **keeps a copy** for later users.
- Copies expire after a **TTL**; after that the CDN re-checks or re-fetches from the origin.
- ✅ Little maintenance; only popular content is stored. ❌ The first user in each place is slow; stale content until TTL ends.

**Push strategy**
- We **publish** the content to the CDN ourselves, ahead of time, whenever it changes.
- ✅ No slow first request; full control of what's there and when it's updated; good for big files that rarely change, or for low-traffic sites. ❌ More work for us; we must republish on every change.

## Diagram
```mermaid
flowchart LR
  U[End user] -- request --> CDN[CDN edge]
  CDN -- miss: pull asset --> O[Origin server]
  O -. push: publish asset .-> CDN
```

## Trade-offs and when NOT to use it
- Costs money and adds invalidation problems ("why do users still see the old logo?").
- Not useful for personal, rarely re-used or real-time data.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Azure Blob Storage intro](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blobs-introduction)

---
[⬅ 09 API gateway](../09-api-gateway/) · [🗺 HLD line map](../) · [11 Relational databases & ACID ➡](../11-relational-databases-and-acid/)
