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

## 10. 아이템 (코코 전용)
상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.
‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.
더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.

### 별 헤어밴드 · 착용(머리)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="별 헤어밴드" xmlns="http://www.w3.org/2000/svg"><path d="M27 50 Q32 20 60 20 Q88 20 93 50" fill="none" stroke="#FFB86B" stroke-width="5" stroke-linecap="round"/><polygon points="84.0,18.0 86.6,24.4 93.5,24.9 88.3,29.4 89.9,36.1 84.0,32.5 78.1,36.1 79.7,29.4 74.5,24.9 81.4,24.4" fill="#FFD166" stroke="#6F5FE0" stroke-width="2" stroke-linejoin="round"/><polygon points="34.0,28.0 35.6,31.7 39.7,32.1 36.7,34.9 37.5,38.9 34.0,36.8 30.5,38.9 31.3,34.9 28.3,32.1 32.4,31.7" fill="#FFF1C1" stroke="#6F5FE0" stroke-width="1.5" stroke-linejoin="round"/></svg>
```

### 은하수 목도리 · 착용(몸)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="은하수 목도리" xmlns="http://www.w3.org/2000/svg"><path d="M36 78 Q60 90 84 78 L85 86 Q60 99 35 86Z" fill="#5EC8E5" stroke="#6F5FE0" stroke-width="2.5" stroke-linejoin="round"/><path d="M44 86 l-6 22 10 -2 4 -18z" fill="#5EC8E5" stroke="#6F5FE0" stroke-width="2.5" stroke-linejoin="round"/><polygon points="52.0,82.5 52.9,84.7 55.3,84.9 53.5,86.5 54.1,88.8 52.0,87.6 49.9,88.8 50.5,86.5 48.7,84.9 51.1,84.7" fill="#fff" stroke="none" stroke-width="0" stroke-linejoin="round"/><polygon points="68.0,82.0 68.8,83.9 70.9,84.1 69.3,85.4 69.8,87.4 68.0,86.4 66.2,87.4 66.7,85.4 65.1,84.1 67.2,83.9" fill="#fff" stroke="none" stroke-width="0" stroke-linejoin="round"/></svg>
```

### 별 쿠키 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="별 쿠키" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><polygon points="60.0,22.0 72.9,44.2 98.0,49.6 80.9,68.8 83.5,94.4 60.0,84.0 36.5,94.4 39.1,68.8 22.0,49.6 47.1,44.2" fill="#F5C98B" stroke="#6F5FE0" stroke-width="3" stroke-linejoin="round"/><circle cx="54" cy="56" r="3" fill="#8B5E34"/><circle cx="68" cy="66" r="3" fill="#8B5E34"/><circle cx="58" cy="74" r="2.5" fill="#8B5E34"/><circle cx="70" cy="52" r="2" fill="#8B5E34"/></svg>
```

### 별사탕 병 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="별사탕 병" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><rect x="34" y="40" width="52" height="64" rx="14" fill="#EAF2FF" stroke="#6F5FE0" stroke-width="3"/><rect x="40" y="28" width="40" height="14" rx="5" fill="#B9AEF9" stroke="#6F5FE0" stroke-width="3"/><polygon points="48.0,75.0 50.0,79.2 54.7,79.8 51.2,83.1 52.1,87.7 48.0,85.4 43.9,87.7 44.8,83.1 41.3,79.8 46.0,79.2" fill="#FFB86B" stroke="none" stroke-width="0" stroke-linejoin="round"/><polygon points="66.0,83.0 68.0,87.2 72.7,87.8 69.2,91.1 70.1,95.7 66.0,93.4 61.9,95.7 62.8,91.1 59.3,87.8 64.0,87.2" fill="#F47C9C" stroke="none" stroke-width="0" stroke-linejoin="round"/><polygon points="70.0,61.0 72.0,65.2 76.7,65.8 73.2,69.1 74.1,73.7 70.0,71.4 65.9,73.7 66.8,69.1 63.3,65.8 68.0,65.2" fill="#5EC8E5" stroke="none" stroke-width="0" stroke-linejoin="round"/><polygon points="50.0,56.0 51.8,59.6 55.7,60.1 52.9,62.9 53.5,66.9 50.0,65.0 46.5,66.9 47.1,62.9 44.3,60.1 48.2,59.6" fill="#8B7CF6" stroke="none" stroke-width="0" stroke-linejoin="round"/><polygon points="62.0,70.0 63.8,73.6 67.7,74.1 64.9,76.9 65.5,80.9 62.0,79.0 58.5,80.9 59.1,76.9 56.3,74.1 60.2,73.6" fill="#FFD166" stroke="none" stroke-width="0" stroke-linejoin="round"/></svg>
```

### 꼬마 로켓 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="꼬마 로켓" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><path d="M60 12 Q82 34 80 76 L40 76 Q38 34 60 12Z" fill="#FFFFFF" stroke="#6F5FE0" stroke-width="3" stroke-linejoin="round"/><circle cx="60" cy="46" r="10" fill="#5EC8E5" stroke="#6F5FE0" stroke-width="3"/><path d="M40 60 L26 82 L42 78Z M80 60 L94 82 L78 78Z" fill="#8B7CF6" stroke="#6F5FE0" stroke-width="2.5" stroke-linejoin="round"/><path d="M48 78 Q54 100 60 104 Q66 100 72 78Z" fill="#FFB86B"/><path d="M54 78 Q58 92 60 96 Q62 92 66 78Z" fill="#FFE29A"/></svg>
```

### 고리 행성 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="고리 행성" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><circle cx="60" cy="58" r="30" fill="#FFD3A8" stroke="#6F5FE0" stroke-width="3"/><path d="M44 46 q10 -8 24 -4" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="60" cy="62" rx="50" ry="12" fill="none" stroke="#B9AEF9" stroke-width="6" transform="rotate(-14 60 62)"/></svg>
```

### 착용 예시 (캐릭터 + 착용 아이템 겹치기)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="코코 착용 예시" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/><line x1="60" y1="14" x2="60" y2="24" stroke="#8B7CF6" stroke-width="3" stroke-linecap="round"/><circle cx="60" cy="11" r="5" fill="#FFB86B"/><rect x="38" y="80" width="44" height="28" rx="14" fill="#FFFFFF" stroke="#8B7CF6" stroke-width="3"/><circle cx="60" cy="94" r="5" fill="#5EC8E5"/><circle cx="60" cy="58" r="36" fill="#FFFFFF" stroke="#8B7CF6" stroke-width="3.5"/><rect x="32" y="38" width="56" height="44" rx="22" fill="#EAF2FF" stroke="#8B7CF6" stroke-width="2.5"/><path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="43.8" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><ellipse cx="76.2" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><path d="M45.6 59.4 Q50.1 53.5 54.6 59.4" fill="none" stroke="#2F2A4A" stroke-width="2.7" stroke-linecap="round"/><path d="M65.4 59.4 Q69.9 53.5 74.4 59.4" fill="none" stroke="#2F2A4A" stroke-width="2.7" stroke-linecap="round"/><path d="M53.7 64.3 Q60.0 75.1 66.3 64.3 Z" fill="#2F2A4A"/><ellipse cx="60.0" cy="69.2" rx="3.2" ry="2.0" fill="#E8616F"/><path d="M98 11 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#FFB86B"/><path d="M18 24 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#FFB86B"/><path d="M27 50 Q32 20 60 20 Q88 20 93 50" fill="none" stroke="#FFB86B" stroke-width="5" stroke-linecap="round"/><polygon points="84.0,18.0 86.6,24.4 93.5,24.9 88.3,29.4 89.9,36.1 84.0,32.5 78.1,36.1 79.7,29.4 74.5,24.9 81.4,24.4" fill="#FFD166" stroke="#6F5FE0" stroke-width="2" stroke-linejoin="round"/><polygon points="34.0,28.0 35.6,31.7 39.7,32.1 36.7,34.9 37.5,38.9 34.0,36.8 30.5,38.9 31.3,34.9 28.3,32.1 32.4,31.7" fill="#FFF1C1" stroke="#6F5FE0" stroke-width="1.5" stroke-linejoin="round"/><path d="M36 78 Q60 90 84 78 L85 86 Q60 99 35 86Z" fill="#5EC8E5" stroke="#6F5FE0" stroke-width="2.5" stroke-linejoin="round"/><path d="M44 86 l-6 22 10 -2 4 -18z" fill="#5EC8E5" stroke="#6F5FE0" stroke-width="2.5" stroke-linejoin="round"/><polygon points="52.0,82.5 52.9,84.7 55.3,84.9 53.5,86.5 54.1,88.8 52.0,87.6 49.9,88.8 50.5,86.5 48.7,84.9 51.1,84.7" fill="#fff" stroke="none" stroke-width="0" stroke-linejoin="round"/><polygon points="68.0,82.0 68.8,83.9 70.9,84.1 69.3,85.4 69.8,87.4 68.0,86.4 66.2,87.4 66.7,85.4 65.1,84.1 67.2,83.9" fill="#fff" stroke="none" stroke-width="0" stroke-linejoin="round"/></svg>
```

## 11. CSS (그대로 복사해서 사용)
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

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class="decor d1" viewBox="0 0 120 80"><circle cx="60" cy="40" r="24" fill="#FFD3A8"/><ellipse cx="60" cy="42" rx="44" ry="10" fill="none" stroke="#B9AEF9" stroke-width="5" transform="rotate(-12 60 42)"/><circle cx="52" cy="32" r="4" fill="#fff" opacity=".7"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M20 20 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z" fill="#FFB86B"/><path d="M70 6 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z" fill="#8B7CF6"/><path d="M104 22 l2.5 6 6 2.5 -6 2.5 -2.5 6 -2.5 -6 -6 -2.5 6 -2.5z" fill="#5EC8E5"/></svg>
```
