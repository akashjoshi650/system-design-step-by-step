🔵 **HLD line** › Beyond the course (free resources) › Station 25 of 39

… ─ [○ 23 Caching](../23-caching/) ─ [○ 24 Redis](../24-redis/) ─ **● 25 Kafka** ─ [○ 26 Consistency models](../26-consistency-models/) ─ [○ 27 Consensus](../27-consensus/) ─ …

# 25 · Kafka

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Topics, partitions, offsets, consumer groups, replication, delivery guarantees, ordering, Kafka vs RabbitMQ. Concepts alongside stations 08 and 19, hands-on after the course.

**When:** read the concepts while you do [08 Message brokers](../08-message-brokers/) and [19 Tumbling & session windows](../19-tumbling-and-session-windows/) in the Pogrebinsky course. Do the hands-on part after system design, or earlier if a job asks for Kafka. It doesn't take a slot from the four current courses.

## Key takeaway
Kafka is a replicated, partitioned, append-only log: producers append events by key, consumer groups read at their own offsets, so you get high throughput, replay and per-key ordering, but only ordering within a partition and at-least-once delivery unless you design for more.

## My notes
**Kafka** stores events in **topics**. A topic is split into **partitions**; each partition is an ordered, append-only log on disk. Messages aren't deleted when read; they stay until **retention** (e.g. 7 days or N GB) removes them.

### Topics, partitions, offsets
- Each message in a partition gets an increasing number: its **offset**.
- The producer picks the partition: `hash(key) % partitions`. Same key → same partition → **ordered** for that key. No key → spread round-robin (no ordering).
- **Ordering is only guaranteed inside one partition**, never across the whole topic.

### Consumer groups
- Consumers with the same `group.id` share the work: each partition goes to **exactly one** consumer in the group.
- More consumers than partitions → the extras sit idle. So **partitions = the max parallelism** of a group.
- Different groups each get **every** message (pub/sub): billing and analytics read the same topic independently.
- Each group **commits** its offset. Restart → it continues from the last committed offset. **Lag** = latest offset − committed offset.
- Adding/removing a consumer triggers a **rebalance** (partitions are reassigned).

### Replication
- Each partition has a **leader** and followers on other brokers (**replication factor**, usually 3).
- **ISR** (in-sync replicas) = followers that are caught up.
- Producer `acks=all` + topic `min.insync.replicas=2` → a write survives one broker dying.
- Modern Kafka (4.x) runs in **KRaft** mode: its own Raft-based controller, no ZooKeeper (ties to the Consensus station).

### Delivery guarantees
- **At most once:** commit offset, then process. Crash → message lost.
- **At least once (default you should aim for):** process, then commit. Crash → message processed again, so consumers must be **idempotent**.
- **Exactly once:** idempotent producer (on by default) + transactions, for read-from-Kafka → write-to-Kafka pipelines. Side effects outside Kafka (DB, email) still need idempotency or the outbox pattern.

### Log compaction
`cleanup.policy=compact` keeps only the latest value per key: a topic becomes a changelog / table (e.g. latest address per user).

### Kafka vs RabbitMQ
| | Kafka | RabbitMQ |
|---|---|---|
| Model | Log; consumers track offsets | Queue; broker deletes after ack |
| Replay | Yes, re-read from any offset | No (once acked, gone) |
| Ordering | Per partition | Per queue, single consumer |
| Routing | By topic + key | Exchanges: direct, topic, fanout, headers |
| Sweet spot | Event streaming, high throughput, many readers, analytics | Task queues, per-message routing, request/reply |

On Azure: **Event Hubs** speaks the Kafka protocol (point a Kafka client at it); **Service Bus** is the RabbitMQ-style queue.

### Hands-on plan
1. `docker run -d --name kafka -p 9092:9092 apache/kafka:latest` (single-node KRaft).
2. `docker exec -it kafka bash`, then in `/opt/kafka/bin`: `kafka-topics.sh --bootstrap-server localhost:9092 --create --topic orders --partitions 3`.
3. Produce keyed messages: `kafka-console-producer.sh --bootstrap-server localhost:9092 --topic orders --property parse.key=true --property key.separator=:` and type `order42:created`, `order42:paid`.
4. Start two consumers with `--group billing` and watch partitions split; start a third and a fourth (one sits idle).
5. `kafka-consumer-groups.sh --bootstrap-server localhost:9092 --describe --group billing` → see offsets and lag. Reset to earliest and replay.
6. Node (`@confluentinc/kafka-javascript` or `kafkajs`) or Python (`confluent-kafka`): an order service that publishes `OrderPlaced`, and an email consumer that's idempotent (skips ids it already handled).
7. Kill the consumer mid-batch, restart, prove nothing was lost and duplicates were skipped.

## Examples
### 1 · How many partitions?
Peak **60,000 events/s**; one consumer instance handles **5,000/s**. You need at least 60,000 / 5,000 = **12** consumers working in parallel, so at least **12 partitions** (pick 24 to leave room to grow; adding partitions later reshuffles which key goes where).

### 2 · Keep an order's events in order
Swiggy-style events `Created → Paid → Delivered`. Use `order_id` as the key: all three land in the same partition and are consumed in order. Keyed by `restaurant_id` instead, a busy restaurant becomes a **hot partition**.

### 3 · Replay for a new service
A fraud team builds a new service in March. With 7-day retention, its new consumer group starts at `earliest` and processes the last week of payments, without the payment service changing or resending anything.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  P[Order service producer] -- key=order_id --> T
  subgraph T[Topic: orders]
    P0[Partition 0]
    P1[Partition 1]
    P2[Partition 2]
  end
  P0 --> C1[Billing consumer 1]
  P1 --> C1
  P2 --> C2[Billing consumer 2]
  T --> A[Analytics group reads everything]
```

## Trade-offs and when NOT to use it
- Heavy to run yourself (brokers, partitions, monitoring lag); a managed service (Event Hubs, Confluent Cloud) is usually the right call.
- Overkill for a simple task queue with a few hundred jobs/min: a Redis list, RabbitMQ or Service Bus is simpler.
- No global ordering, and per-message routing, delays and priorities are awkward.
- Duplicates happen; every consumer must be idempotent.

## Proof
- [ ] Repo or folder with the hands-on steps above (keyed producer, consumer group demo, lag screenshot, idempotent consumer):

## Free resources
- [Confluent Kafka 101 (free)](https://developer.confluent.io/courses/apache-kafka/events/)
- [Apache Kafka quickstart](https://kafka.apache.org/quickstart)
- [Kafka docs: design (log, replication, delivery semantics)](https://kafka.apache.org/documentation/#design)
- [Azure Event Hubs for Apache Kafka](https://learn.microsoft.com/en-us/azure/event-hubs/azure-event-hubs-apache-kafka-overview)

## Questions I still have


---
[⬅ 24 Redis](../24-redis/) · [🗺 HLD line map](../) · [26 Consistency models ➡](../26-consistency-models/)
