"""Tiny helpers for drawing the station pictures as plain SVG (no packages needed)."""
from html import escape

FONT = "'Segoe UI', 'IBM Plex Sans', system-ui, -apple-system, sans-serif"
MONO = "'IBM Plex Mono', Consolas, ui-monospace, monospace"
INK, MUTED, LINE = "#14243a", "#56677d", "#c9d4e1"
C = {  # stroke, fill
    "blue": ("#1f5fbf", "#e3edfb"), "orange": ("#c2620a", "#fdeedd"), "green": ("#1f8a5b", "#ddf2e7"),
    "red": ("#c0392b", "#fbe3e0"), "grey": ("#56677d", "#eef2f6"), "purple": ("#6b46c1", "#ece6fa"),
    "teal": ("#0e7c86", "#dcf2f3"),
}


class Pic:
    def __init__(self, w, h, title, subtitle=""):
        self.w, self.h, self.el = w, h, []
        self.title, self.subtitle = title, subtitle

    def add(self, s):
        self.el.append(s)

    # ---- text -------------------------------------------------------------------------
    def text(self, x, y, s, size=13, color=INK, anchor="middle", weight=400, mono=False, italic=False):
        lines = s.split("\n")
        fam = MONO if mono else FONT
        st = ' font-style="italic"' if italic else ""
        for i, ln in enumerate(lines):
            self.add(f'<text xml:space="preserve" x="{x}" y="{y + i * size * 1.3:.1f}" font-family="{fam}" font-size="{size}" '
                     f'fill="{color}" text-anchor="{anchor}" font-weight="{weight}"{st}>{escape(ln)}</text>')

    # ---- shapes -----------------------------------------------------------------------
    def box(self, x, y, w, h, label="", color="blue", sub="", size=13, r=8, dashed=False, fill=None, bold=True):
        st, fl = C[color]
        d = ' stroke-dasharray="5 4"' if dashed else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or fl}" stroke="{st}" stroke-width="1.6"{d}/>')
        if label:
            n = label.count("\n") + 1 + (sub.count("\n") + 1 if sub else 0)
            top = y + h / 2 - (n - 1) * size * 0.65 + size * 0.35
            self.text(x + w / 2, top, label, size, INK, weight=600 if bold else 400)
            if sub:
                self.text(x + w / 2, top + (label.count("\n") + 1) * size * 1.3, sub, size - 2, MUTED)

    def db(self, x, y, w, h, label="", color="green", sub="", size=12):
        st, fl = C[color]
        e = 8
        self.add(f'<path d="M{x},{y + e} v{h - 2 * e} a{w / 2},{e} 0 0 0 {w},0 v{-(h - 2 * e)}" fill="{fl}" stroke="{st}" stroke-width="1.6"/>')
        self.add(f'<ellipse cx="{x + w / 2}" cy="{y + e}" rx="{w / 2}" ry="{e}" fill="{fl}" stroke="{st}" stroke-width="1.6"/>')
        if label:
            self.text(x + w / 2, y + h / 2 + 8, label, size, INK, weight=600)
            if sub:
                self.text(x + w / 2, y + h / 2 + 8 + size * 1.3, sub, size - 2, MUTED)

    def circle(self, cx, cy, r, color="blue", label="", size=12, solid=False):
        st, fl = C[color]
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{st if solid else fl}" stroke="{st}" stroke-width="1.6"/>')
        if label:
            self.text(cx, cy + size * 0.35, label, size, "#fff" if solid else INK, weight=600)

    def line(self, x1, y1, x2, y2, color=MUTED, w=1.6, dashed=False):
        d = ' stroke-dasharray="5 4"' if dashed else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d}/>')

    def arrow(self, x1, y1, x2, y2, label="", color=MUTED, dashed=False, size=11, lx=0, ly=-6, both=False, w=1.6):
        mk = {MUTED: "a-grey"}.get(color) or self._marker(color)
        d = ' stroke-dasharray="5 4"' if dashed else ""
        start = f' marker-start="url(#{mk}s)"' if both else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d} marker-end="url(#{mk})"{start}/>')
        if label:
            self.text((x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, label, size, MUTED)

    def path(self, d, color=MUTED, w=1.6, fill="none", dashed=False, arrow=False):
        da = ' stroke-dasharray="5 4"' if dashed else ""
        mk = f' marker-end="url(#{self._marker(color)})"' if arrow else ""
        self.add(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{da}{mk}/>')

    def rect(self, x, y, w, h, fill, stroke="none", r=0, op=1):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" fill-opacity="{op}"/>')

    def pill(self, x, y, s, color="grey", size=11):
        w = len(s) * size * 0.58 + 16
        st, fl = C[color]
        self.add(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{size + 10}" rx="{(size + 10) / 2}" fill="{fl}" stroke="{st}"/>')
        self.text(x + w / 2, y + size + 3, s, size, st, weight=600)
        return w

    def badge(self, x, y, n, color="orange"):
        self.circle(x, y, 11, color, str(n), 11, solid=True)

    def _marker(self, color):
        name = "a" + color.strip("#")
        return name

    # ---- output -----------------------------------------------------------------------
    def svg(self):
        body = "\n".join(self.el)
        colors = {MUTED} | {c[0] for c in C.values()} | {INK}
        marks = "".join(
            f'<marker id="{"a-grey" if c == MUTED else "a" + c.strip("#")}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
            f'<marker id="{"a-grey" if c == MUTED else "a" + c.strip("#")}s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M10,0 L0,5 L10,10 z" fill="{c}"/></marker>'
            for c in colors)
        head = (f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{self.h - 1}" rx="14" fill="#ffffff" stroke="{LINE}"/>'
                f'<text x="24" y="34" font-family="{FONT}" font-size="18" font-weight="700" fill="{INK}">{escape(self.title)}</text>')
        if self.subtitle:
            head += f'<text x="24" y="54" font-family="{FONT}" font-size="12.5" fill="{MUTED}">{escape(self.subtitle)}</text>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'role="img" aria-label="{escape(self.title)}"><defs>{marks}</defs>{head}\n{body}\n</svg>\n')
