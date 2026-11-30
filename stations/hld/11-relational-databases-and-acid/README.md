🔵 **HLD line** › 5 · Data storage at global scale › Station 11 of 37 · Course workbook p. 22

… ─ [○ 09 API gateway](../09-api-gateway/) ─ [○ 10 CDN](../10-cdn/) ─ **● 11 Relational databases & ACID** ─ [○ 12 Non-relational databases](../12-non-relational-databases/) ─ [○ 13 Indexing, replication & sharding](../13-indexing-replication-and-sharding/) ─ …

# 11 · Relational databases & ACID

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Tables, schemas, transactions and when SQL fits.

## Key takeaway
Relational databases define each table's schema ahead of time, which gives powerful queries, efficient storage and ACID transactions; the price is rigid structure and harder horizontal scaling.

## My notes
**Relational database**: data is stored in **tables**; each row is a record, each column an attribute.

### Properties
- The **schema** of each table is **defined ahead of time**.
- So we know exactly what each record must contain (column names, types, constraints).

### Advantages
- **Complex and flexible queries** with SQL: joins, filters, aggregations across tables.
- **Efficient storage**: data is normalised, so it isn't duplicated (store a user once, refer to them by id).
- **Natural structure** that's easy for humans to understand.
- **ACID transactions**:

| Letter | Meaning |
|---|---|
| **A – Atomicity** | All operations in one transaction appear together, or none of them appear at all. (Transfer: debit and credit both happen, or neither.) |
| **C – Consistency** | Once a transaction is committed, every later query/transaction sees it; and a transaction never breaks the constraints we defined (foreign keys, unique, not-null, balance ≥ 0). |
| **I – Isolation** | Atomicity for concurrent operations: transactions running at the same time don't see each other's half-finished work. |
| **D – Durability** | Once a transaction completes, its final state stays in the database permanently, even after a crash. |

### Disadvantages
- **Rigid schema**: every record has the same structure; changing it means migrations.
- **Slower reads** in some cases: joining many tables and enforcing transactions costs time.
- **Harder to scale horizontally** and to replicate across regions while keeping ACID.

### When to use
When data is **structured and related**, you need **complex queries**, and **correctness matters** (payments, orders, inventory, bookings).

Examples: PostgreSQL, MySQL, SQL Server, Azure SQL.

## Trade-offs and when NOT to use it
- Choose SQL when correctness and relationships matter; choose NoSQL (station 12) when you need flexible schemas, very fast simple reads or massive scale.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Use The Index, Luke (free)](https://use-the-index-luke.com/)
- [Azure data store decision guide](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/data-store-overview)

---
[⬅ 10 CDN](../10-cdn/) · [🗺 HLD line map](../) · [12 Non-relational databases ➡](../12-non-relational-databases/)
