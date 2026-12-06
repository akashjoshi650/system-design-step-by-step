🔵 **HLD line** › 5 · Data storage at global scale › Station 13 of 39 · Course workbook p. 24–25

… ─ [○ 11 Relational databases & ACID](../11-relational-databases-and-acid/) ─ [○ 12 Non-relational databases](../12-non-relational-databases/) ─ **● 13 Indexing, replication & sharding** ─ [○ 14 CAP theorem](../14-cap-theorem/) ─ [○ 15 Unstructured data storage](../15-unstructured-data-storage/) ─ …

# 13 · Indexing, replication & sharding

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Techniques that improve database performance, availability and scalability.

## Key takeaway
Indexing speeds up reads, replication adds copies for availability and read scale, and sharding splits data across machines so the database can grow past one server.

## Picture
![Index, replicate, shard](picture.svg)

## My notes
Three techniques to improve a database's **performance, availability and scalability**.

### 1. Indexing → performance (faster queries)
- Without an index, a query like `WHERE city = 'Boston'` must scan **every row** (O(n)).
- An **index** is an extra structure that maps a column's values to the rows that have them (e.g. **City → row ids**), kept sorted, usually as a B-tree or a hash map. Lookups become O(log n) or O(1).
- Can index several columns together (**composite index**) for queries that filter on both.
- ✅ Much faster reads. ❌ Extra storage; **writes get slower** because each index must be updated. Index only columns you query often.

### 2. Replication → availability, fault tolerance, read scaling
- Keep **copies of the same data on several machines** (replicas). If one fails, others keep serving.
- Reads can be spread across replicas → more read throughput.
- ❌ Writes must reach every replica, so there's a cost: **synchronous** replication is consistent but slower; **asynchronous** is faster but replicas can lag (stale reads).
- Common shape: one leader takes writes, followers serve reads.

### 3. Partitioning / sharding → scalability (p. 25)
- Split the data into pieces (**shards**) and store each piece on **a different server**. Each shard holds only part of the rows (e.g. users A–H, I–P, Q–Z, or by hash of user id).
- Now no single machine holds or processes all the data, so we can store more and handle more queries by adding shards.
- ❌ Queries that need data from many shards are slow and complex; picking the shard key is hard (avoid hot shards); rebalancing when you add shards is work.
- Sharding is often combined with replication: each shard has its own replicas.

Relational DBs support all three but sharding is harder for them; most NoSQL DBs shard and replicate built-in.

## Examples
### 1 · Add an index, measure the change
`SELECT * FROM orders WHERE user_id = 42;` on 100 million rows.
- No index: the database reads every row (full scan), seconds.
- `CREATE INDEX idx_orders_user ON orders(user_id);` → binary search needs about log₂(100 M) ≈ **27** comparisons; a real B-tree with hundreds of keys per page reaches the row in **3 to 4 page reads**, milliseconds.
- Cost: every insert now also updates the index, and the index takes disk space. Index the columns you filter and join on, not everything.

### 2 · Replication lag bites
A user changes their address (write goes to the leader) and the next page reads from a replica that is 2 s behind: the old address shows up.
Fix: **read-your-own-writes**: for a few seconds after a user writes, read that user's data from the leader. Product pages and reviews can keep coming from replicas.

### 3 · Sharding, and why `% N` hurts later
`shard = user_id % 3` spreads users evenly. Add a 4th shard and switch to `% 4`: only keys where `id % 3 == id % 4` stay put, which is 3 out of every 12, so **75% of the data moves**.
**Consistent hashing** moves only about 1/4 of the keys when going from 3 to 4 nodes.

Another trap: a **hot shard**. If you shard a social app by user, one celebrity's shard gets most of the traffic.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  C[Client apps] --> LB[LB] --> S1[Server 1] & S2[Server 2] & S3[Server 3]
  S1 --> D1[(Shard 1: Data 1)]
  S2 --> D2[(Shard 2: Data 2)]
  S3 --> D3[(Shard 3: Data 3)]
```

## Trade-offs and when NOT to use it
| Technique | Helps | Costs |
|---|---|---|
| Indexing | Read speed | Slower writes, storage |
| Replication | Availability, read scale | Consistency lag, more storage |
| Sharding | Data size, write scale | Cross-shard queries, complexity |

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Consistent hashing explained (ByteByteGo)](https://www.youtube.com/@ByteByteGo/search?query=consistent%20hashing)

---
[⬅ 12 Non-relational databases](../12-non-relational-databases/) · [🗺 HLD line map](../) · [14 CAP theorem ➡](../14-cap-theorem/)
