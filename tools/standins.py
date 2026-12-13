"""Line art for the Domain Radar site, brand v3 "Lilac" (docs/BRAND.md, section 7).

Line drawings in Ink with Lilac fills and one Leaf detail; radar ring plus leaf blip. Flat: no gradients, no glow.
Every image has a final path `img/<series>/<name>.webp`. Until a real render is dropped into
assets-src/img/<series>/<name>.(png|jpg|webp), build.py writes one of these SVGs in the same frame.
Art on the Paper page adapts to the night theme through prefers-color-scheme inside the SVG; art on a Lilac band
uses fixed colours (lilac is the same in both themes).
"""
import math

INK, LILAC, PLUM, LEAF, MIST, PAPER, CARD = "#1E1B2A", "#C9B8E8", "#5B3E96", "#2F6B3A", "#EFEAF8", "#FAFAF8", "#FFFFFF"
RATIOS = {"16:9": (1600, 900), "21:9": (2100, 900), "4:3": (1600, 1200), "3:2": (1800, 1200), "1:1": (1200, 1200), "og": (1200, 630)}

# Paper-page art: classes so the night theme can re-colour it.
PAGE_CSS = (".i{stroke:%s;fill:none}.if{fill:%s}.m{fill:%s}.c{fill:%s}.p{fill:%s}.pl{stroke:%s;fill:none}.l{fill:%s}"
            "@media (prefers-color-scheme:dark){.i{stroke:#ECE8F4}.if{fill:#ECE8F4}.m{fill:#332E47}.c{fill:#29253A}.p{fill:#C9B8E8}.pl{stroke:#C9B8E8}.l{fill:#8FCB98}}") % (INK, INK, MIST, CARD, PLUM, PLUM, LEAF)


def svg(w, h, body, page=True, align="xMidYMid"):
    css = f"<style>{PAGE_CSS}</style>" if page else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="{align} slice">{css}{body}</svg>'


def rings(cx, cy, radii, sw, cls, op=None):
    o = ""
    for r, a in zip(radii, op or [1] * len(radii)):
        o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" class="{cls}" stroke-width="{sw}" opacity="{a}"/>'
    return o


def wedge(cx, cy, r, a0, a1, cls):
    """filled pie slice from angle a0 to a1 in degrees (0 = right, clockwise)"""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    return f'<path d="M{cx:.0f} {cy:.0f}L{x0:.0f} {y0:.0f}A{r:.0f} {r:.0f} 0 0 1 {x1:.0f} {y1:.0f}Z" class="{cls}" opacity=".35"/>'


def blip(x, y, r, cls="l", halo_cls="i", sw=4):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*2.4:.0f}" class="{halo_cls}" stroke-width="{sw}" opacity=".35"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" class="{cls}"/>')


def a_hero():
    """on the Lilac band: rings, a plum sweep, one leaf blip. Fixed colours."""
    W = H = 1200
    cx, cy = 600, 600
    f = lambda c: f'fill="{c}"'
    o = f'<circle cx="{cx}" cy="{cy}" r="560" fill="{MIST}" fill-opacity=".35"/>'
    o += f'<path d="M{cx} {cy}V40A560 560 0 0 1 1160 {cy}Z" fill="{PLUM}" fill-opacity=".22"/>'
    for r, a in ((560, .9), (420, .6), (280, .6), (140, .6)):
        o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4" opacity="{a}"/>'
    o += f'<path d="M{cx} {cy}H1160" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    o += f'<path d="M{cx} 40V160M{cx} 1040V1160M40 {cy}H160" stroke="{INK}" stroke-width="4" stroke-linecap="round" opacity=".6"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="10" fill="{INK}"/>'
    o += f'<circle cx="905" cy="300" r="46" fill="none" stroke="{INK}" stroke-width="4" opacity=".4"/><circle cx="905" cy="300" r="20" fill="{LEAF}"/>'
    o += f'<circle cx="250" cy="820" r="9" fill="{INK}" opacity=".7"/><circle cx="470" cy="215" r="7" fill="{INK}" opacity=".5"/><circle cx="1020" cy="740" r="8" fill="{INK}" opacity=".6"/>'
    return svg(W, H, o, page=False)


def a_cta():
    """wide band on Lilac: three arcs and one leaf blip. Fixed colours."""
    W, H = 2100, 900
    cx, cy = 1560, 450
    o = ""
    for r, a in ((620, .5), (440, .6), (260, .8)):
        o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4" opacity="{a}"/>'
    o += f'<path d="M{cx} {cy}L{cx+440*math.cos(math.radians(-50)):.0f} {cy+440*math.sin(math.radians(-50)):.0f}A440 440 0 0 1 {cx+440:.0f} {cy}Z" fill="{PLUM}" fill-opacity=".25"/>'
    o += f'<path d="M{cx} {cy}H{cx+620}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="10" fill="{INK}"/>'
    o += f'<circle cx="{cx+300}" cy="{cy-210}" r="44" fill="none" stroke="{INK}" stroke-width="4" opacity=".4"/><circle cx="{cx+300}" cy="{cy-210}" r="19" fill="{LEAF}"/>'
    return svg(W, H, o, page=False, align="xMaxYMid")


def a_privacy():
    """on Paper: a phone outline holding a short list, a dashed boundary around it, one leaf mark."""
    W, H = 1600, 1200
    cx, cy = 800, 600
    o = f'<circle cx="{cx}" cy="{cy}" r="470" class="pl" stroke-width="4" stroke-dasharray="3 18" stroke-linecap="round" opacity=".7"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="360" class="m"/>'
    o += f'<rect x="{cx-170}" y="{cy-290}" width="340" height="580" rx="44" class="c i" stroke-width="5"/>'
    o += f'<path d="M{cx-40} {cy-250}H{cx+40}" class="i" stroke-width="5" stroke-linecap="round"/>'
    for k, y in enumerate((cy - 150, cy - 40, cy + 70)):
        o += f'<rect x="{cx-120}" y="{y}" width="240" height="80" rx="16" class="m i" stroke-width="3" opacity=".9"/>'
        o += f'<path d="M{cx-96} {y+40}H{cx+20}" class="i" stroke-width="5" stroke-linecap="round"/>'
        o += f'<circle cx="{cx+86}" cy="{y+40}" r="11" class="{"l" if k != 1 else "p"}"/>'
    o += f'<path d="M{cx-60} {cy+220}H{cx+60}" class="i" stroke-width="5" stroke-linecap="round" opacity=".5"/>'
    # a closed latch on the boundary
    lx, ly = cx + 470 * math.cos(math.radians(-35)), cy + 470 * math.sin(math.radians(-35))
    o += f'<circle cx="{lx:.0f}" cy="{ly:.0f}" r="46" class="c i" stroke-width="5"/><path d="M{lx-16:.0f} {ly+2:.0f}l11 11 22 -24" class="l" fill="none" stroke="{LEAF}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(W, H, o)


def a_404():
    """on Paper: an empty radar, the blip is gone."""
    W, H = 1600, 900
    cx, cy = 800, 450
    o = ""
    for r, a in ((380, 1), (270, .6), (160, .6)):
        o += f'<circle cx="{cx}" cy="{cy}" r="{r}" class="i" stroke-width="4" opacity="{a}"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="380" class="m" opacity=".5"/>'
    o += f'<path d="M{cx} {cy}V70A380 380 0 0 1 {cx+380*math.sin(math.radians(40)):.0f} {cy-380*math.cos(math.radians(40)):.0f}Z" class="p" opacity=".25"/>'
    o += f'<path d="M{cx} {cy}L{cx+380*math.sin(math.radians(40)):.0f} {cy-380*math.cos(math.radians(40)):.0f}" class="i" stroke-width="4" stroke-linecap="round"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="9" class="if"/>'
    o += f'<circle cx="{cx+190}" cy="{cy+120}" r="34" class="i" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round" opacity=".6"/>'
    o += f'<path d="M{cx-60} {cy-120}h-120M{cx-60} {cy-80}h-70" class="i" stroke-width="4" stroke-linecap="round" opacity=".0"/>'
    return svg(W, H, o)


def a_og():
    """1200x630 Lilac field with rings on the right; the card HTML adds wordmark, headline and the phone."""
    W, H = 1200, 630
    cx, cy = 930, 330
    o = f'<rect width="{W}" height="{H}" fill="{LILAC}"/>'
    for r, a in ((440, .5), (320, .55), (200, .7), (90, .8)):
        o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="3" opacity="{a}"/>'
    o += f'<path d="M{cx} {cy}V{cy-440}A440 440 0 0 1 {cx+440} {cy}Z" fill="{PLUM}" fill-opacity=".2"/>'
    o += f'<path d="M{cx} {cy}H{cx+440}" stroke="{INK}" stroke-width="3"/>'
    o += f'<circle cx="{cx-340}" cy="{cy-150}" r="30" fill="none" stroke="{INK}" stroke-width="3" opacity=".4"/><circle cx="{cx-340}" cy="{cy-150}" r="13" fill="{LEAF}"/>'
    return svg(W, H, o, page=False, align="xMaxYMid")


GEN = {"hero": a_hero, "cta": a_cta, "privacy": a_privacy, "404": a_404, "og": a_og}

# name -> (series, ratio, target width px, generator)
IMAGES = {
    "radar/hero": ("r", "1:1", 1200, "hero"),
    "radar/cta": ("r", "21:9", 2100, "cta"),
    "radar/privacy": ("r", "4:3", 1600, "privacy"),
    "radar/404": ("r", "16:9", 1600, "404"),
    "og/radar": ("r", "og", 1200, "og"),
}


def render(name):
    return GEN[IMAGES[name][3]]()


def frame(name):
    """(target width, target height) of the final raster, from the index"""
    series, ratio, w, *_ = IMAGES[name]
    rw, rh = RATIOS[ratio]
    return w, round(w * rh / rw)


# ---- pipeline: real image from assets-src/img if present, otherwise the SVG stand-in -----------------
import pathlib, subprocess, tempfile, html as _h, shutil

EXTS = (".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff")


def _source(name, srcroot):
    for e in EXTS:
        p = pathlib.Path(srcroot) / "img" / (name + e)
        if p.exists():
            return p
    return None


def _convert(src, dst, w, h):
    if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        tmp = pathlib.Path(t) / "x.png"
        subprocess.run(["magick", str(src), "-resize", f"{w}x{h}^", "-gravity", "center", "-extent", f"{w}x{h}", str(tmp)], check=True)
        subprocess.run(["cwebp", "-quiet", "-q", "80", str(tmp), "-o", str(dst)], check=True)


def prepare(name, root, srcroot):
    """Makes img/<name>.webp (+@2x) from a real source, or img/<name>.svg as a stand-in. Returns (kind, w1, h1)."""
    root = pathlib.Path(root)
    w2, h2 = frame(name)
    w1 = min(w2, max(w2 // 2, 1280))
    h1 = round(w1 * h2 / w2)
    base = root / "img" / name
    base.parent.mkdir(parents=True, exist_ok=True)
    src = _source(name, srcroot)
    if src and shutil.which("cwebp") and shutil.which("magick"):
        _convert(src, base.with_suffix(".webp"), w1, h1)
        _convert(src, pathlib.Path(str(base) + "@2x.webp"), w2, h2)
        base.with_suffix(".svg").unlink(missing_ok=True)
        return "webp", w1, h1
    base.with_suffix(".svg").write_text(render(name))
    return "svg", w1, h1


def tag(name, up, root, srcroot, alt="", eager=False, cls="fill"):
    kind, w, h = prepare(name, root, srcroot)
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    a = f'class="{cls}" width="{w}" height="{h}" alt="{_h.escape(alt)}"{load}'
    if kind == "webp":
        return f'<img src="{up}img/{name}.webp" srcset="{up}img/{name}@2x.webp 2x" {a}>'
    return f'<img src="{up}img/{name}.svg" {a}>'
