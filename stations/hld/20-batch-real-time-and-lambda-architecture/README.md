🔵 **HLD line** › 8 · Big data patterns › Station 20 of 37 · Course workbook p. 37–38

… ─ [○ 18 Event-driven architecture](../18-event-driven-architecture/) ─ [○ 19 Tumbling & session windows](../19-tumbling-and-session-windows/) ─ **● 20 Batch, real-time & Lambda architecture** ─ [○ 21 Discussion forum design](../21-discussion-forum-design/) ─ [○ 22 E-commerce marketplace design](../22-e-commerce-marketplace-design/) ─ …

# 20 · Batch, real-time & Lambda architecture

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Big data processing strategies and the Lambda architecture.

## Key takeaway
Batch processing gives complete, accurate results late; real-time stream processing gives fast but partial results; the Lambda architecture runs both and merges them in a serving layer.

## Picture
![Lambda: a slow exact path + a fast rough path](picture.svg)

## My notes
**Big data**: data too large, too fast or too varied to process on one machine in a normal way (volume, velocity, variety).

### Batch processing (p. 37)
- Store the incoming data stream, then process it in **batches** (Batch 1, Batch 2, … Batch N): every hour, every night, or every N records.
- ✅ Simple, can process **all** the data with complex logic; easy to rerun when there's a bug; high throughput, cheaper.
- ❌ **High latency**: results are only as fresh as the last batch.
- Use for: daily reports, billing, ML training, search index rebuilds. Tools: Hadoop MapReduce, Spark.

### Real-time (stream) processing
- **Data stream → message broker → stream processing job → processed data → query database**. Each event is processed within milliseconds or seconds of arriving.
- ✅ Fresh results: live dashboards, fraud detection, alerts, recommendations.
- ❌ Harder; works on limited windows of recent data (station 19), so complex analysis over all history is difficult.
- Tools: Kafka Streams, Flink, Spark Streaming, Azure Stream Analytics.

### Lambda architecture (p. 38)
Gets the best of both by running two paths over the same input, with three layers:
1. **Batch layer**: stores all raw data (e.g. in a distributed file system) and periodically computes accurate **batch views** over historic data.
2. **Speed layer**: processes new data in real time from the message broker into **real-time views** covering only the data since the last batch.
3. **Serving layer**: answers queries by **merging** historic data (batch views) + recent data (real-time views) → result.

❌ Downside: the same logic is written and maintained twice (batch + stream). The **Kappa architecture** answers this by using only a stream path and replaying the log when you need to reprocess.

## Examples
### 1 · The sale dashboard number
- Batch view (Spark job at midnight, all orders, minus cancellations and returns): **48,210** units of Phone X.
- Speed view (Flink, counting live since midnight): **6,905**.
- Serving layer answers **55,115**. At the next midnight the batch job recomputes the day exactly and the speed counts for that day are thrown away.

### 2 · Pure batch is fine sometimes
Monthly payroll, nightly bank statements, a weekly "top sellers" email. Nobody needs these in seconds, and batch makes them exact and cheap.

### 3 · Pure real-time is needed sometimes
Surge pricing in a ride app, fraud checks on a card swipe, live match scores. A result 6 hours late is worthless here, even if it's exact.

### 4 · Kappa instead of Lambda
Keep only the stream path, with Kafka retaining 30 days of events. When the counting logic changes, start a new stream job that **replays** the log from the beginning, then switch the dashboard to it. One codebase instead of two.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  D((Data)) --> BL[Batch layer: DFS → batch views]
  D --> SL[Speed layer: broker → real-time views]
  BL -- historic data --> SV[Serving layer]
  SL -- recent data --> SV
  SV --> R[Result]
```

## Trade-offs and when NOT to use it
| | Batch | Real-time |
|---|---|---|
| Freshness | Minutes to days | Seconds |
| Accuracy | Complete | Approximate / windowed |
| Complexity | Lower | Higher |

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [DDIA chapters 10–11 (book)](https://dataintensive.net/)

---
[⬅ 19 Tumbling & session windows](../19-tumbling-and-session-windows/) · [🗺 HLD line map](../) · [21 Discussion forum design ➡](../21-discussion-forum-design/)
