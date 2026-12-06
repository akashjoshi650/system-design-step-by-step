🔵 **HLD line** › 5 · Data storage at global scale › Station 15 of 39 · Course workbook p. 27

… ─ [○ 13 Indexing, replication & sharding](../13-indexing-replication-and-sharding/) ─ [○ 14 CAP theorem](../14-cap-theorem/) ─ **● 15 Unstructured data storage** ─ [○ 16 Multi-tier architecture](../16-multi-tier-architecture/) ─ [○ 17 Microservices](../17-microservices/) ─ …

# 15 · Unstructured data storage

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
Object storage and distributed file systems for blobs and media.

## Key takeaway
Unstructured data (images, video, logs, backups) goes into blob storage: a distributed file system or, more often, an object store with buckets and cheaper storage tiers for rarely accessed data.

## Picture
![Object storage: buckets, keys, tiers](picture.svg)

## My notes
**Unstructured data**: data that doesn't follow a structure, schema or model: images, audio, video, documents, logs, backups, ML datasets.
**Blob**: **B**inary **L**arge **Ob**ject, i.e. one such file.

Databases are a poor fit: they're built for structured, small records; big blobs make them slow and expensive.

### Solution 1: DFS – Distributed File System
- Files and folders like a normal file system, but spread and replicated over many machines (e.g. HDFS).
- ✅ Familiar folder structure; can modify files in place; good for big data / ML jobs that read files directly.
- ❌ Limited number of files, harder to access over the web.

### Solution 2: Object store (most common)
- Stores files as **objects**; scales to billions of objects and huge sizes. Accessed over HTTP (REST API).
- Each object has:
  - a **unique name / identifier** (key),
  - the **value** (the content itself),
  - **metadata** (type, size, owner, custom tags),
  - an **ACL** (Access Control List: who can read/write it).
- Objects live in **containers / buckets**; it's a flat namespace (the "folders" are just prefixes in the name).
- Objects are usually **immutable**: you replace an object rather than edit it, and versioning keeps old copies.
- Examples: Amazon S3, Google Cloud Storage, Azure Blob Storage, Alibaba OSS.

### Storage tiers / classes
Cloud object stores split storage into tiers: **hot** = high availability and performance but expensive; **archive** = cheap but limited access, slower (minutes to hours to retrieve).

| | Amazon S3 | GCP Storage | Azure Blob | Alibaba OSS |
|---|---|---|---|---|
| Hot | S3 Standard | Standard | Hot tier | Standard |
| Less frequent | Standard-IA | Nearline | – | IA |
| Cold | Glacier Instant Retrieval | Coldline | Cool tier | Archive |
| Archive | Glacier Deep Archive | Archive | Archive tier | Cold Archive |

Move data down the tiers as it gets older (lifecycle rules) to save money.

## Examples
### 1 · Upload a photo without passing it through your servers
1. App asks the backend: "I want to upload trip.jpg".
2. Backend checks the user and returns a **pre-signed URL** for `u42/2026/trip.jpg`, valid 10 minutes.
3. Phone uploads the 3 MB file **directly to the bucket** with that URL.
4. Backend saves the key `u42/2026/trip.jpg` in the photos table (SQL), never the bytes.

Your app servers never carry the heavy bytes, so they stay small.

### 2 · What storage tiers save (illustrative prices)
10 TB of photos. Say hot = ₹2, cool = ₹1, archive = ₹0.2 per GB per month.
- All hot: 10,240 GB × ₹2 = **₹20,480 / month**
- 2 TB hot + 3 TB cool + 5 TB archive = ₹4,096 + ₹3,072 + ₹1,024 = **₹8,192 / month**, 60% less.

A lifecycle rule ("move to cool after 30 days, archive after 1 year") does it automatically. Catch: reading from archive can take hours and costs per GB read.

### 3 · Object store vs distributed file system
- **Object store** (Azure Blob, S3): user uploads, videos, backups, static websites; accessed over HTTP by key.
- **DFS** (HDFS): huge files read in parallel by Spark or Hadoop batch jobs, e.g. a year of click logs.

## Diagram
```mermaid
%%{init: {"flowchart": {"padding": 28}}}%%
flowchart LR
  App[Service] -- PUT/GET over HTTP --> B[(Bucket / container)]
  B --> O1["object: key + content + metadata + ACL"]
  B -. lifecycle .-> Cold[(Cold / archive tier)]
```

## Trade-offs and when NOT to use it
- Object storage is cheap and nearly unlimited but has higher latency than a local disk and no in-place edits.
- Cold tiers are cheap to store but charge for, and are slow at, retrieval.

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Azure Blob Storage intro](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blobs-introduction)

---
[⬅ 14 CAP theorem](../14-cap-theorem/) · [🗺 HLD line map](../) · [16 Multi-tier architecture ➡](../16-multi-tier-architecture/)
