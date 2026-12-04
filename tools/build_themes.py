# -*- coding: utf-8 -*-
"""
테마 레퍼런스 페이지 생성기
-------------------------------------------------------------
THEMES 목록을 고치고 아래 명령을 실행하면 themes/ 폴더의
테마 페이지(.html), AI용 사양(.md), 갤러리(index.html), themes.json 이 다시 만들어집니다.

    python3 tools/build_themes.py

썸네일(themes/thumbs/*.png)은 tools/make_thumbs.py 로 만듭니다.
"""
import html, json, os, sys, textwrap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from theme_items import ITEMS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "themes")
BASE_URL = "https://heewonsong1114.github.io/math-app-prompt-maker/themes/"

# ────────────────────────────────────────────────────────────
#  캐릭터 SVG
# ────────────────────────────────────────────────────────────
EXPRS = [("basic", "기본"), ("happy", "정답·기쁨"), ("confused", "오답·갸웃"), ("cheer", "응원")]

def face(expr, cx, cy, ink, blush, gap=13, s=1.0, mouth="#E8616F"):
    g = gap * s
    out = [f'<ellipse cx="{cx-g-7*s:.1f}" cy="{cy+7*s:.1f}" rx="{6*s:.1f}" ry="{3.6*s:.1f}" fill="{blush}" opacity=".75"/>',
           f'<ellipse cx="{cx+g+7*s:.1f}" cy="{cy+7*s:.1f}" rx="{6*s:.1f}" ry="{3.6*s:.1f}" fill="{blush}" opacity=".75"/>']
    def dot(x, y, r=4.2):
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*s:.1f}" fill="{ink}"/>'
                f'<circle cx="{x+1.4*s:.1f}" cy="{y-1.4*s:.1f}" r="{1.3*s:.1f}" fill="#fff"/>')
    def arc(x, y):
        return f'<path d="M{x-5*s:.1f} {y+1.5*s:.1f} Q{x:.1f} {y-5*s:.1f} {x+5*s:.1f} {y+1.5*s:.1f}" fill="none" stroke="{ink}" stroke-width="{3*s:.1f}" stroke-linecap="round"/>'
    sw = f'stroke="{ink}" stroke-width="{2.8*s:.1f}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    if expr == "basic":
        out += [dot(cx-g, cy), dot(cx+g, cy),
                f'<path d="M{cx-5*s:.1f} {cy+8*s:.1f} Q{cx:.1f} {cy+13*s:.1f} {cx+5*s:.1f} {cy+8*s:.1f}" {sw}/>']
    elif expr == "happy":
        out += [arc(cx-g, cy), arc(cx+g, cy),
                f'<path d="M{cx-7*s:.1f} {cy+7*s:.1f} Q{cx:.1f} {cy+19*s:.1f} {cx+7*s:.1f} {cy+7*s:.1f} Z" fill="{ink}"/>',
                f'<ellipse cx="{cx:.1f}" cy="{cy+12.5*s:.1f}" rx="{3.6*s:.1f}" ry="{2.2*s:.1f}" fill="{mouth}"/>']
    elif expr == "confused":
        out += [dot(cx-g, cy, 4.2), dot(cx+g, cy+1*s, 3.2),
                f'<path d="M{cx-7*s:.1f} {cy+11*s:.1f} q{3*s:.1f} {-3.5*s:.1f} {6*s:.1f} 0 t{6*s:.1f} 0" {sw}/>']
    elif expr == "cheer":
        out += [arc(cx-g, cy), dot(cx+g, cy),
                f'<path d="M{cx-7*s:.1f} {cy+7*s:.1f} Q{cx:.1f} {cy+16*s:.1f} {cx+7*s:.1f} {cy+7*s:.1f}" {sw}/>']
    return "".join(out)

def extras(expr, ink, accent, x=98, y=20):
    if expr == "happy":
        return (f'<path d="M{x} {y-9} l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="{accent}"/>'
                f'<path d="M{x-80} {y+4} l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="{accent}"/>')
    if expr == "confused":
        return (f'<text x="{x}" y="{y+6}" font-family="sans-serif" font-weight="700" font-size="24" fill="{ink}" text-anchor="middle">?</text>'
                f'<path d="M{x-6} {y+18} q-4 7 0 9 q4 -2 0 -9z" fill="#9BD4F5"/>')
    if expr == "cheer":
        return f'<path d="M{x} {y+8} c-6 -6 -14 0 -7 7 l7 7 7 -7 c7 -7 -1 -13 -7 -7z" fill="#FF6B8B"/>'
    return ""

def svg_wrap(inner, label):
    return f'<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="{html.escape(label)}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'

# 1. 토끼 젤리 (동물 마을)
def ch_bunny(expr):
    ink, line, body, inner, blush = "#4A3B3B", "#6B4F4F", "#FFE0E8", "#FFB3C6", "#FF9EB5"
    p = [
      f'<ellipse cx="60" cy="110" rx="30" ry="5" fill="#000" opacity=".08"/>',
      f'<ellipse cx="42" cy="30" rx="10" ry="24" transform="rotate(-12 42 30)" fill="{body}" stroke="{line}" stroke-width="3"/>',
      f'<ellipse cx="78" cy="30" rx="10" ry="24" transform="rotate(12 78 30)" fill="{body}" stroke="{line}" stroke-width="3"/>',
      f'<ellipse cx="42" cy="32" rx="4.5" ry="15" transform="rotate(-12 42 32)" fill="{inner}"/>',
      f'<ellipse cx="78" cy="32" rx="4.5" ry="15" transform="rotate(12 78 32)" fill="{inner}"/>',
      f'<path d="M22 76 C22 48 40 40 60 40 C80 40 98 48 98 76 C98 98 82 106 60 106 C38 106 22 98 22 76Z" fill="{body}" stroke="{line}" stroke-width="3"/>',
      f'<ellipse cx="44" cy="54" rx="8" ry="5" fill="#fff" opacity=".7"/>',
      face(expr, 60, 72, ink, blush)]
    return "".join(p) + extras(expr, ink, "#FFC94D")

# 2. 우주 탐험가
def ch_astro(expr):
    ink, suit, glass, rim, blush = "#2F2A4A", "#FFFFFF", "#EAF2FF", "#8B7CF6", "#FFA8C5"
    p = [
      f'<ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/>',
      f'<line x1="60" y1="14" x2="60" y2="24" stroke="{rim}" stroke-width="3" stroke-linecap="round"/>',
      f'<circle cx="60" cy="11" r="5" fill="#FFB86B"/>',
      f'<rect x="38" y="80" width="44" height="28" rx="14" fill="{suit}" stroke="{rim}" stroke-width="3"/>',
      f'<circle cx="60" cy="94" r="5" fill="#5EC8E5"/>',
      f'<circle cx="60" cy="58" r="36" fill="{suit}" stroke="{rim}" stroke-width="3.5"/>',
      f'<rect x="32" y="38" width="56" height="44" rx="22" fill="{glass}" stroke="{rim}" stroke-width="2.5"/>',
      f'<path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/>',
      face(expr, 60, 58, ink, blush, gap=11, s=.9)]
    return "".join(p) + extras(expr, ink, "#FFB86B")

# 3. 새싹 슬라임 (판타지)
def ch_slime(expr):
    ink, line, body, blush = "#2E3B2F", "#3E8E5E", "#B8EBC8", "#F59E9E"
    p = [
      f'<ellipse cx="60" cy="110" rx="36" ry="5" fill="#000" opacity=".09"/>',
      f'<path d="M60 30 C80 44 100 62 100 84 C100 102 84 108 60 108 C36 108 20 102 20 84 C20 62 40 44 60 30Z" fill="{body}" stroke="{line}" stroke-width="3"/>',
      f'<path d="M60 30 C60 20 64 12 72 8" stroke="{line}" stroke-width="3" fill="none" stroke-linecap="round"/>',
      f'<path d="M72 8 C84 6 90 14 86 20 C78 22 72 16 72 8Z" fill="#6CC28B" stroke="{line}" stroke-width="2.5"/>',
      f'<path d="M64 16 C56 8 46 10 46 17 C52 22 60 20 64 16Z" fill="#8ED8A6" stroke="{line}" stroke-width="2.5"/>',
      f'<ellipse cx="42" cy="66" rx="7" ry="10" transform="rotate(25 42 66)" fill="#fff" opacity=".65"/>',
      face(expr, 60, 80, ink, blush)]
    return "".join(p) + extras(expr, ink, "#E0A526")

# 4. 구름 스티커 (다이어리)
def ch_cloud(expr):
    ink, body, blush = "#3D3D3D", "#FFFFFF", "#FF9F9F"
    shape = "M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z"
    p = [
      f'<path d="{shape}" transform="translate(3 4)" fill="#000" opacity=".12"/>',
      f'<path d="{shape}" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>',
      f'<path d="{shape}" fill="#DDF0FF" stroke="#8FC1E3" stroke-width="3" stroke-linejoin="round"/>',
      f'<ellipse cx="42" cy="66" rx="7" ry="4" fill="#fff" opacity=".9"/>',
      face(expr, 61, 74, ink, blush, gap=12, s=.95)]
    return "".join(p) + extras(expr, ink, "#FFD86E", x=100, y=26)

# 5. 픽셀 친구 (레트로)
PIX_BASE = [
 "................",
 "................",
 "....kkkkkkkk....",
 "..kkbbbbbbbbkk..",
 ".kbbbbbbbbbbbbk.",
 ".kbhhbbbbbbbbbk.",
 "kbbhbbbbbbbbbbbk",
 "kbbbbbbbbbbbbbbk",
 "kbbbbbbbbbbbbbbk",
 "kbbbbbbbbbbbbbbk",
 "kbbbbbbbbbbbbbbk",
 "kbbbbbbbbbbbbbbk",
 ".kbbbbbbbbbbbbk.",
 "..kkbbbbbbbbkk..",
 "...kkk.kk.kkk...",
 "................",
]
PIX_FACE = {
 "basic":    [(5,8,"k"),(5,9,"k"),(10,8,"k"),(10,9,"k"),(3,10,"p"),(4,10,"p"),(11,10,"p"),(12,10,"p"),(7,11,"k"),(8,11,"k")],
 "happy":    [(4,9,"k"),(5,8,"k"),(6,9,"k"),(9,9,"k"),(10,8,"k"),(11,9,"k"),(3,10,"p"),(12,10,"p"),(6,10,"k"),(9,10,"k"),(7,11,"k"),(8,11,"k"),(7,10,"r"),(8,10,"r"),(14,1,"a"),(13,2,"a"),(15,2,"a"),(14,3,"a")],
 "confused": [(5,8,"k"),(5,9,"k"),(10,9,"k"),(3,10,"p"),(12,10,"p"),(6,12,"k"),(7,11,"k"),(8,12,"k"),(9,11,"k"),(14,4,"d"),(14,5,"d"),(13,5,"d")],
 "cheer":    [(4,9,"k"),(5,9,"k"),(6,9,"k"),(10,8,"k"),(10,9,"k"),(3,10,"p"),(12,10,"p"),(6,10,"k"),(7,11,"k"),(8,11,"k"),(9,10,"k"),(13,1,"r"),(15,1,"r"),(13,2,"r"),(14,2,"r"),(15,2,"r"),(14,3,"r")],
}
PIX_COL = {"k":"#1F3A2B","b":"#9BD67B","h":"#D9F5C4","p":"#F59E9E","r":"#E4572E","a":"#F2C14E","d":"#7EC8E3"}
def ch_pixel(expr):
    grid = [list(r) for r in PIX_BASE]
    for x, y, c in PIX_FACE[expr]:
        grid[y][x] = c
    px = 7
    rects = [f'<rect x="{4+x*px}" y="{4+y*px}" width="{px}" height="{px}" fill="{PIX_COL[c]}"/>'
             for y, row in enumerate(grid) for x, c in enumerate(row) if c != "."]
    return f'<g shape-rendering="crispEdges">{"".join(rects)}</g>'

# 6. 푸딩 (디저트 카페)
def ch_pudding(expr):
    ink, line, body, top, blush = "#5A3E36", "#B7794E", "#FFE39A", "#B5651D", "#F7A1B0"
    p = [
      f'<ellipse cx="60" cy="108" rx="44" ry="8" fill="#fff" stroke="#E8C9BC" stroke-width="3"/>',
      f'<path d="M30 48 C28 72 30 92 36 104 L84 104 C90 92 92 72 90 48 Z" fill="{body}" stroke="{line}" stroke-width="3" stroke-linejoin="round"/>',
      f'<path d="M30 48 C32 38 88 38 90 48 C90 56 84 52 80 58 C76 64 72 54 66 60 C60 66 56 54 50 60 C44 66 40 54 36 58 C32 62 30 56 30 48Z" fill="{top}" stroke="{line}" stroke-width="3" stroke-linejoin="round"/>',
      f'<path d="M60 34 C60 26 64 20 70 18" stroke="#3E7D4E" stroke-width="2.5" fill="none" stroke-linecap="round"/>',
      f'<circle cx="58" cy="36" r="8" fill="#E8434F" stroke="#A62B35" stroke-width="2"/>',
      f'<circle cx="55.5" cy="33.5" r="2.2" fill="#fff" opacity=".8"/>',
      f'<ellipse cx="40" cy="78" rx="4" ry="9" fill="#fff" opacity=".55"/>',
      face(expr, 60, 78, ink, blush, gap=12, s=.95)]
    return "".join(p) + extras(expr, ink, "#F7B8C4", x=102, y=26)

# ────────────────────────────────────────────────────────────
#  테마 데이터
# ────────────────────────────────────────────────────────────
GF = "https://fonts.googleapis.com/css2?family={}&display=swap"
THEMES = [
 dict(id="animal-village", name="포근 동물 마을", short="말랑한 파스텔, 둥근 카드, 토끼 젤리 친구",
   concept="작은 동물 마을을 여행하며 문제를 풀면 마을이 하나씩 밝아지는 세계. 모든 것이 말랑하고 둥글며, 따뜻한 크림색 바탕에 딸기우유·민트·꿀색이 포인트가 된다.",
   palette=[("배경","크림","#FFF7EC"),("카드","화이트","#FFFFFF"),("주색","딸기우유","#FF8FAB"),("보조","민트","#7CC6B8"),("강조","꿀","#FFC94D"),("글자","코코아","#4A3B3B"),("선","살구 테두리","#F2D9C9"),("정답","새싹","#5DBB8A"),("오답","산호","#F28B82")],
   primary_ink="#FFFFFF", primary_dark="#E86F8E",
   fonts=dict(head="Jua", body="Gowun Dodum", css=GF.format("Jua&family=Gowun+Dodum")),
   radius="22px", bw="2px", shadow="0 6px 0 #F1D9C8", btn_shadow="0 5px 0 #E06A8A",
   bg_css="background-color:#FFF7EC;background-image:radial-gradient(#F6E3D3 1.6px, transparent 1.7px);background-size:22px 22px;",
   extra_css=".t-card{box-shadow:0 6px 0 #F1D9C8}",
   decor='<svg class="decor d1" viewBox="0 0 120 50"><path d="M20 40 C6 40 6 22 20 22 C22 10 42 8 48 20 C54 6 80 8 80 24 C96 22 98 40 84 40Z" fill="#fff" stroke="#F2D9C9" stroke-width="2"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M0 40 C20 22 40 22 60 32 C80 20 100 22 120 40Z" fill="#CDEBD9"/><path d="M30 30 l4 -12 4 12" fill="#7CC6B8"/><path d="M86 30 l4 -10 4 10" fill="#7CC6B8"/></svg>',
   char=dict(name="몽글이", fn=ch_bunny, desc="분홍빛 토끼 젤리. 긴 귀 두 개, 통통한 물방울 몸, 까만 점 눈, 분홍 볼터치. 진한 코코아색 3px 외곽선."),
   vocab=[("점수","별"),("단계·레벨","마을"),("시작하기","여행 떠나기"),("다음 문제","다음 집으로"),("정답","딩동! 맞았어요"),("오답","다시 해 볼까?"),("결과 화면","오늘의 마을 일기")],
   motion=["캐릭터는 평소 3초 주기로 위아래 4px 둥실(float)","정답이면 캐릭터가 통통 2번 튀고(bounce) 별이 점수판으로 날아감","오답이면 캐릭터가 고개를 좌우로 갸웃(tilt), 화면은 흔들지 않음","버튼은 누르면 4px 아래로 쏙 들어감"],
   dos=["모서리는 20px 이상으로 둥글게","카드 아래에 살구색 ‘두께감’ 그림자(0 6px 0)","배경에 작은 점무늬와 구름·풀잎 장식"],
   donts=["어두운 배경, 회색 기본 버튼","날카로운 모서리, 얇은 1px 선만 쓰기","캐릭터를 이모지로 대신하기"]),

 dict(id="pastel-space", name="파스텔 우주 탐험", short="라벤더 하늘, 반짝이는 별, 꼬마 우주인",
   concept="밝은 라벤더빛 우주를 꼬마 우주인과 함께 탐험한다. 행성 하나가 한 단계이고, 문제를 풀면 로켓 연료가 채워진다. 우주지만 어둡지 않고 새벽하늘처럼 밝다.",
   palette=[("배경","라벤더 하늘","#F3F0FF"),("카드","화이트","#FFFFFF"),("주색","보라 행성","#8B7CF6"),("보조","하늘 물빛","#5EC8E5"),("강조","주황 별","#FFB86B"),("글자","밤하늘 남색","#2F2A4A"),("선","연보라 테두리","#DCD6FA"),("정답","오로라 초록","#4CC9A0"),("오답","분홍 혜성","#F47C9C")],
   primary_ink="#FFFFFF", primary_dark="#6F5FE0",
   fonts=dict(head="Do Hyeon", body="Gowun Dodum", css=GF.format("Do+Hyeon&family=Gowun+Dodum")),
   radius="18px", bw="2px", shadow="0 8px 24px rgba(139,124,246,.18)", btn_shadow="0 6px 16px rgba(139,124,246,.35)",
   bg_css="background-color:#F3F0FF;background-image:radial-gradient(circle at 20% 15%, #FFFFFF 0 2px, transparent 3px),radial-gradient(circle at 70% 40%, #FFFFFF 0 1.5px, transparent 2.5px),radial-gradient(circle at 40% 80%, #E3DCFF 0 2px, transparent 3px),linear-gradient(180deg,#EDE8FF 0%,#E8F6FF 100%);background-size:140px 140px,180px 180px,160px 160px,100% 100%;",
   extra_css=".t-title{letter-spacing:.02em}.t-progress span{background:linear-gradient(90deg,#8B7CF6,#5EC8E5)}",
   decor='<svg class="decor d1" viewBox="0 0 120 80"><circle cx="60" cy="40" r="24" fill="#FFD3A8"/><ellipse cx="60" cy="42" rx="44" ry="10" fill="none" stroke="#B9AEF9" stroke-width="5" transform="rotate(-12 60 42)"/><circle cx="52" cy="32" r="4" fill="#fff" opacity=".7"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M20 20 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z" fill="#FFB86B"/><path d="M70 6 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z" fill="#8B7CF6"/><path d="M104 22 l2.5 6 6 2.5 -6 2.5 -2.5 6 -2.5 -6 -6 -2.5 6 -2.5z" fill="#5EC8E5"/></svg>',
   char=dict(name="코코", fn=ch_astro, desc="하얀 우주복의 꼬마 우주인. 둥근 헬멧 유리창 안에 얼굴, 머리 위 주황 안테나 공, 가슴에 하늘색 단추. 보라 3px 외곽선."),
   vocab=[("점수","별 조각"),("단계·레벨","행성"),("시작하기","발사!"),("다음 문제","다음 행성으로"),("정답","교신 성공!"),("오답","궤도를 다시 계산해 볼까?"),("결과 화면","탐사 일지")],
   motion=["배경의 작은 별이 천천히 반짝임(twinkle, 2~4초)","정답이면 로켓 연료 막대가 차오르고 별 조각이 반짝이며 모임","오답이면 우주인이 살짝 빙글 기울어짐","화면 전환은 아래에서 위로 부드럽게 떠오름"],
   dos=["밝은 라벤더→하늘색 그라데이션 배경","그림자는 보랏빛으로 부드럽게 번지게","행성·별 장식은 문제 영역 밖에만"],
   donts=["검정·남색 우주 배경에 흰 글씨","네온 색, 강한 빛번짐","별 장식이 글자를 가리는 배치"]),

 dict(id="forest-fantasy", name="숲속 판타지 모험", short="양피지 지도, 퀘스트 카드, 새싹 슬라임",
   concept="양피지 지도를 펼쳐 숲속 왕국을 모험한다. 문제는 ‘퀘스트’, 정답을 맞히면 금화와 경험치를 얻고 다음 지역이 열린다. 따뜻한 종이색 바탕에 숲 초록과 금색.",
   palette=[("배경","양피지","#F7EED8"),("카드","밝은 종이","#FFFBF0"),("주색","숲 초록","#3E8E5E"),("보조","단풍 적갈색","#C8553D"),("강조","금화","#E0A526"),("글자","고목 갈색","#3B2F25"),("선","낡은 테두리","#D9C7A0"),("정답","새싹","#4FA36B"),("오답","단풍","#D0614A")],
   primary_ink="#FFFFFF", primary_dark="#2E6E48",
   fonts=dict(head="Gowun Batang", body="Gowun Dodum", css=GF.format("Gowun+Batang:wght@400;700&family=Gowun+Dodum")),
   radius="12px", bw="2px", shadow="0 4px 0 #E3D3AE", btn_shadow="0 4px 0 #2A5E3E",
   bg_css="background-color:#F7EED8;background-image:radial-gradient(ellipse at 30% 20%, rgba(255,255,255,.55), transparent 60%),radial-gradient(ellipse at 80% 90%, rgba(201,168,110,.18), transparent 55%);",
   extra_css=".t-title{font-weight:700}.t-card{outline:1.5px solid #E6D6B2;outline-offset:-8px}.t-chip{border-style:dashed}",
   decor='<svg class="decor d1" viewBox="0 0 120 80"><path d="M10 70 L30 30 L50 70Z" fill="#6E9E72"/><path d="M40 70 L64 18 L88 70Z" fill="#4E8A5E"/><path d="M78 70 L96 38 L114 70Z" fill="#7DAE7F"/><rect x="60" y="60" width="8" height="12" fill="#8A6A4A"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M10 30 Q40 10 60 26 T110 18" fill="none" stroke="#C8553D" stroke-width="2.5" stroke-dasharray="6 6"/><path d="M104 10 l8 8 m0 -8 l-8 8" stroke="#C8553D" stroke-width="3" stroke-linecap="round"/></svg>',
   char=dict(name="말랑", fn=ch_slime, desc="민트색 물방울 슬라임. 머리 위에 새싹 잎 두 장, 반짝이는 하이라이트, 까만 점 눈. 숲 초록 3px 외곽선."),
   vocab=[("점수","금화"),("단계·레벨","지역"),("시작하기","모험 시작"),("다음 문제","다음 퀘스트"),("정답","퀘스트 완료!"),("오답","함정이었어! 다시 도전"),("결과 화면","모험 기록서")],
   motion=["정답이면 금화가 튀어 올라 주머니로 들어감","퀘스트 카드는 양피지가 펼쳐지듯 위에서 아래로 열림","오답이면 슬라임이 납작하게 눌렸다 원래대로(squash)","지도 위 경로 점선이 다음 지역까지 그려짐"],
   dos=["양피지색 바탕과 안쪽 이중 테두리 카드","제목은 명조 계열(고운바탕) 굵게","지도·경로·깃발 같은 모험 소품"],
   donts=["검은 판타지 배경, 어두운 던전 분위기","무기·폭력적인 이미지","너무 많은 장식으로 문제가 묻히기"]),

 dict(id="diary-deco", name="다꾸 다이어리", short="모눈 종이, 마스킹테이프, 구름 스티커",
   concept="다이어리를 꾸미듯 문제를 푼다. 모눈 종이 위에 카드가 살짝 기울어 붙어 있고, 마스킹테이프와 스티커가 포인트. 정답을 맞히면 스티커를 모은다.",
   palette=[("배경","모눈 종이","#FFFDF7"),("카드","화이트","#FFFFFF"),("주색","코랄","#FF7A7A"),("보조","레몬","#FFD86E"),("강조","하늘","#8FC1E3"),("글자","연필 먹색","#3D3D3D"),("선","연한 모눈","#DDEBF5"),("정답","풀잎","#6CC08B"),("오답","코랄","#FF7A7A")],
   primary_ink="#FFFFFF", primary_dark="#E65F5F",
   fonts=dict(head="Gaegu", body="Gowun Dodum", css=GF.format("Gaegu:wght@400;700&family=Gowun+Dodum")),
   radius="10px", bw="2px", shadow="2px 4px 0 rgba(61,61,61,.12)", btn_shadow="2px 4px 0 rgba(61,61,61,.25)",
   bg_css="background-color:#FFFDF7;background-image:linear-gradient(#DDEBF5 1px, transparent 1px),linear-gradient(90deg,#DDEBF5 1px, transparent 1px);background-size:24px 24px;",
   extra_css=".t-title{font-weight:700;font-size:1.25em}.t-card{position:relative;transform:rotate(-.6deg)}.t-card::before{content:'';position:absolute;top:-10px;left:50%;width:84px;height:22px;transform:translateX(-50%) rotate(-3deg);background:repeating-linear-gradient(45deg,rgba(255,216,110,.85) 0 8px,rgba(255,232,160,.85) 8px 16px);}.t-choice{border-style:dashed}",
   decor='<svg class="decor d1" viewBox="0 0 120 60"><path d="M60 8 l9 18 20 3 -14 14 3 20 -18 -9 -18 9 3 -20 -14 -14 20 -3z" fill="#FFD86E" stroke="#fff" stroke-width="4"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M20 30 c-10 -10 0 -24 12 -14 c12 -10 22 4 12 14 l-12 10z" fill="#FF9F9F" stroke="#fff" stroke-width="3"/><circle cx="90" cy="20" r="10" fill="#8FC1E3" stroke="#fff" stroke-width="3"/></svg>',
   char=dict(name="뭉게", fn=ch_cloud, desc="하늘색 구름 모양 스티커. 흰색 두꺼운 테두리(스티커 여백)와 살짝 떨어진 그림자, 까만 점 눈, 분홍 볼."),
   vocab=[("점수","스티커"),("단계·레벨","페이지"),("시작하기","다이어리 펼치기"),("다음 문제","다음 장 넘기기"),("정답","참 잘했어요!"),("오답","지우개로 지우고 다시!"),("결과 화면","오늘의 다꾸 완성")],
   motion=["정답이면 ‘참 잘했어요’ 도장이 쾅 찍힘(scale 1.4→1)","스티커가 붙을 때 살짝 회전하며 내려앉음","카드는 -1~1도 사이로 각각 다르게 기울기","오답이면 연필 선이 지워지듯 흐려졌다 사라짐"],
   dos=["모눈 종이 배경","카드 위 마스킹테이프, 스티커 흰 테두리","제목은 손글씨 느낌(개구 Bold)"],
   donts=["본문까지 손글씨체로 써서 읽기 어렵게 하기","너무 많이 기울여 문제를 읽기 힘들게 하기","어두운 색 종이"]),

 dict(id="retro-pixel", name="레트로 픽셀 게임", short="밝은 연두 화면, 각진 픽셀, 8비트 친구",
   concept="옛날 휴대용 게임기 화면처럼 각진 픽셀 세계. 모든 상자는 굵은 테두리와 딱 떨어지는 그림자를 가진다. 밝은 연두색 화면 위에서 스테이지를 깨 나간다.",
   palette=[("배경","게임기 화면","#E9F5D6"),("카드","밝은 화면","#F8FFF0"),("주색","도트 초록","#3A7D44"),("보조","코인 노랑","#F2C14E"),("강조","하트 빨강","#E4572E"),("글자","진초록","#1F3A2B"),("선","진초록 테두리","#1F3A2B"),("정답","초록","#3A7D44"),("오답","빨강","#E4572E")],
   primary_ink="#FFFFFF", primary_dark="#1F3A2B",
   fonts=dict(head="Galmuri11", body="Galmuri11", css="https://cdn.jsdelivr.net/npm/galmuri@2.40.3/dist/galmuri.css"),
   radius="0px", bw="3px", shadow="4px 4px 0 #1F3A2B", btn_shadow="4px 4px 0 #1F3A2B",
   bg_css="background-color:#E9F5D6;background-image:linear-gradient(rgba(31,58,43,.05) 50%, transparent 50%);background-size:100% 4px;",
   extra_css=".t-chip,.t-bubble,.t-choice{border-radius:0}.t-card,.t-btn,.t-choice,.t-chip,.t-bubble{border-color:#1F3A2B}.t-btn{border-color:#1F3A2B}.t-title{font-size:1.05em;line-height:1.4}.t-progress{border:3px solid #1F3A2B;border-radius:0}.t-progress span{border-radius:0;background:repeating-linear-gradient(90deg,#3A7D44 0 10px,#2F6A38 10px 12px)}.char svg{image-rendering:pixelated}",
   decor='<svg class="decor d1" viewBox="0 0 120 40" shape-rendering="crispEdges"><g fill="#F2C14E" stroke="#1F3A2B" stroke-width="2"><rect x="10" y="10" width="16" height="16"/><rect x="40" y="10" width="16" height="16"/><rect x="70" y="10" width="16" height="16"/></g></svg><svg class="decor d2" viewBox="0 0 120 40" shape-rendering="crispEdges"><g fill="#E4572E"><rect x="10" y="10" width="6" height="6"/><rect x="22" y="10" width="6" height="6"/><rect x="4" y="16" width="30" height="6"/><rect x="10" y="22" width="18" height="6"/><rect x="16" y="28" width="6" height="6"/></g></svg>',
   char=dict(name="픽셀이", fn=ch_pixel, desc="16×16 픽셀로 그린 연두색 동글이. 진초록 1픽셀 외곽선, 2픽셀 점 눈, 분홍 볼. 모든 도형은 정사각형 픽셀로만."),
   vocab=[("점수","코인"),("단계·레벨","스테이지"),("시작하기","PRESS START"),("다음 문제","NEXT STAGE"),("정답","CLEAR!"),("오답","MISS! 한 번 더"),("결과 화면","하이스코어")],
   motion=["움직임은 부드럽지 않게 steps()로 뚝뚝 끊어서","정답이면 코인이 위로 튀었다 사라짐(steps 4)","오답이면 화면 테두리가 빨강으로 2번 깜빡","글자는 한 글자씩 타자 치듯 나타남"],
   dos=["둥근 모서리 0, 굵은 3px 테두리, 4px 딱 떨어지는 그림자","픽셀 글꼴(갈무리11)","밝은 연두 화면 배경"],
   donts=["검정 배경 + 네온 글자의 ‘아케이드’ 스타일","부드러운 그라데이션·블러 그림자","픽셀 글꼴로 긴 설명문 쓰기(설명은 짧게)"]),

 dict(id="dessert-cafe", name="달콤 디저트 카페", short="딸기크림, 캐러멜, 푸딩 친구",
   concept="작은 디저트 카페에서 주문을 받듯 문제를 푼다. 정답을 맞힐 때마다 진열대에 디저트가 하나씩 채워진다. 딸기크림·캐러멜·민트의 달콤한 색감.",
   palette=[("배경","딸기우유","#FFF4F0"),("카드","생크림","#FFFFFF"),("주색","캐러멜","#D98E5B"),("보조","딸기","#F7B8C4"),("강조","민트","#A8DCC9"),("글자","초콜릿","#5A3E36"),("선","크림 테두리","#F1D6CB"),("정답","민트","#5FB89A"),("오답","라즈베리","#E86A7E")],
   primary_ink="#FFFFFF", primary_dark="#B8703F",
   fonts=dict(head="Sunflower", body="Gowun Dodum", css=GF.format("Sunflower:wght@500;700&family=Gowun+Dodum")),
   radius="26px", bw="2px", shadow="0 8px 0 #F6DDD3", btn_shadow="0 5px 0 #B8703F",
   bg_css="background-color:#FFF4F0;background-image:repeating-linear-gradient(90deg,#FFEAE3 0 18px,#FFF4F0 18px 36px);",
   extra_css=".t-title{font-weight:700}.t-card{border-top:10px solid #F7B8C4}.t-btn{border-radius:999px}",
   decor='<svg class="decor d1" viewBox="0 0 120 50"><path d="M0 0 H120 V20 Q110 34 100 20 Q90 34 80 20 Q70 34 60 20 Q50 34 40 20 Q30 34 20 20 Q10 34 0 20Z" fill="#F7B8C4"/></svg><svg class="decor d2" viewBox="0 0 120 50"><circle cx="30" cy="30" r="14" fill="#FFE39A" stroke="#B7794E" stroke-width="2.5"/><circle cx="30" cy="30" r="5" fill="#FFF4F0"/><path d="M70 40 h30 l-4 -22 h-22z" fill="#A8DCC9" stroke="#5FB89A" stroke-width="2"/><circle cx="85" cy="14" r="5" fill="#E8434F"/></svg>',
   char=dict(name="푸딩이", fn=ch_pudding, desc="캐러멜 소스가 흘러내린 노란 푸딩. 머리 위에 체리, 흰 접시 위에 앉아 있음, 까만 점 눈, 분홍 볼. 갈색 3px 외곽선."),
   vocab=[("점수","디저트"),("단계·레벨","메뉴"),("시작하기","오픈하기"),("다음 문제","다음 주문"),("정답","주문 완성!"),("오답","레시피를 다시 볼까?"),("결과 화면","오늘의 진열대")],
   motion=["정답이면 진열대에 디저트가 ‘톡’ 떨어져 말랑하게 흔들림(jelly)","푸딩이는 평소 좌우로 말랑말랑 흔들림","버튼은 누르면 쿠키처럼 살짝 눌림","결과 화면에서 디저트가 하나씩 차례로 등장"],
   dos=["카드 위쪽에 딸기색 두꺼운 띠(케이크 크림)","알약 모양 버튼(완전 둥글게)","줄무늬 차양 같은 카페 소품"],
   donts=["갈색을 너무 많이 써서 어둡게 만들기","실제 브랜드 로고·메뉴명","음식 사진 사용"]),
]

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

# ────────────────────────────────────────────────────────────
#  미리보기 목업 (썸네일도 여기서 찍음)
# ────────────────────────────────────────────────────────────
def mock(t, sv):
    v = dict(t["vocab"])
    return f"""
<div class="mock" id="preview">
  <div class="t-app screen start" style="{t['bg_css']}">
    {t['decor']}
    <div class="start-inner">
      <div class="char big">{sv['basic']}</div>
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
      <div class="char small">{sv['happy']}</div>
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
.char.big svg{width:150px;height:150px}
.char.small svg{width:84px;height:84px}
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
    return [(n, k, svg_wrap(inner, n)) for n, k, inner in ITEMS[t["id"]]]

def item_card_svg(t, n, k, inner):
    # 착용 아이템은 흐린 캐릭터 위에 올려 위치를 보여 줌 (화면 표시용)
    if k.startswith("착용"):
        return svg_wrap(f'<g opacity=".22">{t["char"]["fn"]("basic")}</g>' + inner, n)
    return svg_wrap(inner, n)

def worn_svg(t):
    wear = "".join(inner for n, k, inner in ITEMS[t["id"]] if k.startswith("착용"))
    return svg_wrap(t["char"]["fn"]("happy") + wear, f'{t["char"]["name"]} 착용 예시')

def spec_md(t, sv):
    p = t["palette"]; f = t["fonts"]
    lines = [f"# 디자인 레퍼런스: {t['name']}", "",
      "이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,",
      "문제 내용과 기능은 사용자의 프롬프트를 따른다.", "",
      f"- 미리보기 페이지: {BASE_URL}{t['id']}.html", "",
      "## 1. 콘셉트", t["concept"], "",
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
    lines += ["", f"## 9. 캐릭터: {t['char']['name']}", t["char"]["desc"],
      "아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).", ""]
    for k, lab in EXPRS:
        lines += [f"### {lab} ({k})", "```svg", sv[k], "```", ""]
    lines += [f"## 10. 아이템 ({t['char']['name']} 전용)",
      "상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.",
      "‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.",
      "더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.", ""]
    for n, k, code in item_svgs(t):
        lines += [f"### {n} · {k}", "```svg", code, "```", ""]
    lines += ["### 착용 예시 (캐릭터 + 착용 아이템 겹치기)", "```svg", worn_svg(t), "```", ""]
    lines += ["## 11. CSS (그대로 복사해서 사용)", "```css", tokens_css(t), "", COMPONENT_CSS, t["extra_css"], "```", "",
      "## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)", "```html", t["decor"], "```", ""]
    return "\n".join(lines)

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
    <div class="char big">{sv['cheer']}</div>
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

  <h2>캐릭터 · {html.escape(t['char']['name'])}</h2>
  <p>{html.escape(t['char']['desc'])}</p>
  <div class="chars">{chars}</div>

  <h2>아이템 · 상점과 꾸미기용</h2>
  <p>착용 아이템은 캐릭터와 같은 좌표로 그려져 있어 겹쳐 놓기만 하면 바로 입혀집니다.</p>
  <div class="items">
    <figure class="worn">{worn_svg(t)}<figcaption>착용 예시</figcaption></figure>
    {"".join(f'<figure>{item_card_svg(t, n, k, inner)}<figcaption><b>{html.escape(n)}</b><span>{html.escape(k)}</span></figcaption></figure>' for n, k, inner in ITEMS[t["id"]])}
  </div>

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

def gallery():
    cards = "".join(f"""
    <a class="card" href="{t['id']}.html">
      <img src="thumbs/{t['id']}.png" alt="{html.escape(t['name'])} 미리보기" loading="lazy">
      <div><b>{html.escape(t['name'])}</b><span>{html.escape(t['short'])}</span></div>
    </a>""" for t in THEMES)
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

def main():
    os.makedirs(os.path.join(OUT, "thumbs"), exist_ok=True)
    meta = []
    for t in THEMES:
        sv = char_svgs(t)
        open(os.path.join(OUT, f"{t['id']}.html"), "w", encoding="utf-8").write(page(t))
        open(os.path.join(OUT, f"{t['id']}.md"), "w", encoding="utf-8").write(spec_md(t, sv))
        meta.append(dict(v=t["id"], label=t["name"], desc=t["short"], character=t["char"]["name"],
                         page=f"{BASE_URL}{t['id']}.html", spec=f"{BASE_URL}{t['id']}.md",
                         summary=[f"콘셉트: {t['concept']}",
                                  "색: " + ", ".join(f"{r} {h}" for r, _, h in t["palette"]),
                                  f"글꼴: 제목 {t['fonts']['head']}, 본문 {t['fonts']['body']} ({t['fonts']['css']})",
                                  f"모양: 모서리 {t['radius']}, 테두리 {t['bw']}, 카드 그림자 {t['shadow']}",
                                  f"캐릭터 {t['char']['name']}: {t['char']['desc']}",
                                  f"{t['char']['name']} 전용 아이템(사양 문서에 SVG 코드 있음): " + ", ".join(f"{n}({k})" for n, k, _ in ITEMS[t['id']]),
                                  "세계관 표현: " + ", ".join(f"{a}→{b}" for a, b in t["vocab"])]))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(gallery())
    open(os.path.join(OUT, "themes.json"), "w", encoding="utf-8").write(json.dumps(meta, ensure_ascii=False, indent=1))
    open(os.path.join(OUT, "themes.js"), "w", encoding="utf-8").write(
        "// 자동 생성 파일입니다. 고치려면 tools/build_themes.py 의 THEMES 를 고친 뒤 다시 실행하세요.\n"
        "const THEMES = " + json.dumps(meta, ensure_ascii=False, indent=1) + ";\n")
    print("built", len(THEMES), "themes")
    return meta

if __name__ == "__main__":
    main()
