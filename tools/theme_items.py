# -*- coding: utf-8 -*-
"""
테마별 캐릭터 아이템 (build_themes.py 가 불러 씁니다)

- 모든 아이템은 viewBox="0 0 120 120" 안에 그립니다.
- '착용' 아이템은 캐릭터 SVG와 같은 좌표계로 그려져 있어서,
  캐릭터 SVG 위에 같은 크기로 겹쳐 놓으면 바로 착용한 모습이 됩니다.
- 형식: (이름, 종류, SVG 내용)   종류: 착용(머리) / 착용(몸) / 먹이 / 소품
"""

def flower(cx, cy, r, petal, center, line, n=5):
    import math
    ps = "".join(f'<circle cx="{cx + r*math.cos(2*math.pi*i/n - math.pi/2):.1f}" cy="{cy + r*math.sin(2*math.pi*i/n - math.pi/2):.1f}" r="{r*0.75:.1f}" fill="{petal}" stroke="{line}" stroke-width="1.8"/>' for i in range(n))
    return ps + f'<circle cx="{cx}" cy="{cy}" r="{r*0.6:.1f}" fill="{center}" stroke="{line}" stroke-width="1.8"/>'

def star(cx, cy, R, r, fill, line="none", sw=0):
    import math
    pts = []
    for i in range(10):
        rad = R if i % 2 == 0 else r
        a = -math.pi/2 + i*math.pi/5
        pts.append(f"{cx + rad*math.cos(a):.1f},{cy + rad*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{line}" stroke-width="{sw}" stroke-linejoin="round"/>'

def pix_runs(grid, colors, px, ox, oy):
    """같은 색 픽셀을 가로로 이어 붙이고, 위아래로 같은 띠는 하나로 합쳐 코드 길이를 줄임"""
    runs = []
    for y, row in enumerate(grid):
        x = 0
        while x < len(row):
            c = row[x]
            if c == ".": x += 1; continue
            n = 1
            while x + n < len(row) and row[x + n] == c: n += 1
            runs.append([x, y, n, 1, c]); x += n
    merged = []
    for r in runs:
        for m in merged:
            if m[0] == r[0] and m[2] == r[2] and m[4] == r[4] and m[1] + m[3] == r[1]:
                m[3] += 1; break
        else:
            merged.append(r)
    out = [f'<rect x="{ox+x*px}" y="{oy+y*px}" width="{w*px}" height="{h*px}" fill="{colors[c]}"/>' for x, y, w, h, c in merged]
    return f'<g shape-rendering="crispEdges">{"".join(out)}</g>'

def pix(rows, colors, px=7, ox=4, oy=4):
    return pix_runs([list(r) for r in rows], colors, px, ox, oy)

SH = '<ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/>'

# ── 포근 동물 마을 (몽글이) ─────────────────────────────
L1 = "#6B4F4F"
ANIMAL = [
 ("꽃 머리핀", "착용(머리)", flower(43, 47, 7, "#FFFFFF", "#FFC94D", L1) + '<path d="M50 52 l6 -2" stroke="#7CC6B8" stroke-width="3" stroke-linecap="round"/>'),
 ("민트 스카프", "착용(몸)",
  f'<path d="M28 88 Q60 100 92 88 L93 97 Q60 110 27 97Z" fill="#7CC6B8" stroke="{L1}" stroke-width="2.5" stroke-linejoin="round"/>'
  f'<path d="M74 96 l-4 16 9 -3 3 -12z" fill="#7CC6B8" stroke="{L1}" stroke-width="2.5" stroke-linejoin="round"/>'
  '<path d="M34 92 h6 M46 96 h6 M58 98 h6 M70 96 h6" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>'),
 ("아기 당근", "먹이", SH +
  f'<path d="M60 104 L42 46 Q60 36 78 46 Z" fill="#FF9F43" stroke="{L1}" stroke-width="3" stroke-linejoin="round"/>'
  '<path d="M50 60 h8 M54 74 h7 M57 88 h5" stroke="#E57E25" stroke-width="2.5" stroke-linecap="round"/>'
  f'<path d="M60 42 Q52 20 44 18 Q56 24 60 40 Q62 16 70 12 Q66 28 62 42 Q72 26 82 24 Q72 34 64 44Z" fill="#7CC6B8" stroke="{L1}" stroke-width="2.5" stroke-linejoin="round"/>'),
 ("딸기우유", "먹이", SH +
  f'<path d="M38 40 L60 24 L82 40 L82 104 L38 104Z" fill="#FFE0E8" stroke="{L1}" stroke-width="3" stroke-linejoin="round"/>'
  f'<path d="M38 40 L82 40" stroke="{L1}" stroke-width="3"/><path d="M60 24 L60 40" stroke="{L1}" stroke-width="2"/>'
  f'<rect x="44" y="54" width="32" height="30" rx="8" fill="#FF8FAB"/>'
  '<path d="M60 64 c-5 -6 -12 0 -6 6 l6 6 6 -6 c6 -6 -1 -12 -6 -6z" fill="#fff"/>'
  f'<path d="M70 24 L76 6" stroke="{L1}" stroke-width="3" stroke-linecap="round"/>'),
 ("버섯 집", "소품", SH +
  f'<rect x="40" y="58" width="40" height="46" rx="8" fill="#FFF7EC" stroke="{L1}" stroke-width="3"/>'
  f'<rect x="54" y="78" width="13" height="26" rx="6" fill="#F2D9C9" stroke="{L1}" stroke-width="2.5"/>'
  f'<circle cx="49" cy="70" r="5" fill="#BDE6F0" stroke="{L1}" stroke-width="2"/>'
  f'<path d="M18 62 Q22 22 60 18 Q98 22 102 62 Z" fill="#FF8FAB" stroke="{L1}" stroke-width="3" stroke-linejoin="round"/>'
  '<circle cx="42" cy="40" r="6" fill="#fff"/><circle cx="72" cy="32" r="5" fill="#fff"/><circle cx="84" cy="50" r="4" fill="#fff"/>'),
 ("꽃 화분", "소품", SH +
  f'<path d="M36 72 H84 L78 104 H42Z" fill="#F2B38B" stroke="{L1}" stroke-width="3" stroke-linejoin="round"/>'
  f'<rect x="32" y="66" width="56" height="10" rx="4" fill="#E89C70" stroke="{L1}" stroke-width="3"/>'
  '<path d="M60 66 V40 M48 66 Q46 52 40 46 M72 66 Q74 52 80 46" stroke="#5DBB8A" stroke-width="3" fill="none"/>'
  + flower(60, 34, 7, "#FF8FAB", "#FFC94D", L1) + flower(38, 44, 5.5, "#FFC94D", "#fff", L1) + flower(82, 44, 5.5, "#B9E3D9", "#FFC94D", L1)),
]

# ── 파스텔 우주 탐험 (코코) ─────────────────────────────
L2 = "#6F5FE0"
SPACE = [
 ("별 헤어밴드", "착용(머리)",
  '<path d="M27 50 Q32 20 60 20 Q88 20 93 50" fill="none" stroke="#FFB86B" stroke-width="5" stroke-linecap="round"/>'
  + star(84, 28, 10, 4.5, "#FFD166", L2, 2) + star(34, 34, 6, 2.8, "#FFF1C1", L2, 1.5)),
 ("은하수 목도리", "착용(몸)",
  f'<path d="M36 78 Q60 90 84 78 L85 86 Q60 99 35 86Z" fill="#5EC8E5" stroke="{L2}" stroke-width="2.5" stroke-linejoin="round"/>'
  f'<path d="M44 86 l-6 22 10 -2 4 -18z" fill="#5EC8E5" stroke="{L2}" stroke-width="2.5" stroke-linejoin="round"/>'
  + star(52, 86, 3.5, 1.6, "#fff") + star(68, 85, 3, 1.4, "#fff")),
 ("별 쿠키", "먹이", SH + star(60, 62, 40, 22, "#F5C98B", L2, 3) + '<circle cx="54" cy="56" r="3" fill="#8B5E34"/><circle cx="68" cy="66" r="3" fill="#8B5E34"/><circle cx="58" cy="74" r="2.5" fill="#8B5E34"/><circle cx="70" cy="52" r="2" fill="#8B5E34"/>'),
 ("별사탕 병", "먹이", SH +
  f'<rect x="34" y="40" width="52" height="64" rx="14" fill="#EAF2FF" stroke="{L2}" stroke-width="3"/>'
  f'<rect x="40" y="28" width="40" height="14" rx="5" fill="#B9AEF9" stroke="{L2}" stroke-width="3"/>'
  + star(48, 82, 7, 3.4, "#FFB86B") + star(66, 90, 7, 3.4, "#F47C9C") + star(70, 68, 7, 3.4, "#5EC8E5") + star(50, 62, 6, 3, "#8B7CF6") + star(62, 76, 6, 3, "#FFD166")),
 ("꼬마 로켓", "소품", SH +
  f'<path d="M60 12 Q82 34 80 76 L40 76 Q38 34 60 12Z" fill="#FFFFFF" stroke="{L2}" stroke-width="3" stroke-linejoin="round"/>'
  f'<circle cx="60" cy="46" r="10" fill="#5EC8E5" stroke="{L2}" stroke-width="3"/>'
  f'<path d="M40 60 L26 82 L42 78Z M80 60 L94 82 L78 78Z" fill="#8B7CF6" stroke="{L2}" stroke-width="2.5" stroke-linejoin="round"/>'
  '<path d="M48 78 Q54 100 60 104 Q66 100 72 78Z" fill="#FFB86B"/><path d="M54 78 Q58 92 60 96 Q62 92 66 78Z" fill="#FFE29A"/>'),
 ("고리 행성", "소품", SH +
  f'<circle cx="60" cy="58" r="30" fill="#FFD3A8" stroke="{L2}" stroke-width="3"/>'
  '<path d="M44 46 q10 -8 24 -4" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>'
  f'<ellipse cx="60" cy="62" rx="50" ry="12" fill="none" stroke="#B9AEF9" stroke-width="6" transform="rotate(-14 60 62)"/>'),
]

# ── 숲속 판타지 모험 (말랑) ─────────────────────────────
L3 = "#3B2F25"
FOREST = [
 ("금빛 왕관", "착용(머리)",
  f'<path d="M42 50 L40 30 L50 40 L60 26 L70 40 L80 30 L78 50 Z" fill="#E0A526" stroke="{L3}" stroke-width="2.5" stroke-linejoin="round"/>'
  '<circle cx="60" cy="42" r="3.5" fill="#C8553D"/><circle cx="48" cy="45" r="2.5" fill="#6CC28B"/><circle cx="72" cy="45" r="2.5" fill="#6CC28B"/>'),
 ("나뭇잎 망토", "착용(몸)",
  f'<path d="M30 92 Q60 104 90 92 L94 104 Q60 116 26 104Z" fill="#6CC28B" stroke="{L3}" stroke-width="2.5" stroke-linejoin="round"/>'
  '<path d="M40 100 q4 -6 8 0 M56 103 q4 -6 8 0 M72 100 q4 -6 8 0" stroke="#3E8E5E" stroke-width="2" fill="none"/>'
  f'<circle cx="60" cy="98" r="4.5" fill="#E0A526" stroke="{L3}" stroke-width="2"/>'),
 ("빨간 사과", "먹이", SH +
  f'<path d="M60 40 C40 26 22 44 28 70 C34 96 50 104 60 98 C70 104 86 96 92 70 C98 44 80 26 60 40Z" fill="#D0614A" stroke="{L3}" stroke-width="3" stroke-linejoin="round"/>'
  f'<path d="M60 40 Q58 28 64 18" stroke="{L3}" stroke-width="3" fill="none" stroke-linecap="round"/>'
  f'<path d="M64 26 Q78 16 84 26 Q74 34 64 26Z" fill="#6CC28B" stroke="{L3}" stroke-width="2"/>'
  '<ellipse cx="42" cy="56" rx="5" ry="9" fill="#fff" opacity=".45"/>'),
 ("회복 물약", "먹이", SH +
  f'<path d="M50 30 H70 V48 Q90 58 88 80 Q86 104 60 104 Q34 104 32 80 Q30 58 50 48Z" fill="#FFFBF0" stroke="{L3}" stroke-width="3" stroke-linejoin="round"/>'
  '<path d="M35 74 Q60 66 85 74 Q86 102 60 102 Q34 102 35 74Z" fill="#7DD3A8"/>'
  f'<rect x="47" y="20" width="26" height="12" rx="4" fill="#C8A06A" stroke="{L3}" stroke-width="2.5"/>'
  '<circle cx="50" cy="84" r="3" fill="#fff" opacity=".8"/><circle cx="66" cy="90" r="2" fill="#fff" opacity=".8"/>'),
 ("보물상자", "소품", SH +
  f'<rect x="24" y="56" width="72" height="46" rx="6" fill="#B07A47" stroke="{L3}" stroke-width="3"/>'
  f'<path d="M24 58 Q24 32 60 32 Q96 32 96 58Z" fill="#C98D55" stroke="{L3}" stroke-width="3" stroke-linejoin="round"/>'
  f'<path d="M24 58 H96" stroke="{L3}" stroke-width="3"/><rect x="38" y="32" width="8" height="70" fill="#E0A526" stroke="{L3}" stroke-width="2"/><rect x="74" y="32" width="8" height="70" fill="#E0A526" stroke="{L3}" stroke-width="2"/>'
  f'<rect x="53" y="52" width="14" height="16" rx="3" fill="#E0A526" stroke="{L3}" stroke-width="2.5"/>'),
 ("숲 버섯", "소품", SH +
  f'<path d="M48 70 Q46 92 44 104 H76 Q74 92 72 70Z" fill="#FFFBF0" stroke="{L3}" stroke-width="3" stroke-linejoin="round"/>'
  f'<path d="M20 72 Q20 30 60 28 Q100 30 100 72 Q60 80 20 72Z" fill="#C8553D" stroke="{L3}" stroke-width="3" stroke-linejoin="round"/>'
  '<circle cx="40" cy="54" r="6" fill="#FFFBF0"/><circle cx="64" cy="44" r="7" fill="#FFFBF0"/><circle cx="84" cy="60" r="5" fill="#FFFBF0"/>'),
]

# ── 다꾸 다이어리 (뭉게) ───────────────────────────────
L4 = "#3D3D3D"
DIARY = [
 ("리본 핀", "착용(머리)",
  '<g transform="translate(76 40) rotate(12)">'
  f'<path d="M0 0 L-16 -9 L-16 9Z M0 0 L16 -9 L16 9Z" fill="#FF7A7A" stroke="#fff" stroke-width="5" stroke-linejoin="round" paint-order="stroke"/>'
  '<path d="M0 0 L-16 -9 L-16 9Z M0 0 L16 -9 L16 9Z" fill="#FF7A7A" stroke="#D85D5D" stroke-width="1.5" stroke-linejoin="round"/>'
  '<circle r="5" fill="#FFD86E" stroke="#D85D5D" stroke-width="1.5"/></g>'),
 ("하트 스티커", "착용(몸)",
  '<path d="M90 86 c-7 -7 -17 0 -9 9 l9 9 9 -9 c8 -9 -2 -16 -9 -9z" fill="#FF9F9F" stroke="#fff" stroke-width="4" paint-order="stroke"/>'
  '<path d="M84 90 q2 -3 5 -2" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/>'),
 ("막대 사탕", "먹이",
  '<rect x="57" y="60" width="6" height="48" rx="3" fill="#fff" stroke="#C9C9C9" stroke-width="2"/>'
  '<circle cx="60" cy="44" r="28" fill="#fff" stroke="#fff" stroke-width="8"/>'
  '<circle cx="60" cy="44" r="26" fill="#FFD86E" stroke="#E5B84A" stroke-width="2"/>'
  '<path d="M60 44 m0 -20 a20 20 0 0 1 0 40 a14 14 0 0 1 0 -28 a8 8 0 0 1 0 16" fill="none" stroke="#FF7A7A" stroke-width="5" stroke-linecap="round"/>'),
 ("구름 쿠키", "먹이",
  '<path d="M30 92 C14 92 14 70 30 68 C28 48 52 42 60 56 C66 40 94 42 92 64 C108 64 108 92 92 92Z" fill="#F3D3A2" stroke="#fff" stroke-width="10" stroke-linejoin="round" paint-order="stroke"/>'
  '<path d="M30 92 C14 92 14 70 30 68 C28 48 52 42 60 56 C66 40 94 42 92 64 C108 64 108 92 92 92Z" fill="#F3D3A2" stroke="#C89A5E" stroke-width="2.5" stroke-linejoin="round"/>'
  '<circle cx="44" cy="76" r="3.5" fill="#8B5E34"/><circle cx="64" cy="70" r="3.5" fill="#8B5E34"/><circle cx="80" cy="80" r="3.5" fill="#8B5E34"/>'),
 ("마스킹테이프", "소품",
  '<circle cx="60" cy="62" r="40" fill="#fff" stroke="#fff" stroke-width="8"/>'
  '<circle cx="60" cy="62" r="38" fill="#8FC1E3" stroke="#6FA6CC" stroke-width="2"/>'
  '<circle cx="60" cy="62" r="18" fill="#FFFDF7" stroke="#6FA6CC" stroke-width="2"/>'
  '<path d="M60 24 a38 38 0 0 1 34 22" stroke="#FFD86E" stroke-width="8" fill="none" stroke-dasharray="6 6"/>'
  '<path d="M96 62 L114 66 L112 80 L94 74" fill="#8FC1E3" stroke="#6FA6CC" stroke-width="2"/>'),
 ("별 연필", "소품",
  '<g transform="rotate(-35 60 60)">'
  '<rect x="52" y="22" width="16" height="70" fill="#FFD86E" stroke="#fff" stroke-width="7" paint-order="stroke"/>'
  f'<rect x="52" y="22" width="16" height="70" fill="#FFD86E" stroke="{L4}" stroke-width="2"/>'
  f'<rect x="52" y="14" width="16" height="10" rx="3" fill="#FF9F9F" stroke="{L4}" stroke-width="2"/>'
  f'<path d="M52 92 L60 108 L68 92Z" fill="#F3D3A2" stroke="{L4}" stroke-width="2" stroke-linejoin="round"/><path d="M57 102 L60 108 L63 102Z" fill="{L4}"/></g>'
  + star(92, 26, 10, 4.5, "#FF7A7A", "#fff", 3)),
]

# ── 레트로 픽셀 게임 (픽셀이) ──────────────────────────
PC = {"k":"#1F3A2B","y":"#F2C14E","r":"#E4572E","g":"#3A7D44","l":"#9BD67B","w":"#F8FFF0","b":"#8A5A2B","o":"#F28C28","p":"#F59E9E","c":"#7EC8E3"}
RETRO = [
 ("픽셀 왕관", "착용(머리)", pix([
  "....k..kk..k....",
  "...kyk.kk.kyk...",
  "...kyykyykyyk...",
  "...kyyyryyyyk...",
  "...kkkkkkkkkk...",
 ], PC, oy=-3)),
 ("픽셀 스카프", "착용(몸)", pix([
  ".krrrrrrrrrrrrk.",
  "..kkkkrrkkkkkk..",
  "......rr........",
 ], PC, oy=4+12*7)),
 ("픽셀 사과", "먹이", pix([
  "........",
  "....kg..",
  "...kgk..",
  ".kkkkkk.",
  "krrwrrrk",
  "krwrrrrk",
  "krrrrrrk",
  "krrrrrrk",
  ".krrrrk.",
  "..kkkk..",
 ], PC, px=10, ox=20, oy=6)),
 ("픽셀 우유", "먹이", pix([
  "..kkkk..",
  ".kwwwwk.",
  "kkkkkkkk",
  "kwwwwwwk",
  "kwccccwk",
  "kwcwwcwk",
  "kwccccwk",
  "kwwwwwwk",
  "kkkkkkkk",
 ], PC, px=10, ox=20, oy=12)),
 ("픽셀 보물상자", "소품", pix([
  "..kkkkkkkk..",
  ".kbbbbbbbbk.",
  "kbbbybbybbbk",
  "kkkkkyykkkkk",
  "kbbbkyykbbbk",
  "kbbbbkkbbbbk",
  "kbbbbbbbbbbk",
  "kkkkkkkkkkkk",
 ], PC, px=8, ox=12, oy=28)),
 ("픽셀 깃발", "소품", pix([
  "kk..........",
  "kkrrrrr.....",
  "kkrrrrrrr...",
  "kkrrrrrrrrr.",
  "kkrrrrrrr...",
  "kkrrrrr.....",
  "kk..........",
  "kk..........",
  "kk..........",
  "kk..........",
  "kk..........",
  "kkkk........",
  "kkkkkk......",
 ], PC, px=8, ox=24, oy=8)),
]

# ── 달콤 디저트 카페 (푸딩이) ───────────────────────────
L6 = "#B7794E"
DESSERT = [
 ("셰프 모자", "착용(머리)",
  f'<path d="M42 44 L40 30 Q30 30 30 20 Q30 8 44 10 Q48 0 60 2 Q72 0 76 10 Q90 8 90 20 Q90 30 80 30 L78 44Z" fill="#FFFFFF" stroke="{L6}" stroke-width="2.5" stroke-linejoin="round"/>'
  f'<rect x="41" y="38" width="38" height="9" rx="3" fill="#F7B8C4" stroke="{L6}" stroke-width="2.5"/>'),
 ("딸기 리본", "착용(몸)",
  '<g transform="translate(84 62) rotate(-10)">'
  f'<path d="M0 0 L-13 -8 L-13 8Z M0 0 L13 -8 L13 8Z" fill="#F7B8C4" stroke="{L6}" stroke-width="2" stroke-linejoin="round"/>'
  '<circle r="4.5" fill="#E8434F"/><circle cx="-1" cy="-1" r="1" fill="#fff"/></g>'),
 ("마카롱", "먹이", SH +
  f'<rect x="26" y="40" width="68" height="22" rx="11" fill="#F7B8C4" stroke="{L6}" stroke-width="3"/>'
  '<rect x="30" y="60" width="60" height="10" rx="5" fill="#FFF4F0"/>'
  f'<path d="M30 62 h60" stroke="{L6}" stroke-width="2" stroke-dasharray="3 4"/>'
  f'<rect x="26" y="70" width="68" height="22" rx="11" fill="#F7B8C4" stroke="{L6}" stroke-width="3"/>'
  '<ellipse cx="42" cy="47" rx="8" ry="3" fill="#fff" opacity=".6"/>'),
 ("딸기 컵케이크", "먹이", SH +
  f'<path d="M34 64 H86 L78 104 H42Z" fill="#A8DCC9" stroke="{L6}" stroke-width="3" stroke-linejoin="round"/>'
  '<path d="M46 66 L50 102 M60 66 V102 M74 66 L70 102" stroke="#7CC6B0" stroke-width="2.5"/>'
  f'<path d="M30 66 Q28 50 42 48 Q42 34 60 34 Q78 34 78 48 Q92 50 90 66Z" fill="#FFF4F0" stroke="{L6}" stroke-width="3" stroke-linejoin="round"/>'
  f'<path d="M60 34 C50 34 50 20 60 18 C70 20 70 34 60 34Z" fill="#E8434F" stroke="#A62B35" stroke-width="2"/>'
  '<path d="M56 18 l4 -6 4 6" fill="#5FB89A"/>'),
 ("찻잔", "소품", SH +
  f'<ellipse cx="60" cy="100" rx="40" ry="7" fill="#FFFFFF" stroke="{L6}" stroke-width="2.5"/>'
  f'<path d="M30 54 H86 Q86 96 58 96 Q30 96 30 54Z" fill="#FFFFFF" stroke="{L6}" stroke-width="3" stroke-linejoin="round"/>'
  f'<path d="M86 62 Q102 62 100 74 Q98 86 82 84" fill="none" stroke="{L6}" stroke-width="3"/>'
  '<ellipse cx="58" cy="56" rx="26" ry="5" fill="#D98E5B"/>'
  '<path d="M48 44 q-4 -8 2 -14 M62 42 q-4 -8 2 -14" stroke="#E8C9BC" stroke-width="3" fill="none" stroke-linecap="round"/>'
  '<path d="M52 76 c-4 -4 -10 0 -5 5 l5 5 5 -5 c5 -5 -1 -9 -5 -5z" fill="#F7B8C4"/>'),
 ("케이크 진열대", "소품", SH +
  f'<rect x="57" y="76" width="6" height="26" fill="#E8C9BC" stroke="{L6}" stroke-width="2"/>'
  f'<ellipse cx="60" cy="104" rx="22" ry="5" fill="#fff" stroke="{L6}" stroke-width="2.5"/>'
  f'<ellipse cx="60" cy="76" rx="40" ry="7" fill="#fff" stroke="{L6}" stroke-width="2.5"/>'
  f'<path d="M36 74 V48 Q60 40 84 48 V74Z" fill="#FFE39A" stroke="{L6}" stroke-width="3" stroke-linejoin="round"/>'
  '<path d="M36 50 Q42 58 48 50 Q54 58 60 50 Q66 58 72 50 Q78 58 84 50 V46 Q60 38 36 46Z" fill="#F7B8C4"/>'
  '<circle cx="48" cy="40" r="5" fill="#E8434F"/><circle cx="60" cy="38" r="5" fill="#E8434F"/><circle cx="72" cy="40" r="5" fill="#E8434F"/>'),
]

ITEMS = {
  "animal-village": ANIMAL, "pastel-space": SPACE, "forest-fantasy": FOREST,
  "diary-deco": DIARY, "retro-pixel": RETRO, "dessert-cafe": DESSERT,
}
