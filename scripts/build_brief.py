#!/usr/bin/env python3
"""Build mutual aid field briefings: one PDF per day.

Page 1 is the briefing and must fit one Letter page. Page 2 is condition photos,
optional to print, and is skipped when the mission has no photos.

Usage:
    python3 build_brief.py "<mission folder>"

Reads   <mission folder>/mission.json and <mission folder>/photos/
Writes  <mission folder>/briefings/<slug>-briefing-<day>-v<version>.pdf (the HTML it prints from goes to a temp dir)

Filenames carry the version, so a shared version is never overwritten: bump
"version" in mission.json before editing a version the teams already have.

Text in mission.json is HTML (use <b>, &deg;, <span class="hl"> for a yellow
highlight). Any {key} in a shared string is filled from the day's "vars", so
one sentence can differ per day without duplicating the section.

Needs Google Chrome (headless print). Stdlib only.
"""
import base64
import html as htmlmod
import json
import pathlib
import re
import subprocess
import sys
import tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DEFAULT_LOGO = pathlib.Path(__file__).resolve().parent.parent / "assets/logo-placeholder.png"

CSS = """
@page { size: letter; margin: 0; }
:root { --orange:#E9531F; --ink:#1d1d1e; --forest:#2B4A35; --ice:#EAF2F8; --icebd:#9CC0DA; --muted:#555; --rule:#d9d9d9; }
* { box-sizing:border-box; }
body { margin:0; font-family:-apple-system,"Helvetica Neue",Arial,sans-serif; color:var(--ink); font-size:8.5pt; line-height:1.3; background:#fff; }
.page { width:8.5in; height:11in; padding:0.3in 0.42in 0.3in; page-break-after:always; position:relative; overflow:hidden; }
.page:last-child { page-break-after:auto; }
header { display:flex; align-items:center; gap:12px; border-bottom:3px solid var(--orange); padding-bottom:7px; }
header img { width:62px; height:62px; }
.org { font-size:8pt; letter-spacing:.12em; font-weight:700; color:var(--forest); }
h1 { margin:1px 0 1px; font-size:17pt; line-height:1.1; }
.sub { font-size:9pt; color:var(--muted); }
.daytag { margin-left:auto; text-align:right; }
.daytag .d { background:var(--orange); color:#fff; font-weight:800; font-size:15pt; padding:3px 12px; border-radius:3px; display:inline-block; }
.daytag .dt { font-size:9pt; font-weight:600; margin-top:3px; }
.daytag .ver { font-size:7.5pt; color:var(--muted); margin-top:1px; }
.bluf { margin:6px 0 6px; background:#FFF1EB; border-left:5px solid var(--orange); padding:6px 10px; font-size:9.6pt; }
.bluf .k { font-weight:800; color:var(--orange); letter-spacing:.05em; margin-right:4px; }
.grid { display:grid; grid-template-columns:1fr 1fr; gap:6px 16px; }
h2 { font-size:9.6pt; text-transform:uppercase; letter-spacing:.06em; color:#fff; background:var(--forest); padding:2px 7px; margin:0 0 4px; }
section { break-inside:avoid; }
ul { margin:0; padding-left:14px; }
li { margin:0 0 2px; }
table { border-collapse:collapse; width:100%; }
.tl td { padding:1.5px 4px; border-bottom:1px solid var(--rule); vertical-align:top; }
.tl td:first-child { font-weight:800; white-space:nowrap; width:44px; color:var(--orange); }
.wx { background:var(--ice); border:1px solid var(--icebd); padding:5px 7px; }
.temps { display:grid; grid-template-columns:repeat(4,1fr); gap:4px; margin-bottom:4px; }
.temps div { background:#fff; border:1px solid var(--icebd); text-align:center; padding:3px 2px; }
.temps b { display:block; font-size:13pt; }
.temps span { font-size:7.2pt; color:var(--muted); }
.note { font-size:7.6pt; color:var(--muted); margin-top:3px; }
.pack { display:grid; grid-template-columns:1fr 1fr 1fr; gap:6px; }
.pack h3 { font-size:8.4pt; margin:0 0 2px; color:var(--forest); border-bottom:1.5px solid var(--forest); }
.pack h3.no { color:#9b1c1c; border-color:#9b1c1c; }
.pack h3 + ul + h3 { margin-top:4px; }
.full { grid-column:1 / -1; }
.callout { border:1.5px solid var(--orange); padding:5px 8px; }
.callout .lbl { color:var(--orange); }
.callout .blk + .blk { margin-top:4px; }
.hl { background:#FFE45C; padding:0 3px; font-weight:800; }
.photos { display:grid; grid-template-columns:repeat(3,1fr); gap:8px 12px; margin-top:6px; }
.photos figure { margin:0; }
.photos img { width:100%; aspect-ratio:1/1; object-fit:cover; display:block; border:1px solid var(--rule); }
.photos figcaption { font-size:7.8pt; line-height:1.25; margin-top:3px; }
.photos figcaption span { display:block; color:var(--muted); font-size:7pt; }
footer { position:absolute; left:0.42in; right:0.42in; bottom:0.14in; border-top:1px solid var(--rule); padding-top:3px;
         font-size:7pt; color:var(--muted); display:flex; justify-content:space-between; }
"""

_PLACEHOLDER = re.compile(r"\{([a-z_][a-z0-9_]*)\}")


def fill(obj, vars_):
    """Replace {key} with the day's value, recursively. An unknown key is an error, not a silent blank."""
    if isinstance(obj, str):
        def sub(m):
            if m.group(1) not in vars_:
                raise KeyError(f"placeholder {{{m.group(1)}}} has no value in this day's vars")
            return str(vars_[m.group(1)])
        return _PLACEHOLDER.sub(sub, obj)
    if isinstance(obj, list):
        return [fill(x, vars_) for x in obj]
    if isinstance(obj, dict):
        return {k: fill(v, vars_) for k, v in obj.items()}
    return obj


def b64(path):
    return base64.b64encode(pathlib.Path(path).read_bytes()).decode()


def header(m, day, logo, title, sub):
    return f"""<header>
  <img src="data:image/png;base64,{logo}" alt="Team logo">
  <div>
    <div class="org">{m.get("org", "")}</div>
    <h1>{title}</h1>
    <div class="sub">{sub}</div>
  </div>
  <div class="daytag"><div class="d">{day['day'].upper()}</div><div class="dt">{day['date']}</div><div class="ver">v{m['version']}</div></div>
</header>"""


def render_section(s):
    cls = "full" if s.get("width") == "full" else ""
    if s["type"] == "callout":
        cls = (cls + " callout").strip()
    out = [f'<section class="{cls}">' if cls else "<section>"]
    if s.get("title"):
        out.append(f"  <h2>{s['title']}</h2>")
    t = s["type"]
    if t == "timeline":
        rows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in s["rows"])
        out.append(f'  <table class="tl">{rows}</table>')
    elif t == "weather":
        temps = "".join(f"<div><b>{v}</b><span>{lbl}</span></div>" for lbl, v in s["temps"])
        paras = "".join(f'<div style="margin-top:4px">{p}</div>' if i else p for i, p in enumerate(s["paragraphs"]))
        check = (f'<div style="margin-top:4px;border-top:1px solid var(--icebd);padding-top:3px">{s["check"]}</div>'
                 if s.get("check") else "")
        src = f'<div class="note">{s["source"]}</div>' if s.get("source") else ""
        out.append(f'  <div class="wx"><div class="temps">{temps}</div>{paras}{check}{src}</div>')
    elif t == "bullets":
        out.append("  <ul>" + "".join(f"<li>{i}</li>" for i in s["items"]) + "</ul>")
    elif t == "pack":
        cols = []
        for col in s["columns"]:
            parts = []
            for g in col:
                hcls = ' class="no"' if g.get("style") == "no" else ""
                parts.append(f"<h3{hcls}>{g['title']}</h3><ul>" + "".join(f"<li>{i}</li>" for i in g["items"]) + "</ul>")
            cols.append("<div>" + "".join(parts) + "</div>")
        out.append('  <div class="pack">' + "".join(cols) + "</div>")
    elif t == "callout":
        blks = []
        for b in s["blocks"]:
            lbl = f'<b class="lbl">{b["label"]}</b> ' if b.get("label") else ""
            blks.append(f'<div class="blk">{lbl}{b["text"]}</div>')
        out.append("  " + "".join(blks))
    else:
        raise ValueError(f"unknown section type {t!r}")
    out.append("</section>")
    return "\n".join(out)


def briefing_page(m, day, logo):
    p = fill(m["page1"], day.get("vars", {}))
    secs = "\n".join(render_section(s) for s in p["sections"])
    return f"""<div class="page">
{header(m, day, logo, p['title'], p['subtitle'])}
<div class="bluf"><span class="k">BOTTOM LINE</span>{day['bluf']}</div>
<div class="grid">
{secs}
</div>
<footer><span><b>Version {m['version']}</b>, issued {m['issued']}. {p['footer']}</span><span>{p['footer_right']}</span></footer>
</div>"""


def photo_page(m, day, logo, folder):
    p = m["photo_page"]
    figs = "".join(
        f'<figure><img src="data:image/jpeg;base64,{b64(folder / "photos" / ph["file"])}" alt="">'
        f'<figcaption>{ph["caption"]}<span>{ph["date"]}</span></figcaption></figure>'
        for ph in p["photos"])
    return f"""<div class="page">
{header(m, day, logo, p['title'], p['subtitle'])}
<div class="bluf"><span class="k">{p['banner_label']}</span>{p['banner']}</div>
<div class="photos">{figs}</div>
<footer><span><b>Version {m['version']}</b>, issued {m['issued']}. {p['footer']}</span><span>Page 2 of 2</span></footer>
</div>"""


def main(folder):
    folder = pathlib.Path(folder).expanduser().resolve()
    m = json.loads((folder / "mission.json").read_text())
    logo = b64(folder / m["logo"] if m.get("logo") else DEFAULT_LOGO)
    out_dir = folder / "briefings"
    out_dir.mkdir(exist_ok=True)
    has_photos = bool(m.get("photo_page", {}).get("photos"))
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="briefing-html-"))
    for day in m["days"]:
        body = briefing_page(m, day, logo) + (photo_page(m, day, logo, folder) if has_photos else "")
        title = htmlmod.escape(f"{m['page1']['title']}: {day['day']}")
        doc = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{title}</title>"
               f"<style>{CSS}</style></head><body>{body}</body></html>")
        stem = f"{m['slug']}-briefing-{day['slug']}-v{m['version']}"
        src = tmp / f"{stem}.html"
        src.write_text(doc)
        pdf = out_dir / f"{stem}.pdf"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", src.as_uri()], check=True, capture_output=True)
        print(pdf)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
