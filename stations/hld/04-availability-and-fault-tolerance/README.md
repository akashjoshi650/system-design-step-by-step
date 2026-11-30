🔵 **HLD line** › 2 · Quality attributes › Station 04 of 37 · Course workbook p. 8–10

… ─ [○ 02 Performance](../02-performance/) ─ [○ 03 Scalability](../03-scalability/) ─ **● 04 Availability & fault tolerance** ─ [○ 05 SLA, SLO, SLI](../05-sla-slo-sli/) ─ [○ 06 API design: RPC & REST](../06-api-design-rpc-and-rest/) ─ …

# 04 · Availability & fault tolerance

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Availability = MTBF / (MTBF + MTTR), redundancy, failure detection, recovery.

## Key takeaway
Availability = uptime / (uptime + downtime) = MTBF / (MTBF + MTTR); you raise it with redundancy, fast failure detection and fast recovery.

## My notes
### Availability (p. 8)
**Availability**: the fraction of time (or the probability) that the service works and users can reach it.

```text
Availability = Uptime / (Uptime + Downtime)
Availability = MTBF / (MTBF + MTTR)
```
- **Uptime**: time the system works and is reachable. **Downtime**: time it is not.
- **MTBF** (Mean Time Between Failures): how long it runs between failures.
- **MTTR** (Mean Time To Recovery): how long it takes to detect and fix a failure.
- Two levers: fail less often (bigger MTBF) **or recover faster** (smaller MTTR). Fast recovery is usually cheaper.

**The "nines"** (downtime allowed per year):

| Availability | Downtime / year |
|---|---|
| 99% | ~3.65 days |
| 99.9% | ~8.8 hours |
| 99.99% | ~53 minutes |
| 99.999% | ~5.3 minutes |

Why it matters: lost revenue and users, and for critical systems (healthcare, payments, flights) real harm.

### Fault tolerance & high availability (p. 9–10)
**Sources of failure**: **human error** (bad config, bad deploy), **software errors** (bugs, memory leaks, crashes, timeouts), **hardware failures** (disks, servers, power, network, a whole data centre).

**Fault tolerance**: the system keeps working and stays available even when one or more of its parts fail.

Three tactics:
1. **Failure prevention: redundancy and replication**
   - Remove every **single point of failure**: run several instances of each service and keep several **replicas** of the data, ideally in different zones/regions.
   - Redundancy can be **active-active** (all replicas serve traffic) or **active-passive** (a standby takes over).
2. **Failure detection and isolation: monitoring**
   - A **monitoring service** sends **health checks** to every instance (or listens to their heartbeats) and watches error rates and latency.
   - When an instance looks faulty, it is detected and isolated quickly. Watch for false positives/negatives.
3. **Recovery**
   - **Stop sending traffic** to the faulty instance.
   - **Restart the host** (often fixes leaks or hung processes).
   - **Roll back** to the last good version if a deploy caused it.

## Diagram
```mermaid
flowchart LR
  U[Users] --> LB[Load balancer]
  LB --> I1[Instance 1 ✗] & I2[Instance 2] & I3[Instance 3]
  M[Monitoring service] -. health checks .-> I1 & I2 & I3
  I2 & I3 --> R1[(Replica 1)] & R2[(Replica 2)] & R3[(Replica 3)]
```

## Trade-offs and when NOT to use it
- Every extra nine costs much more: more replicas, more regions, more automation.
- Replicating data raises availability but brings consistency problems (see CAP, station 14).

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Azure cloud design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/)
- [Google SRE books (free)](https://sre.google/books/)

---
[⬅ 03 Scalability](../03-scalability/) · [🗺 HLD line map](../) · [05 SLA, SLO, SLI ➡](../05-sla-slo-sli/)
