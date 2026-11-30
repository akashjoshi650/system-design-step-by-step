🔵 **HLD line** › 3 · API design › Station 06 of 37 · Course workbook p. 12–15

… ─ [○ 04 Availability & fault tolerance](../04-availability-and-fault-tolerance/) ─ [○ 05 SLA, SLO, SLI](../05-sla-slo-sli/) ─ **● 06 API design: RPC & REST** ─ [○ 07 DNS, load balancing & GSLB](../07-dns-load-balancing-and-gslb/) ─ [○ 08 Message brokers](../08-message-brokers/) ─ …

# 06 · API design: RPC & REST

**Status:** ⬜ Not started  <!-- change to ✅ Done · YYYY-MM-DD, and tick this station in the line map and the main README -->

## What this station covers
API design principles, RPC vs REST, resources, methods and status codes.

## Key takeaway
An API is a contract between the people who build a system and the clients who use it: hide the internals, keep it easy, idempotent, paginated and versioned; use RPC for action-style calls and REST for resource-style CRUD.

## My notes
### API design basics (p. 12)
An **API is a contract** between the engineers who implement the system and the client applications that use it. Once published it is hard to change.

**Categories**
- **Public APIs**: open to any (usually registered) developer.
- **Private / internal APIs**: used only inside the company, between our own services.
- **Partner APIs**: shared with specific business partners under an agreement.

**Best practices**
- **Complete encapsulation**: hide the internal design; clients must not depend on how it is built inside.
- **Easy to use**: one obvious way to do each thing, clear names, no surprises.
- **Idempotent operations**: running an operation again has no extra effect on the result. Needed because clients retry when a response is lost (e.g. "set status = paid" is idempotent; "add ₹100" is not, unless you use an idempotency key).
- **Pagination**: return large results in pages (`?limit=20&offset=40` or a cursor).
- **Asynchronous operations**: for long jobs, return immediately with a job id the client can poll or be notified about.
- **Versioning**: put a version in the API (`/v1/…`) so you can make breaking changes without breaking old clients.

### RPC – Remote Procedure Call (p. 13–14)
- The client calls a method on a remote server **as if it were a local function**; a subroutine runs on the server and the response comes back.
- You describe the methods and data types in an **IDL (Interface Description Language)**, e.g. `debitAccount(UserInfo, amount) -> Response`. A **code-generation tool** creates a **client stub** and a **server stub** from it, and the stubs handle serialising data and the network.
- Frameworks support many languages (e.g. **gRPC** with Protocol Buffers, Thrift).
- **Benefits**: convenient for developers; connection and data-transfer details are hidden; communication failures come back as normal errors/exceptions in your language.
- **Drawbacks**: much **slower** than a local call and **less reliable** (network can fail), and it's easy to forget that because it looks local.
- Good fit: **action/method-centric** APIs, internal service-to-service calls, performance-sensitive traffic.

### REST – Representational State Transfer (p. 15)
A set of **architectural constraints and best practices** for web APIs, centred on **resources**, not methods.

**Key ideas**
- **HATEOAS**: responses include links to what the client can do next, so the interface is discoverable dynamically.
- **Stateless**: every request carries all the info the server needs; the server keeps no client session. Helps scaling and availability.
- **Cacheable**: responses say whether they can be cached (helps performance).
- **Named resources**: each is a **simple resource** (`/users/42`) or a **collection resource** (`/users`).

**Resource best practices**
- Name resources with **nouns**, not verbs (`/orders`, not `/getOrders`).
- Keep collections and simple resources distinct (plural for collections).
- Clear, meaningful names; identifiers that are **unique and URL-friendly**.

**Operations → HTTP methods**

| Operation | HTTP method |
|---|---|
| Create a new resource | **POST** |
| Update an existing resource | **PUT** |
| Delete a resource | **DELETE** |
| Get one resource's state / list a collection | **GET** |

Sometimes you add custom actions (e.g. `POST /orders/7/cancel`).

**REST API, step by step**
1. Identify the **entities**.
2. Map entities to **URIs** (nest sub-resources: `/posts/{id}/comments`).
3. Define each resource's **representation** (JSON/XML fields).
4. Assign **HTTP methods** to the operations on each resource.

## Diagram
```mermaid
sequenceDiagram
  participant C as Client app
  participant CS as Client stub
  participant SS as Server stub
  participant S as Server
  C->>CS: debitAccount(user, amount)
  CS->>SS: serialised request over network
  SS->>S: call method
  S-->>SS: Response
  SS-->>CS: serialised response
  CS-->>C: Response / exception
```

## Trade-offs and when NOT to use it
| | RPC (gRPC) | REST |
|---|---|---|
| Shape | Actions / methods | Resources / CRUD |
| Speed | Fast, binary | Slower, text JSON |
| Browser / public clients | Harder | Easy, universal |
| Caching | Hard | Built into HTTP |

## Proof
- [ ] Code, diagram or write-up (put files in this folder or link a repo):

## Free resources
- [Stripe: idempotency](https://stripe.com/blog/idempotency)
- [Microsoft REST API guidelines](https://github.com/microsoft/api-guidelines)

---
[⬅ 05 SLA, SLO, SLI](../05-sla-slo-sli/) · [🗺 HLD line map](../) · [07 DNS, load balancing & GSLB ➡](../07-dns-load-balancing-and-gslb/)
