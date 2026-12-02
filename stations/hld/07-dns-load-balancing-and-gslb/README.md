🔵 **HLD line** › 4 · Architectural building blocks › Station 07 of 37 · Course workbook p. 16–17

… ─ [○ 05 SLA, SLO, SLI](../05-sla-slo-sli/) ─ [○ 06 API design: RPC & REST](../06-api-design-rpc-and-rest/) ─ **● 07 DNS, load balancing & GSLB** ─ [○ 08 Message brokers](../08-message-brokers/) ─ [○ 09 API gateway](../09-api-gateway/) ─ …

# 07 · DNS, load balancing & GSLB

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
DNS load balancing, L4 vs L7, global server load balancing across regions.

## Key takeaway
A load balancer spreads requests across a group of servers; DNS, hardware and software balancers work at one site, and GSLB picks the best data centre by location and health.

## Picture
![From a domain name to one server](picture.svg)

## My notes
**Load balancer (LB)**: balances the load from client applications across a **group of servers**. It gives:
- **Scalability**: add/remove servers behind it without clients knowing (works with autoscaling).
- **High availability**: it stops sending traffic to servers that fail health checks.
- **Performance**: no server is overloaded while others sit idle.
- One address for clients (and often TLS termination).

### Types of load balancers
1. **DNS load balancing**
   - The DNS server returns a **list of IPs** for one domain (e.g. `123.53.0.1`, `.2`, `.3`), rotating the order (round robin); the client connects to one.
   - ✅ Cheap and simple. ❌ DNS doesn't check server health; clients and resolvers **cache** answers so a dead IP keeps getting traffic; no smart balancing; exposes server IPs.
2. **Hardware load balancing**
   - Dedicated devices built and optimised only for load balancing.
   - ✅ Very fast, high throughput. ❌ Expensive, fixed capacity.
3. **Software load balancing**
   - Programs on general-purpose computers that do load balancing (NGINX, HAProxy, cloud LBs).
   - ✅ Cheap, flexible, smarter algorithms (round robin, least connections, weighted, hashing), can look at HTTP content (L7). ❌ Usually less raw speed than hardware.
4. **GSLB – Global Server Load Balancing** (p. 17)
   - Works **across data centres / regions**. It is a smart DNS: when a client resolves the name, GSLB returns the IPs of the best region.
   - Decides using the client's **location** (a user in Germany → Europe, a user in Canada → US East) and the **health** of each region, which it **monitors** all the time.
   - If a whole region goes down, GSLB sends users to another one: disaster recovery.

Real setups combine them: **GSLB → regional load balancer → servers**.

## Examples
### 1 · Round robin vs least connections
Three servers. Most requests take 20 ms, but video uploads take 30 s.
- **Round robin** keeps sending every 3rd request to S2, even while S2 is busy with five uploads.
- **Least connections** sends the next request to the server with the fewest open requests, so S1 and S3 take the short ones.

Use round robin when requests are similar, least connections when they vary a lot.

### 2 · Why plain DNS load balancing is not enough
`nslookup shop.example.com` returns 3 IPs. Clients cache the answer for the TTL (say 300 s). If one server dies, clients keep sending to the dead IP for up to 5 minutes, because DNS doesn't check health. A real load balancer (or GSLB) runs health checks and stops sending at once.

### 3 · GSLB during a data-centre outage
- Normal: users in Germany get the Frankfurt IP (20 ms), users in Canada get US East (25 ms).
- Frankfurt fails its health checks → GSLB answers German users with the US East IP.
- German users now see ~110 ms instead of 20 ms, but the site stays up.

### 4 · Sticky sessions
`hash(client IP) % 3` always picks the same server for a user, useful if a server keeps a cache for that user. Downside: if that server dies, those users lose their state, so store state outside the server when you can.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  DE[Client in Germany] -- DNS lookup --> G[GSLB]
  CA[Client in Canada] -- DNS lookup --> G
  G -. location + health .-> EU[Europe: LB → servers]
  G -. location + health .-> US[US East: LB → servers]
```

## Trade-offs and when NOT to use it
- The LB itself can become a single point of failure: run it in pairs.
- Sticky sessions make balancing uneven; prefer stateless servers.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [System Design Primer: load balancer](https://github.com/donnemartin/system-design-primer#load-balancer)
- [Azure load-balancing options](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/load-balancing-overview)

---
[⬅ 06 API design: RPC & REST](../06-api-design-rpc-and-rest/) · [🗺 HLD line map](../) · [08 Message brokers ➡](../08-message-brokers/)
