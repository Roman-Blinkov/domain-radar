"""Static SVG stand-ins for the generated image series (docs/IMAGE-PROMPTS.md).

Every image has a final path `img/<series>/<name>.webp`. Until the real render is dropped into
assets-src/img/<series>/<name>.(png|jpg|webp), build.py writes one of these SVGs in the same frame.
Pure geometry, no JavaScript. The file is shared by both site repos: keep the two copies identical.
"""
import math, random

SIGNALS = {"s": "#FF5B22", "r": "#4DF0A0"}   # studio vermilion, radar phosphor
RATIOS = {"16:9": (1600, 900), "21:9": (2100, 900), "4:3": (1600, 1200), "3:2": (1800, 1200), "1:1": (1200, 1200)}

MATS = {
    "g": ("#262A30", "#1A1D21", "#111316", None),
    "t": ("#3B4046", "#2A2E33", "#1D2024", None),
    "w": ("rgba(190,208,214,.16)", "rgba(190,208,214,.08)", "rgba(190,208,214,.05)", "rgba(236,238,240,.30)"),
}


def slab(cx, cy, w, t, m, hole=False):
    d = w * .5
    top, l, r, st = MATS[m]
    s = f' stroke="{st}" stroke-width="1"' if st else ""
    o = f'<polygon points="{cx-w:.0f},{cy:.0f} {cx:.0f},{cy+d:.0f} {cx:.0f},{cy+d+t:.0f} {cx-w:.0f},{cy+t:.0f}" fill="{l}"{s}/>'
    o += f'<polygon points="{cx:.0f},{cy+d:.0f} {cx+w:.0f},{cy:.0f} {cx+w:.0f},{cy+t:.0f} {cx:.0f},{cy+d+t:.0f}" fill="{r}"{s}/>'
    o += f'<polygon points="{cx:.0f},{cy-d:.0f} {cx+w:.0f},{cy:.0f} {cx:.0f},{cy+d:.0f} {cx-w:.0f},{cy:.0f}" fill="{top}"{s}/>'
    o += f'<polyline points="{cx-w:.0f},{cy:.0f} {cx:.0f},{cy+d:.0f} {cx+w:.0f},{cy:.0f}" fill="none" stroke="rgba(236,238,240,.35)" stroke-width="1"/>'
    if hole:
        o += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{w*.09:.0f}" ry="{w*.045:.0f}" fill="#050607"/>'
    return o


class Canvas:
    def __init__(self, ratio, sig, anim=False):
        self.W, self.H = RATIOS[ratio]
        self.k = self.H / 900
        self.sig = sig
        self.anim = anim
        self.b = ""

    def add(self, s):
        self.b += s

    def halo(self, cx, cy, rx, ry, op=.30):
        self.add(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="url(#hz)" opacity="{op/.30:.2f}"/>')

    def thread(self, d_pts, w=2.5, glow=10, cls=True):
        pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in d_pts)
        self.add(f'<polyline points="{pts}" fill="none" stroke="{self.sig}" stroke-width="{glow}" opacity=".25" filter="url(#bl)" stroke-linejoin="round"/>')
        self.add(f'<polyline points="{pts}" fill="none" stroke="{self.sig}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{" class=\"th\"" if (cls and self.anim) else ""}/>')

    def bead(self, x, y, r=5):
        self.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*2.6:.0f}" fill="{self.sig}" opacity=".5" filter="url(#bl)"/>'
                 f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r*.7:.1f}" fill="{self.sig}"/>')

    def svg(self, align="xMaxYMid"):
        css = ""
        if self.anim:
            css = '<style>@media (prefers-reduced-motion:no-preference){.th{stroke-dasharray:6 14;animation:t 9s linear infinite}@keyframes t{to{stroke-dashoffset:-200}}}</style>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H}" preserveAspectRatio="{align} slice">{css}<defs>'
                '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0A0B0D"/><stop offset="1" stop-color="#15171B"/></linearGradient>'
                f'<radialGradient id="hz" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{self.sig}" stop-opacity=".30"/><stop offset="1" stop-color="{self.sig}" stop-opacity="0"/></radialGradient>'
                '<filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><filter-placeholder/></filter></defs>'
                f'<rect width="{self.W}" height="{self.H}" fill="url(#bg)"/>{self.b}</svg>').replace(
                    "<filter-placeholder/>", '<feGaussianBlur stdDeviation="6"/>')


def g_stack(c, fx=.68, fb=.78, n=7, gap=62, w0=330, mats="wgtwgwg", ghost=False):
    k = c.k
    cx, base, gap, w0 = fx * c.W, fb * c.H, gap * k, w0 * k
    top_y = base - (n - 1) * gap
    if ghost:
        for i in range(n):
            c.add(f'<g opacity=".18" filter="url(#bl)">{slab(cx-250*k, base-i*gap*.8-40*k, w0*.8, 14, mats[i % len(mats)])}</g>')
    c.halo(cx, (top_y + base) / 2 + 40 * k, w0 * 1.1, (base - top_y) * .55 + 60 * k)
    c.add(f'<line x1="{cx:.0f}" y1="{top_y-80*k:.0f}" x2="{cx:.0f}" y2="{base+16:.0f}" stroke="{c.sig}" stroke-width="2.5"{" class=\"th\"" if c.anim else ""} opacity=".95"/>')
    c.add(f'<line x1="{cx:.0f}" y1="{top_y-80*k:.0f}" x2="{cx:.0f}" y2="{base+16:.0f}" stroke="{c.sig}" stroke-width="10" opacity=".25" filter="url(#bl)"/>')
    for i in range(n - 1, -1, -1):
        m = mats[i % len(mats)]
        w = w0 - (i % 3) * 18 * k
        c.add(slab(cx, base - i * gap, w, 14 if m != "w" else 10, m, hole=(i == n - 1)))
    c.add(f'<line x1="{cx:.0f}" y1="{top_y-80*k:.0f}" x2="{cx:.0f}" y2="{top_y+gap*.55:.0f}" stroke="{c.sig}" stroke-width="3"/>')
    c.bead(cx, top_y - 4, 5)


def g_discs(c, fx=.68, fy=.52, n=6, rx=360, ry=150, gap=38):
    k = c.k
    cx, cy, rx, ry, gap = fx * c.W, fy * c.H, rx * k, ry * k, gap * k
    c.halo(cx, cy, rx * 1.3, ry * 2.2)
    for i in range(n - 1, -1, -1):
        y = cy + (n - 1 - i) * gap - (n - 1) * gap / 2
        rr, ryy = rx * (1 - .045 * (n - 1 - i)), ry * (1 - .045 * (n - 1 - i))
        top, l, r, st = MATS["w" if i % 2 == 0 else "g"]
        s = f' stroke="{st}"' if st else ""
        c.add(f'<path d="M{cx-rr:.0f},{y:.0f} a{rr:.0f},{ryy:.0f} 0 0 0 {2*rr:.0f},0 v14 a{rr:.0f},{ryy:.0f} 0 0 1 {-2*rr:.0f},0z" fill="{l}"{s}/>')
        c.add(f'<ellipse cx="{cx:.0f}" cy="{y:.0f}" rx="{rr:.0f}" ry="{ryy:.0f}" fill="{top}"{s}/>')
        if i == n - 1:
            for q in (.25, .5, .75):
                c.add(f'<ellipse cx="{cx:.0f}" cy="{y:.0f}" rx="{rr*q:.0f}" ry="{ryy*q:.0f}" fill="none" stroke="rgba(236,238,240,.22)"/>')
            ex, ey = cx + rr * .95, y - ryy * .35
            c.add(f'<path d="M{cx:.0f},{y:.0f} L{ex:.0f},{ey:.0f} A{rr:.0f},{ryy:.0f} 0 0 1 {cx+rr*.55:.0f},{y-ryy*.85:.0f}Z" fill="{c.sig}" opacity=".16"/>')
            c.thread([(cx, y), (ex, ey)])
            c.bead(ex, ey, 5)


def g_grid(c, fx=.5, n=3, spacing=190, size=90):
    k = c.k
    cx = fx * c.W
    sp, sz = spacing * k, size * k
    c.halo(cx, c.H * .52, 620 * k, 260 * k)
    pts = [(cx + (cc - r) * sp, c.H * .36 + (cc + r) * sp / 2) for r in range(n) for cc in range(n)]
    order = [0, 1, 2, 5, 4, 3, 6, 7, 8] if n == 3 else list(range(len(pts)))
    path = [pts[i] for i in order]
    c.thread(path, glow=9)
    for (x, y), m in zip(pts, "gtgwgtgwg" * 3):
        c.add(slab(x, y, sz, 12, m))
    c.bead(*path[-1], 5)


def g_band(c, fx=.72):
    k = c.k
    cx = fx * c.W
    c.halo(cx, c.H * .53, 520 * k, 220 * k)
    c.add(slab(cx - 170 * k, c.H * .58, 230 * k, 22, "w") + slab(cx + 170 * k, c.H * .58, 230 * k, 22, "g"))
    c.thread([(cx - 300 * k, c.H * .56), (cx + 330 * k, c.H * .555)])
    c.bead(cx + 330 * k, c.H * .555, 5)


def g_pulses(c, fx=.7, seed=1, count=150):
    """a dense field converging into one clean line, which crosses an ordered grid"""
    r = random.Random(seed)
    k = c.k
    cx, cy = fx * c.W, c.H * .52
    x0 = c.W * .22
    c.halo(cx, cy, 480 * k, 260 * k)
    for _ in range(count):
        x = r.uniform(x0, cx - 260 * k)
        y = cy + r.gauss(0, 150 * k) * (1 - (x - x0) / (cx - 260 * k - x0) * .85)
        c.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.4,3):.1f}" fill="#9AA1A9" opacity="{r.uniform(.25,.8):.2f}"/>')
    for i, m in enumerate("gwg"):
        c.add(slab(cx + 20 * k, cy + (i - 1) * 70 * k, 240 * k, 14, m))
    c.thread([(cx - 260 * k, cy), (cx + 300 * k, cy)])
    c.bead(cx + 300 * k, cy, 5)


def g_lattice(c, fx=.66, seed=2, roads=False):
    """top-down network of poles and spans; one route lit"""
    r = random.Random(seed)
    k = c.k
    cx, cy = fx * c.W, c.H * .52
    c.halo(cx, cy, 560 * k, 300 * k)
    nodes = []
    for i in range(9):
        a = i / 8
        nodes.append((cx - 420 * k + a * 840 * k, cy + math.sin(a * 5 + seed) * 150 * k + r.uniform(-30, 30) * k))
    ghost = []
    for j in (-1, 1):
        ghost.append([(x + 0, y + j * (120 + r.uniform(0, 80)) * k) for x, y in nodes])
    for line in ghost:
        pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in line)
        c.add(f'<polyline points="{pts}" fill="none" stroke="rgba(236,238,240,.18)" stroke-width="1.2"{" stroke-dasharray=\"2 7\"" if roads else ""}/>')
        for x, y in line:
            c.add(f'<rect x="{x-4:.0f}" y="{y-4:.0f}" width="8" height="8" fill="#3B4046" stroke="rgba(236,238,240,.3)"/>')
    for (x1, y1), (x2, y2) in zip(nodes, ghost[0]):
        pass
    c.thread(nodes, glow=9)
    for x, y in nodes:
        c.add(f'<rect x="{x-7:.0f}" y="{y-7:.0f}" width="14" height="14" fill="#262A30" stroke="rgba(236,238,240,.45)"/>'
              f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2" fill="{c.sig}"/>')
    c.bead(*nodes[-1], 5)


def g_gate(c, fx=.66, seed=3):
    """many thin paths enter one narrow aperture and leave as one"""
    r = random.Random(seed)
    k = c.k
    gx, cy = fx * c.W, c.H * .52
    c.halo(gx, cy, 420 * k, 220 * k)
    for _ in range(26):
        y = cy + r.uniform(-280, 280) * k
        c.add(f'<path d="M{c.W*.18:.0f},{y:.0f} C{gx-300*k:.0f},{y:.0f} {gx-160*k:.0f},{cy:.0f} {gx:.0f},{cy+r.uniform(-8,8)*k:.0f}" fill="none" stroke="rgba(236,238,240,.22)" stroke-width="1"/>')
    c.add(slab(gx, cy - 70 * k, 150 * k, 18, "g") + slab(gx, cy + 70 * k, 150 * k, 18, "t"))
    c.thread([(gx - 120 * k, cy), (gx + 330 * k, cy)])
    c.bead(gx + 330 * k, cy, 5)


GEN = {"stack": g_stack, "discs": g_discs, "grid": g_grid, "band": g_band, "pulses": g_pulses, "lattice": g_lattice, "gate": g_gate}

# name -> (series, ratio, target width px, generator, kwargs, anim, alignment)
def _i(series, ratio, w, gen, anim=False, align="xMaxYMid", **kw):
    return (series, ratio, w, gen, kw, anim, align)

IMAGES = {
    # studio, hero and band images
    "studio/hero-home": _i("s", "16:9", 2400, "stack", True, ghost=True),
    "studio/hero-services": _i("s", "21:9", 2800, "discs", n=5, fx=.72),
    "studio/hero-expertise": _i("s", "21:9", 2800, "stack", n=13, gap=44, w0=230, fx=.72, mats="wgtgwgtgw", fb=.9),
    "studio/hero-work": _i("s", "21:9", 2800, "grid", fx=.72),
    "studio/hero-approach": _i("s", "21:9", 2800, "band", fx=.7),
    "studio/hero-about": _i("s", "21:9", 2800, "discs", n=3, fx=.72, rx=420, ry=170),
    "studio/cta-band": _i("s", "21:9", 2800, "band", True, fx=.74),
    "studio/hero-apps": _i("s", "16:9", 2400, "discs", n=4, fx=.7),
    # expertise tiles (4:3, centred)
    "expertise/ai": _i("s", "4:3", 1600, "gate", align="xMidYMid", fx=.55, seed=4),
    "expertise/backend": _i("s", "4:3", 1600, "stack", align="xMidYMid", fx=.5, fb=.82, n=5, gap=80, w0=300, mats="gtgwg"),
    "expertise/architecture": _i("s", "4:3", 1600, "grid", align="xMidYMid", fx=.5),
    "expertise/kubernetes": _i("s", "4:3", 1600, "grid", align="xMidYMid", fx=.5, spacing=210, size=80),
    "expertise/virtualisation": _i("s", "4:3", 1600, "discs", align="xMidYMid", fx=.5, n=4, rx=340, ry=140),
    "expertise/linux": _i("s", "4:3", 1600, "stack", align="xMidYMid", fx=.5, fb=.84, n=6, gap=74, w0=320, mats="tgtgwg"),
    "expertise/storage": _i("s", "4:3", 1600, "discs", align="xMidYMid", fx=.5, n=6, rx=360, ry=150, gap=44),
    "expertise/networking": _i("s", "4:3", 1600, "lattice", align="xMidYMid", fx=.5, seed=5),
    "expertise/security": _i("s", "4:3", 1600, "gate", align="xMidYMid", fx=.5, seed=6),
    "expertise/data": _i("s", "4:3", 1600, "stack", align="xMidYMid", fx=.5, fb=.84, n=4, gap=96, w0=340, mats="wgwg"),
    "expertise/observability": _i("s", "4:3", 1600, "pulses", align="xMidYMid", fx=.62, seed=7, count=90),
    "expertise/mail-dns": _i("s", "4:3", 1600, "band", align="xMidYMid", fx=.5),
    "expertise/mobile-desktop": _i("s", "4:3", 1600, "stack", align="xMidYMid", fx=.5, fb=.82, n=3, gap=110, w0=360, mats="gwt"),
    # cases (3:2, centred)
    "cases/sms-vote": _i("s", "3:2", 1800, "pulses", align="xMidYMid", fx=.66, seed=11),
    "cases/game-backend": _i("s", "3:2", 1800, "stack", align="xMidYMid", fx=.55, fb=.82, n=6, gap=70, w0=310, mats="wgwgtg", ghost=True),
    "cases/gxp-data": _i("s", "3:2", 1800, "stack", align="xMidYMid", fx=.55, fb=.82, n=5, gap=80, w0=320, mats="wwgwt"),
    "cases/analytics-tb": _i("s", "3:2", 1800, "pulses", align="xMidYMid", fx=.62, seed=12, count=210),
    "cases/gis-grid": _i("s", "3:2", 1800, "lattice", align="xMidYMid", fx=.52, seed=2),
    "cases/gis-roads": _i("s", "3:2", 1800, "lattice", align="xMidYMid", fx=.52, seed=9, roads=True),
    "cases/security-product": _i("s", "3:2", 1800, "stack", align="xMidYMid", fx=.55, fb=.82, n=4, gap=96, w0=330, mats="gtwg"),
    "cases/ai-gateway": _i("s", "3:2", 1800, "gate", align="xMidYMid", fx=.58, seed=13),
    "cases/self-hosted": _i("s", "3:2", 1800, "stack", align="xMidYMid", fx=.55, fb=.84, n=5, gap=84, w0=320, mats="gtgtw"),
    "cases/finance": _i("s", "3:2", 1800, "grid", align="xMidYMid", fx=.52, spacing=180, size=84),
    # radar
    "radar/hero": _i("r", "16:9", 2400, "discs", True, n=6, fx=.74, fy=.45, rx=430, ry=170),
    "radar/features": _i("r", "21:9", 2800, "grid", fx=.72),
    "radar/steps": _i("r", "21:9", 2800, "gate", fx=.7, seed=21),
    "radar/privacy": _i("r", "4:3", 1600, "discs", align="xMidYMid", fx=.5, n=3, rx=380, ry=160),
    "radar/cta": _i("r", "21:9", 2800, "discs", True, n=5, fx=.74, rx=380, ry=150),
    "radar/404": _i("r", "16:9", 2000, "band", fx=.7),
    "og/studio": _i("s", "16:9", 2400, "stack", False, ghost=True),
    "og/radar": _i("r", "16:9", 2400, "discs", False, n=6, fx=.74, fy=.45, rx=430, ry=170),
}


def render(name):
    series, ratio, w, gen, kw, anim, align = IMAGES[name]
    c = Canvas(ratio, SIGNALS[series], anim)
    kw = dict(kw)
    GEN[gen](c, **kw)
    return c.svg(align)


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
