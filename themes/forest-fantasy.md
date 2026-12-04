# 디자인 레퍼런스: 숲속 판타지 모험

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/forest-fantasy.html

## 1. 콘셉트
양피지 지도를 펼쳐 숲속 왕국을 모험한다. 문제는 ‘퀘스트’, 정답을 맞히면 금화와 경험치를 얻고 다음 지역이 열린다. 따뜻한 종이색 바탕에 숲 초록과 금색.

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 양피지 `#F7EED8`
- 카드: 밝은 종이 `#FFFBF0`
- 주색: 숲 초록 `#3E8E5E`
- 보조: 단풍 적갈색 `#C8553D`
- 강조: 금화 `#E0A526`
- 글자: 고목 갈색 `#3B2F25`
- 선: 낡은 테두리 `#D9C7A0`
- 정답: 새싹 `#4FA36B`
- 오답: 단풍 `#D0614A`

## 3. 글꼴
- 제목: Gowun Batang / 본문: Gowun Dodum
- 불러오기: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=Gowun+Dodum&display=swap">`

## 4. 모양 규칙
- 모서리 둥글기 12px, 테두리 2px, 카드 그림자 `0 4px 0 #E3D3AE`, 버튼 그림자 `0 4px 0 #2A5E3E`
- 배경: `background-color:#F7EED8;background-image:radial-gradient(ellipse at 30% 20%, rgba(255,255,255,.55), transparent 60%),radial-gradient(ellipse at 80% 90%, rgba(201,168,110,.18), transparent 55%);`

## 5. 꼭 지킬 것
- 양피지색 바탕과 안쪽 이중 테두리 카드
- 제목은 명조 계열(고운바탕) 굵게
- 지도·경로·깃발 같은 모험 소품

## 6. 피할 것
- 검은 판타지 배경, 어두운 던전 분위기
- 무기·폭력적인 이미지
- 너무 많은 장식으로 문제가 묻히기

## 7. 세계관 표현 (일반 표현 → 이 테마에서)
- 점수 → 금화
- 단계·레벨 → 지역
- 시작하기 → 모험 시작
- 다음 문제 → 다음 퀘스트
- 정답 → 퀘스트 완료!
- 오답 → 함정이었어! 다시 도전
- 결과 화면 → 모험 기록서

## 8. 움직임
- 정답이면 금화가 튀어 올라 주머니로 들어감
- 퀘스트 카드는 양피지가 펼쳐지듯 위에서 아래로 열림
- 오답이면 슬라임이 납작하게 눌렸다 원래대로(squash)
- 지도 위 경로 점선이 다음 지역까지 그려짐

## 9. 캐릭터: 말랑
민트색 물방울 슬라임. 머리 위에 새싹 잎 두 장, 반짝이는 하이라이트, 까만 점 눈. 숲 초록 3px 외곽선.
아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).

### 기본 (basic)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="말랑 기본" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="110" rx="36" ry="5" fill="#000" opacity=".09"/><path d="M60 30 C80 44 100 62 100 84 C100 102 84 108 60 108 C36 108 20 102 20 84 C20 62 40 44 60 30Z" fill="#B8EBC8" stroke="#3E8E5E" stroke-width="3"/><path d="M60 30 C60 20 64 12 72 8" stroke="#3E8E5E" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M72 8 C84 6 90 14 86 20 C78 22 72 16 72 8Z" fill="#6CC28B" stroke="#3E8E5E" stroke-width="2.5"/><path d="M64 16 C56 8 46 10 46 17 C52 22 60 20 64 16Z" fill="#8ED8A6" stroke="#3E8E5E" stroke-width="2.5"/><ellipse cx="42" cy="66" rx="7" ry="10" transform="rotate(25 42 66)" fill="#fff" opacity=".65"/><ellipse cx="40.0" cy="87.0" rx="6.0" ry="3.6" fill="#F59E9E" opacity=".75"/><ellipse cx="80.0" cy="87.0" rx="6.0" ry="3.6" fill="#F59E9E" opacity=".75"/><circle cx="47.0" cy="80.0" r="4.2" fill="#2E3B2F"/><circle cx="48.4" cy="78.6" r="1.3" fill="#fff"/><circle cx="73.0" cy="80.0" r="4.2" fill="#2E3B2F"/><circle cx="74.4" cy="78.6" r="1.3" fill="#fff"/><path d="M55.0 88.0 Q60.0 93.0 65.0 88.0" stroke="#2E3B2F" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
```

### 정답·기쁨 (happy)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="말랑 정답·기쁨" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="110" rx="36" ry="5" fill="#000" opacity=".09"/><path d="M60 30 C80 44 100 62 100 84 C100 102 84 108 60 108 C36 108 20 102 20 84 C20 62 40 44 60 30Z" fill="#B8EBC8" stroke="#3E8E5E" stroke-width="3"/><path d="M60 30 C60 20 64 12 72 8" stroke="#3E8E5E" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M72 8 C84 6 90 14 86 20 C78 22 72 16 72 8Z" fill="#6CC28B" stroke="#3E8E5E" stroke-width="2.5"/><path d="M64 16 C56 8 46 10 46 17 C52 22 60 20 64 16Z" fill="#8ED8A6" stroke="#3E8E5E" stroke-width="2.5"/><ellipse cx="42" cy="66" rx="7" ry="10" transform="rotate(25 42 66)" fill="#fff" opacity=".65"/><ellipse cx="40.0" cy="87.0" rx="6.0" ry="3.6" fill="#F59E9E" opacity=".75"/><ellipse cx="80.0" cy="87.0" rx="6.0" ry="3.6" fill="#F59E9E" opacity=".75"/><path d="M42.0 81.5 Q47.0 75.0 52.0 81.5" fill="none" stroke="#2E3B2F" stroke-width="3.0" stroke-linecap="round"/><path d="M68.0 81.5 Q73.0 75.0 78.0 81.5" fill="none" stroke="#2E3B2F" stroke-width="3.0" stroke-linecap="round"/><path d="M53.0 87.0 Q60.0 99.0 67.0 87.0 Z" fill="#2E3B2F"/><ellipse cx="60.0" cy="92.5" rx="3.6" ry="2.2" fill="#E8616F"/><path d="M98 11 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#E0A526"/><path d="M18 24 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#E0A526"/></svg>
```

### 오답·갸웃 (confused)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="말랑 오답·갸웃" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="110" rx="36" ry="5" fill="#000" opacity=".09"/><path d="M60 30 C80 44 100 62 100 84 C100 102 84 108 60 108 C36 108 20 102 20 84 C20 62 40 44 60 30Z" fill="#B8EBC8" stroke="#3E8E5E" stroke-width="3"/><path d="M60 30 C60 20 64 12 72 8" stroke="#3E8E5E" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M72 8 C84 6 90 14 86 20 C78 22 72 16 72 8Z" fill="#6CC28B" stroke="#3E8E5E" stroke-width="2.5"/><path d="M64 16 C56 8 46 10 46 17 C52 22 60 20 64 16Z" fill="#8ED8A6" stroke="#3E8E5E" stroke-width="2.5"/><ellipse cx="42" cy="66" rx="7" ry="10" transform="rotate(25 42 66)" fill="#fff" opacity=".65"/><ellipse cx="40.0" cy="87.0" rx="6.0" ry="3.6" fill="#F59E9E" opacity=".75"/><ellipse cx="80.0" cy="87.0" rx="6.0" ry="3.6" fill="#F59E9E" opacity=".75"/><circle cx="47.0" cy="80.0" r="4.2" fill="#2E3B2F"/><circle cx="48.4" cy="78.6" r="1.3" fill="#fff"/><circle cx="73.0" cy="81.0" r="3.2" fill="#2E3B2F"/><circle cx="74.4" cy="79.6" r="1.3" fill="#fff"/><path d="M53.0 91.0 q3.0 -3.5 6.0 0 t6.0 0" stroke="#2E3B2F" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/><text x="98" y="26" font-family="sans-serif" font-weight="700" font-size="24" fill="#2E3B2F" text-anchor="middle">?</text><path d="M92 38 q-4 7 0 9 q4 -2 0 -9z" fill="#9BD4F5"/></svg>
```

### 응원 (cheer)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="말랑 응원" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="110" rx="36" ry="5" fill="#000" opacity=".09"/><path d="M60 30 C80 44 100 62 100 84 C100 102 84 108 60 108 C36 108 20 102 20 84 C20 62 40 44 60 30Z" fill="#B8EBC8" stroke="#3E8E5E" stroke-width="3"/><path d="M60 30 C60 20 64 12 72 8" stroke="#3E8E5E" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M72 8 C84 6 90 14 86 20 C78 22 72 16 72 8Z" fill="#6CC28B" stroke="#3E8E5E" stroke-width="2.5"/><path d="M64 16 C56 8 46 10 46 17 C52 22 60 20 64 16Z" fill="#8ED8A6" stroke="#3E8E5E" stroke-width="2.5"/><ellipse cx="42" cy="66" rx="7" ry="10" transform="rotate(25 42 66)" fill="#fff" opacity=".65"/><ellipse cx="40.0" cy="87.0" rx="6.0" ry="3.6" fill="#F59E9E" opacity=".75"/><ellipse cx="80.0" cy="87.0" rx="6.0" ry="3.6" fill="#F59E9E" opacity=".75"/><path d="M42.0 81.5 Q47.0 75.0 52.0 81.5" fill="none" stroke="#2E3B2F" stroke-width="3.0" stroke-linecap="round"/><circle cx="73.0" cy="80.0" r="4.2" fill="#2E3B2F"/><circle cx="74.4" cy="78.6" r="1.3" fill="#fff"/><path d="M53.0 87.0 Q60.0 96.0 67.0 87.0" stroke="#2E3B2F" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M98 28 c-6 -6 -14 0 -7 7 l7 7 7 -7 c7 -7 -1 -13 -7 -7z" fill="#FF6B8B"/></svg>
```

## 10. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#F7EED8; --card:#FFFBF0; --primary:#3E8E5E; --primary-ink:#FFFFFF; --primary-dark:#2E6E48;
  --secondary:#C8553D; --accent:#E0A526; --ink:#3B2F25; --line:#D9C7A0; --good:#4FA36B; --bad:#D0614A;
  --r:12px; --bw:2px; --shadow:0 4px 0 #E3D3AE; --btn-shadow:0 4px 0 #2A5E3E;
  --fh:'Gowun Batang', 'Gowun Dodum', sans-serif; --fb:'Gowun Dodum', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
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
.t-title{font-weight:700}.t-card{outline:1.5px solid #E6D6B2;outline-offset:-8px}.t-chip{border-style:dashed}
```

## 11. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class="decor d1" viewBox="0 0 120 80"><path d="M10 70 L30 30 L50 70Z" fill="#6E9E72"/><path d="M40 70 L64 18 L88 70Z" fill="#4E8A5E"/><path d="M78 70 L96 38 L114 70Z" fill="#7DAE7F"/><rect x="60" y="60" width="8" height="12" fill="#8A6A4A"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M10 30 Q40 10 60 26 T110 18" fill="none" stroke="#C8553D" stroke-width="2.5" stroke-dasharray="6 6"/><path d="M104 10 l8 8 m0 -8 l-8 8" stroke="#C8553D" stroke-width="3" stroke-linecap="round"/></svg>
```
