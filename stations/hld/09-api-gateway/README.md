🔵 **HLD line** › 4 · Architectural building blocks › Station 09 of 37 · Course workbook p. 19–20

… ─ [○ 07 DNS, load balancing & GSLB](../07-dns-load-balancing-and-gslb/) ─ [○ 08 Message brokers](../08-message-brokers/) ─ **● 09 API gateway** ─ [○ 10 CDN](../10-cdn/) ─ [○ 11 Relational databases & ACID](../11-relational-databases-and-acid/) ─ …

# 09 · API gateway

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
One entry point: routing, auth, rate limits, caching.

## Key takeaway
An API gateway is the single entry point that composes many internal services behind one API and handles security, routing, caching, monitoring and protocol translation in one place, without any business logic.

## My notes
**API gateway**: follows the **API composition** pattern. Clients call **one single service** (the gateway), which hides the internal services (frontend, users, video, comments…) behind it.

### Benefits
- **Internal changes are invisible**: we can split, merge or refactor services without changing the public API.
- **Security in one place**: authentication, authorisation, TLS, rate limiting/throttling for all services together.
- **Request routing**: sends each request to the right service (and can be combined with load balancing).
- **Static content and response caching**: lowers load and latency.
- **Monitoring and alerting**: one place to see all incoming traffic, errors and latency.
- **Protocol translation**: external clients speak one thing (REST + JSON, SOAP + XML, Thrift), internal services speak another (gRPC + Protocol Buffers, REST, XML); the gateway converts.

### Considerations
- **No business logic in the gateway.** It should only route, secure and translate; otherwise it becomes a new monolith.
- It can become a **single point of failure**: run several instances behind a load balancer, across zones.
- **Don't let outside clients bypass it** and call internal services directly: that skips the security and monitoring.

Examples: Azure API Management, AWS API Gateway, Kong, NGINX.

## Diagram
```mermaid
flowchart LR
  W[Web: REST/JSON] --> G[API gateway]
  M[Mobile: REST/JSON] --> G
  P[Partner: SOAP/XML] --> G
  G -- gRPC --> FE[Frontend service]
  G -- gRPC --> U[Users service]
  G -- REST --> V[Video service]
  G -- REST --> CM[Comments service]
```

## Trade-offs and when NOT to use it
- Extra network hop adds a little latency.
- Gateway vs load balancer: an LB spreads traffic over copies of the **same** service; a gateway routes to **different** services and adds cross-cutting features.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [microservices.io](https://microservices.io/)
- [Azure microservices guide](https://learn.microsoft.com/en-us/azure/architecture/microservices/)

---
[⬅ 08 Message brokers](../08-message-brokers/) · [🗺 HLD line map](../) · [10 CDN ➡](../10-cdn/)
