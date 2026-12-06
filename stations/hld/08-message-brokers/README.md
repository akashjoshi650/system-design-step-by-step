🔵 **HLD line** › 4 · Architectural building blocks › Station 08 of 39 · Course workbook p. 18

… ─ [○ 06 API design: RPC & REST](../06-api-design-rpc-and-rest/) ─ [○ 07 DNS, load balancing & GSLB](../07-dns-load-balancing-and-gslb/) ─ **● 08 Message brokers** ─ [○ 09 API gateway](../09-api-gateway/) ─ [○ 10 CDN](../10-cdn/) ─ …

# 08 · Message brokers

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Async communication, decoupling, buffering traffic peaks.

## Key takeaway
A message broker is an internal queue between services that makes communication asynchronous, so the sender doesn't need the receiver to be up right now.

## Picture
![A queue soaks up the spike](picture.svg)

## My notes
**Message broker**: a building block that uses a **queue** to store messages between senders and receivers. It's **used inside our system** and not exposed to outside clients.

### Synchronous vs asynchronous
- With a direct (synchronous) call, both services must be up at the same time and the sender waits for the receiver. If the receiver is down or slow, the sender fails too.
- With a broker the sender puts a message in the queue and moves on (**asynchronous communication**). The receiver processes it when it can, even if it was down when the message was sent.

### Benefits
- **Decoupling**: sender and receiver don't need to know each other's address or be up at the same time.
- **Fault tolerance**: messages wait in the queue while a receiver is down or being redeployed.
- **Buffering traffic spikes**: a sudden burst fills the queue instead of crashing the consumers; consumers work through it at their own pace.
- **Publish / subscribe**: services can **publish** messages to a channel (topic), other services **subscribe** to that channel and **get notified** when a new event is published. One event can reach many consumers (e.g. "order placed" → email, inventory, analytics).
- Patterns built on top: load levelling, competing consumers, retries and dead-letter queues.

Examples: Apache Kafka, RabbitMQ, Azure Service Bus / Event Hubs, Amazon SQS/SNS.

## Examples
### 1 · How big does the queue get?
Tatkal opens: **20,000 bookings/s** arrive for 60 s; the payment step handles **3,000/s**.
- Backlog grows by 17,000/s → after 60 s the queue holds **1,020,000** messages.
- After the rush, it drains at 3,000/s → 1,020,000 / 3,000 = **340 s ≈ 6 minutes**.

Users get "booking received, confirming…" right away instead of an error. Nothing crashed; work just waited.

### 2 · Publish / subscribe: add a feature without touching the sender
A food app like Zomato: the order service publishes `OrderPlaced`. Subscribers: restaurant tablet, rider assignment, invoice email, analytics.
Later the business wants loyalty points: a new **Points service** subscribes to `OrderPlaced`. The order service code doesn't change at all.

### 3 · Duplicates are normal; handle them
Brokers usually deliver **at least once**. The payment consumer charges the card, then crashes before acknowledging the message, so the broker delivers it again.
Fix: before charging, check a `processed_orders` table for the order id; if it's there, just acknowledge. After 5 failed attempts, move the message to a **dead-letter queue** for a human to look at.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  S[Sender app] -- publish --> B[[Message broker queue]]
  B -- deliver when ready --> R1[Receiver A]
  B -- deliver when ready --> R2[Receiver B]
```

## Trade-offs and when NOT to use it
- Adds latency and a new component to run and monitor.
- Harder to debug; you must handle duplicates (at-least-once delivery) and ordering.
- No immediate response to the user, so it fits background work, not "show me my balance now".

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Confluent Kafka 101 (free)](https://developer.confluent.io/courses/apache-kafka/events/)
- [Azure messaging comparison](https://learn.microsoft.com/en-us/azure/service-bus-messaging/compare-messaging-services)

---
[⬅ 07 DNS, load balancing & GSLB](../07-dns-load-balancing-and-gslb/) · [🗺 HLD line map](../) · [09 API gateway ➡](../09-api-gateway/)
