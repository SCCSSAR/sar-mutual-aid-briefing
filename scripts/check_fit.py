#!/usr/bin/env python3
"""Check that each day's briefing fits, then render previews to look at.

Usage:
    ~/.venvs/sar-briefing/bin/python check_fit.py "<mission folder>" [preview dir]

For every briefings/<slug>-briefing-<day>-v<version>.pdf of the CURRENT version:
  - page count is 2 with photos, 1 without (a 3rd page means page 2 spilled)
  - nothing on a page reaches the footer: the page clips overflow silently, so
    an overlong callout slides UNDER the footer instead of making a new page
  - no unfilled {placeholder} survived into the text
  - prints the clearance above the footer, so you know how much room is left

Writes PNG previews (full page at 70 dpi, bottom strip at 110 dpi) to the preview
dir, default a temp folder, and prints their paths: read them, a PASS is not a look.
Exit 1 on any failure. Needs pdfplumber (MIT; pip install pdfplumber).
"""
import json
import pathlib
import re
import sys
import tempfile

import pdfplumber

FOOTER_GAP_PT = 2.0   # content closer than this to the footer rule counts as a collision


def _boxes(page):
    """Every drawn rectangle, rule and curve on the page, as (top, bottom, width) dicts."""
    return page.rects + page.lines + page.curves


def footer_top(page):
    """y of the footer's top rule, and the footer's font size, from its 'Version N, issued' text."""
    words = page.extract_words(extra_attrs=["size"])
    ver = [w for w in words if w["text"] == "Version" and w["top"] > page.height * 0.85]
    if not ver:
        return None, None
    text_top = min(w["top"] for w in ver)
    rules = [o["top"] for o in _boxes(page)
             if o["bottom"] - o["top"] < 2 and o["x1"] - o["x0"] > page.width * 0.6 and text_top - 12 < o["top"] <= text_top]
    return (min(rules) if rules else text_top - 3), ver[0]["size"]


def check_page(page, label, fails):
    top, footer_size = footer_top(page)
    if top is None:
        fails.append(f"{label}: no footer found (it may have been pushed off the page)")
        return None
    # Characters, not words or lines: overflow slides UNDER the footer and can share a
    # line with it. A footer character is below the rule AND in the footer's type size;
    # anything else that ends below the rule is a collision, wherever it starts.
    def is_footer(c):
        return c["top"] >= top - 1 and abs(c["size"] - footer_size) < 0.05
    chars = [c for c in page.chars if c["text"].strip() and not is_footer(c)]
    low = [c for c in chars if c["bottom"] > top - FOOTER_GAP_PT]
    # Boxes and rules: skip the page-sized background and the footer's own rule.
    draws = [o for o in _boxes(page)
             if o["bottom"] - o["top"] < page.height * 0.5 and not (o["bottom"] - o["top"] < 2 and abs(o["top"] - top) < 1)]
    low_draw = [o for o in draws if o["bottom"] > top - FOOTER_GAP_PT]
    if low or low_draw:
        if low:
            row = sorted((w for w in page.extract_words(extra_attrs=["size"])
                          if abs(w["top"] - low[0]["top"]) < 1 and abs(w["size"] - footer_size) >= 0.05),
                         key=lambda w: w["x0"])
            sample = " ".join(w["text"] for w in row[:8])
        else:
            sample = "a box or rule"
        fails.append(f"{label}: content reaches the footer ({sample} ...). Cut text; do not shrink type.")
    bottoms = [c["bottom"] for c in chars if c["bottom"] < top] + [o["bottom"] for o in draws if o["bottom"] < top]
    content_bottom = max(bottoms) if bottoms else 0
    left = re.findall(r"\{[a-z_][a-z0-9_]*\}", page.extract_text() or "")
    if left:
        fails.append(f"{label}: unfilled placeholders {sorted(set(left))}")
    return top - content_bottom


def main(folder, preview=None):
    folder = pathlib.Path(folder).expanduser().resolve()
    m = json.loads((folder / "mission.json").read_text())
    want_pages = 2 if m.get("photo_page", {}).get("photos") else 1
    preview = pathlib.Path(preview) if preview else pathlib.Path(tempfile.mkdtemp(prefix="briefing-preview-"))
    preview.mkdir(parents=True, exist_ok=True)
    fails = []
    for day in m["days"]:
        pdf = folder / "briefings" / f"{m['slug']}-briefing-{day['slug']}-v{m['version']}.pdf"
        if not pdf.exists():
            fails.append(f"{pdf.name}: not built")
            continue
        with pdfplumber.open(pdf) as doc:
            check_doc(doc, pdf, day, want_pages, preview, fails)
    print(f"Previews: {preview}")
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print("PASS (now look at the previews)")


def check_doc(doc, pdf, day, want_pages, preview, fails):
    if len(doc.pages) != want_pages:
        fails.append(f"{pdf.name}: {len(doc.pages)} pages, expected {want_pages}")
    for i, page in enumerate(doc.pages):
        label = f"{day['slug']} p{i + 1}"
        before = len(fails)
        room = check_page(page, label, fails)
        if len(fails) > before:
            print(f"{label}: COLLISION or error, see FAIL below")
        elif room is not None:
            print(f"{label}: {room:.1f} pt clear above the footer (about {room / 11.5:.1f} lines of body text)")
        stem = f"{day['slug']}-p{i + 1}"
        page.to_image(resolution=70).save(preview / f"{stem}.png")
        h = page.height
        page.crop((0, h - 175, page.width, h)).to_image(resolution=110).save(preview / f"{stem}-bottom.png")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(*sys.argv[1:])
