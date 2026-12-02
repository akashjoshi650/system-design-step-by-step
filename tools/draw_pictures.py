"""Draw the explainer picture for each HLD station: stations/hld/<nn-name>/picture.svg

Run:  python tools/draw_pictures.py   (no packages needed), then python tools/build_notes.py
"""
import pathlib
from svgkit import Pic, C, INK, MUTED, LINE

ROOT = pathlib.Path(__file__).resolve().parent.parent / "stations" / "hld"
W = 760
PICS = {}


def pic(folder):
    def deco(fn):
        PICS[folder] = fn
        return fn
    return deco


# ---------------------------------------------------------------- 01 requirements
@pic("01-requirements-and-architectural-drivers")
def p01():
    p = Pic(W, 400, "Three architectural drivers", "Example: a food delivery app like Swiggy")
    cols = [("blue", "Features", "WHAT the system does",
             ["Search restaurants", "Place an order", "Track the rider live", "Pay with UPI / card"]),
            ("orange", "Quality attributes", "HOW WELL it does it",
             ["Search answers in < 300 ms", "99.95% available at dinner", "Handles 10x on IPL nights", "Card data kept secure"]),
            ("purple", "Constraints", "Limits you can't change",
             ["Launch in 4 months", "Team of 6 developers", "Must run on Azure", "RBI data-in-India rule"])]
    for i, (c, t, s, items) in enumerate(cols):
        x = 24 + i * 244
        p.box(x, 74, 228, 56, t, c, s, 15)
        for j, it in enumerate(items):
            p.box(x + 12, 142 + j * 38, 204, 30, it, c, size=12, bold=False, fill="#ffffff")
        p.arrow(x + 114, 300, 380, 336, color=C[c][0])
    p.box(250, 336, 260, 48, "Software architecture", "green", "shaped mostly by the orange + purple", 14)
    return p


# ---------------------------------------------------------------- 02 performance
@pic("02-performance")
def p02():
    p = Pic(W, 400, "Look at percentiles, then find the knee", "Left: 1,000 response times. Right: latency as load grows.")
    # histogram
    x0, y0, bw = 40, 330, 15
    hs = [10, 40, 95, 150, 170, 150, 120, 90, 65, 45, 32, 22, 16, 12, 9, 7, 5, 4, 3, 2, 2]
    for i, h in enumerate(hs):
        col = "#c9dcf5" if i < 13 else ("#f6cf9e" if i < 17 else "#f2b4ad")
        p.rect(x0 + i * bw, y0 - h * 1.35, bw - 2, h * 1.35, col)
    p.line(x0 - 4, y0, x0 + 21 * bw + 6, y0, MUTED)
    p.text(x0 + 160, y0 + 18, "response time (ms) →", 11, MUTED)
    for lbl, i, c in [("avg 180", 6.1, "#56677d"), ("p50 150", 4.6, "#1f5fbf"), ("p95 420", 15.2, "#c2620a"), ("p99 800", 19.2, "#c0392b")]:
        x = x0 + i * bw
        p.line(x, 92, x, y0, c, 1.4, dashed=True)
    p.text(x0 + 4.6 * bw - 4, 88, "p50 150", 11, "#1f5fbf", "end", 600)
    p.text(x0 + 6.1 * bw + 4, 104, "avg 180", 11, "#56677d", "start", 600)
    p.text(x0 + 15.2 * bw - 4, 88, "p95 420", 11, "#c2620a", "end", 600)
    p.text(x0 + 19.2 * bw + 4, 120, "p99 800", 11, "#c0392b", "start", 600)
    p.text(x0 + 170, 362, "The average hides the slow tail: 1 in 100", 11.5, INK)
    p.text(x0 + 170, 378, "users waits 800 ms or more.", 11.5, INK)
    # latency vs load curve
    gx, gy, gw, gh = 430, 92, 300, 238
    p.line(gx, gy + gh, gx + gw, gy + gh, MUTED)
    p.line(gx, gy, gx, gy + gh, MUTED)
    p.text(gx + gw / 2, gy + gh + 18, "load (requests / second) →", 11, MUTED)
    p.text(gx - 10, gy + gh / 2, "p99", 11, MUTED, "end")
    p.path(f"M{gx},{gy + gh - 30} C{gx + 120},{gy + gh - 34} {gx + 170},{gy + gh - 50} {gx + 200},{gy + gh - 80} "
           f"S{gx + 250},{gy + 40} {gx + 270},{gy}", "#1f5fbf", 2.6)
    p.circle(gx + 200, gy + gh - 80, 6, "red", solid=True)
    p.text(gx + 190, gy + gh - 98, "knee ≈ 2,000 rps", 12, "#c0392b", "end", 700)
    p.text(gx + 190, gy + gh - 82, "queues start to grow", 11, MUTED, "end")
    p.rect(gx + 1, gy, 199, gh - 1, "#1f8a5b", op=0.06)
    p.text(gx + 90, gy + 30, "safe zone", 12, "#1f8a5b", weight=600)
    p.text(gx + 90, gy + 46, "run here", 11, MUTED)
    p.text(gx + gw / 2, 378, "Response time = waiting (queue) + processing.", 11.5, INK)
    return p


# ---------------------------------------------------------------- 03 scalability
@pic("03-scalability")
def p03():
    p = Pic(W, 380, "Three ways to scale", "Black Friday sale: traffic goes from 1,000 to 10,000 requests per second")
    # vertical
    p.box(24, 74, 230, 34, "Scale UP (vertical)", "blue", size=14)
    p.box(44, 232, 50, 60, "4 CPU", "grey", size=11)
    p.arrow(100, 262, 134, 262, color=C["blue"][0])
    p.box(140, 132, 94, 160, "64 CPU\n512 GB", "blue", size=12)
    p.text(139, 316, "Easy: no code change", 11.5, C["green"][0])
    p.text(139, 332, "Limit: biggest machine,", 11.5, C["red"][0])
    p.text(139, 347, "one point of failure", 11.5, C["red"][0])
    # horizontal
    x = 276
    p.box(x, 74, 230, 34, "Scale OUT (horizontal)", "orange", size=14)
    p.box(x + 65, 126, 100, 34, "Load balancer", "orange", size=12)
    for i in range(5):
        bx = x + 6 + i * 45
        p.box(bx, 222, 38, 60, f"S{i + 1}", "grey" if i < 2 else "orange", size=11, dashed=i >= 2)
        p.arrow(x + 115, 160, bx + 19, 220)
    p.text(x + 115, 300, "added for the sale ↑ (S3–S5)", 11, MUTED)
    p.text(x + 115, 316, "No upper limit, survives failures", 11.5, C["green"][0])
    p.text(x + 115, 332, "Needs stateless servers", 11.5, C["red"][0])
    p.text(x + 115, 347, "and a load balancer", 11.5, C["red"][0])
    # team
    x = 528
    p.box(x, 74, 208, 34, "Scale the TEAM", "purple", size=14)
    for i, (t, c) in enumerate([("Search team", "purple"), ("Cart team", "purple"), ("Payments team", "purple")]):
        p.box(x + 14, 128 + i * 52, 180, 40, t, c, "own code · own deploys", 12, fill="#ffffff")
    p.text(x + 104, 316, "More developers ship more", 11.5, C["green"][0])
    p.text(x + 104, 332, "only if they don't step", 11.5, C["red"][0])
    p.text(x + 104, 347, "on each other's code", 11.5, C["red"][0])
    return p


# ---------------------------------------------------------------- 04 availability
@pic("04-availability-and-fault-tolerance")
def p04():
    p = Pic(W, 400, "What the nines allow", "Allowed downtime per year, and how MTBF and MTTR set availability")
    rows = [("99%", "two nines", "3.65 days", 1.0), ("99.9%", "three nines", "8.77 hours", 0.10),
            ("99.99%", "four nines", "52.6 minutes", 0.0100), ("99.999%", "five nines", "5.26 minutes", 0.0010)]
    for i, (a, n, d, f) in enumerate(rows):
        y = 78 + i * 46
        p.text(40, y + 22, a, 16, INK, "start", 700)
        p.text(118, y + 22, n, 11.5, MUTED, "start")
        p.rect(214, y + 6, 340, 24, "#eef2f6", r=5)
        p.rect(214, y + 6, max(340 * f, 3), 24, ["#c0392b", "#e67e22", "#1f8a5b", "#1f5fbf"][i], r=5)
        p.text(570, y + 23, d, 14, INK, "start", 700)
    p.text(214, 270, "bar = downtime per year, relative to 99%", 11, MUTED, "start", italic=True)
    # timeline
    y = 306
    p.text(40, y - 6, "Timeline:", 12, INK, "start", 700)
    segs = [(40, 220, 1), (220, 262, 0), (262, 470, 1), (470, 512, 0), (512, 720, 1)]
    for a, b, up in segs:
        p.rect(a, y + 4, b - a, 26, "#ddf2e7" if up else "#fbe3e0", "#1f8a5b" if up else "#c0392b", 3)
        p.text((a + b) / 2, y + 22, "UP" if up else "✗", 11, "#1f8a5b" if up else "#c0392b", weight=600)
    p.arrow(40, y + 44, 220, y + 44, both=True, color=C["green"][0])
    p.text(130, y + 60, "MTBF (time between failures)", 11, C["green"][0])
    p.arrow(220, y + 44, 262, y + 44, both=True, color=C["red"][0])
    p.text(241, y + 60, "MTTR", 11, C["red"][0], weight=700)
    p.text(241, y + 74, "(time to repair)", 10, C["red"][0])
    p.text(720, y + 60, "Availability = MTBF / (MTBF + MTTR)", 12, INK, "end", 700)
    return p


# ---------------------------------------------------------------- 05 SLA SLO SLI
@pic("05-sla-slo-sli")
def p05():
    p = Pic(W, 390, "SLA ⊃ SLO ⊃ SLI", "Example: a payments API for one month (30 days = 43,200 minutes)")
    p.box(24, 72, 420, 300, "", "purple", r=14)
    p.text(40, 96, "SLA: the contract with customers", 14, C["purple"][0], "start", 700)
    p.text(40, 114, "\"99.9% uptime, or we refund 10% of the bill\"", 12, INK, "start")
    p.box(48, 132, 372, 220, "", "blue", r=12)
    p.text(64, 156, "SLO: our internal target (stricter)", 14, C["blue"][0], "start", 700)
    p.text(64, 174, "99.95% of requests succeed in < 500 ms", 12, INK, "start")
    p.box(72, 192, 324, 140, "", "green", r=10)
    p.text(88, 216, "SLI: what we actually measured", 14, C["green"][0], "start", 700)
    p.text(88, 236, "good requests / all requests", 12, INK, "start", mono=True)
    p.text(88, 262, "= 9,996,500 / 10,000,000", 12, INK, "start", mono=True)
    p.text(88, 292, "= 99.965%  ✓ inside SLO", 15, C["green"][0], "start", 700)
    p.text(88, 316, "and the SLA", 12, MUTED, "start")
    # error budget
    x = 470
    p.text(x, 96, "Error budget (from the SLO)", 14, INK, "start", 700)
    p.text(x, 116, "0.05% of 43,200 min = 21.6 minutes", 12, MUTED, "start")
    p.rect(x, 134, 266, 30, "#eef2f6", r=6)
    p.rect(x, 134, 266 * 0.7, 30, "#f6cf9e", r=6)
    p.text(x + 93, 154, "used 15 min", 12, INK, weight=600)
    p.text(x + 226, 154, "6.6 left", 12, INK, weight=600)
    p.text(x, 196, "Budget left → ship new features", 12, C["green"][0], "start", 600)
    p.text(x, 216, "Budget gone → freeze releases,", 12, C["red"][0], "start", 600)
    p.text(x, 232, "fix reliability first", 12, C["red"][0], "start", 600)
    p.text(x, 276, "Why SLO is stricter than SLA:", 12, INK, "start", 700)
    p.text(x, 294, "we notice and fix problems before", 12, MUTED, "start")
    p.text(x, 310, "the customer contract is broken.", 12, MUTED, "start")
    return p


# ---------------------------------------------------------------- 06 RPC vs REST
@pic("06-api-design-rpc-and-rest")
def p06():
    p = Pic(W, 400, "Same bank app, two API styles", "RPC names actions. REST names resources and uses HTTP verbs.")
    for i, (c, t, s, rows) in enumerate([
        ("orange", "RPC (gRPC, Thrift)", "call a function on another machine",
         [("debitAccount(acc, 500)", ""), ("getBalance(acc)", ""), ("transferMoney(a, b, 500)", ""), ("blockCard(cardId)", "")]),
        ("blue", "REST (HTTP + JSON)", "act on resources with HTTP methods",
         [("GET", "/accounts/42"), ("GET", "/accounts/42/transactions?page=2"), ("POST", "/transfers"),
          ("PATCH", "/cards/7  {\"status\":\"blocked\"}")])]):
        x = 24 + i * 368
        p.box(x, 72, 344, 52, t, c, s, 15)
        for j, (a, b) in enumerate(rows):
            y = 138 + j * 40
            p.rect(x, y, 344, 32, "#ffffff", C[c][0], 6)
            if b:
                p.text(x + 12, y + 21, a, 12, C[c][0], "start", 700, mono=True)
                p.text(x + 66, y + 21, b, 12, INK, "start", mono=True)
            else:
                p.text(x + 12, y + 21, a, 12, INK, "start", mono=True)
    p.text(196, 322, "Good for: service-to-service calls,", 12, INK)
    p.text(196, 338, "fast binary messages, actions", 12, INK)
    p.text(564, 322, "Good for: public APIs, CRUD on data,", 12, INK)
    p.text(564, 338, "caching GETs, any HTTP client", 12, INK)
    p.text(W / 2, 374, "Both: version the API (/v1/), paginate long lists, make retries safe (idempotent).", 12, MUTED)
    return p


# ---------------------------------------------------------------- 07 LB and GSLB
@pic("07-dns-load-balancing-and-gslb")
def p07():
    p = Pic(W, 400, "From a domain name to one server", "GSLB picks the data centre, the load balancer picks the server")
    p.box(24, 160, 104, 60, "User in\nMumbai", "grey", size=12)
    p.box(176, 74, 160, 60, "DNS + GSLB", "purple", "\"closest healthy DC?\"", 13)
    p.arrow(80, 160, 190, 134, color=C["purple"][0])
    p.text(110, 136, "① lookup", 11, C["purple"][0], weight=600)
    p.arrow(230, 134, 120, 160, color=C["purple"][0], dashed=True)
    p.text(226, 162, "② IP of Mumbai DC", 11, C["purple"][0], "start", 600)
    p.box(380, 74, 356, 180, "", "blue", r=12)
    p.text(396, 96, "Mumbai data centre  ✓ healthy, 8 ms", 13, C["blue"][0], "start", 700)
    p.box(396, 136, 110, 46, "Load\nbalancer", "blue", size=12)
    for i in range(3):
        p.box(600, 108 + i * 40, 116, 30, f"Server {i + 1}", "grey", size=12)
        p.arrow(506, 159, 598, 123 + i * 40)
    p.arrow(128, 200, 394, 166, color=C["blue"][0])
    p.text(200, 214, "③ HTTPS request", 11, C["blue"][0], "start", 600)
    p.text(396, 240, "round robin: req1→S1, req2→S2, req3→S3, req4→S1…", 11, MUTED, "start")
    p.box(380, 270, 356, 70, "", "grey", r=12, dashed=True)
    p.text(396, 294, "Chennai data centre  ✗ down for maintenance", 13, C["red"][0], "start", 700)
    p.text(396, 316, "GSLB health checks fail, so it gets no traffic", 12, MUTED, "start")
    p.text(24, 372, "Algorithms: round robin · weighted · least connections · hash of user IP (sticky).", 12, INK, "start")
    return p


# ---------------------------------------------------------------- 08 message brokers
@pic("08-message-brokers")
def p08():
    p = Pic(W, 400, "A queue soaks up the spike", "IRCTC Tatkal at 10:00: bookings arrive far faster than the payment step can confirm them")
    gx, gy, gw, gh = 50, 92, 400, 220
    p.line(gx, gy + gh, gx + gw, gy + gh, MUTED)
    p.line(gx, gy, gx, gy + gh, MUTED)
    p.text(gx + gw / 2, gy + gh + 18, "time: 09:59 → 10:10", 11, MUTED)
    p.text(gx - 8, gy + 10, "req/s", 11, MUTED, "end")
    p.path(f"M{gx + 63},{gy + 150} L{gx + 72},{gy + 10} L{gx + 130},{gy + 20} L{gx + 170},{gy + 120} L{gx + 202.7},{gy + 150} Z",
           "none", 0, fill="#fdeedd")
    p.path(f"M{gx},{gy + 200} L{gx + 60},{gy + 198} L{gx + 72},{gy + 10} L{gx + 130},{gy + 20} L{gx + 170},{gy + 120} "
           f"L{gx + 230},{gy + 175} L{gx + 300},{gy + 196} L{gx + gw},{gy + 200}", "#c2620a", 2.4)
    p.line(gx, gy + 150, gx + gw, gy + 150, "#1f5fbf", 2.4)
    p.text(gx + 340, gy + 142, "consumers: 3,000/s", 12, "#1f5fbf", weight=700)
    p.text(gx + 132, gy + 6, "arrivals: 20,000/s", 12, "#c2620a", "start", 700)
    p.text(gx + 118, gy + 80, "waits in", 12, INK, weight=600)
    p.text(gx + 118, gy + 96, "the queue", 12, INK, weight=600)
    p.text(gx + 300, gy + 176, "then the queue drains", 11, MUTED)
    x = 486
    p.box(x, 80, 250, 120, "", "red", r=10)
    p.text(x + 14, 102, "Without a broker (sync)", 13, C["red"][0], "start", 700)
    for i, t in enumerate(["Booking calls Payment directly", "Payment overloaded → timeouts", "Users see errors, retry,", "and make it worse"]):
        p.text(x + 14, 124 + i * 18, t, 12, INK, "start")
    p.box(x, 214, 250, 120, "", "green", r=10)
    p.text(x + 14, 236, "With a broker (async)", 13, C["green"][0], "start", 700)
    for i, t in enumerate(["Booking writes a message, replies", "\"request received\" at once", "Payment works through the queue", "at its own safe pace"]):
        p.text(x + 14, 258 + i * 18, t, 12, INK, "start")
    p.text(W / 2, 376, "Senders and receivers never need to be up at the same time.", 12, MUTED)
    return p

# ---------------------------------------------------------------- 09 API gateway
@pic("09-api-gateway")
def p09():
    p = Pic(W, 400, "Without vs with an API gateway", "A video app like YouTube: the phone needs data from many services")
    svcs = ["Users", "Videos", "Comments", "Recommend", "Billing"]
    p.text(190, 86, "Without: the app calls every service", 13, C["red"][0], weight=700)
    p.box(24, 190, 90, 56, "Mobile\napp", "grey", size=12)
    for i, t in enumerate(svcs):
        y = 104 + i * 50
        p.box(256, y, 110, 34, t, "grey", size=12)
        p.arrow(114, 218, 254, y + 17, color=C["red"][0])
    p.text(190, 372, "5 addresses, 5 auth checks, 5 round trips on 4G", 11.5, C["red"][0])
    p.line(392, 80, 392, 380, LINE)
    x = 410
    p.text(x + 165, 86, "With: one entry point", 13, C["green"][0], weight=700)
    p.box(x, 190, 80, 56, "Mobile\napp", "grey", size=12)
    p.box(x + 104, 104, 116, 248, "", "orange", r=10)
    p.text(x + 162, 126, "API gateway", 13, C["orange"][0], weight=700)
    for i, t in enumerate(["auth (JWT)", "rate limit", "routing", "cache", "REST→gRPC", "logs/metrics"]):
        p.pill(x + 114, 140 + i * 34, t, "orange", 10.5)
    p.arrow(x + 80, 218, x + 102, 218, color=C["green"][0])
    for i, t in enumerate(svcs):
        y = 104 + i * 50
        p.box(x + 250, y, 96, 34, t, "grey", size=12)
        p.arrow(x + 220, 228, x + 248, y + 17)
    p.text(x + 165, 372, "1 address, 1 call; no business logic in it", 11.5, C["green"][0])
    return p


# ---------------------------------------------------------------- 10 CDN
@pic("10-cdn")
def p10():
    p = Pic(W, 380, "A CDN puts copies near the user", "Hotstar streaming an IPL highlight to a viewer in Chennai; origin servers in Mumbai")
    p.box(24, 150, 110, 56, "Viewer in\nChennai", "grey", size=12)
    p.box(300, 90, 170, 70, "CDN edge Chennai", "teal", "copy of video + images", 13)
    p.box(560, 196, 176, 66, "Origin (Mumbai)", "blue", "the real servers", 13)
    p.arrow(134, 170, 298, 132, color=C["teal"][0], both=True)
    p.text(210, 136, "HIT: 8 ms", 13, C["teal"][0], weight=700)
    p.arrow(470, 140, 600, 194, color=C["blue"][0], dashed=True)
    p.text(500, 136, "MISS: fetch once,", 11.5, C["blue"][0], "start", 600)
    p.text(500, 152, "keep for TTL", 11.5, C["blue"][0], "start", 600)
    p.arrow(134, 196, 558, 236, color=C["red"][0], dashed=True)
    p.text(320, 248, "without a CDN: every viewer → origin, 45 ms + origin load", 11.5, C["red"][0])
    p.box(24, 300, 330, 60, "", "grey", r=10)
    p.text(36, 322, "PULL: edge fetches on the first request", 12, INK, "start", 700)
    p.text(36, 342, "good for long-tail content (old videos)", 11.5, MUTED, "start")
    p.box(370, 300, 366, 60, "", "grey", r=10)
    p.text(382, 322, "PUSH: publish to edges before the rush", 12, INK, "start", 700)
    p.text(382, 342, "good for the final-over highlight at 11 pm", 11.5, MUTED, "start")
    return p


# ---------------------------------------------------------------- 11 relational / ACID
@pic("11-relational-databases-and-acid")
def p11():
    p = Pic(W, 400, "Tables, keys and one ACID transaction", "UPI transfer of ₹500 from Asha to Ravi")
    def table(x, y, name, cols, rows, hl=None):
        cw = 84
        p.text(x, y - 8, name, 13, INK, "start", 700)
        for j, c in enumerate(cols):
            p.rect(x + j * cw, y, cw, 24, "#e3edfb", "#1f5fbf")
            p.text(x + j * cw + 8, y + 16, c, 11, C["blue"][0], "start", 700, mono=True)
        for i, r in enumerate(rows):
            for j, v in enumerate(r):
                fill = "#fdeedd" if hl and (i, j) in hl else "#ffffff"
                p.rect(x + j * cw, y + 24 + i * 24, cw, 24, fill, LINE)
                p.text(x + j * cw + 8, y + 40 + i * 24, v, 11, INK, "start", mono=True)
    table(24, 92, "accounts", ["id (PK)", "owner", "balance"], [["1", "Asha", "2000→1500"], ["2", "Ravi", "300→800"]], {(0, 2), (1, 2)})
    table(24, 210, "transfers", ["id (PK)", "from (FK)", "to (FK)"], [["901", "1", "2"]])
    p.path("M150,272 C150,300 10,300 10,200 C10,140 14,128 22,128", C["blue"][0], dashed=True, arrow=True)
    p.text(160, 300, "transfers.from → accounts.id (foreign key)", 10.5, C["blue"][0], "start")
    x = 300
    p.box(x, 80, 436, 146, "", "green", r=10)
    p.text(x + 14, 102, "One transaction", 13, C["green"][0], "start", 700)
    for i, t in enumerate(["BEGIN;", "UPDATE accounts SET balance = balance - 500 WHERE id = 1;",
                           "UPDATE accounts SET balance = balance + 500 WHERE id = 2;",
                           "INSERT INTO transfers VALUES (901, 1, 2);", "COMMIT;  -- or ROLLBACK if anything fails"]):
        p.text(x + 14, 126 + i * 20, t, 11, INK, "start", mono=True)
    acid = [("A", "Atomic", "both updates or neither"), ("C", "Consistent", "balance never < 0 (rule)"),
            ("I", "Isolated", "others never see ₹500 vanish"), ("D", "Durable", "after COMMIT, survives a crash")]
    for i, (l, t, d) in enumerate(acid):
        xx, yy = x + (i % 2) * 220, 244 + (i // 2) * 60
        p.circle(xx + 18, yy + 22, 16, "orange", l, 14, solid=True)
        p.text(xx + 42, yy + 18, t, 12.5, INK, "start", 700)
        p.text(xx + 42, yy + 35, d, 11.5, MUTED, "start")
    p.text(24, 374, "Schema first: every row has the same columns and types.", 12, MUTED, "start")
    return p


# ---------------------------------------------------------------- 12 NoSQL
@pic("12-non-relational-databases")
def p12():
    p = Pic(W, 380, "Three NoSQL shapes for three jobs", "Same e-commerce site, different data, different stores")
    # key value
    x = 24
    p.box(x, 72, 226, 40, "Key / value", "orange", "Redis, DynamoDB", 13)
    for i, (k, v) in enumerate([("session:8f2a", "{user: 42}"), ("cart:42", "[sku1, sku9]"), ("otp:98xxxx", "4821 (60 s)")]):
        y = 130 + i * 40
        p.rect(x, y, 104, 30, "#fdeedd", C["orange"][0], 5)
        p.text(x + 8, y + 19, k, 10.5, INK, "start", mono=True)
        p.arrow(x + 106, y + 15, x + 120, y + 15)
        p.rect(x + 122, y, 104, 30, "#ffffff", LINE, 5)
        p.text(x + 130, y + 19, v, 10.5, INK, "start", mono=True)
    p.text(x + 113, 268, "lookup by key in ~1 ms", 11.5, INK)
    p.text(x + 113, 284, "sessions, carts, OTPs", 11.5, MUTED)
    # document
    x = 268
    p.box(x, 72, 226, 40, "Document", "blue", "MongoDB, Cosmos DB", 13)
    p.rect(x, 124, 226, 128, "#ffffff", C["blue"][0], 6)
    for i, t in enumerate(['{ "sku": "PHN-128",', '  "name": "Phone 128GB",', '  "specs": { "ram": "8GB",', '             "5g": true },',
                           '  "colours": ["black","blue"] }']):
        p.text(x + 10, 146 + i * 21, t, 10.5, INK, "start", mono=True)
    p.text(x + 113, 268, "each product has its own fields", 11.5, INK)
    p.text(x + 113, 284, "catalogue, user profiles", 11.5, MUTED)
    # graph
    x = 512
    p.box(x, 72, 224, 40, "Graph", "purple", "Neo4j, Neptune", 13)
    nodes = {"Asha": (x + 40, 150), "Ravi": (x + 180, 150), "Phone": (x + 110, 230), "Case": (x + 196, 232)}
    for a, b, t in [("Asha", "Ravi", "follows"), ("Asha", "Phone", "bought"), ("Ravi", "Phone", "viewed"), ("Phone", "Case", "")]:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        p.line(x1, y1, x2, y2, C["purple"][0], 1.4)
        p.text((x1 + x2) / 2, (y1 + y2) / 2 - 4, t, 10, MUTED)
    for n, (cx, cy) in nodes.items():
        p.circle(cx, cy, 22, "purple", n, 10.5)
    p.text(x + 112, 284, "\"people who bought this…\"", 11.5, INK)
    p.box(24, 308, 712, 50, "Trade: easy to scale and flexible, but no JOINs and weaker multi-row transactions than SQL", "grey", size=12.5, bold=False)
    return p


# ---------------------------------------------------------------- 13 index / replication / sharding
@pic("13-indexing-replication-and-sharding")
def p13():
    p = Pic(W, 400, "Index, replicate, shard", "Orders table of an app with 100 million orders")
    # index
    x = 24
    p.box(x, 72, 224, 40, "1  Index", "blue", "faster reads", 13)
    p.text(x, 134, "WHERE user_id = 42", 11, INK, "start", 600, mono=True)
    p.text(x, 156, "No index: scan 100 M rows", 11.5, C["red"][0], "start", 600)
    for i in range(14):
        p.rect(x + i * 16, 164, 13, 10, "#f2b4ad", r=2)
    p.text(x, 196, "B-tree index: ~27 steps", 11.5, C["green"][0], "start", 600)
    p.circle(x + 112, 216, 9, "green")
    for dx in (-60, 0, 60):
        p.line(x + 112, 225, x + 112 + dx, 248, C["green"][0])
        p.circle(x + 112 + dx, 254, 7, "green")
    p.text(x + 112, 290, "costs: extra disk, slower writes", 11.5, MUTED)
    # replication
    x = 268
    p.box(x, 72, 224, 40, "2  Replicate", "green", "availability + read scale", 13)
    p.db(x + 72, 128, 80, 56, "Leader", "green", "writes")
    for i in range(3):
        fx = x + i * 80
        p.db(fx + 4, 218, 68, 50, f"Copy {i + 1}", "grey", "reads", 11)
        p.arrow(x + 112, 186, fx + 38, 216, color=C["green"][0])
    p.text(x + 112, 290, "leader dies → a copy takes over", 11.5, MUTED)
    # sharding
    x = 512
    p.box(x, 72, 224, 40, "3  Shard", "orange", "split data to grow", 13)
    p.box(x + 42, 128, 140, 34, "hash(user_id) % 3", "orange", size=11.5)
    for i, t in enumerate(["users 0", "users 1", "users 2"]):
        fx = x + i * 76
        p.db(fx + 2, 210, 70, 56, f"Shard {i}", "orange", t, 11)
        p.arrow(x + 112, 162, fx + 37, 208, color=C["orange"][0])
    p.text(x + 112, 290, "each shard: ⅓ of data and load", 11.5, MUTED)
    p.box(24, 316, 712, 60, "", "grey", r=10)
    p.text(40, 340, "Real systems do all three:", 12.5, INK, "start", 700)
    p.text(40, 360, "every shard has its own leader + copies, and indexes on the columns you query.", 12, MUTED, "start")
    return p


# ---------------------------------------------------------------- 14 CAP
@pic("14-cap-theorem")
def p14():
    p = Pic(W, 400, "During a network partition, pick C or A", "A like-counter on 3 replicas; the cable to replica 3 is cut")
    p.db(40, 100, 90, 60, "R1 = 8", "green")
    p.db(40, 200, 90, 60, "R2 = 8", "green")
    p.db(300, 150, 90, 60, "R3 = 6", "red")
    p.line(85, 160, 85, 200, C["green"][0], 2)
    p.path("M130,140 L215,170", C["green"][0], 2)
    p.path("M215,190 L300,182", C["green"][0], 2)
    p.text(215, 186, "✂", 24, C["red"][0])
    p.text(215, 214, "partition", 11.5, C["red"][0], weight=600)
    p.box(450, 160, 110, 40, "Read likes", "grey", size=12)
    p.arrow(450, 180, 392, 180)
    p.box(560, 74, 176, 80, "", "blue", r=10)
    p.text(574, 96, "CP: refuse", 13, C["blue"][0], "start", 700)
    p.text(574, 116, "\"error, try again\"", 12, INK, "start")
    p.text(574, 136, "never shows a wrong value", 11, MUTED, "start")
    p.box(560, 206, 176, 80, "", "orange", r=10)
    p.text(574, 228, "AP: answer anyway", 13, C["orange"][0], "start", 700)
    p.text(574, 248, "\"6 likes\" (stale)", 12, INK, "start")
    p.text(574, 268, "fixed when cable is back", 11, MUTED, "start")
    p.arrow(560, 172, 610, 156, color=C["blue"][0])
    p.arrow(560, 188, 610, 204, color=C["orange"][0])
    p.box(24, 300, 350, 76, "", "blue", r=10, dashed=True)
    p.text(38, 322, "Choose CP for:", 12.5, C["blue"][0], "start", 700)
    p.text(38, 342, "bank balance, seat booking, stock count", 12, INK, "start")
    p.text(38, 362, "(e.g. HBase, MongoDB majority, etcd)", 11, MUTED, "start")
    p.box(386, 300, 350, 76, "", "orange", r=10, dashed=True)
    p.text(400, 322, "Choose AP for:", 12.5, C["orange"][0], "start", 700)
    p.text(400, 342, "likes, views, feeds, shopping cart", 12, INK, "start")
    p.text(400, 362, "(e.g. Cassandra, DynamoDB, CouchDB)", 11, MUTED, "start")
    return p


# ---------------------------------------------------------------- 15 blob storage
@pic("15-unstructured-data-storage")
def p15():
    p = Pic(W, 390, "Object storage: buckets, keys, tiers", "A photo-sharing app storing user uploads")
    p.box(24, 76, 120, 50, "App", "grey", "PUT / GET (HTTPS)", 13)
    p.arrow(144, 101, 196, 101, color=C["blue"][0], both=True)
    p.box(198, 70, 316, 196, "", "blue", r=12)
    p.text(214, 94, "bucket: user-photos", 13, C["blue"][0], "start", 700, mono=True)
    objs = [("u42/2026/trip.jpg", "3.1 MB"), ("u42/2026/dosa.jpg", "2.4 MB"), ("u77/profile.png", "180 KB")]
    for i, (k, sz) in enumerate(objs):
        y = 108 + i * 40
        p.rect(214, y, 284, 32, "#ffffff", LINE, 6)
        p.text(224, y + 20, k, 11, INK, "start", mono=True)
        p.text(488, y + 20, sz, 11, MUTED, "end")
    p.text(214, 250, "object = key + bytes + metadata + access rules", 11, MUTED, "start")
    p.box(540, 70, 196, 196, "", "grey", r=12)
    p.text(552, 94, "Metadata of trip.jpg", 12, INK, "start", 700)
    for i, t in enumerate(["content-type: image/jpeg", "owner: u42", "camera: Pixel 8", "created: 2026-11-02", "acl: friends-only"]):
        p.text(552, 120 + i * 24, t, 10.5, INK, "start", mono=True)
    tiers = [("Hot", "opened daily", "₹₹₹ store · fast", "orange"), ("Cool", "not opened 30 days", "₹₹ · ms", "blue"),
             ("Archive", "older than 1 year", "₹ · hours to read", "grey")]
    for i, (t, w, c, col) in enumerate(tiers):
        x = 24 + i * 244
        p.box(x, 290, 220, 70, t, col, w + "\n" + c, 13)
        if i < 2:
            p.arrow(x + 220, 325, x + 242, 325)
    p.text(W / 2, 380, "Lifecycle rules move objects to cheaper tiers automatically.", 11.5, MUTED)
    return p

# ---------------------------------------------------------------- 16 multi-tier
@pic("16-multi-tier-architecture")
def p16():
    p = Pic(W, 400, "Three tiers, one request", "A college results portal: student checks marks")
    tiers = [("Presentation tier", "what the user sees", "blue", ["Web page", "Android app", "Admin panel"]),
             ("Application tier", "business logic", "orange", ["Login + roles", "Calculate CGPA", "Generate PDF"]),
             ("Data tier", "stores and serves data", "green", ["PostgreSQL", "Blob: mark-sheets", "Redis cache"])]
    for i, (t, sub, c, items) in enumerate(tiers):
        y = 76 + i * 102
        p.box(24, y, 520, 84, "", c, r=12)
        p.text(40, y + 24, t, 14, C[c][0], "start", 700)
        p.text(40, y + 42, sub, 11.5, MUTED, "start")
        for j, it in enumerate(items):
            p.box(186 + j * 118, y + 26, 108, 36, it, c, size=11.5, bold=False, fill="#ffffff")
        if i < 2:
            p.arrow(284, y + 84, 284, y + 100, color=INK)
            p.arrow(424, y + 100, 424, y + 84, color=INK)
    x = 566
    p.text(x, 96, "One request:", 13, INK, "start", 700)
    steps = ["App sends GET /results/2026", "Logic checks the student's", "token, then asks the DB", "DB returns 8 rows of marks",
             "Logic computes CGPA = 8.4", "App renders the result card"]
    for i, t in enumerate(steps):
        p.text(x, 122 + i * 24, t, 11.5, INK, "start")
    p.text(x, 286, "Each tier scales on its", 11.5, C["green"][0], "start", 600)
    p.text(x, 302, "own: add more logic servers", 11.5, C["green"][0], "start", 600)
    p.text(x, 318, "behind a load balancer.", 11.5, C["green"][0], "start", 600)
    p.text(x, 344, "Catch: the logic tier is", 11.5, C["red"][0], "start", 600)
    p.text(x, 360, "still one big codebase.", 11.5, C["red"][0], "start", 600)
    return p


# ---------------------------------------------------------------- 17 microservices
@pic("17-microservices")
def p17():
    p = Pic(W, 400, "Monolith vs microservices", "A dating app: the same four capabilities, two ways to deploy them")
    p.box(24, 76, 300, 220, "", "grey", r=12)
    p.text(40, 100, "Monolith: one deployable", 13.5, INK, "start", 700)
    for i, t in enumerate(["Images", "Profiles", "Matching", "Billing"]):
        p.box(40 + (i % 2) * 138, 116 + (i // 2) * 56, 128, 44, t, "grey", size=12, fill="#ffffff")
    p.db(110, 232, 120, 52, "One shared DB", "grey", size=11.5)
    p.text(174, 318, "a bug in Billing can take down", 11.5, C["red"][0])
    p.text(174, 334, "everything; deploy all or nothing", 11.5, C["red"][0])
    x = 352
    p.text(x + 192, 100, "Microservices: deploy each on its own", 13.5, INK, weight=700)
    p.box(x + 112, 112, 160, 34, "API gateway", "orange", size=12)
    cols = [("Images", "Blob"), ("Profiles", "SQL"), ("Matching", "Graph"), ("Billing", "SQL")]
    for i, (t, d) in enumerate(cols):
        bx = x + i * 98
        p.box(bx, 176, 88, 44, t, "blue", size=12)
        p.arrow(x + 192, 146, bx + 44, 174, color=C["orange"][0])
        p.db(bx + 14, 236, 60, 46, d, "green", size=11)
    p.path(f"M{x + 214},{221} Q{x + 190},{236} {x + 168},{222}", C["blue"][0], arrow=True)
    p.text(x + 192, 318, "own code, own DB, own team, own scaling", 11.5, C["green"][0])
    p.text(x + 192, 334, "Matching gets 10 servers, Billing just 2", 11.5, C["green"][0])
    p.box(24, 350, 712, 36, "Start as a monolith; split when teams or parts of the load clearly need it.", "grey", size=12, bold=False)
    return p


# ---------------------------------------------------------------- 18 event driven
@pic("18-event-driven-architecture")
def p18():
    p = Pic(W, 400, "Event sourcing + CQRS", "A wallet: store what happened, compute the balance from it")
    p.text(24, 90, "Event log (append-only, never edited)", 13, INK, "start", 700)
    evs = [("Deposited", "+1000", "green"), ("Paid Swiggy", "−350", "red"), ("Refund", "+50", "green"), ("Paid metro", "−40", "red")]
    for i, (t, a, c) in enumerate(evs):
        x = 24 + i * 112
        p.box(x, 104, 102, 54, t, c, a, 12)
        if i < 3:
            p.arrow(x + 102, 131, x + 112, 131)
    p.text(24, 186, "Replay: 1000 − 350 + 50 − 40 = ₹660", 13, INK, "start", 700, mono=True)
    p.text(24, 206, "Bug in the balance code? Fix it and replay the log.", 11.5, MUTED, "start")
    x = 490
    p.box(x, 92, 246, 112, "", "grey", r=10)
    p.text(x + 12, 114, "Why events?", 13, INK, "start", 700)
    for i, t in enumerate(["full audit trail for free", "rebuild any past state", "new services can subscribe", "later and replay history"]):
        p.text(x + 12, 136 + i * 18, "• " + t, 11.5, INK, "start")
    y = 236
    p.box(24, y, 120, 48, "User", "grey", size=12)
    p.box(184, y - 10, 140, 34, "Write side", "orange", size=12)
    p.box(184, y + 34, 140, 34, "Read side", "blue", size=12)
    p.arrow(144, y + 14, 182, y + 6, color=C["orange"][0])
    p.text(158, y - 6, "pay", 10.5, MUTED)
    p.arrow(182, y + 50, 144, y + 34, color=C["blue"][0])
    p.text(152, y + 66, "view", 10.5, MUTED)
    p.db(356, y - 22, 110, 50, "Event store", "orange", size=11)
    p.arrow(324, y + 7, 354, y + 7, color=C["orange"][0])
    p.box(500, y - 16, 110, 40, "Broker", "purple", size=12)
    p.arrow(466, y + 4, 498, y + 4, color=C["purple"][0])
    p.db(626, y + 34, 110, 50, "Read DB", "blue", "balance + history", 11)
    p.arrow(560, y + 24, 640, y + 40, color=C["purple"][0])
    p.arrow(624, y + 58, 326, y + 52, color=C["blue"][0])
    p.text(24, 360, "CQRS: writes go to a write-optimised store, reads come from a copy shaped for the screen.", 12, INK, "start")
    p.text(24, 380, "The read copy is a moment behind (eventual consistency).", 11.5, MUTED, "start")
    return p


# ---------------------------------------------------------------- 19 windows
@pic("19-tumbling-and-session-windows")
def p19():
    p = Pic(W, 400, "Four ways to cut a stream into windows", "Clicks from one user over 60 seconds (dots), counting per window")
    x0, x1 = 150, 730
    sx = lambda t: x0 + (x1 - x0) * t / 60
    ev = [3, 5, 8, 14, 16, 31, 33, 34, 47, 52, 55, 58]
    y = 82
    p.line(x0, y + 18, x1, y + 18, LINE)
    for t in ev:
        p.circle(sx(t), y + 18, 5, "grey", solid=True)
    for t in range(0, 61, 10):
        p.text(sx(t), y + 40, f"{t}s", 10, MUTED)
    p.text(24, y + 22, "events", 12.5, INK, "start", 700)
    def row(yy, name, sub, wins, c):
        p.text(24, yy + 18, name, 12.5, INK, "start", 700)
        p.text(24, yy + 34, sub, 10.5, MUTED, "start")
        for a, b, lane in wins:
            n = sum(1 for t in ev if a <= t < b)
            p.rect(sx(a) + 1, yy + lane * 15, sx(b) - sx(a) - 2, 22 if lane == 0 and not any(l for _, _, l in wins) else 13, C[c][1], C[c][0], 3)
            p.text((sx(a) + sx(b)) / 2, yy + lane * 15 + (15 if not any(l for _, _, l in wins) else 10.5), str(n), 10, C[c][0], weight=700)
    row(140, "Tumbling", "20 s, no overlap", [(0, 20, 0), (20, 40, 0), (40, 60, 0)], "blue")
    row(196, "Hopping", "20 s, every 10 s", [(0, 20, 0), (10, 30, 1), (20, 40, 0), (30, 50, 1), (40, 60, 0)], "orange")
    row(252, "Sliding", "last 10 s, per event", [(6.1, 16.1, 0), (24.1, 34.1, 1), (45.1, 55.1, 0), (48.1, 58.1, 1)], "purple")
    # session: gap 8s
    p.text(24, 326, "Session", 12.5, INK, "start", 700)
    p.text(24, 342, "closes after 8 s idle", 10.5, MUTED, "start")
    for a, b in [(3, 16), (31, 34), (47, 58)]:
        n = sum(1 for t in ev if a <= t <= b)
        p.rect(sx(a) - 6, 312, sx(b) - sx(a) + 12, 22, C["green"][1], C["green"][0], 3)
        p.text((sx(a) + sx(b)) / 2, 327, f"{n} clicks", 10, C["green"][0], weight=700)
    p.text(x0, 384, "Numbers = events counted in each window. Session windows differ per user.", 11, MUTED, "start")
    return p


# ---------------------------------------------------------------- 20 lambda
@pic("20-batch-real-time-and-lambda-architecture")
def p20():
    p = Pic(W, 400, "Lambda: a slow exact path + a fast rough path", "Flipkart sale dashboard: \"units sold of Phone X\"")
    p.box(24, 176, 100, 50, "Orders\nstream", "grey", size=12)
    p.box(170, 84, 300, 96, "", "blue", r=12)
    p.text(186, 106, "Batch layer (every night)", 13, C["blue"][0], "start", 700)
    p.text(186, 128, "all orders in the data lake → Spark job", 11.5, INK, "start")
    p.text(186, 148, "exact, dedups, handles returns", 11.5, C["green"][0], "start")
    p.text(186, 166, "but only up to midnight", 11.5, C["red"][0], "start")
    p.box(170, 222, 300, 96, "", "orange", r=12)
    p.text(186, 244, "Speed layer (live)", 13, C["orange"][0], "start", 700)
    p.text(186, 266, "Kafka → Flink counts each order", 11.5, INK, "start")
    p.text(186, 286, "seconds old", 11.5, C["green"][0], "start")
    p.text(186, 304, "approximate, today only", 11.5, C["red"][0], "start")
    p.arrow(124, 194, 168, 140, color=C["blue"][0])
    p.arrow(124, 210, 168, 266, color=C["orange"][0])
    p.box(512, 150, 224, 104, "", "green", r=12)
    p.text(526, 172, "Serving layer", 13, C["green"][0], "start", 700)
    p.text(526, 196, "until midnight:  48,210", 12, INK, "start", mono=True)
    p.text(526, 216, "since midnight: + 6,905", 12, INK, "start", mono=True)
    p.text(526, 240, "= 55,115 sold", 13, INK, "start", 700, mono=True)
    p.arrow(470, 140, 510, 180, color=C["blue"][0])
    p.arrow(470, 266, 510, 228, color=C["orange"][0])
    p.box(24, 336, 712, 44, "Kappa alternative: only a stream layer, and replay the log when you need to recompute.", "grey", size=12, bold=False)
    return p


# ---------------------------------------------------------------- 21 forum
@pic("21-discussion-forum-design")
def p21():
    p = Pic(W, 400, "The journey of one upvote", "Reddit-style forum: a vote must count, and the front page must stay fast")
    nodes = [(24, 160, 92, 48, "User", "grey"), (148, 160, 110, 48, "API gateway", "orange"),
             (292, 160, 110, 48, "Votes\nservice", "blue"), (438, 160, 110, 48, "Broker\n\"votes\" topic", "purple"),
             (584, 160, 136, 48, "Ranking\nservice", "blue")]
    for x, y, w, h, t, c in nodes:
        p.box(x, y, w, h, t, c, size=12)
    for i in range(4):
        x, y, w, h = nodes[i][:4]
        p.arrow(x + w, y + 24, nodes[i + 1][0] - 2, y + 24, color=INK)
        p.badge((x + w + nodes[i + 1][0]) / 2, y + 4, i + 1)
    p.db(296, 262, 102, 54, "Votes DB", "green", "NoSQL, AP", 11)
    p.arrow(347, 208, 347, 260, color=C["green"][0])
    p.db(600, 262, 104, 54, "Top posts", "green", "cache", 11)
    p.arrow(652, 208, 652, 260, color=C["green"][0])
    p.badge(668, 236, 5)
    p.box(24, 72, 330, 66, "", "grey", r=10)
    p.text(36, 94, "① ② ③ synchronous, ~50 ms", 12, INK, "start", 700)
    p.text(36, 114, "vote saved, user sees the arrow turn orange", 11.5, MUTED, "start")
    p.box(390, 72, 346, 66, "", "grey", r=10)
    p.text(402, 94, "④ ⑤ asynchronous, a few seconds", 12, INK, "start", 700)
    p.text(402, 114, "score = f(votes, age) recalculated in batches", 11.5, MUTED, "start")
    p.box(24, 336, 712, 44, "Front page reads come from the cache via the CDN/gateway, never by counting votes live.", "grey", size=12, bold=False)
    return p


# ---------------------------------------------------------------- 22 e-commerce
@pic("22-e-commerce-marketplace-design")
def p22():
    p = Pic(W, 400, "The journey of one order", "A marketplace like Amazon: reply fast, finish the slow steps in the background")
    p.box(24, 96, 90, 50, "Buyer", "grey", size=12)
    p.box(150, 96, 120, 50, "Orders\nservice", "blue", size=12)
    p.arrow(114, 121, 148, 121, color=INK)
    p.badge(131, 106, 1)
    p.box(150, 190, 120, 50, "Inventory", "blue", "reserve 1 unit", 12)
    p.arrow(210, 146, 210, 188, color=INK)
    p.badge(222, 167, 2)
    p.arrow(148, 138, 116, 138, color=C["green"][0])
    p.badge(132, 154, 3, "green")
    p.text(24, 84, "reply \"Order placed!\" in 300 ms (step 3)", 11.5, C["green"][0], "start", 700)
    p.box(312, 96, 130, 50, "Broker\n\"order-placed\"", "purple", size=12)
    p.arrow(270, 121, 310, 121, color=INK)
    p.badge(290, 104, 4)
    cons = [("Payments", "charge UPI / card", "orange"), ("Shipping", "book courier pickup", "orange"),
            ("Notifications", "SMS + email", "orange"), ("Analytics", "sales dashboard", "orange")]
    for i, (t, sub, c) in enumerate(cons):
        y = 72 + i * 62
        p.box(500, y, 150, 50, t, c, sub, 12)
        p.arrow(442, 121, 498, y + 25, color=C["purple"][0])
    p.badge(472, 92, 5)
    p.box(24, 280, 418, 94, "", "red", r=10)
    p.text(38, 302, "If payment fails?", 13, C["red"][0], "start", 700)
    p.text(38, 324, "Payments publishes \"payment-failed\" → Order recovery", 11.5, INK, "start")
    p.text(38, 344, "cancels the order and Inventory releases the unit", 11.5, INK, "start")
    p.text(38, 362, "(a saga: undo steps instead of one big transaction)", 11, MUTED, "start")
    p.box(470, 330, 266, 44, "each consumer retries on its own", "grey", size=12, bold=False)
    return p


def main():
    import sys
    only = sys.argv[1:]
    for folder, fn in PICS.items():
        if only and not any(folder.startswith(o) for o in only):
            continue
        out = ROOT / folder / "picture.svg"
        out.write_text(fn().svg(), encoding="utf-8")
        print("wrote", out.relative_to(ROOT.parent.parent))


if __name__ == "__main__":
    main()
