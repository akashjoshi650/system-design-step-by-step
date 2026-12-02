🔵 **HLD line** › 5 · Data storage at global scale › Station 14 of 37 · Course workbook p. 26

… ─ [○ 12 Non-relational databases](../12-non-relational-databases/) ─ [○ 13 Indexing, replication & sharding](../13-indexing-replication-and-sharding/) ─ **● 14 CAP theorem** ─ [○ 15 Unstructured data storage](../15-unstructured-data-storage/) ─ [○ 16 Multi-tier architecture](../16-multi-tier-architecture/) ─ …

# 14 · CAP theorem

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Consistency vs availability when the network partitions.

## Key takeaway
When the network partitions, a distributed database must choose: stay consistent (return an error) or stay available (return possibly stale data). It can't guarantee both.

## Picture
![During a network partition, pick C or A](picture.svg)

## My notes
**Brewer's CAP theorem**: if there is a **network partition**, a distributed database **can't guarantee both Consistency and Availability**; it has to pick one.

- **C – Consistency**: every read gets either the **most recent write** or an **error**. (Not the same "C" as in ACID.)
- **A – Availability**: every request gets a **non-error response**, but **without a guarantee that it holds the most recent write**.
- **P – Partition tolerance**: the system keeps working even when messages between nodes are lost (the network is split).

### Workbook example: a counter in a key/value store with 3 replicas
- Service A increments the counter to **8**. Replicas 1 and 2 get the update, but a **network partition** cuts off replica 3, which still says **6**.
- Service B now reads from replica 3. The DB must choose:
  - **Choose consistency (CP)**: replica 3 can't confirm it has the latest value, so it **returns an error** ✗. Correct, but not available.
  - **Choose availability (AP)**: replica 3 **answers 6** ✓. Available, but stale.

### What this means in practice
- In a distributed system partitions **will** happen, so P is not optional. The real choice during a partition is **CP or AP**.
- When there's no partition, you get both C and A.
- **CP** fits banking, payments, inventory, seat booking. **AP** fits social feeds, likes, view counts, product catalogues, where slightly stale data is fine.
- Many DBs let you tune this per query (e.g. quorum reads in Cassandra/Cosmos DB).

## Examples
### 1 · The workbook counter, step by step
1. Likes = 6 on all three replicas.
2. The network cable to replica 3 is cut (partition).
3. Service A writes likes = 8; replicas 1 and 2 get it, replica 3 can't.
4. Service B reads from replica 3.
   - **CP:** replica 3 knows it can't reach the others, so it returns an error.
   - **AP:** replica 3 returns 6, a stale but valid answer.
5. Cable fixed → replica 3 catches up to 8.

### 2 · Choosing per feature in one app (IRCTC-style)
- **Seat booking:** CP. "Please try again" is far better than selling berth 23 twice.
- **"Trains between stations" search:** AP. A seat count that's a few seconds old is fine.

### 3 · Tuning it in Cassandra
3 replicas (N = 3).
- Write to 2 (W = 2) and read from 2 (R = 2): W + R = 4 > 3, so every read overlaps the latest write → consistent, slower, needs 2 replicas up.
- W = 1, R = 1: fastest and stays up with 1 replica, but a read can miss the latest write.

Even with no partition there's a trade: waiting for more replicas costs latency (that's the "ELC" in PACELC).

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  A[Service A] -- write counter=8 --> R1[(Replica 1: 8)] & R2[(Replica 2: 8)]
  R2 -. partition ✂ .- R3[(Replica 3: 6)]
  B[Service B] -- read --> R3
  R3 -- CP: error / AP: 6 --> B
```

## Trade-offs and when NOT to use it
- PACELC extends this: even with no partition, you trade **latency vs consistency**.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Jepsen: consistency models](https://jepsen.io/consistency)

---
[⬅ 13 Indexing, replication & sharding](../13-indexing-replication-and-sharding/) · [🗺 HLD line map](../) · [15 Unstructured data storage ➡](../15-unstructured-data-storage/)
