# -*- coding: utf-8 -*-
"""
테마 레퍼런스 페이지 생성기
-------------------------------------------------------------
테마 하나 = tools/themes/<id>.json 파일 하나입니다.
JSON을 추가·수정한 뒤 아래 명령을 실행하면 themes/ 폴더의
테마 페이지(.html), AI용 사양(.md), 갤러리(index.html), themes.json, themes.js 가 다시 만들어집니다.

    python3 tools/build_themes.py          # 페이지 생성 (검사 포함)
    python3 tools/make_thumbs.py           # 미리보기 이미지 생성

JSON 형식과 디자인 규칙은 THEME_DESIGN_GUIDE.md 를 보세요.
"""
import glob, html, json, os, re, sys, textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "themes")
SRC = os.path.join(ROOT, "tools", "themes")
BASE_URL = "https://heewonsong1114.github.io/math-app-prompt-maker/themes/"

EXPRS = [("basic", "기본"), ("happy", "정답·기쁨"), ("confused", "오답·갸웃"), ("cheer", "응원")]
ROLES = ["배경", "카드", "주색", "보조", "강조", "글자", "선", "정답", "오답"]
VOCAB_KEYS = ["점수", "단계·레벨", "시작하기", "다음 문제", "정답", "오답", "결과 화면"]
KINDS = ["착용(머리)", "착용(몸)", "먹이", "능력", "소품", "보상"]


def svg_wrap(inner, label):
    return f'<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="{html.escape(label)}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'

def strip_svg(s):
    """<svg ...> 겉 태그가 붙어 있으면 떼어 내고 안쪽 내용만 남김"""
    s = (s or "").strip()
    m = re.match(r"^<svg[^>]*>(.*)</svg>$", s, re.S)
    return m.group(1).strip() if m else s

# ────────────────────────────────────────────────────────────
#  테마 JSON 불러오기와 검사
# ────────────────────────────────────────────────────────────
def lum(hexcode):
    h = hexcode.lstrip("#")
    r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

def load_theme(path):
    errs, warns = [], []
    try:
        d = json.load(open(path, encoding="utf-8"))
    except json.JSONDecodeError as e:
        return None, [f"JSON 문법 오류 {e.lineno}번째 줄 {e.colno}번째 글자: {e.msg} (SVG 안의 큰따옴표는 \\\" 로 써야 해요)"], warns
    need = ["id", "name", "short", "concept", "palette", "primary_ink", "primary_dark", "fonts", "radius", "bw",
            "shadow", "btn_shadow", "bg_css", "character", "items", "vocab", "motion", "dos", "donts"]
    for k in need:
        if k not in d: errs.append(f"필수 항목 없음: {k}")
    if errs: return None, errs, warns
    if not re.fullmatch(r"[a-z0-9-]+", d["id"]): errs.append("id는 영어 소문자·숫자·하이픈만")
    if os.path.basename(path) != d["id"] + ".json": errs.append("파일 이름이 id와 달라요")
    pal = {p["role"]: p for p in d["palette"]}
    for r in ROLES:
        if r not in pal: errs.append(f"팔레트 역할 없음: {r}")
        elif not re.fullmatch(r"#[0-9A-Fa-f]{6}", pal[r]["hex"]): errs.append(f"색 코드 형식 오류: {r}")
    if not errs:
        if lum(pal["배경"]["hex"]) < 0.6: errs.append("배경이 너무 어두워요(밝은 배경만 허용)")
        if contrast(pal["글자"]["hex"], pal["배경"]["hex"]) < 4.5: errs.append("글자와 배경의 대비가 부족해요(4.5 이상)")
        if contrast(pal["글자"]["hex"], pal["카드"]["hex"]) < 4.5: errs.append("글자와 카드의 대비가 부족해요(4.5 이상)")
        if contrast(d["primary_ink"], pal["주색"]["hex"]) < 2.5: warns.append("주색 버튼 글자 대비가 낮아요")
    for f in ("head", "body", "css"):
        if f not in d["fonts"]: errs.append(f"fonts.{f} 없음")
    ch = d["character"]
    for k, _ in EXPRS:
        if not ch.get("svg", {}).get(k): errs.append(f"캐릭터 표정 없음: {k}")
    vk = [v["from"] for v in d["vocab"]]
    for k in VOCAB_KEYS:
        if k not in vk: errs.append(f"세계관 표현 없음: {k}")
    if len(d["items"]) < 4: warns.append("아이템이 4개 미만이에요")
    g = d.get("game")
    if not g: warns.append("대표 게임 형태(game)가 없어요")
    else:
        for k in GAME_KEYS:
            if k not in g: errs.append(f"game.{k} 없음")
    adir = os.path.join(OUT, "assets", d["id"])
    def need_file(f, what):
        if f and not os.path.isfile(os.path.join(adir, f)): errs.append(f"그림 파일 없음({what}): themes/assets/{d['id']}/{f}")
    for it in d["items"]:
        if it.get("kind") not in KINDS: errs.append(f"아이템 종류 오류: {it.get('name')} → {KINDS} 중 하나")
        if not it.get("svg") and not it.get("img"): errs.append(f"아이템에 svg나 img가 없음: {it.get('name')}")
        need_file(it.get("img"), it.get("name"))
        o = it.get("overlay")
        for f in (o.values() if isinstance(o, dict) else [o]): need_file(f, it.get("name") + " 착용 레이어")
    for a in (d.get("game") or {}).get("art", []): need_file(a.get("img"), "게임용 그림 " + a.get("name", ""))
    im = d.get("images") or {}
    for k, f in (im.get("character") or {}).items(): need_file(f, "캐릭터 " + k)
    need_file(im.get("dressed"), "꾸민 모습"); need_file(im.get("scene"), "배경")
    for c in d.get("cast", []):
        for k, f in c.get("img", {}).items(): need_file(f, c["name"] + " " + k)
    blob = json.dumps(d, ensure_ascii=False)
    if re.search(r'<image|href=\\?"http|xlink:href|<script|url\(http', re.sub(r'"css": "[^"]*"', "", blob)):
        errs.append("외부 이미지·스크립트 링크는 쓸 수 없어요(SVG 도형으로 직접 그리기)")
    if errs: return None, errs, warns
    t = dict(d)
    t["palette"] = [(p["role"], p["name"], p["hex"]) for p in d["palette"]]
    t["vocab"] = [(v["from"], v["to"]) for v in d["vocab"]]
    t["extra_css"] = d.get("extra_css", ""); t["decor"] = d.get("decor", ""); t["scene"] = strip_svg(d.get("scene", ""))
    svg = {k: strip_svg(v) for k, v in ch["svg"].items()}
    t["char"] = dict(name=ch["name"], desc=ch["desc"], fn=lambda k, svg=svg: svg[k])
    t["item_list"] = [(it["name"], it["kind"], strip_svg(it["svg"])) for it in d["items"] if it.get("svg")]
    t["items_full"] = d["items"]; t["images"] = d.get("images") or {}; t["cast"] = d.get("cast", [])
    t["has_img"] = bool(t["images"].get("character"))
    t["game"] = d.get("game")
    return t, errs, warns

def load_all():
    themes, bad = [], False
    for p in sorted(glob.glob(os.path.join(SRC, "*.json"))):
        if os.path.basename(p).startswith("_"): continue
        t, errs, warns = load_theme(p)
        name = os.path.basename(p)
        for w in warns: print(f"  ⚠ {name}: {w}")
        if errs:
            bad = True
            for e in errs: print(f"  ✗ {name}: {e}")
        else:
            themes.append(t)
    if bad:
        sys.exit("검사를 통과하지 못한 테마가 있어 중단했어요. 위 ✗ 항목을 고쳐 주세요.")
    return sorted(themes, key=lambda t: (t.get("order", 99), t["id"]))

# ────────────────────────────────────────────────────────────
#  공통 구성 요소 CSS (테마 값은 CSS 변수로)
# ────────────────────────────────────────────────────────────
COMPONENT_CSS = """
.t-app{font-family:var(--fb);color:var(--ink);border-radius:var(--r);border:var(--bw) solid var(--line);overflow:hidden;position:relative}
.t-title{font-family:var(--fh);color:var(--ink);line-height:1.2}
.t-card{background:var(--card);border:var(--bw) solid var(--line);border-radius:var(--r);box-shadow:var(--shadow);padding:18px}
.t-btn{font-family:var(--fh);font-size:18px;background:var(--primary);color:var(--primary-ink);border:var(--bw) solid var(--primary-dark);
  border-radius:var(--r);box-shadow:var(--btn-shadow);padding:12px 22px;cursor:pointer;transition:transform .08s, box-shadow .08s}
.t-btn:active{transform:translateY(4px);box-shadow:none}
.t-btn.sub{background:var(--card);color:var(--ink);border-color:var(--line);box-shadow:var(--shadow)}
.t-choice{display:block;width:100%;text-align:left;font-family:var(--fb);font-size:16px;background:var(--card);color:var(--ink);
  border:var(--bw) solid var(--line);border-radius:calc(var(--r) * .7);padding:12px 14px;cursor:pointer}
.t-choice.is-correct{border-color:var(--good);background:color-mix(in srgb, var(--good) 14%, white);font-weight:700}
.t-choice.is-wrong{border-color:var(--bad);background:color-mix(in srgb, var(--bad) 12%, white)}
.t-chip{display:inline-flex;align-items:center;gap:6px;font-family:var(--fh);background:var(--card);border:var(--bw) solid var(--line);
  border-radius:999px;padding:4px 12px;font-size:15px}
.t-progress{height:14px;background:color-mix(in srgb, var(--line) 60%, white);border-radius:999px;overflow:hidden}
.t-progress span{display:block;height:100%;background:var(--secondary);border-radius:inherit}
.t-bubble{position:relative;background:var(--card);border:var(--bw) solid var(--line);border-radius:calc(var(--r) * .8);padding:10px 14px;font-family:var(--fh);font-size:16px}
.t-bubble::after{content:"";position:absolute;left:-9px;top:18px;width:14px;height:14px;background:var(--card);border-left:var(--bw) solid var(--line);border-bottom:var(--bw) solid var(--line);transform:rotate(45deg)}
@keyframes t-float{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}
@keyframes t-bounce{0%,100%{transform:translateY(0)}30%{transform:translateY(-14px)}60%{transform:translateY(0)}80%{transform:translateY(-6px)}}
@keyframes t-tilt{0%,100%{transform:rotate(0)}25%{transform:rotate(-8deg)}75%{transform:rotate(8deg)}}
@keyframes t-pop{0%{transform:scale(.4);opacity:0}70%{transform:scale(1.15);opacity:1}100%{transform:scale(1)}}
.char{animation:t-float 3s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
""".strip()

def tokens_css(t):
    p = {r: h for r, _, h in t["palette"]}
    return textwrap.dedent(f"""\
    :root{{
      --bg:{p['배경']}; --card:{p['카드']}; --primary:{p['주색']}; --primary-ink:{t['primary_ink']}; --primary-dark:{t['primary_dark']};
      --secondary:{p['보조']}; --accent:{p['강조']}; --ink:{p['글자']}; --line:{p['선']}; --good:{p['정답']}; --bad:{p['오답']};
      --r:{t['radius']}; --bw:{t['bw']}; --shadow:{t['shadow']}; --btn-shadow:{t['btn_shadow']};
      --fh:'{t['fonts']['head']}', 'Gowun Dodum', sans-serif; --fb:'{t['fonts']['body']}', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
    }}""")

def char_svgs(t):
    return {k: svg_wrap(t["char"]["fn"](k), f'{t["char"]["name"]} {lab}') for k, lab in EXPRS}

def ov_main(it):
    """착용 레이어: 파일 하나 또는 표정별 파일 묶음 {basic, happy, confused, cheer}"""
    o = it.get("overlay"); return o.get("basic") if isinstance(o, dict) else o
def ov_files(it):
    o = it.get("overlay"); return list(o.values()) if isinstance(o, dict) else ([o] if o else [])
def ov_desc(t, it):
    o = it["overlay"]
    if isinstance(o, dict): return " / ".join(f"{dict(EXPRS)[k]} {url(t, f)}" for k, f in o.items())
    return url(t, o)

def rel(t, f):  return f"assets/{t['id']}/{f}"            # 페이지에서 쓰는 상대 주소
def url(t, f):  return f"{BASE_URL}assets/{t['id']}/{f}"   # AI에게 주는 절대 주소

def char_view(t, sv, k):
    """그림 파일이 있으면 이미지, 없으면 SVG"""
    f = (t["images"].get("character") or {}).get(k)
    if f: return f'<img src="{rel(t, f)}" alt="{html.escape(t["char"]["name"])} {dict(EXPRS)[k]}">'
    return sv[k]

# ────────────────────────────────────────────────────────────
#  미리보기 목업 (썸네일도 여기서 찍음)
# ────────────────────────────────────────────────────────────
def mock(t, sv):
    v = dict(t["vocab"])
    return f"""
<div class="mock" id="{'preview-ui' if t.get('game') else 'preview'}">
  <div class="t-app screen start" style="{t['bg_css']}{f"background:url({rel(t, t['images']['scene'])}) center/cover;" if t['images'].get('scene') else ''}">
    {'' if t['images'].get('scene') else (f'<svg class="scene" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{t["scene"]}</svg>' if t.get("scene") else t['decor'])}
    <div class="start-inner">
      <div class="char big">{char_view(t, sv, 'basic')}</div>
      <h3 class="t-title" style="font-size:30px;margin:8px 0 4px">극한 나라 여행</h3>
      <p style="margin:0 0 16px">{html.escape(t['char']['name'])}와 함께 떠나요</p>
      <button class="t-btn">{html.escape(v['시작하기'])}</button>
    </div>
  </div>
  <div class="t-app screen quiz" style="{t['bg_css']}">
    <div class="topbar">
      <span class="t-chip">★ 12 {html.escape(v['점수'])}</span>
      <span class="t-title" style="font-size:16px">{html.escape(v['단계·레벨'])} 2 / 5</span>
    </div>
    <div class="t-progress"><span style="width:40%"></span></div>
    <div class="t-card qcard">
      <div class="t-title" style="font-size:15px;opacity:.75;margin-bottom:6px">문제 3</div>
      <div class="q">x가 1에 가까워질 때<br>f(x) = x + 2 의 값은 어디로 가까워질까요?</div>
      <div class="choices">
        <button class="t-choice">① 1</button>
        <button class="t-choice">② 2</button>
        <button class="t-choice is-correct">③ 3</button>
        <button class="t-choice">④ 없다</button>
      </div>
    </div>
    <div class="talk">
      <div class="char small">{char_view(t, sv, 'happy')}</div>
      <div class="t-bubble">{html.escape(v['정답'])} ★ +3</div>
    </div>
    <div style="text-align:right"><button class="t-btn">{html.escape(v['다음 문제'])} →</button></div>
  </div>
</div>"""

PAGE_CSS = """
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--fb);line-height:1.65;font-size:16px;word-break:keep-all}
.wrap{max-width:1120px;margin:0 auto;padding:28px 20px 60px}
a{color:var(--primary-dark)}
.hero{display:flex;gap:20px;align-items:center;flex-wrap:wrap;margin-bottom:18px}
.hero h1{font-family:var(--fh);font-size:clamp(30px,5vw,46px);margin:0;line-height:1.1}
.hero p{margin:6px 0 0;max-width:640px}
.links{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.links a{font-size:14px;background:var(--card);border:var(--bw) solid var(--line);border-radius:999px;padding:5px 12px;text-decoration:none;color:var(--ink)}
.ai-note{background:var(--card);border:var(--bw) dashed var(--primary);border-radius:12px;padding:14px 16px;font-size:14.5px;margin:10px 0 26px}
h2{font-family:var(--fh);font-size:24px;margin:38px 0 12px}
.mock{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:18px}
.screen{min-height:430px;padding:20px}
.start{display:grid;place-items:center;text-align:center}
.start-inner{position:relative;z-index:1}
.quiz{display:flex;flex-direction:column;gap:12px}
.topbar{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:1}
.qcard{position:relative;z-index:1}
.q{font-size:17px;margin-bottom:12px}
.choices{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.talk{display:flex;align-items:center;gap:12px;position:relative;z-index:1}
.char.big svg,.char.big img{width:150px;height:150px;display:block;margin:0 auto}
.char.small svg,.char.small img{width:84px;height:84px;display:block}
.start-inner{background:color-mix(in srgb, var(--card) 72%, transparent);border-radius:var(--r);padding:16px 22px}
.imgs{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.imgs figure{margin:0;background:var(--card);border:var(--bw) solid var(--line);border-radius:var(--r);padding:10px;text-align:center}
.imgs img{width:100%;height:auto;display:block}
.imgs figcaption b{display:block;font-family:var(--fh);font-weight:400}
.imgs figcaption span{font-size:12.5px;opacity:.7;word-break:break-all}
.stack{position:relative;aspect-ratio:1}.stack img{position:absolute;inset:0}
.fallback{opacity:.9}.fallback summary{cursor:pointer;font-family:var(--fh);font-size:18px;margin:26px 0 8px}
.scene{position:absolute;inset:0;width:100%;height:100%;z-index:0}
.decor{position:absolute;pointer-events:none;opacity:.95}
.decor.d1{width:130px;top:14px;right:14px}
.decor.d2{width:150px;bottom:10px;left:10px}
.chars{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.chars figure{margin:0;background:var(--card);border:var(--bw) solid var(--line);border-radius:var(--r);padding:12px;text-align:center}
.chars svg{width:100%;max-width:130px;height:auto}
.chars figcaption{font-family:var(--fh)}
.items{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:12px}
.items figure{margin:0;background:var(--card);border:var(--bw) solid var(--line);border-radius:var(--r);padding:10px;text-align:center}
.items svg{width:100%;max-width:110px;height:auto}
.items figcaption b{display:block;font-family:var(--fh);font-weight:400}
.items figcaption span{font-size:12.5px;opacity:.7}
.items .worn{grid-row:span 2;display:flex;flex-direction:column;justify-content:center;border-style:dashed}
.items .worn svg{max-width:170px;margin:0 auto}
.pal{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.sw{background:var(--card);border:var(--bw) solid var(--line);border-radius:12px;overflow:hidden;font-size:14px}
.sw i{display:block;height:54px}
.sw div{padding:8px 10px}
.sw code{font-size:13px}
.parts{display:flex;flex-wrap:wrap;gap:14px;align-items:center}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.box{background:var(--card);border:var(--bw) solid var(--line);border-radius:12px;padding:14px 18px}
.box ul{margin:6px 0 0;padding-left:20px}
table.voc{width:100%;border-collapse:collapse;background:var(--card);border-radius:12px;overflow:hidden}
table.voc td,table.voc th{border:1px solid var(--line);padding:8px 12px;text-align:left}
code{overflow-wrap:anywhere;word-break:break-all}
pre{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px;overflow:auto;font-size:12.5px;line-height:1.5;color:#333;white-space:pre-wrap;word-break:break-all}
.fontdemo{display:flex;gap:16px;flex-wrap:wrap}
.fontdemo .box{flex:1 1 260px}
@media (max-width:760px){
  .mock,.two{grid-template-columns:minmax(0,1fr)}
  .chars{grid-template-columns:repeat(2,minmax(0,1fr))}
  .screen{min-height:0}
  .choices{grid-template-columns:1fr}
}
""".strip()

GAME_KEYS = ["genre", "label", "emoji", "pitch", "loop", "layout", "math", "rules", "rewards", "extra_art", "fits"]

def g_img(t, f, cls="", style="", alt=""):
    return f'<img class="{cls}" src="{rel(t, f)}" alt="{html.escape(alt)}" style="{style}" loading="lazy">'

def item_img(t, name):
    for it in t["items_full"]:
        if it["name"] == name and it.get("img"): return it["img"]
    return None

def cast_img(t, i, k="기본"):
    if i < len(t["cast"]):
        c = t["cast"][i]["img"]; return c.get(k) or next(iter(c.values()))
    return None

def char_img(t, k):
    return (t["images"].get("character") or {}).get(k)

def spr(t, f, x, y, w, extra=""):
    """f: 파일 이름, x·y: 가운데 기준 %, w: 너비 %"""
    if not f: return ""
    return f'<img class="gm-s" src="{rel(t, f)}" alt="" loading="lazy" style="left:{x}%;top:{y}%;width:{w}%;{extra}">'

def tag(x, y, text, cls="gm-tag", extra=""):
    return f'<div class="{cls}" style="left:{x}%;top:{y}%;{extra}">{text}</div>'

def ga(t, f):
    g = t.get("game") or {}
    return f if any(a["img"] == f for a in g.get("art", [])) else None

def game_mock(t):
    g = t["game"]; im = t["images"]; v = dict(t["vocab"])
    bg = f"background:url({rel(t, im['scene'])}) center/cover;" if im.get("scene") else t["bg_css"]
    items = [it.get("img") for it in t["items_full"]]
    I = lambda n: item_img(t, n)
    body = ""
    gn = g["genre"]
    if gn == "growth":
        body = (f'<div class="gm-bar"><span class="t-chip">Lv.3</span><div class="t-progress" style="flex:1"><span style="width:55%"></span></div><span class="t-chip">🪙 42</span></div>'
                + spr(t, char_img(t, "happy"), 50, 52, 34)
                + spr(t, items[7] if len(items) > 7 else None, 20, 62, 16) + spr(t, items[6] if len(items) > 6 else None, 80, 60, 18)
                + tag(50, 24, f'<div class="t-bubble gm-bubble">{html.escape(v["정답"])}</div>', "gm-at")
                + '<div class="gm-tabs"><span>🏠 캐릭터</span><span class="on">📝 미션</span><span>🛍️ 상점</span><span>🎨 꾸미기</span></div>')
    elif gn == "shooter":
        rock = lambda x, y, f, n, ok="": spr(t, f, x, y, 14) + tag(x, y, n, "gm-num" + ok)
        body = ('<div class="gm-bar"><div class="gm-q">2x + 1 = 7 일 때, x의 값은?</div><span class="t-chip">❤️❤️❤️</span><span class="t-chip">★ 120</span></div>'
                + spr(t, cast_img(t, 1), 84, 26, 15) + spr(t, cast_img(t, 0), 14, 28, 15)
                + rock(28, 44, ga(t, "game-rock-a.webp"), "4") + rock(72, 46, ga(t, "game-rock-b.webp"), "6")
                + spr(t, ga(t, "game-boom.webp"), 50, 36, 18) + tag(50, 36, "3", "gm-num ok")
                + spr(t, ga(t, "game-bullets.webp"), 50, 60, 10)
                + spr(t, ga(t, "game-ship-fire.webp") or char_img(t, "cheer"), 50, 82, 22)
                + '<div class="gm-pad"><span>◀</span><span class="fire">발사</span><span>▶</span></div>')
    elif gn == "platformer":
        g_ = ga(t, "game-block-grass.webp"); ans = ga(t, "game-block-answer.webp")
        ground = "".join(spr(t, g_, 4 + 8 * i, 92, 8.2) for i in range(13)) if g_ else '<div class="gm-ground"></div>'
        blk = lambda x, y, n: (spr(t, ans, x, y, 10) + tag(x, y, n, "gm-num")) if ans else f'<div class="gm-block" style="left:{x}%;top:{y}%">{n}</div>'
        body = ('<div class="gm-bar"><span class="t-chip">WORLD 1-2</span><div class="gm-q">첫째항 2, 공차 3인 등차수열의 제4항은?</div><span class="t-chip">❤️×3</span></div>'
                + ground + blk(46, 46, "9") + blk(62, 34, "11") + spr(t, ga(t, "game-block-break.webp"), 78, 46, 10)
                + spr(t, ga(t, "game-block-brick.webp"), 30, 58, 8) + spr(t, ga(t, "game-block-star.webp"), 38, 58, 8)
                + spr(t, char_img(t, "basic"), 18, 76, 13) + spr(t, ga(t, "game-enemy.webp"), 66, 80, 8)
                + spr(t, I("스테이지 깃발") or (items[7] if len(items) > 7 else None), 92, 74, 10)
                + spr(t, I("골드 코인"), 62, 22, 6) + '<div class="gm-pad" style="bottom:20%"><span>◀</span><span>▶</span><span class="fire">점프</span></div>')
    elif gn == "puzzle":
        back = [ga(t, "game-card-back-a.webp"), ga(t, "game-card-back-b.webp")]; front = ga(t, "game-card-front.webp")
        cards = [("", 0), ("(x+1)(x−1)", 1), ("", 0), ("", 0), ("2³", 2), ("", 0), ("x² − 1", 1), ("", 0), ("", 0), ("8", 2), ("", 0), ("", 0)]
        def cd(i, s_, p):
            f = front if s_ else back[i % 2]
            if not f: return f'<div class="gm-card{" open" if s_ else ""}{" pair" if p == 1 else ""}">{html.escape(s_)}</div>'
            return f'<div class="gm-cardimg{" pair" if p == 1 and s_ else ""}"><img src="{rel(t, f)}" alt="">{f"<span>{html.escape(s_)}</span>" if s_ else ""}</div>'
        grid = "".join(cd(i, s_, p) for i, (s_, p) in enumerate(cards))
        body = ('<div class="gm-bar"><span class="t-chip">페이지 2</span><span class="t-chip">찾은 짝 1 / 6</span><span class="t-chip">뒤집기 9번</span></div>'
                + f'<div class="gm-grid">{grid}</div>' + spr(t, ga(t, "game-match.webp"), 40, 50, 12)
                + spr(t, char_img(t, "cheer"), 88, 74, 20)
                + tag(84, 46, '<div class="t-bubble gm-bubble">짝을 찾았어요!</div>', "gm-at"))
    elif gn == "tycoon":
        cnt = ga(t, "game-counter.webp"); bub = ga(t, "game-bubble.webp")
        order = (spr(t, bub, 30, 22, 34) + tag(30, 21, "컵케이크<br>(2 + 3) × 4 개 주세요!", "gm-txt")) if bub else tag(30, 20, '<div class="t-bubble gm-bubble">컵케이크 (2 + 3) × 4 개 주세요!</div>', "gm-at")
        body = ('<div class="gm-bar"><span class="t-chip">3일째 영업</span><span class="t-chip">🪙 85</span><span class="t-chip">목표 5 / 8</span></div>'
                + spr(t, ga(t, "game-guest-bear-basic.webp") or cast_img(t, 0), 30, 56, 22) + order
                + spr(t, ga(t, "game-hourglass.webp"), 46, 50, 6)
                + spr(t, ga(t, "game-guest-bunny-happy.webp") or cast_img(t, 1), 64, 58, 18) + spr(t, ga(t, "game-tips.webp"), 72, 66, 7)
                + (f'' if cnt else '<div class="gm-counter"></div>') + spr(t, char_img(t, "basic"), 86, 70, 14)
                + spr(t, ga(t, "game-tray.webp"), 50, 74, 14) + spr(t, I("딸기 컵케이크"), 47, 70, 6) + spr(t, I("마카롱"), 53, 71, 5)
                + '<div class="gm-answer"><span class="gm-q">답:</span><span class="gm-input">20</span><span class="t-btn">내어 주기</span></div>')
        if cnt: bg = f"background:url({rel(t, cnt)}) center/cover;"
    elif gn == "rpg":
        body = ('<div class="gm-hp" style="right:4%;top:6%"><b>그늘몽</b><div class="gm-meter bad"><span style="width:60%"></span></div></div>'
                + spr(t, cast_img(t, 1) or cast_img(t, 0), 76, 34, 20)
                + spr(t, ga(t, "game-shield.webp"), 24, 50, 26, "opacity:.75") + spr(t, char_img(t, "cheer"), 24, 50, 20)
                + spr(t, ga(t, "game-spell.webp"), 50, 40, 18) + spr(t, ga(t, "game-hit.webp"), 74, 34, 16)
                + '<div class="gm-hp" style="left:4%;top:68%"><b>' + html.escape(t["char"]["name"]) + '</b><div class="gm-meter"><span style="width:85%"></span></div></div>'
                + ('' if ga(t, "game-spell.webp") else '<div class="gm-spell"></div>')
                + '<div class="gm-panel"><div class="gm-q">log₂ 8 의 값은?</div><div class="gm-choices"><span>2</span><span class="ok">3</span><span>4</span><span>8</span></div></div>')
    elif gn == "board":
        mapbg = ga(t, "game-bg.webp")
        if mapbg:
            bg = f"background:url({rel(t, mapbg)}) center/cover;"
            pts = [(13.9,85.2),(25,79.6),(33.3,74),(34.7,64.8),(30.6,55.6),(18,53.7),(13.9,46.3),(19.4,38.9),(29.2,38.9),(37.5,42.6),(47.2,38.9),(48.6,27.8),(58.3,25.9),(66.7,33.3),(76.4,37),(86.1,35.2)]
            kind = {i: "rest" for i in range(len(pts))}; kind.update({2: "quest", 5: "quest", 8: "fork", 10: "quest", 13: "quest", 15: "treasure"})
            tw = 6.5; me = 5
        else:
            pts = [(10, 80), (20, 72), (30, 78), (40, 68), (50, 62), (58, 52), (67, 59), (76, 51), (85, 44)]
            kind = {0: "rest", 1: "quest", 2: "rest", 3: "quest", 4: "rest", 5: "fork", 6: "quest", 7: "rest", 8: "treasure"}; tw = 9; me = 4
        def tile(i, x, y):
            f = ga(t, f"game-tile-{kind[i]}.webp") if i in kind else None
            if f: return spr(t, f, x, y, tw)
            return f'<div class="gm-tile" style="left:{x}%;top:{y}%"></div>'
        path = "".join(tile(i, x, y) for i, (x, y) in enumerate(pts))
        cx, cy = pts[me]
        body = ('<div class="gm-bar"><span class="t-chip">🪙 30</span><span class="t-chip">이끼 숲</span><span class="t-chip">성까지 10칸</span></div>'
                + path + spr(t, char_img(t, "basic"), cx, cy - 6, 9) + spr(t, ga(t, "game-sign.webp"), 22, 34, 7)
                + '<div class="gm-quest" style="left:60%;top:62%"><b>퀘스트 칸!</b><br>√49 의 값은?</div>'
                + (spr(t, ga(t, "game-dice.webp"), 92, 88, 10) if ga(t, "game-dice.webp") else '<div class="gm-dice">⚂</div>'))
    elif gn == "escape":
        lock = ga(t, "game-lock.webp"); scroll = ga(t, "game-scroll.webp")
        clue = (spr(t, scroll, 72, 50, 30) + tag(72, 50, "<b>둘째 자리 단서</b><br>15 ÷ 5 의 값", "gm-txt")) if scroll else '<div class="gm-quest" style="left:60%;top:52%"><b>둘째 자리 단서</b><br>15 ÷ 5 의 값</div>'
        lk = (spr(t, lock, 50, 86, 26) + "".join(tag(x, 87.3, d, "gm-num sm") for x, d in [(48.0, "4"), (51.5, "3"), (55.1, "?")])) if lock else '<div class="gm-lock"><span>4</span><span>3</span><span>?</span><b>🔒</b></div>'
        if ga(t, "game-bg.webp"): bg = f"background:url({rel(t, ga(t, 'game-bg.webp'))}) center/cover;"
        body = ('<div class="gm-bar"><span class="t-chip">첫째 방</span><span class="t-chip">단서 2 / 3</span><span class="t-chip">⏱ 04:12</span></div>'
                + spr(t, ga(t, "game-chest-closed.webp"), 30, 66, 15) + spr(t, I("서책"), 64, 47, 8)
                + spr(t, ga(t, "game-sparkle.webp"), 64, 40, 7) + spr(t, ga(t, "game-sparkle.webp"), 30, 56, 8)
                + spr(t, char_img(t, "confused"), 44, 58, 17) + clue + lk)
    return f'<div class="t-app gm gm-{gn}" id="preview" style="{bg}">{body}</div>'

GAME_CSS = """
.gm{position:relative;aspect-ratio:4/3;max-width:760px;margin:8px 0 14px;overflow:hidden;container-type:inline-size}
.gm-num{position:absolute;transform:translate(-50%,-50%);z-index:4;font-family:var(--fh);font-size:clamp(14px,3.4cqw,26px);color:var(--ink)}
.gm-num.ok{color:var(--good);text-shadow:0 0 6px #fff,0 0 2px #fff}
.gm-num.sm{font-size:clamp(11px,2.6cqw,20px)}
.gm-txt{position:absolute;transform:translate(-50%,-50%);z-index:4;text-align:center;font-size:clamp(10px,2.1cqw,16px);line-height:1.35;white-space:nowrap}
.gm-cardimg{position:relative;display:grid;place-items:center}.gm-cardimg img{width:100%;height:100%;object-fit:contain}.gm-cardimg span{position:absolute;font-family:var(--fh);font-size:clamp(10px,2.1cqw,16px)}
.gm-cardimg.pair img{filter:drop-shadow(0 0 6px var(--good))}
.gm .gm-s{position:absolute;z-index:2;transform:translate(-50%,-50%);height:auto;filter:drop-shadow(0 6px 6px rgba(0,0,0,.12))}
.gm-bar{position:absolute;left:3%;right:3%;top:3%;display:flex;gap:2%;align-items:center;z-index:3;flex-wrap:wrap}
.gm-bar .t-chip{font-size:clamp(11px,2.2cqw,16px);background:var(--card)}
.gm-q{font-family:var(--fh);background:var(--card);border:var(--bw) solid var(--line);border-radius:calc(var(--r)*.7);padding:.4em .9em;font-size:clamp(12px,2.6cqw,20px);flex:1;text-align:center}
.gm-at,.gm-tag,.gm-ans{position:absolute;transform:translate(-50%,-50%);z-index:3}
.gm-bubble{font-size:clamp(11px,2.2cqw,16px);white-space:nowrap}
.gm-ans{font-family:var(--fh);background:var(--card);border:var(--bw) solid var(--line);border-radius:999px;min-width:2.4em;text-align:center;padding:.1em .5em;font-size:clamp(13px,3cqw,22px)}
.gm-ans.ok{border-color:var(--good);box-shadow:0 0 0 4px color-mix(in srgb,var(--good) 35%,transparent)}
.gm-laser{position:absolute;width:6px;transform:translateX(-50%);background:linear-gradient(var(--accent),var(--secondary));border-radius:4px;box-shadow:0 0 12px var(--accent);z-index:2}
.gm-pad{position:absolute;right:3%;bottom:4%;display:flex;gap:8px;z-index:3}
.gm-pad span{font-family:var(--fh);background:var(--card);border:var(--bw) solid var(--line);border-radius:999px;padding:.3em .8em;font-size:clamp(11px,2.2cqw,16px)}
.gm-pad .fire{background:var(--primary);color:var(--primary-ink);border-color:var(--primary-dark)}
.gm-ground{position:absolute;left:0;right:0;bottom:0;height:16%;background:repeating-linear-gradient(90deg,var(--primary) 0 8%,var(--primary-dark) 8% 8.6%);border-top:6px solid var(--primary-dark)}
.gm-block{position:absolute;transform:translate(-50%,-50%);width:10%;aspect-ratio:1;display:grid;place-items:center;font-family:var(--fh);font-size:clamp(13px,3cqw,22px);background:var(--accent);border:4px solid var(--line);box-shadow:inset -4px -4px 0 rgba(0,0,0,.15);z-index:2}
.gm-grid{position:absolute;left:6%;top:16%;width:66%;height:76%;display:grid;grid-template-columns:repeat(4,1fr);gap:3%;z-index:2}
.gm-card{border-radius:calc(var(--r)*.6);border:var(--bw) solid var(--line);background:repeating-linear-gradient(45deg,var(--secondary) 0 8px,color-mix(in srgb,var(--secondary) 60%,white) 8px 16px);display:grid;place-items:center;font-family:var(--fh);font-size:clamp(11px,2.3cqw,17px);box-shadow:var(--shadow)}
.gm-card.open{background:var(--card)}
.gm-card.pair{border-color:var(--good);box-shadow:0 0 0 4px color-mix(in srgb,var(--good) 35%,transparent)}
.gm-wait{position:absolute;transform:translateX(-50%);width:16%;height:10px;background:#fff;border:2px solid var(--line);border-radius:99px;overflow:hidden;z-index:3}
.gm-wait span{display:block;height:100%;background:var(--good)}
.gm-counter{position:absolute;left:0;right:0;bottom:0;height:24%;background:color-mix(in srgb,var(--card) 70%,transparent);backdrop-filter:blur(2px);border-top:var(--bw) solid var(--line);z-index:1}
.gm-answer{position:absolute;left:4%;bottom:4%;display:flex;gap:8px;align-items:center;z-index:3}
.gm-answer .gm-q{flex:none}.gm-answer .t-btn{font-size:clamp(11px,2.2cqw,16px);padding:.3em .9em}
.gm-input{font-family:var(--fh);background:#fff;border:var(--bw) solid var(--line);border-radius:8px;padding:.2em 1em;font-size:clamp(12px,2.6cqw,20px)}
.gm-hp{position:absolute;z-index:3;width:30%;font-family:var(--fh);background:var(--card);border:var(--bw) solid var(--line);border-radius:calc(var(--r)*.6);padding:.3em .6em;font-size:clamp(11px,2.2cqw,15px)}
.gm-meter{height:10px;border-radius:99px;background:#eee;overflow:hidden;margin-top:4px}.gm-meter span{display:block;height:100%;background:var(--good)}.gm-meter.bad span{background:var(--bad)}
.gm-spell{position:absolute;left:34%;top:40%;width:30%;height:6px;background:linear-gradient(90deg,transparent,var(--accent));border-radius:6px;box-shadow:0 0 14px var(--accent);transform:rotate(-12deg);z-index:2}
.gm-panel{position:absolute;left:3%;right:3%;bottom:3%;background:var(--card);border:var(--bw) solid var(--line);border-radius:calc(var(--r)*.7);padding:2%;z-index:3}
.gm-panel .gm-q{border:0;padding:0 0 .3em}
.gm-choices{display:grid;grid-template-columns:repeat(4,1fr);gap:2%}
.gm-choices span{text-align:center;font-family:var(--fh);border:var(--bw) solid var(--line);border-radius:10px;padding:.2em;font-size:clamp(12px,2.5cqw,18px)}
.gm-choices .ok{border-color:var(--good);background:color-mix(in srgb,var(--good) 15%,white)}
.gm-tile{position:absolute;transform:translate(-50%,-50%);width:7%;aspect-ratio:1;border-radius:50%;background:var(--card);border:var(--bw) solid var(--line);display:grid;place-items:center;font-family:var(--fh);font-size:clamp(11px,2.4cqw,18px);z-index:2;box-shadow:var(--shadow)}
.gm-tile.q{background:var(--accent)}.gm-tile.gold{background:var(--secondary)}
.gm-quest{position:absolute;left:66%;top:74%;transform:translate(-50%,-50%);background:var(--card);border:var(--bw) solid var(--line);border-radius:calc(var(--r)*.7);padding:.5em .9em;font-size:clamp(11px,2.3cqw,17px);z-index:3;box-shadow:var(--shadow)}
.gm-dice{position:absolute;left:6%;bottom:5%;font-size:clamp(26px,7cqw,54px);line-height:1;background:var(--card);border:var(--bw) solid var(--line);border-radius:14px;padding:0 .15em;z-index:3}
.gm-lock{position:absolute;left:50%;bottom:4%;transform:translateX(-50%);display:flex;gap:8px;align-items:center;background:var(--card);border:var(--bw) solid var(--line);border-radius:calc(var(--r)*.7);padding:.4em .8em;z-index:3}
.gm-lock span{font-family:var(--fh);width:1.8em;text-align:center;border:var(--bw) solid var(--line);border-radius:8px;font-size:clamp(14px,3.2cqw,24px);background:#fff}
.gm-lock b{font-size:clamp(16px,3.6cqw,28px)}
.gm-tabs{position:absolute;left:0;right:0;bottom:0;display:grid;grid-template-columns:repeat(4,1fr);background:var(--card);border-top:var(--bw) solid var(--line);z-index:3}
.gm-tabs span{text-align:center;padding:.5em 0;font-family:var(--fh);font-size:clamp(11px,2.2cqw,16px)}.gm-tabs .on{color:var(--primary-dark);font-weight:700}
.gart{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px}.gart figure{margin:0;background:var(--card);border:var(--bw) solid var(--line);border-radius:calc(var(--r)*.6);padding:8px;text-align:center}.gart img{width:100%;aspect-ratio:1;object-fit:contain}.gart figcaption{font-size:13px;line-height:1.35}
.game-info{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.game-info .box ol,.game-info .box ul{margin:6px 0 0;padding-left:1.3em}
.genre{display:inline-block;font-family:var(--fh);background:var(--card);border:var(--bw) solid var(--line);border-radius:999px;padding:2px 12px;margin:0 0 6px}
@media (max-width:760px){.game-info{grid-template-columns:1fr}}
"""

def game_section(t):
    g = t.get("game")
    if not g: return ""
    li = lambda xs: "".join(f"<li>{html.escape(x)}</li>" for x in xs)
    uses = "".join(f"<li><b>{html.escape(it['name'])}</b> — {html.escape(it['use'])}</li>" for it in t["items_full"] if it.get("use"))
    art = f'<div class="box"><b>그림 파일에 없어 AI가 테마 그림체로 직접 그릴 것</b><ul>{li(g["extra_art"])}</ul></div>' if g["extra_art"] else ""
    gart = "".join(f'<figure><img src="{rel(t, a["img"])}" alt="" loading="lazy"><figcaption>{html.escape(a["name"])}</figcaption></figure>' for a in g.get("art", []))
    gart = f'<h3>게임용 그림</h3><div class="gart">{gart}</div>' if gart else ""
    return f"""
  <h2>🎮 대표 게임 형태 · {html.escape(g['emoji'])} {html.escape(g['label'])}</h2>
  <p>{html.escape(g['pitch'])}. <small>(프롬프트 메이커에서 ‘겉모습만 쓰기’를 고르면 이 게임 형태 대신 선생님이 구상한 활동을 따릅니다.)</small></p>
  {game_mock(t)}
  <div class="game-info">
    <div class="box"><b>게임 방법</b><ol>{li(g['loop'])}</ol></div>
    <div class="box"><b>화면 구성</b><ul>{li(g['layout'])}</ul><b>수학 문제가 들어가는 자리</b><p style="margin:4px 0 0">{html.escape(g['math'])}</p></div>
    <div class="box"><b>규칙</b><ul>{li(g['rules'])}</ul><b>보상</b><ul>{li(g['rewards'])}</ul></div>
    <div class="box"><b>아이템의 게임 속 쓰임</b><ul>{uses}</ul></div>
    {art}
    <div class="box"><b>잘 맞는 수업</b><p style="margin:4px 0 0">{html.escape(g['fits'])}</p></div>
  </div>
  {gart}"""

def game_md(t):
    g = t.get("game")
    if not g: return []
    L = [f"## 대표 게임 형태: {g['label']}",
         "사용자의 프롬프트가 이 테마의 게임 형태를 따르라고 하면 아래대로 만든다. ‘겉모습만 쓰기’라고 하면 이 절은 무시하고 색·글꼴·그림만 쓴다.",
         f"- 한 줄 소개: {g['pitch']}", "- 게임 방법:"] + [f"  {i+1}. {x}" for i, x in enumerate(g["loop"])]
    L += ["- 화면 구성:"] + [f"  - {x}" for x in g["layout"]]
    L += [f"- 수학 문제가 들어가는 자리: {g['math']}", "- 규칙:"] + [f"  - {x}" for x in g["rules"]]
    L += ["- 보상: " + ", ".join(g["rewards"]), "- 아이템의 게임 속 쓰임: " + ", ".join(f"{it['name']}({it['use']})" for it in t["items_full"] if it.get("use"))]
    if g.get("art"): L += ["- 게임용 그림 파일(투명 배경, 그대로 <img>로 사용. ‘빈칸’이 있는 그림은 그 위에 숫자·수식을 HTML 글자로 얹음):"] + [f"  - {a['name']}: {url(t, a['img'])}" for a in g["art"]]
    if g["extra_art"]: L += ["- 그림 파일에 없어 테마 그림체로 직접 그릴 것: " + ", ".join(g["extra_art"])]
    L += [f"- 잘 맞는 수업: {g['fits']}", ""]
    return L

def item_svgs(t):
    return [(n, k, svg_wrap(inner, n)) for n, k, inner in t["item_list"]]

def item_card_svg(t, n, k, inner):
    # 착용 아이템은 흐린 캐릭터 위에 올려 위치를 보여 줌 (화면 표시용)
    if k.startswith("착용"):
        return svg_wrap(f'<g opacity=".22">{t["char"]["fn"]("basic")}</g>' + inner, n)
    return svg_wrap(inner, n)

def worn_svg(t):
    wear = "".join(inner for n, k, inner in t["item_list"] if k.startswith("착용"))
    return svg_wrap(t["char"]["fn"]("happy") + wear, f'{t["char"]["name"]} 착용 예시')

def image_md(t):
    if not t["has_img"]: return []
    im = t["images"]; ch = im["character"]; n = t["char"]["name"]
    L = ["## 그림 파일 (가장 먼저 사용)",
         "이 테마에는 그림 파일이 있다. 캐릭터·아이템·등장인물·배경은 아래 주소를 <img src=\"…\">(배경은 CSS background)로 그대로 쓴다.",
         "그림은 학생 기기가 인터넷으로 불러온다. 이미지를 불러오지 못하면(onerror) 아래 ‘SVG 예비 그림’으로 바꿔 보여 준다.",
         "그림 파일이 없는 아이템이나 소품만 테마 분위기에 맞게 새로 그린다.", "",
         f"### {n} 표정 (512×512, 투명 배경. 4장의 크기·위치가 같아서 src만 바꾸면 표정이 바뀜)"]
    L += [f"- {lab}({k}): {url(t, ch[k])}" for k, lab in EXPRS if k in ch]
    ov = [it for it in t["items_full"] if it.get("overlay")]
    if ov:
        L += ["", "### 착용 레이어 (512×512, 투명 배경)",
              "캐릭터 이미지와 같은 크기·같은 위치로 겹치면(부모 position:relative, 레이어 position:absolute; inset:0; width:100%) 착용한 모습이 된다.",
              "‘앞 레이어’는 캐릭터 이미지 위(z-index 높게), ‘뒤 레이어’는 캐릭터 이미지 아래(z-index 낮게)에 깐다."]
        L += [f"- {it['name']} ({'뒤 레이어' if it.get('layer') == 'back' else '앞 레이어'}{', 표정마다 다른 파일' if isinstance(it['overlay'], dict) else ''}): {ov_desc(t, it)}" for it in ov]
        if any(isinstance(it["overlay"], dict) for it in ov):
            L += ["‘표정마다 다른 파일’인 레이어는 지금 보여 주는 캐릭터 표정과 같은 이름의 파일을 겹친다(손이 앞에 보이도록 표정별로 잘라 둠)."]
        L += ["착용 레이어가 없는 착용 아이템은 옆에 아이콘으로 따로 두지 말고, ‘꾸민 모습’처럼 캐릭터의 해당 자리(머리·목·몸·손)에 크기와 위치를 맞춰 겹쳐 입힌다. 손에 드는 아이템은 손에 쥔 모습으로 놓는다."]
    if im.get("dressed"): L += ["", f"### 꾸민 모습: {url(t, im['dressed'])}"]
    L += ["", "### 아이템 아이콘 (정사각형, 투명 배경)"]
    L += [f"- {it['name']} · {it['kind']}{(' · 게임 속 쓰임: ' + it['use']) if it.get('use') else ''}: {url(t, it['img'])}" for it in t["items_full"] if it.get("img")]
    if t["cast"]:
        L += ["", "### 등장인물 (정사각형, 투명 배경)"]
        for c in t["cast"]:
            L += [f"- {c['name']}({c.get('role','')}) {k}: {url(t, f)}" for k, f in c["img"].items()]
    if im.get("scene"):
        L += ["", f"### 배경 (4:3, 가운데가 비어 있음. background-size: cover): {url(t, im['scene'])}"]
    L += ["", "### 사용 예",
          "```html",
          f'<div class="hero" style="position:relative;width:200px;aspect-ratio:1">',
          f'  <img id="heroFace" src="{url(t, ch["basic"])}" alt="{n}" style="position:relative;z-index:1;width:100%">',
          *[f'  <img src="{url(t, ov_main(it))}" alt="" style="position:absolute;inset:0;width:100%;z-index:{0 if it.get("layer") == "back" else 2}">' for it in ov],
          "</div>",
          "```", ""]
    return L

def spec_md(t, sv, compact=False):
    p = t["palette"]; f = t["fonts"]
    lines = [f"# 디자인 레퍼런스: {t['name']}", "",
      "이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,",
      "문제 내용과 기능은 사용자의 프롬프트를 따른다.", "",
      f"- 미리보기 페이지: {BASE_URL}{t['id']}.html", "",
      "## 1. 콘셉트", t["concept"], ""] + game_md(t) + image_md(t) + [
      "## 2. 색상 팔레트 (역할 · 이름 · 코드)"]
    lines += [f"- {r}: {n} `{h}`" for r, n, h in p]
    lines += ["", "## 3. 글꼴",
      f"- 제목: {f['head']} / 본문: {f['body']}",
      f"- 불러오기: `<link rel=\"stylesheet\" href=\"{f['css']}\">`", "",
      "## 4. 모양 규칙",
      f"- 모서리 둥글기 {t['radius']}, 테두리 {t['bw']}, 카드 그림자 `{t['shadow']}`, 버튼 그림자 `{t['btn_shadow']}`",
      f"- 배경: `{t['bg_css']}`", ""]
    lines += ["## 5. 꼭 지킬 것"] + [f"- {x}" for x in t["dos"]] + ["", "## 6. 피할 것"] + [f"- {x}" for x in t["donts"]]
    lines += ["", "## 7. 세계관 표현 (일반 표현 → 이 테마에서)"] + [f"- {a} → {b}" for a, b in t["vocab"]]
    lines += ["", "## 8. 움직임"] + [f"- {x}" for x in t["motion"]]
    lines += ["", f"## 9. 캐릭터: {t['char']['name']}" + (" — SVG 예비 그림" if t["has_img"] else ""), t["char"]["desc"],
      "아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).", ""]
    for k, lab in EXPRS:
        lines += [f"### {lab} ({k})", "```svg", sv[k], "```", ""]
    lines += [f"## 10. 아이템 ({t['char']['name']} 전용)",
      "상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.",
      "‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.",
      "더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.", ""]
    for n, k, code in item_svgs(t):
        lines += [f"### {n} · {k}", "```svg", code, "```", ""]
    if not compact:
        lines += ["### 착용 예시 (캐릭터 + 착용 아이템 겹치기)", "```svg", worn_svg(t), "```", ""]
    lines += ["## 11. CSS (그대로 복사해서 사용)", "```css", tokens_css(t), "", COMPONENT_CSS, t["extra_css"], "```", "",
      "## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)", "```html", t["decor"], "```", ""]
    if t.get("scene"):
        lines += ["## 13. 배경 장면 SVG (시작 화면·캐릭터 화면 배경, viewBox 0 0 400 300, preserveAspectRatio=\"xMidYMid slice\"로 화면을 꽉 채움)",
                  "```svg", f'<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">{t["scene"]}</svg>', "```", ""]
    return "\n".join(lines)

def image_section(t):
    """그림 파일이 있는 테마: 캐릭터·착용·아이템·등장인물·배경 이미지 블록"""
    if not t["has_img"]: return ""
    im = t["images"]; ch = im["character"]; name = html.escape(t["char"]["name"])
    fig = lambda src, b, sub="": f'<figure><img src="{src}" alt="{html.escape(b)}" loading="lazy"><figcaption><b>{html.escape(b)}</b>{f"<span>{html.escape(sub)}</span>" if sub else ""}</figcaption></figure>'
    faces = "".join(fig(rel(t, ch[k]), lab, ch[k]) for k, lab in EXPRS if k in ch)
    overlays = [it for it in t["items_full"] if it.get("overlay")]
    wear = ""
    if overlays:
        back = [it for it in overlays if it.get("layer") == "back"]; front = [it for it in overlays if it.get("layer") != "back"]
        stack = "".join(f'<img src="{rel(t, ov_main(it))}" alt="">' for it in back) + f'<img src="{rel(t, ch["basic"])}" alt="{name}">' + "".join(f'<img src="{rel(t, ov_main(it))}" alt="">' for it in front)
        wear += f'<figure><div class="stack">{stack}</div><figcaption><b>착용 레이어 겹치기</b><span>{html.escape(", ".join(it["name"] for it in overlays))}</span></figcaption></figure>'
        wear += "".join(fig(rel(t, ov_main(it)), it["name"] + " 착용 레이어", ("뒤 레이어 · " if it.get("layer") == "back" else "앞 레이어 · ") + ("표정별 4장" if isinstance(it["overlay"], dict) else it["overlay"])) for it in overlays)
    if im.get("dressed"): wear += fig(rel(t, im["dressed"]), "꾸민 모습", im["dressed"])
    items = "".join(fig(rel(t, it["img"]), it["name"], it["kind"]) for it in t["items_full"] if it.get("img"))
    cast = "".join(fig(rel(t, f), f'{c["name"]} {k}', c.get("role", "")) for c in t["cast"] for k, f in c["img"].items())
    scene = f'<figure style="grid-column:1/-1"><img src="{rel(t, im["scene"])}" alt="배경"><figcaption><b>배경</b><span>{im["scene"]}</span></figcaption></figure>' if im.get("scene") else ""
    return f"""
  <h2>그림 파일 · 캐릭터 {name}</h2>
  <p>그림은 이미지 주소로 바로 쓸 수 있습니다. 표정 4장은 크기와 위치가 같아서 표정만 바꿔 끼우면 됩니다.</p>
  <div class="imgs">{faces}</div>
  {f'<h2>착용 · 꾸민 모습</h2><p>착용 레이어는 캐릭터 그림 위에 같은 크기로 겹치면 입은 모습이 됩니다.</p><div class="imgs">{wear}</div>' if wear else ''}
  <h2>아이템</h2>
  <div class="imgs">{items}</div>
  {f'<h2>등장인물</h2><div class="imgs">{cast}</div>' if cast else ''}
  {f'<h2>배경</h2><div class="imgs">{scene}</div>' if scene else ''}
"""

def page(t):
    sv = char_svgs(t); f = t["fonts"]
    pal = "".join(f'<div class="sw"><i style="background:{h}"></i><div><b>{html.escape(r)}</b> · {html.escape(n)}<br><code>{h}</code></div></div>' for r, n, h in t["palette"])
    chars = "".join(f'<figure>{sv[k]}<figcaption>{lab}</figcaption></figure>' for k, lab in EXPRS)
    voc = "".join(f"<tr><td>{html.escape(a)}</td><td><b>{html.escape(b)}</b></td></tr>" for a, b in t["vocab"])
    lst = lambda xs: "".join(f"<li>{html.escape(x)}</li>" for x in xs)
    code = html.escape(tokens_css(t) + "\n\n" + COMPONENT_CSS + "\n" + t["extra_css"])
    svgcode = html.escape("\n\n".join(f"<!-- {lab} -->\n{sv[k]}" for k, lab in EXPRS))
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(t['name'])} · 수학 웹앱 디자인 레퍼런스</title>
<meta name="description" content="{html.escape(t['short'])}">
<link rel="stylesheet" href="{f['css']}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Dodum&display=swap">
<style>
{tokens_css(t)}
{COMPONENT_CSS}
{t['extra_css']}
{PAGE_CSS}
{GAME_CSS}
</style>
</head>
<body style="{t['bg_css']}">
<div class="wrap">
  <header class="hero">
    <div class="char big">{char_view(t, sv, 'cheer')}</div>
    <div>
      <h1>{html.escape(t['name'])}</h1>
      <p>{html.escape(t['concept'])}</p>
      <div class="links">
        <a href="./">← 테마 갤러리</a>
        <a href="{t['id']}.md">AI용 사양 원문(.md)</a>
        <a href="../">프롬프트 메이커로</a>
      </div>
    </div>
  </header>

  <div class="ai-note"><b>AI에게:</b> 이 페이지는 수학 수업 웹앱의 디자인 레퍼런스입니다. 아래 색상 코드, 글꼴, 구성 요소 CSS, 캐릭터 SVG 코드를 그대로 사용해 같은 분위기로 만들어 주세요. 같은 내용을 텍스트로 정리한 사양은 <a href="{t['id']}.md">{BASE_URL}{t['id']}.md</a> 에 있습니다. 화면 구성과 기능은 사용자의 프롬프트를 따릅니다.</div>

  {game_section(t)}

  <h2>꾸미기·문제 화면 미리보기</h2>
  {mock(t, sv)}

  {image_section(t)}
  {'<details class="fallback"><summary>SVG 예비 그림 (그림 파일을 불러오지 못할 때 사용)</summary>' if t["has_img"] else ''}
  <h2>캐릭터 · {html.escape(t['char']['name'])}{' (SVG)' if t["has_img"] else ''}</h2>
  <p>{html.escape(t['char']['desc'])}</p>
  <div class="chars">{chars}</div>

  <h2>아이템{' (SVG)' if t["has_img"] else ' · 상점과 꾸미기용'}</h2>
  <p>착용 아이템은 캐릭터와 같은 좌표로 그려져 있어 겹쳐 놓기만 하면 바로 입혀집니다.</p>
  <div class="items">
    <figure class="worn">{worn_svg(t)}<figcaption>착용 예시</figcaption></figure>
    {"".join(f'<figure>{item_card_svg(t, n, k, inner)}<figcaption><b>{html.escape(n)}</b><span>{html.escape(k)}</span></figcaption></figure>' for n, k, inner in t["item_list"])}
  </div>
  {'</details>' if t["has_img"] else ''}

  <h2>색상 팔레트</h2>
  <div class="pal">{pal}</div>

  <h2>글꼴</h2>
  <div class="fontdemo">
    <div class="box"><div class="t-title" style="font-size:28px">제목 · {html.escape(f['head'])}</div><div>가나다 ABC 123 함수의 극한</div></div>
    <div class="box"><div style="font-size:18px">본문 · {html.escape(f['body'])}</div><div>x가 1에 가까워질 때 f(x)의 값을 예측해 보세요.</div></div>
  </div>

  <h2>구성 요소</h2>
  <div class="parts">
    <button class="t-btn">{html.escape(dict(t['vocab'])['시작하기'])}</button>
    <button class="t-btn sub">힌트 보기</button>
    <span class="t-chip">★ 12 {html.escape(dict(t['vocab'])['점수'])}</span>
    <div class="t-progress" style="width:200px"><span style="width:60%"></span></div>
    <button class="t-choice is-correct" style="width:auto">정답 선택지</button>
    <button class="t-choice is-wrong" style="width:auto">오답 선택지</button>
    <div class="t-bubble" style="margin-left:10px">{html.escape(dict(t['vocab'])['오답'])}</div>
  </div>

  <h2>세계관 표현</h2>
  <table class="voc"><tr><th>일반 표현</th><th>이 테마에서는</th></tr>{voc}</table>

  <h2>움직임 · 지킬 것 · 피할 것</h2>
  <div class="two">
    <div class="box"><b>움직임</b><ul>{lst(t['motion'])}</ul></div>
    <div class="box"><b>꼭 지킬 것</b><ul>{lst(t['dos'])}</ul><b>피할 것</b><ul>{lst(t['donts'])}</ul></div>
  </div>

  <h2>코드 · CSS</h2>
  <p>글꼴 불러오기: <code>&lt;link rel="stylesheet" href="{html.escape(f['css'])}"&gt;</code></p>
  <pre>{code}</pre>
  <h2>코드 · 캐릭터 SVG</h2>
  <pre>{svgcode}</pre>
  <h2>코드 · 아이템 SVG</h2>
  <pre>{html.escape(chr(10).join(f"<!-- {n} ({k}) -->" + chr(10) + c + chr(10) for n, k, c in item_svgs(t)))}</pre>
</div>
</body>
</html>
"""

THEMES_ = []

def gallery():
    cards = "".join(f"""
    <a class="card" href="{t['id']}.html">
      <img src="thumbs/{t['id']}.png" alt="{html.escape(t['name'])} 미리보기" loading="lazy" onerror="this.style.visibility='hidden'">
      <div>{f'<em class="genre">{html.escape(t["game"]["emoji"])} {html.escape(t["game"]["label"])}</em>' if t.get("game") else ''}<b>{html.escape(t['name'])}</b><span>{html.escape(t['short'])}</span></div>
    </a>""" for t in THEMES_)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>수학 수업 웹앱 테마 갤러리</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:#F6F4EF;color:#1F2430;font-family:"Pretendard Variable",Pretendard,sans-serif;line-height:1.6}}
.wrap{{max-width:1180px;margin:0 auto;padding:32px 20px 60px}}
h1{{font-size:clamp(26px,4vw,38px);margin:0 0 6px;letter-spacing:-.02em}}
p.lead{{color:#5D6472;margin:0 0 8px}}
a{{color:#1A3F8F}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin-top:22px}}
.card{{display:block;background:#fff;border:1px solid #DEDAD0;border-radius:16px;overflow:hidden;text-decoration:none;color:inherit;transition:transform .12s,box-shadow .12s}}
.card:hover{{transform:translateY(-3px);box-shadow:0 10px 24px rgba(0,0,0,.08)}}
.card img{{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;background:#eee}}
.card div{{padding:14px 16px}}
.card b{{display:block;font-size:18px}}
.card span{{color:#5D6472;font-size:14px}}
.card em.genre{{display:inline-block;font-style:normal;font-size:13px;font-weight:700;background:#FFF5CC;border:1px solid #E0C46A;border-radius:999px;padding:1px 10px;margin-bottom:6px;color:#6A4A00}}
</style>
</head>
<body>
<div class="wrap">
  <h1>수학 수업 웹앱 테마 갤러리</h1>
  <p class="lead">프롬프트 메이커에서 고른 테마의 링크가 프롬프트에 들어가면, 생성형 AI가 이 페이지의 색·글꼴·캐릭터·코드를 직접 참고합니다.</p>
  <p><a href="../">← 프롬프트 메이커로 돌아가기</a></p>
  <div class="grid">{cards}
  </div>
</div>
</body>
</html>
"""

def image_summary(t):
    if not t["has_img"]: return []
    im = t["images"]; ch = im["character"]
    out = [f"{t['char']['name']} 표정 이미지(512×512 투명, 4장 위치 동일 → src만 바꿈): " + ", ".join(f"{lab} {url(t, ch[k])}" for k, lab in EXPRS if k in ch)]
    ov = [it for it in t["items_full"] if it.get("overlay")]
    if ov: out.append("착용 레이어(캐릭터 이미지와 같은 크기로 겹침, 앞 레이어는 위·뒤 레이어는 아래, 표정별 파일은 같은 표정끼리): " + ", ".join(f"{it['name']}({'뒤' if it.get('layer') == 'back' else '앞'}) {ov_desc(t, it)}" for it in ov))
    if im.get("dressed"): out.append(f"꾸민 모습: {url(t, im['dressed'])}")
    out.append("아이템 아이콘: " + ", ".join(f"{it['name']} {url(t, it['img'])}" for it in t["items_full"] if it.get("img")))
    if t["cast"]: out.append("등장인물: " + ", ".join(f"{c['name']} {k} {url(t, f)}" for c in t["cast"] for k, f in c["img"].items()))
    if im.get("scene"): out.append(f"배경(4:3, background-size:cover): {url(t, im['scene'])}")
    return out

def main():
    global THEMES_
    THEMES_ = load_all()
    os.makedirs(os.path.join(OUT, "thumbs"), exist_ok=True)
    meta = []
    for t in THEMES_:
        sv = char_svgs(t)
        open(os.path.join(OUT, f"{t['id']}.html"), "w", encoding="utf-8").write(page(t))
        open(os.path.join(OUT, f"{t['id']}.md"), "w", encoding="utf-8").write(spec_md(t, sv).replace(' xmlns="http://www.w3.org/2000/svg"', ''))
        meta.append(dict(v=t["id"], label=t["name"], desc=t["short"], character=t["char"]["name"],
                         specText=spec_md(t, sv, compact=True).replace(' xmlns="http://www.w3.org/2000/svg"', ''),
                         page=f"{BASE_URL}{t['id']}.html", spec=f"{BASE_URL}{t['id']}.md",
                         summary=[f"콘셉트: {t['concept']}",
                                  "색: " + ", ".join(f"{r} {h}" for r, _, h in t["palette"]),
                                  f"글꼴: 제목 {t['fonts']['head']}, 본문 {t['fonts']['body']} ({t['fonts']['css']})",
                                  f"모양: 모서리 {t['radius']}, 테두리 {t['bw']}, 카드 그림자 {t['shadow']}",
                                  f"캐릭터 {t['char']['name']}: {t['char']['desc']}",
                                  f"{t['char']['name']} 전용 아이템: " + ", ".join(f"{it['name']}({it['kind']})" for it in t['items_full']),
                                  "세계관 표현: " + ", ".join(f"{a}→{b}" for a, b in t["vocab"])] + image_summary(t),
                         hasImages=t["has_img"],
                         game=(dict(t["game"], items=[f"{it['name']}: {it['use']}" for it in t["items_full"] if it.get("use")],
                                    art=[f"{a['name']}: {url(t, a['img'])}" for a in t["game"].get("art", [])]) if t.get("game") else None)))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(gallery())
    open(os.path.join(OUT, "themes.json"), "w", encoding="utf-8").write(json.dumps(meta, ensure_ascii=False, indent=1))
    open(os.path.join(OUT, "themes.js"), "w", encoding="utf-8").write(
        "// 자동 생성 파일입니다. 고치려면 tools/themes/*.json 을 고친 뒤 python3 tools/build_themes.py 를 실행하세요.\n"
        "const THEMES = " + json.dumps(meta, ensure_ascii=False, indent=1) + ";\n")
    print("built", len(THEMES_), "themes")
    return meta

if __name__ == "__main__":
    main()
