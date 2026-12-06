🔵 **HLD line** › 7 · Processing infinite event streams › Station 19 of 39 · Course workbook p. 33–36

… ─ [○ 17 Microservices](../17-microservices/) ─ [○ 18 Event-driven architecture](../18-event-driven-architecture/) ─ **● 19 Tumbling & session windows** ─ [○ 20 Batch, real-time & Lambda architecture](../20-batch-real-time-and-lambda-architecture/) ─ [○ 21 Discussion forum design](../21-discussion-forum-design/) ─ …

# 19 · Tumbling & session windows

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Event-stream processing with tumbling and session window strategies.

## Key takeaway
An infinite event stream must be cut into windows: tumbling (fixed, back-to-back), hopping (fixed, overlapping), sliding (new window per event) and session (per user, closes after inactivity); late events are handled by discarding, a grace period or watermarks.

## Picture
![Four ways to cut a stream into windows](picture.svg)

## My notes
Events from users, devices, clicks or payments arrive **forever** (an unbounded stream). To compute anything (counts, averages, alerts) we must group them into **windows**.

### 1. Tumbling window (p. 33)
- **Fixed size**, **back-to-back**, **no overlap**. Each event is in exactly one window.
- e.g. windows 0–5 s, 5–10 s, 10–15 s; the consumer computes a result when each window closes.
- Use for: "orders per minute", per-hour reports, billing periods.

### 2. Hopping window (p. 34)
- **Fixed size**, but windows **overlap**: a new one starts every *advance interval* (hop), e.g. 10-second windows starting every 2 seconds.
- Each event can belong to **more than one window**.
- Use for: smoother moving metrics ("requests in the last 5 min, updated every minute").

### 3. Sliding window (p. 34)
- **Fixed size**, but the advance interval is **dynamic**: a **new window is created for every new event** (window = the last N seconds before/after that event).
- Each event belongs to many windows.
- Use for: "alert if more than 3 failed logins within 1 minute"; checking a condition right when each event happens.

### 4. Session window (p. 35)
- **No global windows**: each window is per key (e.g. per user).
- **Dynamic size**: it **opens on a specific event** (e.g. user login) and **closes after an inactivity threshold** with no new events (e.g. 30 s idle).
- Use for: user sessions on a website, activity bursts, per-ride analytics.

### Time and late events (p. 36)
**Three timestamps**
- **Event time**: when the event really happened (on the device).
- **Arrival / application time**: when it reached our system.
- **Processing time**: when our stream job processes it.

Networks delay events, so an event can arrive **after its window has closed**. Options:
1. **Discard** late events: simplest, loses some data.
2. **Grace period**: keep the old window open a bit longer after it ends to accept late events.
3. **Watermarking**: track the max event time seen; the **watermark = max event time − allowed delay** (e.g. 1:01 − 10 s = 0:51). A window is only closed when the watermark passes its end (e.g. the window ending at 1:00 stays open until the watermark is past 1:00), so events up to 10 s late still land in the right window.

## Examples
### 1 · Tumbling: UPI transactions per minute
Count transactions per bank in back-to-back 1-minute windows (10:00–10:01, 10:01–10:02…). Each transaction lands in exactly one window, so the dashboard numbers add up to the day's total.

### 2 · Hopping: "orders in the last 5 minutes", updated every minute
A food app checks demand per area to turn on surge fees. Window size 5 min, hop 1 min: each order is counted in 5 overlapping windows, giving a smooth, frequently updated number.

### 3 · Sliding: card fraud rule
"Alert if one card has more than 3 transactions within **any** 60 seconds." A new window is evaluated on every transaction, so 4 swipes at 10:00:10, :25, :40 and :55 trigger an alert even though they'd be split by a fixed 10:00:30 boundary.

### 4 · Session: watch sessions
A session window per user closes after 30 minutes with no activity. Videos at 21:00, 21:20, 21:45, then nothing until 23:00 → one session of 45 minutes, then a new one.

### 5 · A late event
A phone in the metro records a click at 10:00:05 but sends it at 10:02:10, after the 10:00–10:01 window closed.
- **Discard:** simple, slightly wrong counts.
- **Grace period of 3 min:** the window is updated, and results are emitted again.
- **Watermark** ("we've seen all events up to 10:00:55") tells the system when it's safe to close a window.

## Diagram
```mermaid
gantt
  title Tumbling windows (fixed, back-to-back, no overlap)
  dateFormat ss
  axisFormat %S
  section windows
  Window 1 :00, 5s
  Window 2 :05, 5s
  Window 3 :10, 5s
  Active   :15, 5s
```

## Trade-offs and when NOT to use it
- Bigger windows / longer grace periods = more correct results but higher delay and more memory.
- Watermarks trade completeness for latency; pick the allowed delay from how late your events really arrive.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [DDIA chapters 10–11 (book)](https://dataintensive.net/)

---
[⬅ 18 Event-driven architecture](../18-event-driven-architecture/) · [🗺 HLD line map](../) · [20 Batch, real-time & Lambda architecture ➡](../20-batch-real-time-and-lambda-architecture/)
