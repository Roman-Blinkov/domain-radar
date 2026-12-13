"""Renders docs/BRAND.md to the HTML body of the public /brand/ page.
A tiny markdown subset (headings, paragraphs, lists, tables, code, links, bold) plus visual hooks: swatches, contrast samples,
proportion bar, type specimens, icon lockups and do/don't pictures. All colour is applied through CSS classes (CSP: no inline styles)."""
import html, re

NAMES = {"paper": "FAFAF8", "card": "FFFFFF", "mist": "EFEAF8", "lilac": "C9B8E8", "plum": "5B3E96", "ink": "1E1B2A", "ink 2": "4A4558",
         "ink 3": "6B6580", "leaf": "2F6B3A", "leaf deep": "24502D", "amber": "8A5A00", "red": "B3261E", "night": "1D1A2B",
         "night surface": "29253A", "night surface 2": "332E47", "night text": "ECE8F4", "night text 2": "B7B0CA", "night text 3": "8F88A6",
         "night leaf": "8FCB98", "night amber": "F2C46B", "night red": "FF8A80"}


def esc(s):
    return html.escape(s, quote=False)


def inline(s, up=""):
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" rel="noopener">\1</a>', s)
    return s


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def hexes(text):
    return re.findall(r"#([0-9A-Fa-f]{6})\b", text)


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_blocks(md):
    lines = md.splitlines()
    out, i = [], 0
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
        elif l.startswith("#"):
            m = re.match(r"(#+)\s+(.*)", l)
            out.append(("h", len(m.group(1)), m.group(2).strip())); i += 1
        elif l.strip() == "---":
            out.append(("hr",)); i += 1
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(cells(lines[i])); i += 1
            out.append(("table", rows[0], [r for r in rows[2:]]))
        elif re.match(r"(- |\d+\. )", l):
            ordered = bool(re.match(r"\d+\. ", l))
            items = []
            while i < len(lines) and lines[i].strip() and (re.match(r"(- |\d+\. )", lines[i]) or lines[i].startswith(" ")):
                if re.match(r"(- |\d+\. )", lines[i]):
                    items.append(re.sub(r"^(- |\d+\. )", "", lines[i]))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append(("ol" if ordered else "ul", items))
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(#|\||- |\d+\. |---$)", lines[i]):
                para.append(lines[i].strip()); i += 1
            out.append(("p", " ".join(para)))
    return out


def table_html(head, rows):
    if head[:2] == ["Do", "Don't"]:
        o = '<div class="dd voice">'
        for good, bad in rows:
            o += f'<div class="ddc good"><span class="tag do">Do</span><q>{inline(good)}</q></div><div class="ddc bad"><span class="tag dont">Don\'t</span><q>{inline(bad)}</q></div>'
        return o + "</div>"
    first = head[0]
    extra = ""
    if first == "Token":
        extra = '<th scope="col">Swatch</th>'
    elif first == "Pair":
        extra = '<th scope="col">Sample</th>'
    o = '<div class="tw"><table><thead><tr>' + "".join(f'<th scope="col">{esc(h)}</th>' for h in head) + extra + "</tr></thead><tbody>"
    for r in rows:
        tds = "".join(f"<td>{inline(c)}</td>" for c in r)
        if first == "Token":
            hx = hexes(r[1])
            tds += f'<td><span class="sw h-{hx[0]}"></span></td>' if hx else '<td><span class="sw h-line"></span></td>'
        elif first == "Pair":
            tds += "<td>" + sample(r[0]) + "</td>"
        o += f"<tr>{tds}</tr>"
    return o + "</tbody></table></div>"


def sample(pair):
    m = re.match(r"(.+?) on (.+)$", pair)
    if not m:
        return ""
    fg, bg = m.group(1).lower().strip(), m.group(2).lower().strip()
    bgx = NAMES.get(bg)
    fgs = [fg]
    if "/" in fg:
        a, b = [x.strip() for x in fg.split("/")]
        fgs = [a, "night " + b]
    o = ""
    for f in fgs:
        fx = NAMES.get(f)
        if fx and bgx:
            o += f'<span class="smp f-{fx} b-{bgx}">Aa</span> '
    return o


def swatches(md):
    """cards for every colour of the two palette tables"""
    blocks = parse_blocks(md)
    tabs = [b for b in blocks if b[0] == "table" and b[1][0] == "Token"]
    o = ""
    for title, t, cls in (("Light", tabs[0], ""), ("Night (system dark mode)", tabs[1], " nightgrid")):
        o += f'<div class="swgroup"><span class="label">{title}</span><div class="swatches{cls}">'
        for r in t[2]:
            hx = hexes(r[1])
            cls_ = f"h-{hx[0]}" if hx else "h-line"
            val = f"#{hx[0]}" if hx else esc(r[1])
            o += f'<div class="swatch"><div class="chipc {cls_}"></div><div class="meta"><b>{esc(r[0])}</b><span>{val}</span>{esc(r[2])}</div></div>'
        o += "</div></div>"
    return o


def proportions():
    seg = (("Paper", 65, "FAFAF8", ""), ("Lilac", 20, "C9B8E8", ""), ("Ink", 12, "1E1B2A", " lt"), ("Leaf", 3, "2F6B3A", " lt"))
    return '<div class="prop" role="img" aria-label="Paper 65 percent, Lilac 20, Ink 12, Leaf 3">' + "".join(
        f'<span class="w{w} h-{h}{c}">{n if w > 10 else ""}</span>' for n, w, h, c in seg) + "</div>"


def specimen():
    return ('<div class="specimen"><div class="big">Aa 0123 Ёё</div><div class="big m">example.com</div>'
            '<div class="specrow"><small>Display, 56/56, 600, tabular</small><span class="ty-display t">93</span></div>'
            '<div class="specrow"><small>Headline, 28/34, 600</small><span class="ty-headline t">Calm, not alarm.</span></div>'
            '<div class="specrow"><small>Title, 20/26, 600</small><span class="ty-title t">example.com expires 03/14/2027</span></div>'
            '<div class="specrow"><small>Body, 16/24, 400</small><span class="ty-body t">Domain Radar reads public registry records, counts the days and reminds you in time.</span></div>'
            '<div class="specrow"><small>Body small, 14/20, 400</small><span class="ty-small t">Registry data may be incomplete, redacted or delayed.</span></div>'
            '<div class="specrow"><small>Label, 14/20, 500</small><span class="ty-label t">Remind me 30 days before</span></div>'
            '<div class="specrow"><small>Mono for domains, 16/22, 500</small><span class="ty-mono t">blinkov.com  03/19/2028  93 days</span></div>'
            '<div class="specrow"><small>Section label, 14/20, 500, sentence case</small><span class="ty-eyebrow t">Android · Free · No account</span></div></div>')


def logo(up):
    ic = f"{up}img/icon-192.png"
    wm = lambda c, label: f'<div class="lock {c}"><div class="wm"><img src="{ic}" width="36" height="36" alt="">Domain Radar</div><small>{label}</small></div>'
    o = '<div class="lockups">' + wm("on-paper", "On Paper") + wm("on-lilac", "On Lilac") + wm("on-night", "On Night: text turns Night text") + "</div>"
    o += ('<div class="sizes">' + "".join(f'<figure><img src="{ic}" width="{s}" height="{s}" alt="Domain Radar icon at {s} px">{s} px</figure>' for s in (24, 48, 96, 192))
          + '</div>')
    o += '<h3 id="do-and-dont-the-mark">Do and don\'t: the mark</h3><div class="dd three">'
    def card(kind, cls, text, stage="", alt=""):
        tag = '<span class="tag do">Do</span>' if kind else '<span class="tag dont">Don\'t</span>'
        return f'<div class="ddc {cls}"><div class="stage {stage}"><img src="{ic}" width="72" height="72" alt="{alt}"></div>{tag}<p>{text}</p></div>'
    o += card(True, "", "Use the mark as drawn, on Paper, Lilac or Night, with clear space of one ring radius.", alt="Icon as drawn")
    o += card(True, "", "Keep the Lilac square. On Lilac bands, put ink text next to it.", stage="lil", alt="Icon on a lilac band")
    o += card(False, "x-recolor", "Recolour the mark.", alt="Recoloured icon, wrong")
    o += card(False, "x-glow", "Add gradients, glow or shadow.", alt="Icon with glow, wrong")
    o += card(False, "x-stretch", "Stretch or squash it.", alt="Stretched icon, wrong")
    o += card(False, "x-rotate", "Rotate the sweep or the mark.", alt="Rotated icon, wrong")
    return o + "</div>"


def render(md, up="../"):
    blocks = parse_blocks(md)
    hooks = {"3.1": swatches(md), "3.2": proportions(), "4.": specimen(), "5.": logo(up)}
    out, cur, toc = [], None, []

    def flush():
        for k, v in hooks.items():
            if cur and cur.startswith(k):
                out.append(v)

    for b in blocks:
        t = b[0]
        if t == "h":
            level, text = b[1], b[2]
            flush()
            cur = None
            if level == 1:
                out.append(f'<h1 id="top">{inline(text)}</h1>')
            else:
                sid = slug(text)
                out.append(f'<h{level} id="{sid}">{inline(text)}</h{level}>')
                cur = re.match(r"[\d.]+", text).group(0) if re.match(r"\d", text) else None
                if cur and not cur.endswith("."):
                    cur = cur  # "3.1"
                if level == 2:
                    toc.append((sid, text))
        elif t == "p":
            out.append(f"<p>{inline(b[1])}</p>")
        elif t in ("ul", "ol"):
            out.append(f"<{t}>" + "".join(f"<li>{inline(i)}</li>" for i in b[1]) + f"</{t}>")
        elif t == "table":
            out.append(table_html(b[1], b[2]))
        elif t == "hr":
            out.append("")
    flush()
    toc_html = '<nav class="toc" aria-label="Contents"><span class="label">Contents</span><ol>' + "".join(f'<li><a href="#{i}">{inline(x)}</a></li>' for i, x in toc) + "</ol></nav>"
    return toc_html, "\n".join(out)
