# -*- coding: utf-8 -*-
"""
테마 썸네일 생성기: themes/*.html 의 미리보기(#preview)를 찍어 themes/thumbs/*.png 로 저장합니다.
글꼴: FONT_DIR(fontsource·galmuri npm 패키지 폴더)가 있으면 그 글꼴을 쓰고,
없으면 인터넷의 Google Fonts·jsdelivr에서 바로 불러옵니다(GitHub Actions 등 인터넷이 되는 환경).

    python3 tools/make_thumbs.py
"""
import asyncio, glob, json, os, re, threading, http.server, functools, io
from urllib.parse import urlparse, parse_qs
from playwright.async_api import async_playwright
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.environ.get("FONT_DIR", "/home/claude/fontpkgs/node_modules")
PORT = 8765
PKG = {"Jua":"jua","Gowun Dodum":"gowun-dodum","Gaegu":"gaegu","Do Hyeon":"do-hyeon","Gowun Batang":"gowun-batang","Sunflower":"sunflower"}

def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def end_headers(self):
            self.send_header("Access-Control-Allow-Origin", "*"); super().end_headers()
    h = functools.partial(Quiet, directory=FONT_DIR)
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), h).serve_forever()

def google_css(url):
    q = parse_qs(urlparse(url).query)
    out = []
    for fam in q.get("family", []):
        name = fam.split(":")[0].replace("+", " ")
        pkg = PKG.get(name)
        if not pkg: continue
        for f in sorted(glob.glob(f"{FONT_DIR}/@fontsource/{pkg}/[0-9]*.css")):
            css = open(f, encoding="utf-8").read()
            out.append(css.replace("url(./files/", f"url(http://127.0.0.1:{PORT}/@fontsource/{pkg}/files/"))
    return "\n".join(out)

def galmuri_css():
    css = open(f"{FONT_DIR}/galmuri/dist/galmuri.css", encoding="utf-8").read()
    return re.sub(r"url\((['\"]?)(?!http)([^)'\"]+)\1\)", lambda m: f"url(http://127.0.0.1:{PORT}/galmuri/dist/{m.group(2).lstrip('./')})", css)

async def main():
    local = os.path.isdir(FONT_DIR)
    if local: threading.Thread(target=serve, daemon=True).start()
    meta = json.load(open(f"{ROOT}/themes/themes.json", encoding="utf-8"))
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1180, "height": 900}, device_scale_factor=1)
        async def route(r):
            u = r.request.url
            if "fonts.googleapis.com" in u: return await r.fulfill(status=200, content_type="text/css", body=google_css(u))
            if "galmuri" in u and u.endswith(".css"): return await r.fulfill(status=200, content_type="text/css", body=galmuri_css())
            if u.startswith("http://127.0.0.1") or u.startswith("file:"): return await r.continue_()
            return await r.abort()
        if local: await pg.route("**/*", route)
        await pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='*{animation:none!important}';document.head.appendChild(s)})")
        for m in meta:
            await pg.goto(f"file://{ROOT}/themes/{m['v']}.html")
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(300 if local else 1500)
            png = await pg.locator("#preview").screenshot()
            im = Image.open(io.BytesIO(png)).convert("RGB")
            w = 880; im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            im.save(f"{ROOT}/themes/thumbs/{m['v']}.png", optimize=True)
            print("thumb", m["v"], im.size)
        await b.close()

asyncio.run(main())
