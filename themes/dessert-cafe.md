# 디자인 레퍼런스: 달콤 디저트 카페

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/dessert-cafe.html

## 1. 콘셉트
햇살이 따스하게 비치는 골목의 작은 디저트 카페. 푸딩이는 친구들과 함께 손님들의 특별한 수학 주문을 해결한다. 문제를 맞힐 때마다 진열대에 맛있는 디저트가 하나씩 채워지고, 카페는 더욱 풍성하고 달콤해진다.

## 대표 게임 형태: 가게 운영 (주문 처리)
사용자의 프롬프트가 이 테마의 게임 형태를 따르라고 하면 아래대로 만든다. ‘겉모습만 쓰기’라고 하면 이 절은 무시하고 색·글꼴·그림만 쓴다.
- 한 줄 소개: 손님의 주문(문제)을 시간 안에 알맞게 만들어 팁을 받고 가게를 키우는 운영 게임
- 게임 방법:
  1. 손님이 카운터에 와서 말풍선으로 주문한다(주문 = 문제)
  2. 학생은 재료·수량(보기 또는 입력)을 골라 디저트를 만든다(답 입력)
  3. 맞으면 손님이 기뻐하며 값과 팁을 내고, 틀리면 손님이 갸웃하며 다시 주문한다
  4. 하루 영업이 끝나면 번 돈으로 새 메뉴·가게 장식을 사서 가게를 키운다
- 화면 구성:
  - 위: 영업 일차, 번 돈, 오늘의 목표, 손님 대기 줄
  - 가운데: 카운터 앞 손님과 주문 말풍선, 손님마다 기다림 막대
  - 아래: 재료·답 입력 판과 ‘내어 주기’ 버튼, 진열대
- 수학 문제가 들어가는 자리: 주문 말풍선에 문제(예: 공식에 값을 넣어 만들 개수), 학생은 아래 판에서 답을 입력. 실생활 맥락은 수학적으로 정확하게
- 규칙:
  - 기다림 막대는 넉넉하게, 시간이 지나도 손님이 떠나지 않고 팁만 줄어듦
  - 한 번에 손님 1~2명, 날이 지날수록 손님과 메뉴가 늘어남
  - 하루는 5~8문제
- 보상: 돈과 팁, 하루 정산 별, 새 메뉴·가게 장식 해금
- 아이템의 게임 속 쓰임: 셰프 모자(꾸미기(머리)), 체리 머리핀(꾸미기(머리)), 딸기 리본(꾸미기(몸)), 마카롱(메뉴), 딸기 컵케이크(메뉴), 레시피 카드(주문 하나의 풀이 첫 단계를 보여 주는 힌트), 찻잔(가게 장식), 케이크 진열대(가게 장식(놓으면 손님 증가)), 황금 거품기(하루 목표를 달성하면 받는 보상)
- 게임용 그림 파일(투명 배경, 그대로 <img>로 사용. ‘빈칸’이 있는 그림은 그 위에 숫자·수식을 HTML 글자로 얹음):
  - 손님 곰 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-guest-bear-basic.webp
  - 손님 곰 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-guest-bear-happy.webp
  - 손님 곰 갸웃: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-guest-bear-confused.webp
  - 손님 토끼 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-guest-bunny-basic.webp
  - 손님 토끼 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-guest-bunny-happy.webp
  - 손님 토끼 갸웃: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-guest-bunny-confused.webp
  - 손님 펭귄 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-guest-penguin-basic.webp
  - 손님 펭귄 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-guest-penguin-happy.webp
  - 손님 펭귄 갸웃: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-guest-penguin-confused.webp
  - 주문 말풍선(빈칸에 주문): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-bubble.webp
  - 기다림 모래시계: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-hourglass.webp
  - 팁 동전: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-tips.webp
  - 빈 쟁반: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-tray.webp
  - 카운터 배경(4:3, background-size:cover): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/game-counter.webp
- 잘 맞는 수업: 공식 적용, 실생활 문제, 비율·단위 계산, 연습 문제 반복

## 그림 파일 (가장 먼저 사용)
이 테마에는 그림 파일이 있다. 캐릭터·아이템·등장인물·배경은 아래 주소를 <img src="…">(배경은 CSS background)로 그대로 쓴다.
그림은 학생 기기가 인터넷으로 불러온다. 이미지를 불러오지 못하면(onerror) 아래 ‘SVG 예비 그림’으로 바꿔 보여 준다.
그림 파일이 없는 아이템이나 소품만 테마 분위기에 맞게 새로 그린다.

### 푸딩이 표정 (512×512, 투명 배경. 4장의 크기·위치가 같아서 src만 바꾸면 표정이 바뀜)
- 기본(basic): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/char-basic.webp
- 정답·기쁨(happy): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/char-happy.webp
- 오답·갸웃(confused): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/char-confused.webp
- 응원(cheer): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/char-cheer.webp

### 착용 레이어 (512×512, 투명 배경)
캐릭터 이미지와 같은 크기·같은 위치로 겹치면(부모 position:relative, 레이어 position:absolute; inset:0; width:100%) 착용한 모습이 된다.
‘앞 레이어’는 캐릭터 이미지 위(z-index 높게), ‘뒤 레이어’는 캐릭터 이미지 아래(z-index 낮게)에 깐다.
- 셰프 모자 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/wear-1.webp
- 체리 머리핀 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/wear-2.webp
- 딸기 리본 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/wear-3.webp
착용 레이어가 없는 착용 아이템은 아이콘으로 표시하고, 착용 상태는 ‘꾸민 모습’ 이미지로 보여 준다.

### 꾸민 모습: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/dressed.webp

### 아이템 아이콘 (정사각형, 투명 배경)
- 셰프 모자 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/item-1.webp
- 체리 머리핀 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/item-2.webp
- 딸기 리본 · 착용(몸) · 게임 속 쓰임: 꾸미기(몸): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/item-3.webp
- 마카롱 · 먹이 · 게임 속 쓰임: 메뉴: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/item-4.webp
- 딸기 컵케이크 · 먹이 · 게임 속 쓰임: 메뉴: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/item-5.webp
- 레시피 카드 · 능력 · 게임 속 쓰임: 주문 하나의 풀이 첫 단계를 보여 주는 힌트: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/item-6.webp
- 찻잔 · 소품 · 게임 속 쓰임: 가게 장식: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/item-7.webp
- 케이크 진열대 · 소품 · 게임 속 쓰임: 가게 장식(놓으면 손님 증가): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/item-8.webp
- 황금 거품기 · 보상 · 게임 속 쓰임: 하루 목표를 달성하면 받는 보상: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/item-9.webp

### 등장인물 (정사각형, 투명 배경)
- 마카롱이(친구) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/friend-1-basic.webp
- 마카롱이(친구) 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/friend-1-happy.webp
- 쿠키콩(친구) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/friend-2-basic.webp
- 쿠키콩(친구) 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/friend-2-happy.webp

### 배경 (4:3, 가운데가 비어 있음. background-size: cover): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/scene.webp

### 사용 예
```html
<div class="hero" style="position:relative;width:200px;aspect-ratio:1">
  <img id="heroFace" src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/char-basic.webp" alt="푸딩이" style="position:relative;z-index:1;width:100%">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/wear-1.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/wear-2.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/dessert-cafe/wear-3.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
</div>
```

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 바닐라 크림 `#FFF4E8`
- 카드: 생크림 화이트 `#FFFCF7`
- 주색: 딸기 크림 `#F5A6B8`
- 보조: 민트 크림 `#A8DCC6`
- 강조: 커스터드 옐로 `#F5C568`
- 글자: 다크 초콜릿 `#51342B`
- 선: 캐러멜 브라운 `#895437`
- 정답: 피스타치오 그린 `#65B88B`
- 오답: 체리 레드 `#DE6269`

## 3. 글꼴
- 제목: Sunflower / 본문: Gowun Dodum
- 불러오기: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sunflower:wght@500;700&family=Gowun+Dodum&display=swap">`

## 4. 모양 규칙
- 모서리 둥글기 26px, 테두리 2px, 카드 그림자 `0 8px 0 #F6DDD3`, 버튼 그림자 `0 5px 0 #D9849A`
- 배경: `background-color:#FFF4E8;background-image:repeating-linear-gradient(90deg,#FFEBDD 0 18px,#FFF4E8 18px 36px);`

## 5. 꼭 지킬 것
- 카드 위쪽에 딸기색 두꺼운 띠(케이크 크림)
- 알약 모양 버튼(완전 둥글게)
- 줄무늬 차양 같은 카페 소품

## 6. 피할 것
- 갈색을 너무 많이 써서 어둡게 만들기
- 실제 브랜드 로고·메뉴명
- 음식 사진 사용

## 7. 세계관 표현 (일반 표현 → 이 테마에서)
- 점수 → 디저트
- 단계·레벨 → 메뉴
- 시작하기 → 오픈하기
- 다음 문제 → 다음 주문
- 정답 → 주문 완성!
- 오답 → 레시피를 다시 볼까?
- 결과 화면 → 오늘의 진열대

## 8. 움직임
- 정답이면 진열대에 디저트가 ‘톡’ 떨어져 말랑하게 흔들림(jelly)
- 푸딩이는 평소 좌우로 말랑말랑 흔들림
- 버튼은 누르면 쿠키처럼 살짝 눌림
- 결과 화면에서 디저트가 하나씩 차례로 등장

## 9. 캐릭터: 푸딩이 — SVG 예비 그림
윤기 나는 캐러멜 소스가 흘러내린 통통한 노란 푸딩 몸에 생크림과 빨간 체리 하나를 얹고, 까만 점 눈과 딸기우유빛 볼, 앙증맞은 팔을 가진 채 하얀 접시 위에 앉아 있는 캐릭터.
아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).

### 기본 (basic)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="푸딩이 기본" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="44" ry="8" fill="#fff" stroke="#E8C9BC" stroke-width="3"/><path d="M30 48 C28 72 30 92 36 104 L84 104 C90 92 92 72 90 48 Z" fill="#FFE39A" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M30 48 C32 38 88 38 90 48 C90 56 84 52 80 58 C76 64 72 54 66 60 C60 66 56 54 50 60 C44 66 40 54 36 58 C32 62 30 56 30 48Z" fill="#B5651D" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M60 34 C60 26 64 20 70 18" stroke="#3E7D4E" stroke-width="2.5" fill="none" stroke-linecap="round"/><circle cx="58" cy="36" r="8" fill="#E8434F" stroke="#A62B35" stroke-width="2"/><circle cx="55.5" cy="33.5" r="2.2" fill="#fff" opacity=".8"/><ellipse cx="40" cy="78" rx="4" ry="9" fill="#fff" opacity=".55"/><ellipse cx="42.0" cy="84.7" rx="5.7" ry="3.4" fill="#F7A1B0" opacity=".75"/><ellipse cx="78.1" cy="84.7" rx="5.7" ry="3.4" fill="#F7A1B0" opacity=".75"/><circle cx="48.6" cy="78.0" r="4.0" fill="#5A3E36"/><circle cx="49.9" cy="76.7" r="1.2" fill="#fff"/><circle cx="71.4" cy="78.0" r="4.0" fill="#5A3E36"/><circle cx="72.7" cy="76.7" r="1.2" fill="#fff"/><path d="M55.2 85.6 Q60.0 90.3 64.8 85.6" stroke="#5A3E36" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
```

### 정답·기쁨 (happy)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="푸딩이 정답·기쁨" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="44" ry="8" fill="#fff" stroke="#E8C9BC" stroke-width="3"/><path d="M30 48 C28 72 30 92 36 104 L84 104 C90 92 92 72 90 48 Z" fill="#FFE39A" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M30 48 C32 38 88 38 90 48 C90 56 84 52 80 58 C76 64 72 54 66 60 C60 66 56 54 50 60 C44 66 40 54 36 58 C32 62 30 56 30 48Z" fill="#B5651D" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M60 34 C60 26 64 20 70 18" stroke="#3E7D4E" stroke-width="2.5" fill="none" stroke-linecap="round"/><circle cx="58" cy="36" r="8" fill="#E8434F" stroke="#A62B35" stroke-width="2"/><circle cx="55.5" cy="33.5" r="2.2" fill="#fff" opacity=".8"/><ellipse cx="40" cy="78" rx="4" ry="9" fill="#fff" opacity=".55"/><ellipse cx="42.0" cy="84.7" rx="5.7" ry="3.4" fill="#F7A1B0" opacity=".75"/><ellipse cx="78.1" cy="84.7" rx="5.7" ry="3.4" fill="#F7A1B0" opacity=".75"/><path d="M43.9 79.4 Q48.6 73.2 53.4 79.4" fill="none" stroke="#5A3E36" stroke-width="2.8" stroke-linecap="round"/><path d="M66.7 79.4 Q71.4 73.2 76.2 79.4" fill="none" stroke="#5A3E36" stroke-width="2.8" stroke-linecap="round"/><path d="M53.4 84.7 Q60.0 96.0 66.7 84.7 Z" fill="#5A3E36"/><ellipse cx="60.0" cy="89.9" rx="3.4" ry="2.1" fill="#E8616F"/><path d="M102 17 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#F7B8C4"/><path d="M22 30 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#F7B8C4"/></svg>
```

### 오답·갸웃 (confused)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="푸딩이 오답·갸웃" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="44" ry="8" fill="#fff" stroke="#E8C9BC" stroke-width="3"/><path d="M30 48 C28 72 30 92 36 104 L84 104 C90 92 92 72 90 48 Z" fill="#FFE39A" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M30 48 C32 38 88 38 90 48 C90 56 84 52 80 58 C76 64 72 54 66 60 C60 66 56 54 50 60 C44 66 40 54 36 58 C32 62 30 56 30 48Z" fill="#B5651D" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M60 34 C60 26 64 20 70 18" stroke="#3E7D4E" stroke-width="2.5" fill="none" stroke-linecap="round"/><circle cx="58" cy="36" r="8" fill="#E8434F" stroke="#A62B35" stroke-width="2"/><circle cx="55.5" cy="33.5" r="2.2" fill="#fff" opacity=".8"/><ellipse cx="40" cy="78" rx="4" ry="9" fill="#fff" opacity=".55"/><ellipse cx="42.0" cy="84.7" rx="5.7" ry="3.4" fill="#F7A1B0" opacity=".75"/><ellipse cx="78.1" cy="84.7" rx="5.7" ry="3.4" fill="#F7A1B0" opacity=".75"/><circle cx="48.6" cy="78.0" r="4.0" fill="#5A3E36"/><circle cx="49.9" cy="76.7" r="1.2" fill="#fff"/><circle cx="71.4" cy="79.0" r="3.0" fill="#5A3E36"/><circle cx="72.7" cy="77.6" r="1.2" fill="#fff"/><path d="M53.4 88.5 q2.8 -3.3 5.7 0 t5.7 0" stroke="#5A3E36" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><text x="102" y="32" font-family="sans-serif" font-weight="700" font-size="24" fill="#5A3E36" text-anchor="middle">?</text><path d="M96 44 q-4 7 0 9 q4 -2 0 -9z" fill="#9BD4F5"/></svg>
```

### 응원 (cheer)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="푸딩이 응원" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="44" ry="8" fill="#fff" stroke="#E8C9BC" stroke-width="3"/><path d="M30 48 C28 72 30 92 36 104 L84 104 C90 92 92 72 90 48 Z" fill="#FFE39A" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M30 48 C32 38 88 38 90 48 C90 56 84 52 80 58 C76 64 72 54 66 60 C60 66 56 54 50 60 C44 66 40 54 36 58 C32 62 30 56 30 48Z" fill="#B5651D" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M60 34 C60 26 64 20 70 18" stroke="#3E7D4E" stroke-width="2.5" fill="none" stroke-linecap="round"/><circle cx="58" cy="36" r="8" fill="#E8434F" stroke="#A62B35" stroke-width="2"/><circle cx="55.5" cy="33.5" r="2.2" fill="#fff" opacity=".8"/><ellipse cx="40" cy="78" rx="4" ry="9" fill="#fff" opacity=".55"/><ellipse cx="42.0" cy="84.7" rx="5.7" ry="3.4" fill="#F7A1B0" opacity=".75"/><ellipse cx="78.1" cy="84.7" rx="5.7" ry="3.4" fill="#F7A1B0" opacity=".75"/><path d="M43.9 79.4 Q48.6 73.2 53.4 79.4" fill="none" stroke="#5A3E36" stroke-width="2.8" stroke-linecap="round"/><circle cx="71.4" cy="78.0" r="4.0" fill="#5A3E36"/><circle cx="72.7" cy="76.7" r="1.2" fill="#fff"/><path d="M53.4 84.7 Q60.0 93.2 66.7 84.7" stroke="#5A3E36" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M102 34 c-6 -6 -14 0 -7 7 l7 7 7 -7 c7 -7 -1 -13 -7 -7z" fill="#FF6B8B"/></svg>
```

## 10. 아이템 (푸딩이 전용)
상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.
‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.
더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.

### 셰프 모자 · 착용(머리)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="셰프 모자" xmlns="http://www.w3.org/2000/svg"><path d="M42 44 L40 30 Q30 30 30 20 Q30 8 44 10 Q48 0 60 2 Q72 0 76 10 Q90 8 90 20 Q90 30 80 30 L78 44Z" fill="#FFFFFF" stroke="#B7794E" stroke-width="2.5" stroke-linejoin="round"/><rect x="41" y="38" width="38" height="9" rx="3" fill="#F7B8C4" stroke="#B7794E" stroke-width="2.5"/></svg>
```

### 딸기 리본 · 착용(몸)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="딸기 리본" xmlns="http://www.w3.org/2000/svg"><g transform="translate(84 62) rotate(-10)"><path d="M0 0 L-13 -8 L-13 8Z M0 0 L13 -8 L13 8Z" fill="#F7B8C4" stroke="#B7794E" stroke-width="2" stroke-linejoin="round"/><circle r="4.5" fill="#E8434F"/><circle cx="-1" cy="-1" r="1" fill="#fff"/></g></svg>
```

### 마카롱 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="마카롱" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><rect x="26" y="40" width="68" height="22" rx="11" fill="#F7B8C4" stroke="#B7794E" stroke-width="3"/><rect x="30" y="60" width="60" height="10" rx="5" fill="#FFF4F0"/><path d="M30 62 h60" stroke="#B7794E" stroke-width="2" stroke-dasharray="3 4"/><rect x="26" y="70" width="68" height="22" rx="11" fill="#F7B8C4" stroke="#B7794E" stroke-width="3"/><ellipse cx="42" cy="47" rx="8" ry="3" fill="#fff" opacity=".6"/></svg>
```

### 딸기 컵케이크 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="딸기 컵케이크" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><path d="M34 64 H86 L78 104 H42Z" fill="#A8DCC9" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M46 66 L50 102 M60 66 V102 M74 66 L70 102" stroke="#7CC6B0" stroke-width="2.5"/><path d="M30 66 Q28 50 42 48 Q42 34 60 34 Q78 34 78 48 Q92 50 90 66Z" fill="#FFF4F0" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M60 34 C50 34 50 20 60 18 C70 20 70 34 60 34Z" fill="#E8434F" stroke="#A62B35" stroke-width="2"/><path d="M56 18 l4 -6 4 6" fill="#5FB89A"/></svg>
```

### 찻잔 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="찻잔" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><ellipse cx="60" cy="100" rx="40" ry="7" fill="#FFFFFF" stroke="#B7794E" stroke-width="2.5"/><path d="M30 54 H86 Q86 96 58 96 Q30 96 30 54Z" fill="#FFFFFF" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M86 62 Q102 62 100 74 Q98 86 82 84" fill="none" stroke="#B7794E" stroke-width="3"/><ellipse cx="58" cy="56" rx="26" ry="5" fill="#D98E5B"/><path d="M48 44 q-4 -8 2 -14 M62 42 q-4 -8 2 -14" stroke="#E8C9BC" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M52 76 c-4 -4 -10 0 -5 5 l5 5 5 -5 c5 -5 -1 -9 -5 -5z" fill="#F7B8C4"/></svg>
```

### 케이크 진열대 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="케이크 진열대" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><rect x="57" y="76" width="6" height="26" fill="#E8C9BC" stroke="#B7794E" stroke-width="2"/><ellipse cx="60" cy="104" rx="22" ry="5" fill="#fff" stroke="#B7794E" stroke-width="2.5"/><ellipse cx="60" cy="76" rx="40" ry="7" fill="#fff" stroke="#B7794E" stroke-width="2.5"/><path d="M36 74 V48 Q60 40 84 48 V74Z" fill="#FFE39A" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M36 50 Q42 58 48 50 Q54 58 60 50 Q66 58 72 50 Q78 58 84 50 V46 Q60 38 36 46Z" fill="#F7B8C4"/><circle cx="48" cy="40" r="5" fill="#E8434F"/><circle cx="60" cy="38" r="5" fill="#E8434F"/><circle cx="72" cy="40" r="5" fill="#E8434F"/></svg>
```

### 착용 예시 (캐릭터 + 착용 아이템 겹치기)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="푸딩이 착용 예시" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="44" ry="8" fill="#fff" stroke="#E8C9BC" stroke-width="3"/><path d="M30 48 C28 72 30 92 36 104 L84 104 C90 92 92 72 90 48 Z" fill="#FFE39A" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M30 48 C32 38 88 38 90 48 C90 56 84 52 80 58 C76 64 72 54 66 60 C60 66 56 54 50 60 C44 66 40 54 36 58 C32 62 30 56 30 48Z" fill="#B5651D" stroke="#B7794E" stroke-width="3" stroke-linejoin="round"/><path d="M60 34 C60 26 64 20 70 18" stroke="#3E7D4E" stroke-width="2.5" fill="none" stroke-linecap="round"/><circle cx="58" cy="36" r="8" fill="#E8434F" stroke="#A62B35" stroke-width="2"/><circle cx="55.5" cy="33.5" r="2.2" fill="#fff" opacity=".8"/><ellipse cx="40" cy="78" rx="4" ry="9" fill="#fff" opacity=".55"/><ellipse cx="42.0" cy="84.7" rx="5.7" ry="3.4" fill="#F7A1B0" opacity=".75"/><ellipse cx="78.1" cy="84.7" rx="5.7" ry="3.4" fill="#F7A1B0" opacity=".75"/><path d="M43.9 79.4 Q48.6 73.2 53.4 79.4" fill="none" stroke="#5A3E36" stroke-width="2.8" stroke-linecap="round"/><path d="M66.7 79.4 Q71.4 73.2 76.2 79.4" fill="none" stroke="#5A3E36" stroke-width="2.8" stroke-linecap="round"/><path d="M53.4 84.7 Q60.0 96.0 66.7 84.7 Z" fill="#5A3E36"/><ellipse cx="60.0" cy="89.9" rx="3.4" ry="2.1" fill="#E8616F"/><path d="M102 17 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#F7B8C4"/><path d="M22 30 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#F7B8C4"/><path d="M42 44 L40 30 Q30 30 30 20 Q30 8 44 10 Q48 0 60 2 Q72 0 76 10 Q90 8 90 20 Q90 30 80 30 L78 44Z" fill="#FFFFFF" stroke="#B7794E" stroke-width="2.5" stroke-linejoin="round"/><rect x="41" y="38" width="38" height="9" rx="3" fill="#F7B8C4" stroke="#B7794E" stroke-width="2.5"/><g transform="translate(84 62) rotate(-10)"><path d="M0 0 L-13 -8 L-13 8Z M0 0 L13 -8 L13 8Z" fill="#F7B8C4" stroke="#B7794E" stroke-width="2" stroke-linejoin="round"/><circle r="4.5" fill="#E8434F"/><circle cx="-1" cy="-1" r="1" fill="#fff"/></g></svg>
```

## 11. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#FFF4E8; --card:#FFFCF7; --primary:#F5A6B8; --primary-ink:#51342B; --primary-dark:#D9849A;
  --secondary:#A8DCC6; --accent:#F5C568; --ink:#51342B; --line:#895437; --good:#65B88B; --bad:#DE6269;
  --r:26px; --bw:2px; --shadow:0 8px 0 #F6DDD3; --btn-shadow:0 5px 0 #D9849A;
  --fh:'Sunflower', 'Gowun Dodum', sans-serif; --fb:'Gowun Dodum', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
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
.t-title{font-weight:700}.t-card{border-top:10px solid #F5A6B8;border-color:#F1D6CB}.t-choice,.t-chip,.t-bubble{border-color:#F1D6CB}.t-btn{border-radius:999px}.t-progress{background:#F6E3DA}
```

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class="decor d1" viewBox="0 0 120 50"><path d="M0 0 H120 V20 Q110 34 100 20 Q90 34 80 20 Q70 34 60 20 Q50 34 40 20 Q30 34 20 20 Q10 34 0 20Z" fill="#F7B8C4"/></svg><svg class="decor d2" viewBox="0 0 120 50"><circle cx="30" cy="30" r="14" fill="#FFE39A" stroke="#B7794E" stroke-width="2.5"/><circle cx="30" cy="30" r="5" fill="#FFF4F0"/><path d="M70 40 h30 l-4 -22 h-22z" fill="#A8DCC9" stroke="#5FB89A" stroke-width="2"/><circle cx="85" cy="14" r="5" fill="#E8434F"/></svg>
```
