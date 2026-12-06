🔵 **HLD line** › 5 · Data storage at global scale › Station 12 of 39 · Course workbook p. 23

… ─ [○ 10 CDN](../10-cdn/) ─ [○ 11 Relational databases & ACID](../11-relational-databases-and-acid/) ─ **● 12 Non-relational databases** ─ [○ 13 Indexing, replication & sharding](../13-indexing-replication-and-sharding/) ─ [○ 14 CAP theorem](../14-cap-theorem/) ─ …

# 12 · Non-relational databases

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Key-value, document, graph stores and their trade-offs.

## Key takeaway
NoSQL databases drop the fixed table schema for flexible data models (key/value, document, graph) that are faster for simple reads and easier to scale, at the cost of complex queries and full ACID.

## Picture
![Three NoSQL shapes for three jobs](picture.svg)

## My notes
**Non-relational (NoSQL) databases**: solve the drawbacks of relational DBs. They don't force a fixed table schema, so they give a **flexible structure**, **faster** simple queries (data that's read together is stored together) and **easier horizontal scaling**. In return they usually support **fewer analytical queries / joins** and weaker or limited ACID.

### Categories
**1. Key/value store**
- A big hash table: each **key** maps to a **value** (a number, a string, a list, a binary blob…). The DB doesn't care what's inside the value.
- ✅ Extremely fast lookups by key. ❌ You can basically only query by key.
- Use for: caching, sessions, counters, user preferences. Examples: Redis, DynamoDB.

**2. Document store**
- Stores **collections of documents** (JSON-like). Each document is an object with its own attributes, and documents in one collection can have different fields; more structure inside each record than key/value.
- ✅ Matches objects in code; flexible; can query fields inside documents. ❌ Joins across documents are weak.
- Use for: product catalogues, user profiles, content management. Examples: MongoDB, Azure Cosmos DB.

**3. Graph database**
- Optimised for **navigating and analysing relationships** between records (nodes and edges).
- ✅ Fast for "friends of friends", recommendations, fraud rings, routes. ❌ Niche; not for general data.
- Examples: Neo4j, Amazon Neptune.

(Also common: **wide-column** stores like Cassandra for huge write-heavy data, and **search** DBs like Elasticsearch.)

### When to use
- Flexible / changing schema, very fast reads of simple data (cache, real-time big data), or massive scale that one relational server can't handle.

## Examples
### 1 · Key/value: sessions and OTPs (Redis)
```
SET session:8f2a '{"user":42,"role":"buyer"}' EX 1800   -- expires in 30 min
GET session:8f2a
SET otp:98xxxxxx10 4821 EX 60                        -- OTP valid 60 s
```
Lookups by exact key in about a millisecond; the store forgets expired keys on its own. You can't ask "all sessions of user 42" without a key for that.

### 2 · Document: a product catalogue (MongoDB)
A phone has `ram`, `5g`, `camera`; a shirt has `size`, `fabric`. In SQL that's dozens of mostly-empty columns. As documents, each product keeps only its own fields:
```
db.products.find({ "specs.5g": true, "price": { $lt: 20000 } })
```

### 3 · Graph: "people who bought this also bought"
```
MATCH (p:Product {sku:'PHN-128'})<-[:BOUGHT]-(u:User)-[:BOUGHT]->(other)
RETURN other.name, count(*) AS n ORDER BY n DESC LIMIT 5
```
In SQL this is several self-joins on a huge orders table; a graph database follows the edges directly.

### 4 · Wide-column: chat messages (Cassandra)
Partition by `chat_id`, sort by `sent_at`. "Last 50 messages of this chat" reads one partition in order, and writes spread across many machines.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  K1[key 123] --> V1[1003]
  K2[key 057] --> V2["'David Brown'"]
  K3[key 563] --> V3["[15,44,63..]"]
  K4[key 114] --> V4[A6 F1 12 …]
```

## Trade-offs and when NOT to use it
- You must design the data model around your queries up front; an unexpected new query can be expensive.
- Many NoSQL DBs give eventual consistency by default (see CAP, station 14).

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Use The Index, Luke (free)](https://use-the-index-luke.com/)
- [Azure data store decision guide](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/data-store-overview)

---
[⬅ 11 Relational databases & ACID](../11-relational-databases-and-acid/) · [🗺 HLD line map](../) · [13 Indexing, replication & sharding ➡](../13-indexing-replication-and-sharding/)
