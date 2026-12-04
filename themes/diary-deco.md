# 디자인 레퍼런스: 다꾸 다이어리

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/diary-deco.html

## 1. 콘셉트
다이어리를 꾸미듯 문제를 푼다. 모눈 종이 위에 카드가 살짝 기울어 붙어 있고, 마스킹테이프와 스티커가 포인트. 정답을 맞히면 스티커를 모은다.

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 모눈 종이 `#FFFDF7`
- 카드: 화이트 `#FFFFFF`
- 주색: 코랄 `#FF7A7A`
- 보조: 레몬 `#FFD86E`
- 강조: 하늘 `#8FC1E3`
- 글자: 연필 먹색 `#3D3D3D`
- 선: 연한 모눈 `#DDEBF5`
- 정답: 풀잎 `#6CC08B`
- 오답: 코랄 `#FF7A7A`

## 3. 글꼴
- 제목: Gaegu / 본문: Gowun Dodum
- 불러오기: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gaegu:wght@400;700&family=Gowun+Dodum&display=swap">`

## 4. 모양 규칙
- 모서리 둥글기 10px, 테두리 2px, 카드 그림자 `2px 4px 0 rgba(61,61,61,.12)`, 버튼 그림자 `2px 4px 0 rgba(61,61,61,.25)`
- 배경: `background-color:#FFFDF7;background-image:linear-gradient(#DDEBF5 1px, transparent 1px),linear-gradient(90deg,#DDEBF5 1px, transparent 1px);background-size:24px 24px;`

## 5. 꼭 지킬 것
- 모눈 종이 배경
- 카드 위 마스킹테이프, 스티커 흰 테두리
- 제목은 손글씨 느낌(개구 Bold)

## 6. 피할 것
- 본문까지 손글씨체로 써서 읽기 어렵게 하기
- 너무 많이 기울여 문제를 읽기 힘들게 하기
- 어두운 색 종이

## 7. 세계관 표현 (일반 표현 → 이 테마에서)
- 점수 → 스티커
- 단계·레벨 → 페이지
- 시작하기 → 다이어리 펼치기
- 다음 문제 → 다음 장 넘기기
- 정답 → 참 잘했어요!
- 오답 → 지우개로 지우고 다시!
- 결과 화면 → 오늘의 다꾸 완성

## 8. 움직임
- 정답이면 ‘참 잘했어요’ 도장이 쾅 찍힘(scale 1.4→1)
- 스티커가 붙을 때 살짝 회전하며 내려앉음
- 카드는 -1~1도 사이로 각각 다르게 기울기
- 오답이면 연필 선이 지워지듯 흐려졌다 사라짐

## 9. 캐릭터: 뭉게
하늘색 구름 모양 스티커. 흰색 두꺼운 테두리(스티커 여백)와 살짝 떨어진 그림자, 까만 점 눈, 분홍 볼.
아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).

### 기본 (basic)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="뭉게 기본" xmlns="http://www.w3.org/2000/svg"><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" transform="translate(3 4)" fill="#000" opacity=".12"/><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" fill="#DDF0FF" stroke="#8FC1E3" stroke-width="3" stroke-linejoin="round"/><ellipse cx="42" cy="66" rx="7" ry="4" fill="#fff" opacity=".9"/><ellipse cx="43.0" cy="80.7" rx="5.7" ry="3.4" fill="#FF9F9F" opacity=".75"/><ellipse cx="79.1" cy="80.7" rx="5.7" ry="3.4" fill="#FF9F9F" opacity=".75"/><circle cx="49.6" cy="74.0" r="4.0" fill="#3D3D3D"/><circle cx="50.9" cy="72.7" r="1.2" fill="#fff"/><circle cx="72.4" cy="74.0" r="4.0" fill="#3D3D3D"/><circle cx="73.7" cy="72.7" r="1.2" fill="#fff"/><path d="M56.2 81.6 Q61.0 86.3 65.8 81.6" stroke="#3D3D3D" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
```

### 정답·기쁨 (happy)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="뭉게 정답·기쁨" xmlns="http://www.w3.org/2000/svg"><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" transform="translate(3 4)" fill="#000" opacity=".12"/><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" fill="#DDF0FF" stroke="#8FC1E3" stroke-width="3" stroke-linejoin="round"/><ellipse cx="42" cy="66" rx="7" ry="4" fill="#fff" opacity=".9"/><ellipse cx="43.0" cy="80.7" rx="5.7" ry="3.4" fill="#FF9F9F" opacity=".75"/><ellipse cx="79.1" cy="80.7" rx="5.7" ry="3.4" fill="#FF9F9F" opacity=".75"/><path d="M44.9 75.4 Q49.6 69.2 54.4 75.4" fill="none" stroke="#3D3D3D" stroke-width="2.8" stroke-linecap="round"/><path d="M67.7 75.4 Q72.4 69.2 77.2 75.4" fill="none" stroke="#3D3D3D" stroke-width="2.8" stroke-linecap="round"/><path d="M54.4 80.7 Q61.0 92.0 67.7 80.7 Z" fill="#3D3D3D"/><ellipse cx="61.0" cy="85.9" rx="3.4" ry="2.1" fill="#E8616F"/><path d="M100 17 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#FFD86E"/><path d="M20 30 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#FFD86E"/></svg>
```

### 오답·갸웃 (confused)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="뭉게 오답·갸웃" xmlns="http://www.w3.org/2000/svg"><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" transform="translate(3 4)" fill="#000" opacity=".12"/><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" fill="#DDF0FF" stroke="#8FC1E3" stroke-width="3" stroke-linejoin="round"/><ellipse cx="42" cy="66" rx="7" ry="4" fill="#fff" opacity=".9"/><ellipse cx="43.0" cy="80.7" rx="5.7" ry="3.4" fill="#FF9F9F" opacity=".75"/><ellipse cx="79.1" cy="80.7" rx="5.7" ry="3.4" fill="#FF9F9F" opacity=".75"/><circle cx="49.6" cy="74.0" r="4.0" fill="#3D3D3D"/><circle cx="50.9" cy="72.7" r="1.2" fill="#fff"/><circle cx="72.4" cy="75.0" r="3.0" fill="#3D3D3D"/><circle cx="73.7" cy="73.6" r="1.2" fill="#fff"/><path d="M54.4 84.5 q2.8 -3.3 5.7 0 t5.7 0" stroke="#3D3D3D" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><text x="100" y="32" font-family="sans-serif" font-weight="700" font-size="24" fill="#3D3D3D" text-anchor="middle">?</text><path d="M94 44 q-4 7 0 9 q4 -2 0 -9z" fill="#9BD4F5"/></svg>
```

### 응원 (cheer)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="뭉게 응원" xmlns="http://www.w3.org/2000/svg"><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" transform="translate(3 4)" fill="#000" opacity=".12"/><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" fill="#DDF0FF" stroke="#8FC1E3" stroke-width="3" stroke-linejoin="round"/><ellipse cx="42" cy="66" rx="7" ry="4" fill="#fff" opacity=".9"/><ellipse cx="43.0" cy="80.7" rx="5.7" ry="3.4" fill="#FF9F9F" opacity=".75"/><ellipse cx="79.1" cy="80.7" rx="5.7" ry="3.4" fill="#FF9F9F" opacity=".75"/><path d="M44.9 75.4 Q49.6 69.2 54.4 75.4" fill="none" stroke="#3D3D3D" stroke-width="2.8" stroke-linecap="round"/><circle cx="72.4" cy="74.0" r="4.0" fill="#3D3D3D"/><circle cx="73.7" cy="72.7" r="1.2" fill="#fff"/><path d="M54.4 80.7 Q61.0 89.2 67.7 80.7" stroke="#3D3D3D" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M100 34 c-6 -6 -14 0 -7 7 l7 7 7 -7 c7 -7 -1 -13 -7 -7z" fill="#FF6B8B"/></svg>
```

## 10. 아이템 (뭉게 전용)
상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.
‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.
더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.

### 리본 핀 · 착용(머리)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="리본 핀" xmlns="http://www.w3.org/2000/svg"><g transform="translate(76 40) rotate(12)"><path d="M0 0 L-16 -9 L-16 9Z M0 0 L16 -9 L16 9Z" fill="#FF7A7A" stroke="#fff" stroke-width="5" stroke-linejoin="round" paint-order="stroke"/><path d="M0 0 L-16 -9 L-16 9Z M0 0 L16 -9 L16 9Z" fill="#FF7A7A" stroke="#D85D5D" stroke-width="1.5" stroke-linejoin="round"/><circle r="5" fill="#FFD86E" stroke="#D85D5D" stroke-width="1.5"/></g></svg>
```

### 하트 스티커 · 착용(몸)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="하트 스티커" xmlns="http://www.w3.org/2000/svg"><path d="M90 86 c-7 -7 -17 0 -9 9 l9 9 9 -9 c8 -9 -2 -16 -9 -9z" fill="#FF9F9F" stroke="#fff" stroke-width="4" paint-order="stroke"/><path d="M84 90 q2 -3 5 -2" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>
```

### 막대 사탕 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="막대 사탕" xmlns="http://www.w3.org/2000/svg"><rect x="57" y="60" width="6" height="48" rx="3" fill="#fff" stroke="#C9C9C9" stroke-width="2"/><circle cx="60" cy="44" r="28" fill="#fff" stroke="#fff" stroke-width="8"/><circle cx="60" cy="44" r="26" fill="#FFD86E" stroke="#E5B84A" stroke-width="2"/><path d="M60 44 m0 -20 a20 20 0 0 1 0 40 a14 14 0 0 1 0 -28 a8 8 0 0 1 0 16" fill="none" stroke="#FF7A7A" stroke-width="5" stroke-linecap="round"/></svg>
```

### 구름 쿠키 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="구름 쿠키" xmlns="http://www.w3.org/2000/svg"><path d="M30 92 C14 92 14 70 30 68 C28 48 52 42 60 56 C66 40 94 42 92 64 C108 64 108 92 92 92Z" fill="#F3D3A2" stroke="#fff" stroke-width="10" stroke-linejoin="round" paint-order="stroke"/><path d="M30 92 C14 92 14 70 30 68 C28 48 52 42 60 56 C66 40 94 42 92 64 C108 64 108 92 92 92Z" fill="#F3D3A2" stroke="#C89A5E" stroke-width="2.5" stroke-linejoin="round"/><circle cx="44" cy="76" r="3.5" fill="#8B5E34"/><circle cx="64" cy="70" r="3.5" fill="#8B5E34"/><circle cx="80" cy="80" r="3.5" fill="#8B5E34"/></svg>
```

### 마스킹테이프 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="마스킹테이프" xmlns="http://www.w3.org/2000/svg"><circle cx="60" cy="62" r="40" fill="#fff" stroke="#fff" stroke-width="8"/><circle cx="60" cy="62" r="38" fill="#8FC1E3" stroke="#6FA6CC" stroke-width="2"/><circle cx="60" cy="62" r="18" fill="#FFFDF7" stroke="#6FA6CC" stroke-width="2"/><path d="M60 24 a38 38 0 0 1 34 22" stroke="#FFD86E" stroke-width="8" fill="none" stroke-dasharray="6 6"/><path d="M96 62 L114 66 L112 80 L94 74" fill="#8FC1E3" stroke="#6FA6CC" stroke-width="2"/></svg>
```

### 별 연필 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="별 연필" xmlns="http://www.w3.org/2000/svg"><g transform="rotate(-35 60 60)"><rect x="52" y="22" width="16" height="70" fill="#FFD86E" stroke="#fff" stroke-width="7" paint-order="stroke"/><rect x="52" y="22" width="16" height="70" fill="#FFD86E" stroke="#3D3D3D" stroke-width="2"/><rect x="52" y="14" width="16" height="10" rx="3" fill="#FF9F9F" stroke="#3D3D3D" stroke-width="2"/><path d="M52 92 L60 108 L68 92Z" fill="#F3D3A2" stroke="#3D3D3D" stroke-width="2" stroke-linejoin="round"/><path d="M57 102 L60 108 L63 102Z" fill="#3D3D3D"/></g><polygon points="92.0,16.0 94.6,22.4 101.5,22.9 96.3,27.4 97.9,34.1 92.0,30.5 86.1,34.1 87.7,27.4 82.5,22.9 89.4,22.4" fill="#FF7A7A" stroke="#fff" stroke-width="3" stroke-linejoin="round"/></svg>
```

### 착용 예시 (캐릭터 + 착용 아이템 겹치기)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="뭉게 착용 예시" xmlns="http://www.w3.org/2000/svg"><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" transform="translate(3 4)" fill="#000" opacity=".12"/><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="M30 92 C14 92 12 70 28 66 C26 46 50 38 60 52 C66 36 94 38 92 60 C108 60 110 92 92 92 Z" fill="#DDF0FF" stroke="#8FC1E3" stroke-width="3" stroke-linejoin="round"/><ellipse cx="42" cy="66" rx="7" ry="4" fill="#fff" opacity=".9"/><ellipse cx="43.0" cy="80.7" rx="5.7" ry="3.4" fill="#FF9F9F" opacity=".75"/><ellipse cx="79.1" cy="80.7" rx="5.7" ry="3.4" fill="#FF9F9F" opacity=".75"/><path d="M44.9 75.4 Q49.6 69.2 54.4 75.4" fill="none" stroke="#3D3D3D" stroke-width="2.8" stroke-linecap="round"/><path d="M67.7 75.4 Q72.4 69.2 77.2 75.4" fill="none" stroke="#3D3D3D" stroke-width="2.8" stroke-linecap="round"/><path d="M54.4 80.7 Q61.0 92.0 67.7 80.7 Z" fill="#3D3D3D"/><ellipse cx="61.0" cy="85.9" rx="3.4" ry="2.1" fill="#E8616F"/><path d="M100 17 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#FFD86E"/><path d="M20 30 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#FFD86E"/><g transform="translate(76 40) rotate(12)"><path d="M0 0 L-16 -9 L-16 9Z M0 0 L16 -9 L16 9Z" fill="#FF7A7A" stroke="#fff" stroke-width="5" stroke-linejoin="round" paint-order="stroke"/><path d="M0 0 L-16 -9 L-16 9Z M0 0 L16 -9 L16 9Z" fill="#FF7A7A" stroke="#D85D5D" stroke-width="1.5" stroke-linejoin="round"/><circle r="5" fill="#FFD86E" stroke="#D85D5D" stroke-width="1.5"/></g><path d="M90 86 c-7 -7 -17 0 -9 9 l9 9 9 -9 c8 -9 -2 -16 -9 -9z" fill="#FF9F9F" stroke="#fff" stroke-width="4" paint-order="stroke"/><path d="M84 90 q2 -3 5 -2" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>
```

## 11. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#FFFDF7; --card:#FFFFFF; --primary:#FF7A7A; --primary-ink:#FFFFFF; --primary-dark:#E65F5F;
  --secondary:#FFD86E; --accent:#8FC1E3; --ink:#3D3D3D; --line:#DDEBF5; --good:#6CC08B; --bad:#FF7A7A;
  --r:10px; --bw:2px; --shadow:2px 4px 0 rgba(61,61,61,.12); --btn-shadow:2px 4px 0 rgba(61,61,61,.25);
  --fh:'Gaegu', 'Gowun Dodum', sans-serif; --fb:'Gowun Dodum', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
}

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
.t-title{font-weight:700;font-size:1.25em}.t-card{position:relative;transform:rotate(-.6deg)}.t-card::before{content:'';position:absolute;top:-10px;left:50%;width:84px;height:22px;transform:translateX(-50%) rotate(-3deg);background:repeating-linear-gradient(45deg,rgba(255,216,110,.85) 0 8px,rgba(255,232,160,.85) 8px 16px);}.t-choice{border-style:dashed}
```

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class="decor d1" viewBox="0 0 120 60"><path d="M60 8 l9 18 20 3 -14 14 3 20 -18 -9 -18 9 3 -20 -14 -14 20 -3z" fill="#FFD86E" stroke="#fff" stroke-width="4"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M20 30 c-10 -10 0 -24 12 -14 c12 -10 22 4 12 14 l-12 10z" fill="#FF9F9F" stroke="#fff" stroke-width="3"/><circle cx="90" cy="20" r="10" fill="#8FC1E3" stroke="#fff" stroke-width="3"/></svg>
```
