🔵 **HLD line** › 2 · Quality attributes › Station 05 of 37 · Course workbook p. 11

… ─ [○ 03 Scalability](../03-scalability/) ─ [○ 04 Availability & fault tolerance](../04-availability-and-fault-tolerance/) ─ **● 05 SLA, SLO, SLI** ─ [○ 06 API design: RPC & REST](../06-api-design-rpc-and-rest/) ─ [○ 07 DNS, load balancing & GSLB](../07-dns-load-balancing-and-gslb/) ─ …

# 05 · SLA, SLO, SLI

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
What you promise, what you aim for, what you measure.

## Key takeaway
SLA is the legal promise to customers, SLOs are the targets inside it, SLIs are the measurements that show whether we meet them.

## My notes
| Term | What it is | Example |
|---|---|---|
| **SLA** – Service Level Agreement | A **legal contract** with customers about the quality of service, with a penalty (refund/credits) if broken | "99.9% monthly uptime or 10% credit" |
| **SLO** – Service Level Objective | A single **target value or range** the service must meet. An SLA is made of SLOs | Availability ≥ 99.9%; p95 latency < 200 ms |
| **SLI** – Service Level Indicator | A **measured number** that shows whether we meet an SLO | % of successful requests; measured p95 latency |

- Free/internal services often have **SLOs without an SLA** (no legal penalty), but still need them.
- Typical SLIs: availability, error rate, response time percentiles, throughput, data freshness/durability.

### Important considerations
- **Don't turn every metric into an SLO.** Pick the few SLIs users actually feel.
- **Fewer SLOs is better**: easier to focus on and prioritise.
- **Set realistic goals with an error budget.** If the SLA says 99.9%, aim internally for something stricter (e.g. 99.95%) so there is room for mistakes before breaking the contract. The gap between 100% and the SLO is the **error budget** you can "spend" on releases and experiments.
- **Have a recovery plan** for when SLIs show we're missing SLOs: alerts, automatic failover, rollback, on-call steps.

## Trade-offs and when NOT to use it
- Tight SLOs slow releases down (less error budget to spend); loose ones let users down.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [OpenTelemetry docs](https://opentelemetry.io/docs/)
- [Google SRE book: SLOs](https://sre.google/sre-book/service-level-objectives/)

---
[⬅ 04 Availability & fault tolerance](../04-availability-and-fault-tolerance/) · [🗺 HLD line map](../) · [06 API design: RPC & REST ➡](../06-api-design-rpc-and-rest/)
