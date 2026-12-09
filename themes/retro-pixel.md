# 디자인 레퍼런스: 레트로 픽셀 게임

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/retro-pixel.html

## 1. 콘셉트
작은 휴대용 게임기 속에 펼쳐진 초록빛 픽셀 세계. 주인공 픽셀이와 함께 수학 문제를 해결하고, 코인과 아이템을 모으며 새로운 스테이지로 나아간다. 다양한 아이템으로 픽셀이를 꾸미고 친구들과 모험할 수 있다.

## 대표 게임 형태: 스테이지 클리어 (점프 게임)
사용자의 프롬프트가 이 테마의 게임 형태를 따르라고 하면 아래대로 만든다. ‘겉모습만 쓰기’라고 하면 이 절은 무시하고 색·글꼴·그림만 쓴다.
- 한 줄 소개: 1-1, 1-2… 스테이지마다 정답 블록을 밟고 깃발까지 달려가는 점프 게임
- 게임 방법:
  1. 스테이지 맵(1-1, 1-2, 1-3…)에서 열린 스테이지를 고른다
  2. 캐릭터가 오른쪽으로 나아가다 갈림길에서 문제가 뜨고, 보기가 적힌 블록 위로 점프해 고른다
  3. 정답 블록이면 다음 구간이 열리고, 오답 블록이면 블록이 무너져 아래 발판으로 떨어진 뒤 다시 고른다
  4. 끝의 깃발에 닿으면 스테이지 클리어. 다음 스테이지는 조금 더 어려운 문제
- 화면 구성:
  - 위: 스테이지 번호(예: 1-2), 코인 수, 생명 하트
  - 가운데: 옆으로 스크롤되는 픽셀 지형, 캐릭터, 보기가 적힌 블록 2~4개
  - 아래: 왼쪽·오른쪽·점프 버튼(터치용), 키보드는 방향키와 스페이스
- 수학 문제가 들어가는 자리: 갈림길마다 화면 위쪽에 문제 상자, 블록에 보기. 블록 글씨는 크게 하고 수식은 블록 밖 말풍선에 써도 됨
- 규칙:
  - 조작이 서툰 학생을 위해 블록을 눌러도 점프해 가도록 할 것
  - 오답이면 생명 1 감소, 다 잃으면 스테이지 처음부터(앞 구간 문제는 바뀜)
  - 스테이지 3개마다 월드 하나, 월드마다 하위 개념 하나
- 보상: 코인, 스테이지 별 1~3개(오답 횟수 기준), 월드 클리어 왕관
- 아이템의 게임 속 쓰임: 픽셀 왕관(꾸미기(머리)), 모험가 고글 모자(꾸미기(머리)), 픽셀 스카프(꾸미기(몸)), 픽셀 사과(생명 1 회복), 픽셀 우유(생명 1 회복), 생명 하트(최대 생명 +1), 픽셀 보물상자(스테이지 중간 보너스 상자), 스테이지 깃발(스테이지 끝 지점), 골드 코인(보상·상점 화폐)
- 게임용 그림 파일(투명 배경, 그대로 <img>로 사용. ‘빈칸’이 있는 그림은 그 위에 숫자·수식을 HTML 글자로 얹음):
  - 잔디 블록(이어 붙여 땅): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/game-block-grass.webp
  - 벽돌 블록(발판): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/game-block-brick.webp
  - 정답 블록(가운데 빈칸에 보기): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/game-block-answer.webp
  - 별 블록(보너스): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/game-block-star.webp
  - 무너지는 블록(오답): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/game-block-break.webp
  - 장애물: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/game-enemy.webp
- 잘 맞는 수업: 단계별 난이도 연습, 하위 개념을 차례로 쌓는 단원

## 그림 파일 (가장 먼저 사용)
이 테마에는 그림 파일이 있다. 캐릭터·아이템·등장인물·배경은 아래 주소를 <img src="…">(배경은 CSS background)로 그대로 쓴다.
그림은 학생 기기가 인터넷으로 불러온다. 이미지를 불러오지 못하면(onerror) 아래 ‘SVG 예비 그림’으로 바꿔 보여 준다.
그림 파일이 없는 아이템이나 소품만 테마 분위기에 맞게 새로 그린다.

### 픽셀이 표정 (512×512, 투명 배경. 4장의 크기·위치가 같아서 src만 바꾸면 표정이 바뀜)
- 기본(basic): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/char-basic.webp
- 정답·기쁨(happy): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/char-happy.webp
- 오답·갸웃(confused): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/char-confused.webp
- 응원(cheer): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/char-cheer.webp

### 착용 레이어 (512×512, 투명 배경)
캐릭터 이미지와 같은 크기·같은 위치로 겹치면(부모 position:relative, 레이어 position:absolute; inset:0; width:100%) 착용한 모습이 된다.
‘앞 레이어’는 캐릭터 이미지 위(z-index 높게), ‘뒤 레이어’는 캐릭터 이미지 아래(z-index 낮게)에 깐다.
- 픽셀 왕관 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/wear-1.webp
- 모험가 고글 모자 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/wear-2.webp
- 픽셀 스카프 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/wear-3.webp
착용 레이어가 없는 착용 아이템은 아이콘으로 표시하고, 착용 상태는 ‘꾸민 모습’ 이미지로 보여 준다.

### 꾸민 모습: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/dressed.webp

### 아이템 아이콘 (정사각형, 투명 배경)
- 픽셀 왕관 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/item-1.webp
- 모험가 고글 모자 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/item-2.webp
- 픽셀 스카프 · 착용(몸) · 게임 속 쓰임: 꾸미기(몸): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/item-3.webp
- 픽셀 사과 · 먹이 · 게임 속 쓰임: 생명 1 회복: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/item-4.webp
- 픽셀 우유 · 먹이 · 게임 속 쓰임: 생명 1 회복: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/item-5.webp
- 생명 하트 · 능력 · 게임 속 쓰임: 최대 생명 +1: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/item-6.webp
- 픽셀 보물상자 · 소품 · 게임 속 쓰임: 스테이지 중간 보너스 상자: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/item-7.webp
- 스테이지 깃발 · 소품 · 게임 속 쓰임: 스테이지 끝 지점: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/item-8.webp
- 골드 코인 · 보상 · 게임 속 쓰임: 보상·상점 화폐: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/item-9.webp

### 등장인물 (정사각형, 투명 배경)
- 냥픽(친구(픽셀 고양이)) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/friend-1-basic.webp
- 냥픽(친구(픽셀 고양이)) 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/friend-1-happy.webp
- 로보픽(친구(픽셀 로봇)) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/friend-2-basic.webp
- 로보픽(친구(픽셀 로봇)) 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/friend-2-happy.webp

### 배경 (4:3, 가운데가 비어 있음. background-size: cover): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/scene.webp

### 사용 예
```html
<div class="hero" style="position:relative;width:200px;aspect-ratio:1">
  <img id="heroFace" src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/char-basic.webp" alt="픽셀이" style="position:relative;z-index:1;width:100%">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/wear-1.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/wear-2.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/retro-pixel/wear-3.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
</div>
```

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 밝은 연두 `#E8F5C8`
- 카드: 크림 아이보리 `#FFFBE8`
- 주색: 픽셀이 연두 `#A8D85C`
- 보조: 딸기 분홍 `#F5A4A8`
- 강조: 골드 코인 `#F6CD46`
- 글자: 짙은 초록 `#263D24`
- 선: 진초록 외곽선 `#38572E`
- 정답: 성공 초록 `#62B84E`
- 오답: 하트 빨강 `#E65B59`

## 3. 글꼴
- 제목: Galmuri11 / 본문: Galmuri11
- 불러오기: `<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/galmuri@2.40.3/dist/galmuri.css">`

## 4. 모양 규칙
- 모서리 둥글기 0px, 테두리 3px, 카드 그림자 `4px 4px 0 #38572E`, 버튼 그림자 `4px 4px 0 #38572E`
- 배경: `background-color:#E8F5C8;background-image:linear-gradient(rgba(56,87,46,.05) 50%, transparent 50%);background-size:100% 4px;`

## 5. 꼭 지킬 것
- 둥근 모서리 0, 굵은 3px 테두리, 4px 딱 떨어지는 그림자
- 픽셀 글꼴(갈무리11)
- 밝은 연두 화면 배경

## 6. 피할 것
- 검정 배경 + 네온 글자의 ‘아케이드’ 스타일
- 부드러운 그라데이션·블러 그림자
- 픽셀 글꼴로 긴 설명문 쓰기(설명은 짧게)

## 7. 세계관 표현 (일반 표현 → 이 테마에서)
- 점수 → 코인
- 단계·레벨 → 스테이지
- 시작하기 → PRESS START
- 다음 문제 → NEXT STAGE
- 정답 → CLEAR!
- 오답 → MISS! 한 번 더
- 결과 화면 → 하이스코어

## 8. 움직임
- 움직임은 부드럽지 않게 steps()로 뚝뚝 끊어서
- 정답이면 코인이 위로 튀었다 사라짐(steps 4)
- 오답이면 화면 테두리가 빨강으로 2번 깜빡
- 글자는 한 글자씩 타자 치듯 나타남

## 9. 캐릭터: 픽셀이 — SVG 예비 그림
진초록 도트 외곽선에 동글동글한 연두색 몸, 머리 위 작은 새싹, 작은 팔다리, 까만 점 눈과 분홍색 볼을 가진 귀여운 픽셀 친구.
아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).

### 기본 (basic)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀이 기본" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="32" y="18" width="56" height="7" fill="#1F3A2B"/><rect x="18" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="25" width="56" height="7" fill="#9BD67B"/><rect x="88" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="11" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="32" width="84" height="7" fill="#9BD67B"/><rect x="102" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="39" width="7" height="7" fill="#9BD67B"/><rect x="25" y="39" width="14" height="7" fill="#D9F5C4"/><rect x="39" y="39" width="63" height="7" fill="#9BD67B"/><rect x="4" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="46" width="14" height="7" fill="#9BD67B"/><rect x="25" y="46" width="7" height="7" fill="#D9F5C4"/><rect x="32" y="46" width="77" height="7" fill="#9BD67B"/><rect x="109" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="53" width="98" height="7" fill="#9BD67B"/><rect x="11" y="60" width="28" height="14" fill="#9BD67B"/><rect x="39" y="60" width="7" height="14" fill="#1F3A2B"/><rect x="46" y="60" width="28" height="14" fill="#9BD67B"/><rect x="74" y="60" width="7" height="14" fill="#1F3A2B"/><rect x="81" y="60" width="28" height="14" fill="#9BD67B"/><rect x="11" y="74" width="14" height="7" fill="#9BD67B"/><rect x="25" y="74" width="14" height="7" fill="#F59E9E"/><rect x="39" y="74" width="42" height="7" fill="#9BD67B"/><rect x="81" y="74" width="14" height="7" fill="#F59E9E"/><rect x="95" y="74" width="14" height="7" fill="#9BD67B"/><rect x="11" y="81" width="42" height="7" fill="#9BD67B"/><rect x="53" y="81" width="14" height="7" fill="#1F3A2B"/><rect x="67" y="81" width="42" height="7" fill="#9BD67B"/><rect x="11" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="88" width="84" height="7" fill="#9BD67B"/><rect x="102" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="95" width="56" height="7" fill="#9BD67B"/><rect x="88" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="25" y="102" width="21" height="7" fill="#1F3A2B"/><rect x="53" y="102" width="14" height="7" fill="#1F3A2B"/><rect x="74" y="102" width="21" height="7" fill="#1F3A2B"/></g></svg>
```

### 정답·기쁨 (happy)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀이 정답·기쁨" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="102" y="11" width="7" height="7" fill="#F2C14E"/><rect x="32" y="18" width="56" height="7" fill="#1F3A2B"/><rect x="95" y="18" width="7" height="7" fill="#F2C14E"/><rect x="109" y="18" width="7" height="7" fill="#F2C14E"/><rect x="18" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="25" width="56" height="7" fill="#9BD67B"/><rect x="88" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="102" y="25" width="7" height="7" fill="#F2C14E"/><rect x="11" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="32" width="84" height="7" fill="#9BD67B"/><rect x="102" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="39" width="7" height="7" fill="#9BD67B"/><rect x="25" y="39" width="14" height="7" fill="#D9F5C4"/><rect x="39" y="39" width="63" height="7" fill="#9BD67B"/><rect x="4" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="46" width="14" height="7" fill="#9BD67B"/><rect x="25" y="46" width="7" height="7" fill="#D9F5C4"/><rect x="32" y="46" width="77" height="7" fill="#9BD67B"/><rect x="109" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="53" width="98" height="7" fill="#9BD67B"/><rect x="11" y="60" width="28" height="7" fill="#9BD67B"/><rect x="39" y="60" width="7" height="7" fill="#1F3A2B"/><rect x="46" y="60" width="28" height="7" fill="#9BD67B"/><rect x="74" y="60" width="7" height="7" fill="#1F3A2B"/><rect x="81" y="60" width="28" height="7" fill="#9BD67B"/><rect x="11" y="67" width="21" height="7" fill="#9BD67B"/><rect x="32" y="67" width="7" height="7" fill="#1F3A2B"/><rect x="39" y="67" width="7" height="7" fill="#9BD67B"/><rect x="46" y="67" width="7" height="14" fill="#1F3A2B"/><rect x="53" y="67" width="14" height="7" fill="#9BD67B"/><rect x="67" y="67" width="7" height="14" fill="#1F3A2B"/><rect x="74" y="67" width="7" height="7" fill="#9BD67B"/><rect x="81" y="67" width="7" height="7" fill="#1F3A2B"/><rect x="88" y="67" width="21" height="7" fill="#9BD67B"/><rect x="11" y="74" width="14" height="7" fill="#9BD67B"/><rect x="25" y="74" width="7" height="7" fill="#F59E9E"/><rect x="32" y="74" width="14" height="7" fill="#9BD67B"/><rect x="53" y="74" width="14" height="7" fill="#E4572E"/><rect x="74" y="74" width="14" height="7" fill="#9BD67B"/><rect x="88" y="74" width="7" height="7" fill="#F59E9E"/><rect x="95" y="74" width="14" height="7" fill="#9BD67B"/><rect x="11" y="81" width="42" height="7" fill="#9BD67B"/><rect x="53" y="81" width="14" height="7" fill="#1F3A2B"/><rect x="67" y="81" width="42" height="7" fill="#9BD67B"/><rect x="11" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="88" width="84" height="7" fill="#9BD67B"/><rect x="102" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="95" width="56" height="7" fill="#9BD67B"/><rect x="88" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="25" y="102" width="21" height="7" fill="#1F3A2B"/><rect x="53" y="102" width="14" height="7" fill="#1F3A2B"/><rect x="74" y="102" width="21" height="7" fill="#1F3A2B"/></g></svg>
```

### 오답·갸웃 (confused)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀이 오답·갸웃" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="32" y="18" width="56" height="7" fill="#1F3A2B"/><rect x="18" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="25" width="56" height="7" fill="#9BD67B"/><rect x="88" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="11" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="32" width="84" height="7" fill="#9BD67B"/><rect x="102" y="32" width="7" height="7" fill="#7EC8E3"/><rect x="18" y="39" width="7" height="7" fill="#9BD67B"/><rect x="25" y="39" width="14" height="7" fill="#D9F5C4"/><rect x="39" y="39" width="56" height="7" fill="#9BD67B"/><rect x="95" y="39" width="14" height="7" fill="#7EC8E3"/><rect x="4" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="46" width="14" height="7" fill="#9BD67B"/><rect x="25" y="46" width="7" height="7" fill="#D9F5C4"/><rect x="32" y="46" width="77" height="7" fill="#9BD67B"/><rect x="109" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="53" width="98" height="7" fill="#9BD67B"/><rect x="11" y="60" width="28" height="14" fill="#9BD67B"/><rect x="39" y="60" width="7" height="14" fill="#1F3A2B"/><rect x="46" y="60" width="63" height="7" fill="#9BD67B"/><rect x="46" y="67" width="28" height="7" fill="#9BD67B"/><rect x="74" y="67" width="7" height="7" fill="#1F3A2B"/><rect x="81" y="67" width="28" height="7" fill="#9BD67B"/><rect x="11" y="74" width="14" height="7" fill="#9BD67B"/><rect x="25" y="74" width="7" height="7" fill="#F59E9E"/><rect x="32" y="74" width="56" height="7" fill="#9BD67B"/><rect x="88" y="74" width="7" height="7" fill="#F59E9E"/><rect x="95" y="74" width="14" height="7" fill="#9BD67B"/><rect x="11" y="81" width="42" height="7" fill="#9BD67B"/><rect x="53" y="81" width="7" height="7" fill="#1F3A2B"/><rect x="60" y="81" width="7" height="7" fill="#9BD67B"/><rect x="67" y="81" width="7" height="7" fill="#1F3A2B"/><rect x="74" y="81" width="35" height="7" fill="#9BD67B"/><rect x="11" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="88" width="28" height="7" fill="#9BD67B"/><rect x="46" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="53" y="88" width="7" height="7" fill="#9BD67B"/><rect x="60" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="67" y="88" width="35" height="7" fill="#9BD67B"/><rect x="102" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="95" width="56" height="7" fill="#9BD67B"/><rect x="88" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="25" y="102" width="21" height="7" fill="#1F3A2B"/><rect x="53" y="102" width="14" height="7" fill="#1F3A2B"/><rect x="74" y="102" width="21" height="7" fill="#1F3A2B"/></g></svg>
```

### 응원 (cheer)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀이 응원" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="95" y="11" width="7" height="7" fill="#E4572E"/><rect x="109" y="11" width="7" height="7" fill="#E4572E"/><rect x="32" y="18" width="56" height="7" fill="#1F3A2B"/><rect x="95" y="18" width="21" height="7" fill="#E4572E"/><rect x="18" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="25" width="56" height="7" fill="#9BD67B"/><rect x="88" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="102" y="25" width="7" height="7" fill="#E4572E"/><rect x="11" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="32" width="84" height="7" fill="#9BD67B"/><rect x="102" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="39" width="7" height="7" fill="#9BD67B"/><rect x="25" y="39" width="14" height="7" fill="#D9F5C4"/><rect x="39" y="39" width="63" height="7" fill="#9BD67B"/><rect x="4" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="46" width="14" height="7" fill="#9BD67B"/><rect x="25" y="46" width="7" height="7" fill="#D9F5C4"/><rect x="32" y="46" width="77" height="7" fill="#9BD67B"/><rect x="109" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="53" width="98" height="7" fill="#9BD67B"/><rect x="11" y="60" width="63" height="7" fill="#9BD67B"/><rect x="74" y="60" width="7" height="14" fill="#1F3A2B"/><rect x="81" y="60" width="28" height="14" fill="#9BD67B"/><rect x="11" y="67" width="21" height="7" fill="#9BD67B"/><rect x="32" y="67" width="21" height="7" fill="#1F3A2B"/><rect x="53" y="67" width="21" height="7" fill="#9BD67B"/><rect x="11" y="74" width="14" height="7" fill="#9BD67B"/><rect x="25" y="74" width="7" height="7" fill="#F59E9E"/><rect x="32" y="74" width="14" height="7" fill="#9BD67B"/><rect x="46" y="74" width="7" height="7" fill="#1F3A2B"/><rect x="53" y="74" width="14" height="7" fill="#9BD67B"/><rect x="67" y="74" width="7" height="7" fill="#1F3A2B"/><rect x="74" y="74" width="14" height="7" fill="#9BD67B"/><rect x="88" y="74" width="7" height="7" fill="#F59E9E"/><rect x="95" y="74" width="14" height="7" fill="#9BD67B"/><rect x="11" y="81" width="42" height="7" fill="#9BD67B"/><rect x="53" y="81" width="14" height="7" fill="#1F3A2B"/><rect x="67" y="81" width="42" height="7" fill="#9BD67B"/><rect x="11" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="88" width="84" height="7" fill="#9BD67B"/><rect x="102" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="95" width="56" height="7" fill="#9BD67B"/><rect x="88" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="25" y="102" width="21" height="7" fill="#1F3A2B"/><rect x="53" y="102" width="14" height="7" fill="#1F3A2B"/><rect x="74" y="102" width="21" height="7" fill="#1F3A2B"/></g></svg>
```

## 10. 아이템 (픽셀이 전용)
상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.
‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.
더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.

### 픽셀 왕관 · 착용(머리)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀 왕관" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="32" y="-3" width="7" height="7" fill="#1F3A2B"/><rect x="53" y="-3" width="14" height="14" fill="#1F3A2B"/><rect x="81" y="-3" width="7" height="7" fill="#1F3A2B"/><rect x="25" y="4" width="7" height="21" fill="#1F3A2B"/><rect x="32" y="4" width="7" height="7" fill="#F2C14E"/><rect x="39" y="4" width="7" height="7" fill="#1F3A2B"/><rect x="74" y="4" width="7" height="7" fill="#1F3A2B"/><rect x="81" y="4" width="7" height="7" fill="#F2C14E"/><rect x="88" y="4" width="7" height="21" fill="#1F3A2B"/><rect x="32" y="11" width="14" height="7" fill="#F2C14E"/><rect x="46" y="11" width="7" height="7" fill="#1F3A2B"/><rect x="53" y="11" width="14" height="7" fill="#F2C14E"/><rect x="67" y="11" width="7" height="7" fill="#1F3A2B"/><rect x="74" y="11" width="14" height="7" fill="#F2C14E"/><rect x="32" y="18" width="21" height="7" fill="#F2C14E"/><rect x="53" y="18" width="7" height="7" fill="#E4572E"/><rect x="60" y="18" width="28" height="7" fill="#F2C14E"/><rect x="25" y="25" width="70" height="7" fill="#1F3A2B"/></g></svg>
```

### 픽셀 스카프 · 착용(몸)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀 스카프" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="11" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="88" width="84" height="7" fill="#E4572E"/><rect x="102" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="95" width="28" height="7" fill="#1F3A2B"/><rect x="46" y="95" width="14" height="14" fill="#E4572E"/><rect x="60" y="95" width="42" height="7" fill="#1F3A2B"/></g></svg>
```

### 픽셀 사과 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀 사과" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="60" y="16" width="10" height="10" fill="#1F3A2B"/><rect x="70" y="16" width="10" height="10" fill="#3A7D44"/><rect x="50" y="26" width="10" height="10" fill="#1F3A2B"/><rect x="60" y="26" width="10" height="10" fill="#3A7D44"/><rect x="70" y="26" width="10" height="10" fill="#1F3A2B"/><rect x="30" y="36" width="60" height="10" fill="#1F3A2B"/><rect x="20" y="46" width="10" height="40" fill="#1F3A2B"/><rect x="30" y="46" width="20" height="10" fill="#E4572E"/><rect x="50" y="46" width="10" height="10" fill="#F8FFF0"/><rect x="60" y="46" width="30" height="10" fill="#E4572E"/><rect x="90" y="46" width="10" height="40" fill="#1F3A2B"/><rect x="30" y="56" width="10" height="10" fill="#E4572E"/><rect x="40" y="56" width="10" height="10" fill="#F8FFF0"/><rect x="50" y="56" width="40" height="10" fill="#E4572E"/><rect x="30" y="66" width="60" height="20" fill="#E4572E"/><rect x="30" y="86" width="10" height="10" fill="#1F3A2B"/><rect x="40" y="86" width="40" height="10" fill="#E4572E"/><rect x="80" y="86" width="10" height="10" fill="#1F3A2B"/><rect x="40" y="96" width="40" height="10" fill="#1F3A2B"/></g></svg>
```

### 픽셀 우유 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀 우유" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="40" y="12" width="40" height="10" fill="#1F3A2B"/><rect x="30" y="22" width="10" height="10" fill="#1F3A2B"/><rect x="40" y="22" width="40" height="10" fill="#F8FFF0"/><rect x="80" y="22" width="10" height="10" fill="#1F3A2B"/><rect x="20" y="32" width="80" height="10" fill="#1F3A2B"/><rect x="20" y="42" width="10" height="50" fill="#1F3A2B"/><rect x="30" y="42" width="60" height="10" fill="#F8FFF0"/><rect x="90" y="42" width="10" height="50" fill="#1F3A2B"/><rect x="30" y="52" width="10" height="30" fill="#F8FFF0"/><rect x="40" y="52" width="40" height="10" fill="#7EC8E3"/><rect x="80" y="52" width="10" height="30" fill="#F8FFF0"/><rect x="40" y="62" width="10" height="10" fill="#7EC8E3"/><rect x="50" y="62" width="20" height="10" fill="#F8FFF0"/><rect x="70" y="62" width="10" height="10" fill="#7EC8E3"/><rect x="40" y="72" width="40" height="10" fill="#7EC8E3"/><rect x="30" y="82" width="60" height="10" fill="#F8FFF0"/><rect x="20" y="92" width="80" height="10" fill="#1F3A2B"/></g></svg>
```

### 픽셀 보물상자 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀 보물상자" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="28" y="28" width="64" height="8" fill="#1F3A2B"/><rect x="20" y="36" width="8" height="8" fill="#1F3A2B"/><rect x="28" y="36" width="64" height="8" fill="#8A5A2B"/><rect x="92" y="36" width="8" height="8" fill="#1F3A2B"/><rect x="12" y="44" width="8" height="8" fill="#1F3A2B"/><rect x="20" y="44" width="24" height="8" fill="#8A5A2B"/><rect x="44" y="44" width="8" height="8" fill="#F2C14E"/><rect x="52" y="44" width="16" height="8" fill="#8A5A2B"/><rect x="68" y="44" width="8" height="8" fill="#F2C14E"/><rect x="76" y="44" width="24" height="8" fill="#8A5A2B"/><rect x="100" y="44" width="8" height="8" fill="#1F3A2B"/><rect x="12" y="52" width="40" height="8" fill="#1F3A2B"/><rect x="52" y="52" width="16" height="16" fill="#F2C14E"/><rect x="68" y="52" width="40" height="8" fill="#1F3A2B"/><rect x="12" y="60" width="8" height="24" fill="#1F3A2B"/><rect x="20" y="60" width="24" height="8" fill="#8A5A2B"/><rect x="44" y="60" width="8" height="8" fill="#1F3A2B"/><rect x="68" y="60" width="8" height="8" fill="#1F3A2B"/><rect x="76" y="60" width="24" height="8" fill="#8A5A2B"/><rect x="100" y="60" width="8" height="24" fill="#1F3A2B"/><rect x="20" y="68" width="32" height="8" fill="#8A5A2B"/><rect x="52" y="68" width="16" height="8" fill="#1F3A2B"/><rect x="68" y="68" width="32" height="8" fill="#8A5A2B"/><rect x="20" y="76" width="80" height="8" fill="#8A5A2B"/><rect x="12" y="84" width="96" height="8" fill="#1F3A2B"/></g></svg>
```

### 스테이지 깃발 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="스테이지 깃발" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="24" y="8" width="16" height="88" fill="#1F3A2B"/><rect x="40" y="16" width="40" height="8" fill="#E4572E"/><rect x="40" y="24" width="56" height="8" fill="#E4572E"/><rect x="40" y="32" width="72" height="8" fill="#E4572E"/><rect x="40" y="40" width="56" height="8" fill="#E4572E"/><rect x="40" y="48" width="40" height="8" fill="#E4572E"/><rect x="24" y="96" width="32" height="8" fill="#1F3A2B"/><rect x="24" y="104" width="48" height="8" fill="#1F3A2B"/></g></svg>
```

### 착용 예시 (캐릭터 + 착용 아이템 겹치기)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀이 착용 예시" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="102" y="11" width="7" height="7" fill="#F2C14E"/><rect x="32" y="18" width="56" height="7" fill="#1F3A2B"/><rect x="95" y="18" width="7" height="7" fill="#F2C14E"/><rect x="109" y="18" width="7" height="7" fill="#F2C14E"/><rect x="18" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="25" width="56" height="7" fill="#9BD67B"/><rect x="88" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="102" y="25" width="7" height="7" fill="#F2C14E"/><rect x="11" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="32" width="84" height="7" fill="#9BD67B"/><rect x="102" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="39" width="7" height="7" fill="#9BD67B"/><rect x="25" y="39" width="14" height="7" fill="#D9F5C4"/><rect x="39" y="39" width="63" height="7" fill="#9BD67B"/><rect x="4" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="46" width="14" height="7" fill="#9BD67B"/><rect x="25" y="46" width="7" height="7" fill="#D9F5C4"/><rect x="32" y="46" width="77" height="7" fill="#9BD67B"/><rect x="109" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="53" width="98" height="7" fill="#9BD67B"/><rect x="11" y="60" width="28" height="7" fill="#9BD67B"/><rect x="39" y="60" width="7" height="7" fill="#1F3A2B"/><rect x="46" y="60" width="28" height="7" fill="#9BD67B"/><rect x="74" y="60" width="7" height="7" fill="#1F3A2B"/><rect x="81" y="60" width="28" height="7" fill="#9BD67B"/><rect x="11" y="67" width="21" height="7" fill="#9BD67B"/><rect x="32" y="67" width="7" height="7" fill="#1F3A2B"/><rect x="39" y="67" width="7" height="7" fill="#9BD67B"/><rect x="46" y="67" width="7" height="14" fill="#1F3A2B"/><rect x="53" y="67" width="14" height="7" fill="#9BD67B"/><rect x="67" y="67" width="7" height="14" fill="#1F3A2B"/><rect x="74" y="67" width="7" height="7" fill="#9BD67B"/><rect x="81" y="67" width="7" height="7" fill="#1F3A2B"/><rect x="88" y="67" width="21" height="7" fill="#9BD67B"/><rect x="11" y="74" width="14" height="7" fill="#9BD67B"/><rect x="25" y="74" width="7" height="7" fill="#F59E9E"/><rect x="32" y="74" width="14" height="7" fill="#9BD67B"/><rect x="53" y="74" width="14" height="7" fill="#E4572E"/><rect x="74" y="74" width="14" height="7" fill="#9BD67B"/><rect x="88" y="74" width="7" height="7" fill="#F59E9E"/><rect x="95" y="74" width="14" height="7" fill="#9BD67B"/><rect x="11" y="81" width="42" height="7" fill="#9BD67B"/><rect x="53" y="81" width="14" height="7" fill="#1F3A2B"/><rect x="67" y="81" width="42" height="7" fill="#9BD67B"/><rect x="11" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="88" width="84" height="7" fill="#9BD67B"/><rect x="102" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="95" width="56" height="7" fill="#9BD67B"/><rect x="88" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="25" y="102" width="21" height="7" fill="#1F3A2B"/><rect x="53" y="102" width="14" height="7" fill="#1F3A2B"/><rect x="74" y="102" width="21" height="7" fill="#1F3A2B"/></g><g shape-rendering="crispEdges"><rect x="32" y="-3" width="7" height="7" fill="#1F3A2B"/><rect x="53" y="-3" width="14" height="14" fill="#1F3A2B"/><rect x="81" y="-3" width="7" height="7" fill="#1F3A2B"/><rect x="25" y="4" width="7" height="21" fill="#1F3A2B"/><rect x="32" y="4" width="7" height="7" fill="#F2C14E"/><rect x="39" y="4" width="7" height="7" fill="#1F3A2B"/><rect x="74" y="4" width="7" height="7" fill="#1F3A2B"/><rect x="81" y="4" width="7" height="7" fill="#F2C14E"/><rect x="88" y="4" width="7" height="21" fill="#1F3A2B"/><rect x="32" y="11" width="14" height="7" fill="#F2C14E"/><rect x="46" y="11" width="7" height="7" fill="#1F3A2B"/><rect x="53" y="11" width="14" height="7" fill="#F2C14E"/><rect x="67" y="11" width="7" height="7" fill="#1F3A2B"/><rect x="74" y="11" width="14" height="7" fill="#F2C14E"/><rect x="32" y="18" width="21" height="7" fill="#F2C14E"/><rect x="53" y="18" width="7" height="7" fill="#E4572E"/><rect x="60" y="18" width="28" height="7" fill="#F2C14E"/><rect x="25" y="25" width="70" height="7" fill="#1F3A2B"/></g><g shape-rendering="crispEdges"><rect x="11" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="88" width="84" height="7" fill="#E4572E"/><rect x="102" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="95" width="28" height="7" fill="#1F3A2B"/><rect x="46" y="95" width="14" height="14" fill="#E4572E"/><rect x="60" y="95" width="42" height="7" fill="#1F3A2B"/></g></svg>
```

## 11. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#E8F5C8; --card:#FFFBE8; --primary:#A8D85C; --primary-ink:#263D24; --primary-dark:#38572E;
  --secondary:#F5A4A8; --accent:#F6CD46; --ink:#263D24; --line:#38572E; --good:#62B84E; --bad:#E65B59;
  --r:0px; --bw:3px; --shadow:4px 4px 0 #38572E; --btn-shadow:4px 4px 0 #38572E;
  --fh:'Galmuri11', 'Gowun Dodum', sans-serif; --fb:'Galmuri11', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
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
.t-chip,.t-bubble,.t-choice{border-radius:0}.t-card,.t-btn,.t-choice,.t-chip,.t-bubble{border-color:#38572E}.t-btn{border-color:#38572E}.t-title{font-size:1.05em;line-height:1.4}.t-progress{border:3px solid #38572E;border-radius:0}.t-progress span{border-radius:0;background:repeating-linear-gradient(90deg,#A8D85C 0 10px,#8FC447 10px 12px)}.char svg{image-rendering:pixelated}
```

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class="decor d1" viewBox="0 0 120 40" shape-rendering="crispEdges"><g fill="#F6CD46" stroke="#38572E" stroke-width="2"><rect x="10" y="10" width="16" height="16"/><rect x="40" y="10" width="16" height="16"/><rect x="70" y="10" width="16" height="16"/></g></svg><svg class="decor d2" viewBox="0 0 120 40" shape-rendering="crispEdges"><g fill="#E65B59"><rect x="10" y="10" width="6" height="6"/><rect x="22" y="10" width="6" height="6"/><rect x="4" y="16" width="30" height="6"/><rect x="10" y="22" width="18" height="6"/><rect x="16" y="28" width="6" height="6"/></g></svg>
```
