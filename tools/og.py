#!/usr/bin/env python3
"""Renders img/og-1200x630.png (brand v3): Lilac field, wordmark left, phone right (BRAND.md section 9), via headless Chrome.
usage: python3 tools/og.py radar "<headline>" "<sub line>" """
import sys, pathlib, subprocess, tempfile, html
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import standins
repo = pathlib.Path(__file__).resolve().parent.parent
root = repo
name, head, subl = sys.argv[1:4]
standins.prepare("og/" + name, root, repo / "assets-src")
card = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:G;src:url('{root}/fonts/geist-latin.woff2');font-weight:100 900}}
@font-face{{font-family:GM;src:url('{root}/fonts/geistmono-latin.woff2');font-weight:100 900}}
html,body{{margin:0;width:1200px;height:630px;background:#C9B8E8;overflow:hidden;color:#1E1B2A;font-family:G}}
.bg{{position:absolute;inset:0;width:100%;height:100%}}
.w{{position:absolute;left:72px;top:64px;display:flex;align-items:center;gap:16px;font:600 30px G;letter-spacing:-.02em}}
.w img{{width:48px;height:48px;border-radius:10px}}
.t{{position:absolute;left:72px;bottom:72px;width:560px}}
.k{{font:500 16px GM;letter-spacing:.08em;text-transform:uppercase;color:#4A4558}}
h1{{font-size:62px;line-height:1.04;letter-spacing:-.035em;font-weight:600;margin:16px 0 0}}
.ph{{position:absolute;right:96px;top:70px;width:290px;border-radius:32px;border:2px solid #1E1B2A;overflow:hidden;background:#fff}}
.ph img{{display:block;width:100%}}
</style><img class=bg src="{root}/img/og/{name}.svg"><div class=w><img src="{root}/img/icon-192.png">Domain Radar</div>
<div class=t><div class=k>{html.escape(subl)}</div><h1>{html.escape(head)}</h1></div>
<div class=ph><img src="{root}/img/en-tracker.jpg"></div>"""
with tempfile.TemporaryDirectory() as t:
    f = pathlib.Path(t) / "c.html"; f.write_text(card)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--allow-file-access-from-files", "--force-device-scale-factor=1", "--window-size=1200,630", f"--screenshot={root}/img/og-1200x630.png", f"file://{f}"], check=True, capture_output=True)
print("ok")
