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
    adir = os.path.join(OUT, "assets", d["id"])
    def need_file(f, what):
        if f and not os.path.isfile(os.path.join(adir, f)): errs.append(f"그림 파일 없음({what}): themes/assets/{d['id']}/{f}")
    for it in d["items"]:
        if it.get("kind") not in KINDS: errs.append(f"아이템 종류 오류: {it.get('name')} → {KINDS} 중 하나")
        if not it.get("svg") and not it.get("img"): errs.append(f"아이템에 svg나 img가 없음: {it.get('name')}")
        need_file(it.get("img"), it.get("name"))
        o = it.get("overlay")
        for f in (o.values() if isinstance(o, dict) else [o]): need_file(f, it.get("name") + " 착용 레이어")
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
<div class="mock" id="preview">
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
        L += ["착용 레이어가 없는 착용 아이템은 아이콘으로 표시하고, 착용 상태는 ‘꾸민 모습’ 이미지로 보여 준다."]
    if im.get("dressed"): L += ["", f"### 꾸민 모습: {url(t, im['dressed'])}"]
    L += ["", "### 아이템 아이콘 (정사각형, 투명 배경)"]
    L += [f"- {it['name']} · {it['kind']}: {url(t, it['img'])}" for it in t["items_full"] if it.get("img")]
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
      "## 1. 콘셉트", t["concept"], ""] + image_md(t) + [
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

  <h2>미리보기</h2>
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
      <div><b>{html.escape(t['name'])}</b><span>{html.escape(t['short'])}</span></div>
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
        open(os.path.join(OUT, f"{t['id']}.md"), "w", encoding="utf-8").write(spec_md(t, sv))
        meta.append(dict(v=t["id"], label=t["name"], desc=t["short"], character=t["char"]["name"],
                         specText=spec_md(t, sv, compact=True),
                         page=f"{BASE_URL}{t['id']}.html", spec=f"{BASE_URL}{t['id']}.md",
                         summary=[f"콘셉트: {t['concept']}",
                                  "색: " + ", ".join(f"{r} {h}" for r, _, h in t["palette"]),
                                  f"글꼴: 제목 {t['fonts']['head']}, 본문 {t['fonts']['body']} ({t['fonts']['css']})",
                                  f"모양: 모서리 {t['radius']}, 테두리 {t['bw']}, 카드 그림자 {t['shadow']}",
                                  f"캐릭터 {t['char']['name']}: {t['char']['desc']}",
                                  f"{t['char']['name']} 전용 아이템: " + ", ".join(f"{it['name']}({it['kind']})" for it in t['items_full']),
                                  "세계관 표현: " + ", ".join(f"{a}→{b}" for a, b in t["vocab"])] + image_summary(t),
                         hasImages=t["has_img"]))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(gallery())
    open(os.path.join(OUT, "themes.json"), "w", encoding="utf-8").write(json.dumps(meta, ensure_ascii=False, indent=1))
    open(os.path.join(OUT, "themes.js"), "w", encoding="utf-8").write(
        "// 자동 생성 파일입니다. 고치려면 tools/themes/*.json 을 고친 뒤 python3 tools/build_themes.py 를 실행하세요.\n"
        "const THEMES = " + json.dumps(meta, ensure_ascii=False, indent=1) + ";\n")
    print("built", len(THEMES_), "themes")
    return meta

if __name__ == "__main__":
    main()
