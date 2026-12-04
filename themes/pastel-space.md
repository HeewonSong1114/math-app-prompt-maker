# 디자인 레퍼런스: 파스텔 우주 탐험

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/pastel-space.html

## 1. 콘셉트
밝은 라벤더빛 우주를 꼬마 우주인과 함께 탐험한다. 행성 하나가 한 단계이고, 문제를 풀면 로켓 연료가 채워진다. 우주지만 어둡지 않고 새벽하늘처럼 밝다.

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 라벤더 하늘 `#F3F0FF`
- 카드: 화이트 `#FFFFFF`
- 주색: 보라 행성 `#8B7CF6`
- 보조: 하늘 물빛 `#5EC8E5`
- 강조: 주황 별 `#FFB86B`
- 글자: 밤하늘 남색 `#2F2A4A`
- 선: 연보라 테두리 `#DCD6FA`
- 정답: 오로라 초록 `#4CC9A0`
- 오답: 분홍 혜성 `#F47C9C`

## 3. 글꼴
- 제목: Do Hyeon / 본문: Gowun Dodum
- 불러오기: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Do+Hyeon&family=Gowun+Dodum&display=swap">`

## 4. 모양 규칙
- 모서리 둥글기 18px, 테두리 2px, 카드 그림자 `0 8px 24px rgba(139,124,246,.18)`, 버튼 그림자 `0 6px 16px rgba(139,124,246,.35)`
- 배경: `background-color:#F3F0FF;background-image:radial-gradient(circle at 20% 15%, #FFFFFF 0 2px, transparent 3px),radial-gradient(circle at 70% 40%, #FFFFFF 0 1.5px, transparent 2.5px),radial-gradient(circle at 40% 80%, #E3DCFF 0 2px, transparent 3px),linear-gradient(180deg,#EDE8FF 0%,#E8F6FF 100%);background-size:140px 140px,180px 180px,160px 160px,100% 100%;`

## 5. 꼭 지킬 것
- 밝은 라벤더→하늘색 그라데이션 배경
- 그림자는 보랏빛으로 부드럽게 번지게
- 행성·별 장식은 문제 영역 밖에만

## 6. 피할 것
- 검정·남색 우주 배경에 흰 글씨
- 네온 색, 강한 빛번짐
- 별 장식이 글자를 가리는 배치

## 7. 세계관 표현 (일반 표현 → 이 테마에서)
- 점수 → 별 조각
- 단계·레벨 → 행성
- 시작하기 → 발사!
- 다음 문제 → 다음 행성으로
- 정답 → 교신 성공!
- 오답 → 궤도를 다시 계산해 볼까?
- 결과 화면 → 탐사 일지

## 8. 움직임
- 배경의 작은 별이 천천히 반짝임(twinkle, 2~4초)
- 정답이면 로켓 연료 막대가 차오르고 별 조각이 반짝이며 모임
- 오답이면 우주인이 살짝 빙글 기울어짐
- 화면 전환은 아래에서 위로 부드럽게 떠오름

## 9. 캐릭터: 코코
하얀 우주복의 꼬마 우주인. 둥근 헬멧 유리창 안에 얼굴, 머리 위 주황 안테나 공, 가슴에 하늘색 단추. 보라 3px 외곽선.
아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).

### 기본 (basic)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="코코 기본" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/><line x1="60" y1="14" x2="60" y2="24" stroke="#8B7CF6" stroke-width="3" stroke-linecap="round"/><circle cx="60" cy="11" r="5" fill="#FFB86B"/><rect x="38" y="80" width="44" height="28" rx="14" fill="#FFFFFF" stroke="#8B7CF6" stroke-width="3"/><circle cx="60" cy="94" r="5" fill="#5EC8E5"/><circle cx="60" cy="58" r="36" fill="#FFFFFF" stroke="#8B7CF6" stroke-width="3.5"/><rect x="32" y="38" width="56" height="44" rx="22" fill="#EAF2FF" stroke="#8B7CF6" stroke-width="2.5"/><path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="43.8" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><ellipse cx="76.2" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><circle cx="50.1" cy="58.0" r="3.8" fill="#2F2A4A"/><circle cx="51.4" cy="56.7" r="1.2" fill="#fff"/><circle cx="69.9" cy="58.0" r="3.8" fill="#2F2A4A"/><circle cx="71.2" cy="56.7" r="1.2" fill="#fff"/><path d="M55.5 65.2 Q60.0 69.7 64.5 65.2" stroke="#2F2A4A" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
```

### 정답·기쁨 (happy)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="코코 정답·기쁨" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/><line x1="60" y1="14" x2="60" y2="24" stroke="#8B7CF6" stroke-width="3" stroke-linecap="round"/><circle cx="60" cy="11" r="5" fill="#FFB86B"/><rect x="38" y="80" width="44" height="28" rx="14" fill="#FFFFFF" stroke="#8B7CF6" stroke-width="3"/><circle cx="60" cy="94" r="5" fill="#5EC8E5"/><circle cx="60" cy="58" r="36" fill="#FFFFFF" stroke="#8B7CF6" stroke-width="3.5"/><rect x="32" y="38" width="56" height="44" rx="22" fill="#EAF2FF" stroke="#8B7CF6" stroke-width="2.5"/><path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="43.8" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><ellipse cx="76.2" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><path d="M45.6 59.4 Q50.1 53.5 54.6 59.4" fill="none" stroke="#2F2A4A" stroke-width="2.7" stroke-linecap="round"/><path d="M65.4 59.4 Q69.9 53.5 74.4 59.4" fill="none" stroke="#2F2A4A" stroke-width="2.7" stroke-linecap="round"/><path d="M53.7 64.3 Q60.0 75.1 66.3 64.3 Z" fill="#2F2A4A"/><ellipse cx="60.0" cy="69.2" rx="3.2" ry="2.0" fill="#E8616F"/><path d="M98 11 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#FFB86B"/><path d="M18 24 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#FFB86B"/></svg>
```

### 오답·갸웃 (confused)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="코코 오답·갸웃" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/><line x1="60" y1="14" x2="60" y2="24" stroke="#8B7CF6" stroke-width="3" stroke-linecap="round"/><circle cx="60" cy="11" r="5" fill="#FFB86B"/><rect x="38" y="80" width="44" height="28" rx="14" fill="#FFFFFF" stroke="#8B7CF6" stroke-width="3"/><circle cx="60" cy="94" r="5" fill="#5EC8E5"/><circle cx="60" cy="58" r="36" fill="#FFFFFF" stroke="#8B7CF6" stroke-width="3.5"/><rect x="32" y="38" width="56" height="44" rx="22" fill="#EAF2FF" stroke="#8B7CF6" stroke-width="2.5"/><path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="43.8" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><ellipse cx="76.2" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><circle cx="50.1" cy="58.0" r="3.8" fill="#2F2A4A"/><circle cx="51.4" cy="56.7" r="1.2" fill="#fff"/><circle cx="69.9" cy="58.9" r="2.9" fill="#2F2A4A"/><circle cx="71.2" cy="57.6" r="1.2" fill="#fff"/><path d="M53.7 67.9 q2.7 -3.1 5.4 0 t5.4 0" stroke="#2F2A4A" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><text x="98" y="26" font-family="sans-serif" font-weight="700" font-size="24" fill="#2F2A4A" text-anchor="middle">?</text><path d="M92 38 q-4 7 0 9 q4 -2 0 -9z" fill="#9BD4F5"/></svg>
```

### 응원 (cheer)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="코코 응원" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/><line x1="60" y1="14" x2="60" y2="24" stroke="#8B7CF6" stroke-width="3" stroke-linecap="round"/><circle cx="60" cy="11" r="5" fill="#FFB86B"/><rect x="38" y="80" width="44" height="28" rx="14" fill="#FFFFFF" stroke="#8B7CF6" stroke-width="3"/><circle cx="60" cy="94" r="5" fill="#5EC8E5"/><circle cx="60" cy="58" r="36" fill="#FFFFFF" stroke="#8B7CF6" stroke-width="3.5"/><rect x="32" y="38" width="56" height="44" rx="22" fill="#EAF2FF" stroke="#8B7CF6" stroke-width="2.5"/><path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="43.8" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><ellipse cx="76.2" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><path d="M45.6 59.4 Q50.1 53.5 54.6 59.4" fill="none" stroke="#2F2A4A" stroke-width="2.7" stroke-linecap="round"/><circle cx="69.9" cy="58.0" r="3.8" fill="#2F2A4A"/><circle cx="71.2" cy="56.7" r="1.2" fill="#fff"/><path d="M53.7 64.3 Q60.0 72.4 66.3 64.3" stroke="#2F2A4A" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M98 28 c-6 -6 -14 0 -7 7 l7 7 7 -7 c7 -7 -1 -13 -7 -7z" fill="#FF6B8B"/></svg>
```

## 10. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#F3F0FF; --card:#FFFFFF; --primary:#8B7CF6; --primary-ink:#FFFFFF; --primary-dark:#6F5FE0;
  --secondary:#5EC8E5; --accent:#FFB86B; --ink:#2F2A4A; --line:#DCD6FA; --good:#4CC9A0; --bad:#F47C9C;
  --r:18px; --bw:2px; --shadow:0 8px 24px rgba(139,124,246,.18); --btn-shadow:0 6px 16px rgba(139,124,246,.35);
  --fh:'Do Hyeon', 'Gowun Dodum', sans-serif; --fb:'Gowun Dodum', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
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
.t-title{letter-spacing:.02em}.t-progress span{background:linear-gradient(90deg,#8B7CF6,#5EC8E5)}
```

## 11. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class="decor d1" viewBox="0 0 120 80"><circle cx="60" cy="40" r="24" fill="#FFD3A8"/><ellipse cx="60" cy="42" rx="44" ry="10" fill="none" stroke="#B9AEF9" stroke-width="5" transform="rotate(-12 60 42)"/><circle cx="52" cy="32" r="4" fill="#fff" opacity=".7"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M20 20 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z" fill="#FFB86B"/><path d="M70 6 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z" fill="#8B7CF6"/><path d="M104 22 l2.5 6 6 2.5 -6 2.5 -2.5 6 -2.5 -6 -6 -2.5 6 -2.5z" fill="#5EC8E5"/></svg>
```
