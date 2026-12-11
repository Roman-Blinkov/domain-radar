#!/usr/bin/env python3
"""Renders img/og-1200x630.png: stand-in (or real og/<name> image) plus the wordmark, via headless Chrome.
usage: python3 tools/og.py <name: studio|radar> "<headline>" "<sub line>" """
import sys, pathlib, subprocess, tempfile, html
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import standins
repo = pathlib.Path(__file__).resolve().parent.parent
root = repo / "public" if (repo / "public").is_dir() else repo
name, head, subl = sys.argv[1:4]
standins.prepare("og/" + name, root, repo / "assets-src")
ext = "webp" if (root / "img/og" / (name + ".webp")).exists() else "svg"
sig = standins.SIGNALS[standins.IMAGES["og/" + name][0]]
card = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:G;src:url('{root}/fonts/geist-latin.woff2');font-weight:100 900}}
@font-face{{font-family:GM;src:url('{root}/fonts/geistmono-latin.woff2');font-weight:100 900}}
html,body{{margin:0;width:1200px;height:630px;background:#0A0B0D;overflow:hidden}}
img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.t{{position:absolute;left:64px;bottom:64px;right:520px;color:#ECEEF0;font-family:G}}
.k{{font:500 16px GM;letter-spacing:.12em;text-transform:uppercase;color:#A0A6AE;display:flex;gap:10px;align-items:center}}
.k i{{width:10px;height:10px;border-radius:50%;background:{sig}}}
h1{{font-size:68px;line-height:1;letter-spacing:-.045em;font-weight:580;margin:18px 0 0}}
</style><img src="{root}/img/og/{name}.{ext}"><div class=t><div class=k><i></i>{html.escape(subl)}</div><h1>{html.escape(head)}</h1></div>"""
with tempfile.TemporaryDirectory() as t:
    f = pathlib.Path(t) / "c.html"; f.write_text(card)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--allow-file-access-from-files", "--force-device-scale-factor=1", "--window-size=1200,630", f"--screenshot={root}/img/og-1200x630.png", f"file://{f}"], check=True, capture_output=True)
print("ok")
