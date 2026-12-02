"""Build app/notes.js from the station READMEs.

The app shows each station's "Key takeaway", "Picture", "My notes", "Examples", "Diagram"
(diagram.svg) and "Trade-offs" sections as read-only notes. Pictures (SVG/PNG next to the README) are
embedded into notes.js so they work offline. Edit the README, then run:  python tools/build_notes.py
(no packages needed). Bump VERSION in app/sw.js so installed apps pick it up.
"""
import base64, html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
APP = ROOT / "app" / "index.html"
PLACEHOLDERS = ("_One line", "_Explain it", "_A real system")


def slugify(t):
    t = t.lower().replace("&", "and")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def station_ids():
    """Folder -> app id, in the same order the app numbers them (see STPATH in index.html)."""
    src = APP.read_text(encoding="utf-8")
    block = src[src.index("const LINES=["): src.index("let J={}")]
    out, n = {}, {"h": 0, "l": 0}
    for sid, title in re.findall(r'\["([hl]-[a-z0-9]+)","([^"]+)"', block):
        k = sid[0]
        n[k] += 1
        line = "hld" if k == "h" else "lld"
        out[f"{line}/{n[k]:02d}-{slugify(title)}"] = sid
    return out


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    return s


def md(text):
    lines, out, i = text.strip("\n").split("\n"), [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
        elif ln.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre>" + html.escape("\n".join(lines[i + 1:j])) + "</pre>")
            i = j + 1
        elif m := re.match(r"(#{3,6}) (.*)", ln):
            out.append(f"<h4>{inline(m.group(2))}</h4>")
            i += 1
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            body = [r for r in rows[1:] if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            h = "<tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr>"
            b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="tw"><table><thead>{h}</thead><tbody>{b}</tbody></table></div>')
        elif re.match(r"\s*([-*]|\d+\.) ", ln):
            block = []
            while i < len(lines) and (re.match(r"\s*([-*]|\d+\.) ", lines[i]) or (lines[i].startswith("   ") and lines[i].strip())):
                block.append(lines[i])
                i += 1
            out.append(listify(block))
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(```|#{3,6} |\||\s*([-*]|\d+\.) )", lines[i]):
                para.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "".join(out)


def listify(block):
    items, stack_html = [], []
    # parse into (indent, ordered, text)
    for ln in block:
        m = re.match(r"(\s*)([-*]|\d+\.) (.*)", ln)
        if m:
            items.append([len(m.group(1)), m.group(2)[0].isdigit(), m.group(3)])
        elif items:
            items[-1][2] += " " + ln.strip()

    def build(idx, indent):
        tag = "ol" if items[idx][1] else "ul"
        h = f"<{tag}>"
        while idx < len(items) and items[idx][0] >= indent:
            if items[idx][0] > indent:
                sub, idx = build(idx, items[idx][0])
                h = h[: -len("</li>")] + sub + "</li>"
                continue
            h += f"<li>{inline(items[idx][2])}</li>"
            idx += 1
        return h + f"</{tag}>", idx

    res, idx = "", 0
    while idx < len(items):
        part, idx = build(idx, items[idx][0])
        res += part
    return res


def section(text, name):
    m = re.search(rf"^## {re.escape(name)}[^\n]*\n(.*?)(?=^## |^---\s*$|\Z)", text, re.S | re.M)
    body = (m.group(1).strip() if m else "")
    return "" if not body or body.startswith(PLACEHOLDERS) else body


MIME = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}


def pictures(text, folder):
    """Images linked in the "Picture" section, as data URIs: [(alt, uri)]."""
    out = []
    for alt, src in re.findall(r"!\[([^\]]*)\]\(([^)\s]+)\)", section(text, "Picture")):
        p = folder / src
        if p.suffix.lower() in MIME and p.exists():
            out.append((alt, f"data:{MIME[p.suffix.lower()]};base64," + base64.b64encode(p.read_bytes()).decode()))
    return out


def main():
    notes = {}
    for folder, sid in station_ids().items():
        readme = ROOT / "stations" / folder / "README.md"
        if not readme.exists():
            continue
        t = readme.read_text(encoding="utf-8")
        take, body, trade = section(t, "Key takeaway"), section(t, "My notes"), section(t, "Trade-offs")
        if not (take or body):
            continue
        ex = section(t, "Examples")
        pics = "".join(f'<figure><img src="{uri}" alt="{html.escape(alt)}" loading="lazy"></figure>'
                       for alt, uri in pictures(t, readme.parent))
        dg = readme.parent / "diagram.svg"  # made by tools/render_diagrams.py from the Diagram section
        diag = (f'<figure class="dg"><img src="data:image/svg+xml;base64,{base64.b64encode(dg.read_bytes()).decode()}" '
                f'alt="Diagram" loading="lazy"></figure>') if dg.exists() else ""
        notes[sid] = {"take": take, "pic": pics, "html": md(body), "ex": md(ex) if ex else "", "diag": diag,
                      "trade": md(trade) if trade else ""}
    js = ("// Generated by tools/build_notes.py from the station READMEs. Do not edit by hand.\n"
          "const NOTES=" + json.dumps(notes, ensure_ascii=False, separators=(",", ":")) + ";\n")
    (ROOT / "app" / "notes.js").write_text(js, encoding="utf-8")
    print(f"app/notes.js: notes for {len(notes)} stations")


if __name__ == "__main__":
    main()
