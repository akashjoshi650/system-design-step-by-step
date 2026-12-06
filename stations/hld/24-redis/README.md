🔵 **HLD line** › Beyond the course (free resources) › Station 24 of 39

… ─ [○ 22 E-commerce marketplace design](../22-e-commerce-marketplace-design/) ─ [○ 23 Caching](../23-caching/) ─ **● 24 Redis** ─ [○ 25 Kafka](../25-kafka/) ─ [○ 26 Consistency models](../26-consistency-models/) ─ …

# 24 · Redis

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Hands-on in Docker: data types, TTL, cache-aside and write-through, sessions, rate limiting, pub/sub, locks, persistence, eviction, replication.

**When:** soon, alongside station 23 (Caching). It doesn't take a slot from the four current courses: a few evenings with Docker, `redis-cli`, then `redis-py` or `ioredis`.

## Key takeaway
Redis is an in-memory data-structure server: sub-millisecond reads make it the default cache, session store, rate limiter and lock service, but it's memory-bound and replication is async, so it sits next to your database, not in place of it.

## My notes
**Redis** keeps everything in RAM and runs commands on a single thread (so each command is atomic). Not just strings: it stores data structures, each with its own commands.

### Data types (and what each is for)
| Type | Example command | Use it for |
|---|---|---|
| String | `SET user:1:name Akash EX 60` | cached JSON, counters (`INCR`) |
| Hash | `HSET session:abc uid 1 role admin` | an object with fields (sessions, profiles) |
| List | `LPUSH jobs j1` / `BRPOP jobs 0` | simple queues, recent items |
| Set | `SADD online 1 2 3` | unique members, tags |
| Sorted set | `ZADD board 950 akash` | leaderboards, sliding-window rate limits |
| Stream | `XADD orders * id 42` | append-only log with consumer groups (mini Kafka) |

### TTL
`EXPIRE key 60` or `SET key val EX 60`. `TTL key` shows seconds left. Every cache entry should have a TTL so stale data dies on its own.

### Caching patterns
- **Cache-aside (lazy loading):** app reads Redis; on a miss, reads the DB and writes the result to Redis with a TTL. On update, write the DB, then **delete** the cache key. Most common.
- **Write-through:** every write goes to DB and cache together. Reads are always warm, writes are slower, cache fills with data nobody reads.
- **Write-back (write-behind):** write to cache, flush to DB later. Fast, but you can lose writes.

### Sessions
Store the session in Redis (`HSET session:<id> ...` + `EXPIRE`) so any app server behind the load balancer can read it. Servers stay stateless.

### Rate limiting
- Fixed window: `INCR rl:<user>:<minute>`, `EXPIRE` it on first hit, reject when above the limit.
- Sliding window: a sorted set of request timestamps; `ZREMRANGEBYSCORE` old ones, `ZCARD` to count. Wrap in a Lua script or `MULTI` so it's atomic.

### Pub/sub
`SUBSCRIBE chat:room1` / `PUBLISH chat:room1 "hi"`. Fire-and-forget: a subscriber that's offline misses the message. Need replay or acks → use Streams or Kafka.

### Distributed locks
`SET lock:seat:A12 <random-token> NX PX 10000` (only if not exists, auto-expire). Release with a small Lua script that deletes only if the token is still yours. Locks with expiry aren't perfectly safe (GC pauses, clock jumps); for correctness-critical cases also use a fencing token or a DB constraint.

### Persistence
- **RDB:** point-in-time snapshots. Small files, fast restart, lose the last few minutes.
- **AOF:** logs every write; `appendfsync everysec` loses at most ~1 s. Use both for a cache you'd hate to lose; none for a pure cache.

### Eviction
When `maxmemory` is hit, `maxmemory-policy` decides: `noeviction` (default, writes fail), `allkeys-lru` / `allkeys-lfu` (typical for a cache), `volatile-ttl` (only keys with a TTL).

### Replication, Sentinel, Cluster
- **Replication:** one primary, replicas copy it **asynchronously**, so a failover can lose the last writes.
- **Sentinel:** watches the primary and promotes a replica automatically.
- **Cluster:** shards keys across primaries using 16,384 hash slots. Multi-key commands only work when keys share a slot: use hash tags like `cart:{user42}` and `wish:{user42}`.

On Azure: **Azure Managed Redis** (the successor to Azure Cache for Redis). Valkey is the open-source fork if licensing ever matters.

### Hands-on plan
1. `docker run -d --name redis -p 6379:6379 redis:8` then `docker exec -it redis redis-cli`.
2. Try every data type above, plus `EXPIRE` / `TTL` and `MONITOR` in a second terminal.
3. Node (`ioredis`) or Python (`redis-py`): cache-aside in front of a slow endpoint; log hit/miss and response time.
4. Express session store in Redis; run two app instances and show the login survives switching between them.
5. Rate limiter middleware (5 requests / minute per IP), fixed window first, then sliding window with a sorted set.
6. Pub/sub chat between two terminals; then the same with Streams and a consumer group.
7. Lock: two workers try to book the same seat; only one wins.
8. Turn on AOF, kill the container, restart, check data; set `maxmemory 5mb` + `allkeys-lru` and watch old keys disappear.

## Examples
### 1 · What the cache buys you
Product page: Postgres query **40 ms**, Redis read **~1 ms**, hit ratio **90%**.
Average = 0.9 × 1 + 0.1 × (1 + 40) = **5 ms**, and the DB sees only 10% of the reads. At 2,000 req/s the DB load drops from 2,000 to 200 queries/s.

### 2 · OTP rate limit
"Max 5 OTPs per phone per 10 minutes": `INCR otp:9876543210` → if the result is 1, `EXPIRE otp:9876543210 600`; if it's above 5, reject. Two commands, no table, auto-cleans itself.

### 3 · Seat lock during payment
BookMyShow-style: user picks seat A12 → `SET lock:show7:A12 u42 NX PX 300000` holds it for 5 minutes while they pay. A second user's `SET ... NX` returns nil, so they see "seat held". If the first user abandons, the key expires and the seat frees itself.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  App[App server] -- 1 GET key --> R[(Redis cache)]
  R -- 2 miss --> App
  App -- 3 SELECT --> DB[(Database)]
  App -- 4 SET key EX 300 --> R
```

## Trade-offs and when NOT to use it
- RAM is expensive: dataset must fit in memory (or be sharded).
- Async replication: a failover can lose recent writes, so don't use it as the only copy of money or orders.
- Cache invalidation and stampedes (many misses at once after a key expires) are on you: add TTL jitter or a lock around the rebuild.
- Pub/sub has no delivery guarantee; use Streams or Kafka when messages must not be lost.

## Proof
- [ ] Repo or folder with the hands-on steps above (cache-aside timings, rate limiter, session demo):

## Free resources
- [Redis docs: data types](https://redis.io/docs/latest/develop/data-types/)
- [Redis University (free courses)](https://university.redis.io/)
- [Kleppmann: How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)
- [Azure Managed Redis docs](https://learn.microsoft.com/en-us/azure/redis/)

## Questions I still have


---
[⬅ 23 Caching](../23-caching/) · [🗺 HLD line map](../) · [25 Kafka ➡](../25-kafka/)
