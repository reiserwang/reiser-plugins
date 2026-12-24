#!/usr/bin/env python3
"""
slop_check.py - finds the tells of a generated-looking deck in any .pptx.

check_deck.py proves a deck is not broken (overflow, overlap, contrast). This
reads what that cannot: sameness, missing hierarchy, decoration standing in for
content, and copy that says the same thing twice.

    python3 slop_check.py deck.pptx
    python3 slop_check.py deck.pptx --density presentation
    python3 slop_check.py deck.pptx --allow card-grid,metric-row
    python3 slop_check.py deck.pptx --json
    python3 slop_check.py deck.pptx --strict      # exit 1 when anything is found
    python3 slop_check.py --list-rules

The same script ships in the deck-build skill. Change both together.

Every finding is a question, not a verdict: fix it, or keep it for a reason you
can say aloud. A clean run does not mean the deck is good. Do the design review
in references/critique.md BEFORE running this, so the list does not
decide what you notice.

Rule ideas adapted from Impeccable (https://github.com/pbakaus/impeccable,
Apache-2.0), re-derived for slides. No Impeccable code is included.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, namedtuple

from lxml import etree

try:
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE
except ImportError:
    sys.exit("needs python-pptx:  pip install python-pptx --break-system-packages")

RULES = {
    "over-budget": "More words on the slide than its density allows",
    "restated-title": "A line repeats what the title already says",
    "card-grid": "Equal boxes used as the page structure",
    "nested-cards": "A card inside a card",
    "side-stripe": "A coloured bar down one side of a box",
    "no-focal": "A connected diagram whose nodes are all the same size and fill",
    "repeated-layout": "Three or more slides in a row share one skeleton",
    "flat-type": "Title and body are too close in size",
    "metric-row": "Three or more equally large numbers competing",
    "glyph-icon": "Emoji or symbol characters standing in for icons",
    "effects": "Gradient text or fill, or a glow",
    "ai-copy": "Buzzwords, 'Not X. Y.' cadence, or em-dash saturation",
    "centred-prose": "A paragraph set centred",
    "chart-overload": "Too many series or slices to compare",
    "missing-alt": "A picture without alt text",
}
BUDGET = {  # words, CJK characters: deck-design SKILL.md section 3, title excluded
    "presentation": (25, 50), "balanced": (50, 100), "text": (90, 180)}
CJK = r"\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff"
BUZZ = re.compile(
    r"\b(leverag\w+|seamless\w*|holistic\w*|supercharg\w+|empower\w*|cutting-edge|"
    r"best-in-class|world-class|next-generation|game-chang\w+|synerg\w+|"
    r"unlock (?:the )?(?:power|potential|value))\b|賦能|全面提升|深度融合|無縫|一站式|綜上所述", re.I)
CADENCE = re.compile(r"\b(?:Not|No) [^.!?\n]{2,40}\. [A-Z][^.!?\n]{1,40}\.|不是[^，。\n]{1,16}[，。]\s*而?是")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u26FF\u2705\u274C\u2728\u2B50\u2714\u2716\u2713\u2717]")
NUMBER = re.compile(r"^[<>~≈+\-−]?\s*[$€£¥]?\s*(?:NT\$)?\d[\d.,]*\s*(?:%|x|×|k|m|bn?|pp|倍|萬|億)?$", re.I)
STOP = set("the and for with that this from into are was were has have its our your not now than then".split())

Box = namedtuple("Box", "shape x y w h order")


def flatten(shapes, sx=1.0, sy=1.0, dx=0.0, dy=0.0):
    """Yield (shape, x, y, w, h) in slide EMU, resolving groups."""
    for s in shapes:
        x, y, w, h = (s.left or 0, s.top or 0, s.width or 0, s.height or 0)
        ax, ay, aw, ah = x * sx + dx, y * sy + dy, w * sx, h * sy
        if s.shape_type == MSO_SHAPE_TYPE.GROUP:
            xf = s._element.grpSpPr.find(
                "{http://schemas.openxmlformats.org/drawingml/2006/main}xfrm")
            if xf is not None and xf.chExt is not None and xf.chExt.cx and xf.chExt.cy:
                kx, ky = aw / xf.chExt.cx, ah / xf.chExt.cy
                yield from flatten(s.shapes, kx, ky, ax - xf.chOff.x * kx, ay - xf.chOff.y * ky)
            else:
                yield from flatten(s.shapes, sx, sy, dx, dy)
        else:
            yield s, ax, ay, aw, ah


def text_of(s):
    return s.text_frame.text.strip() if getattr(s, "has_text_frame", False) else ""


def count(text):
    """(latin words, CJK characters)"""
    cjk = len(re.findall(f"[{CJK}]", text))
    return len(re.findall(r"[^\W_][\w.,%'’\-/]*", re.sub(f"[{CJK}]", " ", text))), cjk


def tokens(text):
    t = {w for w in re.findall(r"[a-z]{3,}|\d+", text.lower()) if w not in STOP}
    for run in re.findall(f"[{CJK}]{{2,}}", text):
        t |= {run[i:i + 2] for i in range(len(run) - 1)}
    return t


def font_px(s, scale):
    sizes = [r.font.size * scale for p in s.text_frame.paragraphs for r in p.runs
             if r.font.size and r.text.strip()]
    return max(sizes) if sizes else None


def fill_of(s):
    try:
        f = s.fill
        if f.type == 1:
            c = f.fore_color
            return str(c.rgb) if c.type == 1 else str(c.theme_color)
        if f.type is not None and f.type != 5:   # 5 = no fill
            return "other"
    except Exception:                            # pictures, connectors, lines
        return None
    ns = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    ref = s._element.find(f".//{ns}fillRef")     # no fill of its own: the theme style supplies one
    if f.type is None and ref is not None and ref.get("idx") not in (None, "0"):
        return "theme"
    return None


def outlined(s):
    ln = s._element.find(".//{http://schemas.openxmlformats.org/drawingml/2006/main}ln")
    return ln is not None and any(c.tag.endswith("solidFill") for c in ln)


def inside(a, b, tol=2):
    return (a.x >= b.x - tol and a.y >= b.y - tol and
            a.x + a.w <= b.x + b.w + tol and a.y + a.h <= b.y + b.h + tol)


def centre_in(a, b):
    cx, cy = a.x + a.w / 2, a.y + a.h / 2
    return b.x <= cx <= b.x + b.w and b.y <= cy <= b.y + b.h


def close(a, b, rel=0.04):
    return abs(a - b) <= max(3, rel * max(a, b))


def check(path, density="balanced"):
    prs = Presentation(path)
    k = 1280.0 / prs.slide_width                 # every canvas is measured as 1280 wide
    H = prs.slide_height * k
    out, skeletons, grids, prose = [], [], [], []
    n_slides = len(prs.slides)

    def add(rule, slide, detail):
        out.append(dict(rule=rule, slide=slide, detail=detail))

    for idx, slide in enumerate(prs.slides, 1):
        boxes = [Box(s, x * k, y * k, w * k, h * k, i)
                 for i, (s, x, y, w, h) in enumerate(flatten(slide.shapes))]
        live = [b for b in boxes if not (b.w > 1240 and b.h > 0.96 * H)]   # drop backgrounds
        texts = [b for b in live if text_of(b.shape)]
        body_zone = [b for b in texts if b.y < 0.925 * H]                  # drop footer line

        # the title: a real placeholder, else the largest type in the top 40%
        title = next((b for b in body_zone if b.shape.is_placeholder and
                      "TITLE" in str(b.shape.placeholder_format.type)
                      and "SUB" not in str(b.shape.placeholder_format.type)), None)
        if title is None:
            top = [b for b in body_zone if b.y < 0.4 * H and not NUMBER.match(text_of(b.shape))]
            title = max(top, key=lambda b: (font_px(b.shape, k) or 0, -b.y), default=None)
        ttl = text_of(title.shape) if title else ""
        rest = [b for b in body_zone if b is not title]

        # copy ----------------------------------------------------------------
        copy = [text_of(b.shape) for b in rest
                if not re.match(r"^(source\b|資料來源|來源|出處)", text_of(b.shape), re.I)]
        for b in live:
            if getattr(b.shape, "has_table", False) and b.shape.has_table:
                copy += [c.text for r in b.shape.table.rows for c in r.cells if c.text.strip()]
        words, chars = count("\n".join(copy))
        mw, mc = BUDGET[density]
        load = words / mw + chars / mc
        if load > 1:
            say = " + ".join(f"{n} {u}" for n, u in ((words, "words"), (chars, "字")) if n)
            add("over-budget", idx, f"{say} besides the title; {density} allows {mw} words or {mc} 字. "
                                    "Move words to notes, turn them into a visual, or split")
        tt = tokens(ttl)
        for b in rest:
            t = text_of(b.shape)
            bt = tokens(t)
            if len(tt) >= 3 and len(bt) >= 3 and "\n" not in t and len(tt & bt) / len(bt) >= 0.7:
                add("restated-title", idx, f"{t[:60]!r} repeats the title. Delete it")
        page = "\n".join([ttl] + copy)
        prose.append((idx, page))
        if (hit := BUZZ.search(page)):
            add("ai-copy", idx, f"{hit.group(0)!r}: say what it literally does")
        if EMOJI.search(page):
            add("glyph-icon", idx, f"{EMOJI.search(page).group(0)!r} used as an icon. Draw one, or drop it")
        for b in rest:
            for p in b.shape.text_frame.paragraphs:
                w, c = count(p.text)
                if str(p.alignment).startswith("CENTER") and (w > 22 or c > 44):
                    add("centred-prose", idx, f"{p.text[:50]!r}: left-align anything read as a sentence")
                    break

        # containers ----------------------------------------------------------
        cards = []
        for b in live:
            if b.shape.shape_type in (MSO_SHAPE_TYPE.PICTURE, MSO_SHAPE_TYPE.LINE) or b.w < 60 or b.h < 32:
                continue
            if not hasattr(b.shape, "fill") or not (fill_of(b.shape) or outlined(b.shape)):
                continue
            if text_of(b.shape) or any(t is not b and centre_in(t, b) for t in texts):
                cards.append(b)
        links = sum(1 for s in slide.shapes if s._element.tag.endswith("}cxnSp"))
        best = []
        for a in cards:
            same = [b for b in cards if close(a.w, b.w) and close(a.h, b.h)]
            best = max(best, same, key=len)
        if len(best) >= 3:
            if links >= 2:
                if len(best) >= 4 and len(best) >= 0.8 * len(cards) and len({fill_of(b.shape) for b in best}) == 1:
                    add("no-focal", idx, f"{len(best)} connected nodes, all one size and fill. "
                                         "Make the one that carries the argument 1.5-2x and the only filled one")
            else:
                grids.append((idx, len(best)))
        for a in cards:
            host = next((b for b in cards if b is not a and b.order < a.order and inside(a, b)
                         and a.w * a.h < 0.85 * b.w * b.h and a.w * a.h > 0.06 * b.w * b.h
                         and b.w * b.h < 0.6 * 1280 * H), None)
            if host and links < 2:
                add("nested-cards", idx, "a box sits inside another box. Drop one; group by spacing or a rule")
                break
        for c in cards:
            bar = next((b for b in live if b is not c and b.w <= 14 and b.h >= 0.8 * c.h and b.h <= 1.1 * c.h
                        and abs(b.y - c.y) < 6 and fill_of(b.shape)
                        and (abs(b.x - c.x) < 5 or abs(b.x + b.w - c.x) < 3
                             or abs(b.x + b.w - c.x - c.w) < 5)), None)
            if bar:
                add("side-stripe", idx, "a coloured bar on one side of a box. Use a top rule, a tint or nothing")
                break

        # hierarchy -----------------------------------------------------------
        tp = font_px(title.shape, k) if title else None
        sizes = [(font_px(b.shape, k), b) for b in rest]
        nums = [(s, b) for s, b in sizes if s and s >= 30 and NUMBER.match(text_of(b.shape))]
        for s0, b0 in nums:
            row = [b for s, b in nums if close(s, s0) and abs(b.y - b0.y) < 12]
            if len(row) >= 3:
                add("metric-row", idx, f"{len(row)} equally large numbers. Lead with the one that decides, "
                                       "set the others small, or make it a chart")
                break
        paras = [r.font.size * k for b in rest for p in b.shape.text_frame.paragraphs
                 if sum(count(p.text)) >= 6 for r in p.runs if r.font.size and r.text.strip()]
        if tp and paras and tp / max(paras) < 1.25:
            add("flat-type", idx, f"title is only {tp / max(paras):.2f}x the body. Aim for 1.4x or more")

        # effects, charts, pictures ------------------------------------------
        xml = "".join(etree.tostring(b.shape._element).decode()
                      for b in live)
        if re.search(r"<a:glow\b", xml):
            add("effects", idx, "glow effect")
        elif re.search(r"<a:gradFill\b", xml):
            add("effects", idx, "gradient fill. Use a flat colour unless the gradient encodes a value")
        for b in live:
            if getattr(b.shape, "has_chart", False) and b.shape.has_chart:
                ch = b.shape.chart
                kind = str(ch.chart_type)
                plot = ch.plots[0]
                ns = len(list(plot.series))
                if ("PIE" in kind or "DOUGHNUT" in kind) and len(list(plot.categories)) > 5:
                    add("chart-overload", idx, "more than 5 slices. Use sorted bars")
                elif ns > 5:
                    add("chart-overload", idx, f"{ns} series. Grey out all but the one the title names, or split")
            if b.shape.shape_type == MSO_SHAPE_TYPE.PICTURE and b.w * b.h > 0.02 * 1280 * H:
                pr = b.shape._element.nvPicPr.cNvPr
                d = (pr.get("descr") or "").strip()
                if not d or re.search(r"\.(png|jpe?g|gif|svg|webp)$", d, re.I):
                    add("missing-alt", idx, f"{b.shape.name!r} has no description for screen readers")

        # skeleton: where the parts sit, on a coarse grid
        skeletons.append((idx, tuple(sorted(
            (round(b.x / 80), round(b.y / 72), round(b.w / 80)) for b in live if b.y < 0.925 * H and b.w >= 60))))

    # deck level ---------------------------------------------------------------
    for idx, n in grids:
        if n >= 6 or len(grids) > max(1, 0.2 * n_slides):
            add("card-grid", idx, f"{n} equal boxes" + (f"; {len(grids)} slides in this deck do this"
                if len(grids) > 1 else "") + ". Let the relationship pick the form: table, sequence, chart, or prose")
    run = []
    for idx, sk in skeletons + [(0, None)]:
        if run and sk and len(sk) >= 3 and sk == run[-1][1]:
            run.append((idx, sk))
            continue
        if len(run) >= 3:
            add("repeated-layout", run[0][0], f"slides {run[0][0]}-{run[-1][0]} share one skeleton. "
                                             "Fine for a deliberate series; otherwise vary the form")
        run = [(idx, sk)]
    whole = "\n".join(t for _, t in prose)
    dashes = len(re.findall(r"—(?!—)|(?<=\w) -- (?=\w)", re.sub("——", "", whole)))
    if dashes >= 8 and dashes / max(1, len(whole)) > 1 / 500:
        add("ai-copy", 0, f"{dashes} em dashes across the deck. Use periods, commas or colons")
    cad = [i for i, t in prose if CADENCE.search(t)]
    if len(cad) >= 3:
        add("ai-copy", 0, f"'Not X. Y.' phrasing on slides {', '.join(map(str, cad))}. Once is enough")
    return dict(file=path, slides=n_slides, density=density,
                findings=sorted(out, key=lambda f: (f["slide"], f["rule"])))


def main():
    ap = argparse.ArgumentParser(description="Find the tells of a generated-looking deck.")
    ap.add_argument("pptx", nargs="?")
    ap.add_argument("--density", choices=BUDGET, default="balanced")
    ap.add_argument("--allow", default="", help="comma-separated rule ids that are deliberate here")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="exit 1 when anything is found")
    ap.add_argument("--list-rules", action="store_true")
    a = ap.parse_args()
    if a.list_rules:
        for r, d in RULES.items():
            print(f"{r:16} {d}")
        return 0
    if not a.pptx:
        ap.error("a .pptx is required")
    allow = {r.strip() for r in a.allow.split(",") if r.strip()}
    if allow - set(RULES):
        ap.error(f"unknown rule(s): {', '.join(sorted(allow - set(RULES)))}")
    rep = check(a.pptx, a.density)
    rep["allowed"] = sorted(allow)
    rep["findings"] = [f for f in rep["findings"] if f["rule"] not in allow]
    if a.json:
        print(json.dumps(rep, indent=2, ensure_ascii=False))
    else:
        print(f"{rep['file']} - {rep['slides']} slides, {rep['density']} density")
        for f in rep["findings"]:
            where = f"slide {f['slide']}" if f["slide"] else "deck"
            print(f"  {where:9} [{f['rule']}] {f['detail']}")
        c = Counter(f["rule"] for f in rep["findings"])
        print(", ".join(f"{r} x{n}" for r, n in c.most_common()) if c else "No tells found. That is a floor, not a grade")
    return 1 if a.strict and rep["findings"] else 0


if __name__ == "__main__":
    sys.exit(main())
