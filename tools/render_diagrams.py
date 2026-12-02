"""Render each station's ```mermaid diagram (in its "Diagram" section) to diagram.svg,
so the app can show it offline without loading Mermaid.

Needs Node once:  npm i -g @mermaid-js/mermaid-cli   (gives the `mmdc` command)
Run:              python tools/render_diagrams.py   then   python tools/build_notes.py
"""
import json, pathlib, re, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = {
    "theme": "base",
    "themeVariables": {
        "fontFamily": "Segoe UI, IBM Plex Sans, system-ui, sans-serif", "fontSize": "15px",
        "primaryColor": "#e3edfb", "primaryBorderColor": "#1f5fbf", "primaryTextColor": "#14243a",
        "lineColor": "#56677d", "secondaryColor": "#fdeedd", "tertiaryColor": "#f8fafc",
        "clusterBkg": "#f8fafc", "clusterBorder": "#c9d4e1", "edgeLabelBackground": "#ffffff",
        "actorBkg": "#e3edfb", "actorBorder": "#1f5fbf", "noteBkgColor": "#fdeedd",
    },
    "flowchart": {"htmlLabels": False, "curve": "basis"},
}


def fix_size(svg):
    """Mermaid writes width="100%", which collapses inside an <img>; give it its real size."""
    t = svg.read_text(encoding="utf-8")
    head = t[: t.index(">") + 1]
    vb = re.search(r'viewBox="([-\d.e]+) ([-\d.e]+) ([\d.e]+) ([\d.e]+)"', head)
    new = re.sub(r' width="100%"', f' width="{float(vb.group(3)):.0f}" height="{float(vb.group(4)):.0f}"', head)
    svg.write_text(new + t[len(head):], encoding="utf-8")


def main():
    mmdc = shutil.which("mmdc") or (sys.argv[1] if len(sys.argv) > 1 else None)
    if not mmdc:
        sys.exit("mmdc not found: npm i -g @mermaid-js/mermaid-cli")
    extra = sys.argv[2:]  # e.g. -p puppeteer-config.json
    with tempfile.TemporaryDirectory() as tmp:
        cfg = pathlib.Path(tmp) / "cfg.json"
        cfg.write_text(json.dumps(CONFIG))
        for readme in sorted((ROOT / "stations").glob("*/*/README.md")):
            m = re.search(r"^## Diagram[^\n]*\n(.*?)(?=^## |\Z)", readme.read_text(encoding="utf-8"), re.S | re.M)
            code = re.search(r"^```mermaid\n(.*?)^```", m.group(1), re.S | re.M) if m else None
            if not code or "<!--" in m.group(1).split("```mermaid")[0]:
                continue  # no diagram, or only the commented-out template one
            src = pathlib.Path(tmp) / "d.mmd"
            src.write_text(code.group(1))
            out = readme.parent / "diagram.svg"
            subprocess.run([mmdc, "-i", str(src), "-o", str(out), "-c", str(cfg), "-b", "white", "-q", *extra], check=True)
            fix_size(out)
            print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
