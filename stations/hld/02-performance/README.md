🔵 **HLD line** › 2 · Quality attributes › Station 02 of 37 · Course workbook p. 5–6

[○ 01 Requirements & architectural drivers](../01-requirements-and-architectural-drivers/) ─ **● 02 Performance** ─ [○ 03 Scalability](../03-scalability/) ─ [○ 04 Availability & fault tolerance](../04-availability-and-fault-tolerance/) ─ …

# 02 · Performance

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Response time = processing + waiting time, throughput, percentiles and tail latency.

## Key takeaway
Measure response time as processing + waiting time, look at percentiles (p95/p99) not the average, and find the load where the system starts to degrade.

## My notes
Two main performance metrics:

**1. Response time**: time between the client sending a request and getting the response.

```text
Response time = Processing time + Waiting time
```
- **Processing time**: time actually spent working on the request (code, DB queries).
- **Waiting time**: time the request/response sits **idle** in the system: in queues, in network buffers, waiting for a thread or a DB connection.

**2. Throughput**: how much work the system does per unit of time.
- Requests or tasks per second (e.g. 5,000 req/s), **or**
- Data per second: bits/s, bytes/s, MB/s (e.g. a video upload pipeline).

### Measure response time correctly
- Measure from the **client's point of view**, including waiting time. If request 2 arrives while request 1 is being processed (10 ms each), request 2's response time is ~20 ms, not 10 ms: it waited 10 ms in the queue.
- Measuring only processing time on the server hides queueing problems.

### Response-time distribution (p. 6)
- Don't use the **average**: a few very slow requests are hidden by many fast ones.
- **Percentile**: the x-th percentile is the value below which x% of the measurements fall. p50 = median, p90, p95, p99.
- **Tail latency**: the small share of requests that are much slower than the rest (the top of the percentile chart). Set goals on these, e.g. "p99 < 300 ms".
- Why the tail matters: one user page load can make many backend calls, so the slowest one sets the page speed, and the heaviest users often hit the tail.

### Performance degradation
- Plot **response time vs load** and **throughput vs load**.
- Up to a point, response time stays flat and throughput rises with load.
- Past the **degradation point**, response time shoots up and throughput **flattens and then falls**: some resource is saturated (CPU, memory, DB connections, threads, network, a lock).
- Find that point with load tests, then fix the bottleneck or scale out before real traffic gets there.

## Diagram
```mermaid
flowchart LR
  C[Client] -- request --> Q[(Queue / waiting)] --> P[Processing] -- response --> C
```

## Trade-offs and when NOT to use it
- Higher throughput (batching, bigger queues) often means higher response time for each request.
- Optimising the average can make the tail worse; decide which matters for this system.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Interactive latency numbers](https://colin-scott.github.io/personal_website/research/interactive_latency.html)
- [System Design Primer: estimation](https://github.com/donnemartin/system-design-primer#back-of-the-envelope-calculations)

---
[⬅ 01 Requirements & architectural drivers](../01-requirements-and-architectural-drivers/) · [🗺 HLD line map](../) · [03 Scalability ➡](../03-scalability/)
