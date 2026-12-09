# 디자인 레퍼런스: 숲속 판타지 모험

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/forest-fantasy.html

## 1. 콘셉트
오래된 양피지 지도 속에 펼쳐진 신비로운 숲속 왕국. 학생은 말랑과 함께 수학 퀘스트를 해결하고, 금화와 마법 아이템을 모으며 새로운 지역을 발견한다. 숲속 친구들과 함께 모험하며 왕국 곳곳에 숨겨진 수학의 비밀을 찾아간다.

## 대표 게임 형태: 보드게임·지도 탐험
사용자의 프롬프트가 이 테마의 게임 형태를 따르라고 하면 아래대로 만든다. ‘겉모습만 쓰기’라고 하면 이 절은 무시하고 색·글꼴·그림만 쓴다.
- 한 줄 소개: 양피지 지도 위 칸을 따라 이동하며 퀘스트를 풀고 보물을 찾는 보드게임
- 게임 방법:
  1. 지도 위 출발 칸에서 시작해 주사위를 굴리거나(1~3) 정답 수만큼 칸을 이동한다
  2. 도착한 칸의 종류에 따라 퀘스트 문제, 보물상자, 갈림길, 휴식이 나온다
  3. 퀘스트를 맞히면 금화와 앞으로 이동, 틀리면 그 칸에 머물며 힌트를 받는다
  4. 성에 도착하면 탐험 완료. 모둠은 차례대로 말을 움직이며 함께 할 수 있다
- 화면 구성:
  - 위: 금화, 지금 지역 이름, 남은 칸 수
  - 가운데: 칸이 구불구불 이어진 양피지 지도와 캐릭터 말(모둠이면 말 여러 개)
  - 아래: 주사위 버튼, 도착한 칸의 퀘스트 카드
- 수학 문제가 들어가는 자리: 칸에 도착하면 열리는 퀘스트 카드. 갈림길 칸은 두 문제 중 하나를 골라 쉬운 길·어려운 길 선택
- 규칙:
  - 칸 종류: 퀘스트(문제), 보물(보너스 문제), 갈림길, 쉼터(문제 없음)
  - 혼자 하기와 모둠(2~4명 차례대로) 모두 지원
  - 지도와 칸 수, 문제 목록은 교사가 바꾸기 쉽게
- 보상: 금화, 지역마다 깃발, 보물상자 속 꾸미기 아이템
- 아이템의 게임 속 쓰임: 금빛 왕관(꾸미기(머리)), 꽃잎 화관(꾸미기(머리)), 나뭇잎 망토(꾸미기(몸)), 빨간 사과(한 칸 더 이동), 회복 물약(틀린 퀘스트 한 번 다시 풀기), 보물 지도(다음 보물 칸 위치 보기(힌트)), 보물상자(보물 칸), 숲 버섯(쉼터 칸 표시), 금화 주머니(성에 도착하면 받는 보상)
- 게임용 그림 파일(투명 배경, 그대로 <img>로 사용. ‘빈칸’이 있는 그림은 그 위에 숫자·수식을 HTML 글자로 얹음):
  - 퀘스트 칸: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/game-tile-quest.webp
  - 보물 칸: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/game-tile-treasure.webp
  - 갈림길 칸: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/game-tile-fork.webp
  - 쉼터 칸: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/game-tile-rest.webp
  - 주사위: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/game-dice.webp
  - 갈림길 표지판: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/game-sign.webp
  - 보드 지도 배경(4:3, background-size:cover. 집에서 성까지 이어진 길 위에 칸을 놓음): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/game-bg.webp
- 잘 맞는 수업: 단원 전체 복습, 모둠 활동, 여러 유형을 골고루 섞은 연습

## 그림 파일 (가장 먼저 사용)
이 테마에는 그림 파일이 있다. 캐릭터·아이템·등장인물·배경은 아래 주소를 <img src="…">(배경은 CSS background)로 그대로 쓴다.
그림은 학생 기기가 인터넷으로 불러온다. 이미지를 불러오지 못하면(onerror) 아래 ‘SVG 예비 그림’으로 바꿔 보여 준다.
그림 파일이 없는 아이템이나 소품만 테마 분위기에 맞게 새로 그린다.

### 말랑 표정 (512×512, 투명 배경. 4장의 크기·위치가 같아서 src만 바꾸면 표정이 바뀜)
- 기본(basic): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/char-basic.webp
- 정답·기쁨(happy): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/char-happy.webp
- 오답·갸웃(confused): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/char-confused.webp
- 응원(cheer): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/char-cheer.webp

### 착용 레이어 (512×512, 투명 배경)
캐릭터 이미지와 같은 크기·같은 위치로 겹치면(부모 position:relative, 레이어 position:absolute; inset:0; width:100%) 착용한 모습이 된다.
‘앞 레이어’는 캐릭터 이미지 위(z-index 높게), ‘뒤 레이어’는 캐릭터 이미지 아래(z-index 낮게)에 깐다.
- 금빛 왕관 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/wear-1.webp
- 꽃잎 화관 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/wear-2.webp
- 나뭇잎 망토 (앞 레이어, 표정마다 다른 파일): 기본 https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/wear-3-basic.webp / 정답·기쁨 https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/wear-3-happy.webp / 오답·갸웃 https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/wear-3-confused.webp / 응원 https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/wear-3-cheer.webp
‘표정마다 다른 파일’인 레이어는 지금 보여 주는 캐릭터 표정과 같은 이름의 파일을 겹친다(손이 앞에 보이도록 표정별로 잘라 둠).
착용 레이어가 없는 착용 아이템은 아이콘으로 표시하고, 착용 상태는 ‘꾸민 모습’ 이미지로 보여 준다.

### 꾸민 모습: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/dressed.webp

### 아이템 아이콘 (정사각형, 투명 배경)
- 금빛 왕관 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/item-1.webp
- 꽃잎 화관 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/item-2.webp
- 나뭇잎 망토 · 착용(몸) · 게임 속 쓰임: 꾸미기(몸): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/item-3.webp
- 빨간 사과 · 먹이 · 게임 속 쓰임: 한 칸 더 이동: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/item-4.webp
- 회복 물약 · 먹이 · 게임 속 쓰임: 틀린 퀘스트 한 번 다시 풀기: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/item-5.webp
- 보물 지도 · 능력 · 게임 속 쓰임: 다음 보물 칸 위치 보기(힌트): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/item-6.webp
- 보물상자 · 소품 · 게임 속 쓰임: 보물 칸: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/item-7.webp
- 숲 버섯 · 소품 · 게임 속 쓰임: 쉼터 칸 표시: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/item-8.webp
- 금화 주머니 · 보상 · 게임 속 쓰임: 성에 도착하면 받는 보상: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/item-9.webp

### 등장인물 (정사각형, 투명 배경)
- 포롱(친구(버섯 요정)) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/friend-1-basic.webp
- 포롱(친구(버섯 요정)) 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/friend-1-happy.webp
- 단풍(친구(아기 여우)) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/friend-2-basic.webp
- 단풍(친구(아기 여우)) 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/friend-2-happy.webp

### 배경 (4:3, 가운데가 비어 있음. background-size: cover): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/scene.webp

### 사용 예
```html
<div class="hero" style="position:relative;width:200px;aspect-ratio:1">
  <img id="heroFace" src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/char-basic.webp" alt="말랑" style="position:relative;z-index:1;width:100%">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/wear-1.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/wear-2.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/forest-fantasy/wear-3-basic.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
</div>
```

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 따뜻한 양피지 `#F5E8CA`
- 카드: 밝은 크림색 `#FFF9EB`
- 주색: 숲속 초록 `#5A9865`
- 보조: 말랑 민트 `#A4DFC0`
- 강조: 보물 금색 `#E9B84D`
- 글자: 짙은 숲색 `#293D2B`
- 선: 진한 나뭇잎색 `#355B43`
- 정답: 새싹 초록 `#65B76D`
- 오답: 단풍 적갈색 `#C76A55`

## 3. 글꼴
- 제목: Gowun Batang / 본문: Gowun Dodum
- 불러오기: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=Gowun+Dodum&display=swap">`

## 4. 모양 규칙
- 모서리 둥글기 12px, 테두리 2px, 카드 그림자 `0 4px 0 #E3D3AE`, 버튼 그림자 `0 4px 0 #355B43`
- 배경: `background-color:#F5E8CA;background-image:radial-gradient(ellipse at 30% 20%, rgba(255,255,255,.55), transparent 60%),radial-gradient(ellipse at 80% 90%, rgba(201,168,110,.18), transparent 55%);`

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

## 9. 캐릭터: 말랑 — SVG 예비 그림
머리 위에 초록색 새싹 잎 두 장이 돋아 있고, 반짝이는 하이라이트와 까만 점 눈, 복숭아빛 볼을 가진 통통한 민트색 물방울 슬라임.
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

## 10. 아이템 (말랑 전용)
상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.
‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.
더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.

### 금빛 왕관 · 착용(머리)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="금빛 왕관" xmlns="http://www.w3.org/2000/svg"><path d="M42 50 L40 30 L50 40 L60 26 L70 40 L80 30 L78 50 Z" fill="#E0A526" stroke="#3B2F25" stroke-width="2.5" stroke-linejoin="round"/><circle cx="60" cy="42" r="3.5" fill="#C8553D"/><circle cx="48" cy="45" r="2.5" fill="#6CC28B"/><circle cx="72" cy="45" r="2.5" fill="#6CC28B"/></svg>
```

### 나뭇잎 망토 · 착용(몸)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="나뭇잎 망토" xmlns="http://www.w3.org/2000/svg"><path d="M30 92 Q60 104 90 92 L94 104 Q60 116 26 104Z" fill="#6CC28B" stroke="#3B2F25" stroke-width="2.5" stroke-linejoin="round"/><path d="M40 100 q4 -6 8 0 M56 103 q4 -6 8 0 M72 100 q4 -6 8 0" stroke="#3E8E5E" stroke-width="2" fill="none"/><circle cx="60" cy="98" r="4.5" fill="#E0A526" stroke="#3B2F25" stroke-width="2"/></svg>
```

### 빨간 사과 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="빨간 사과" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><path d="M60 40 C40 26 22 44 28 70 C34 96 50 104 60 98 C70 104 86 96 92 70 C98 44 80 26 60 40Z" fill="#D0614A" stroke="#3B2F25" stroke-width="3" stroke-linejoin="round"/><path d="M60 40 Q58 28 64 18" stroke="#3B2F25" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M64 26 Q78 16 84 26 Q74 34 64 26Z" fill="#6CC28B" stroke="#3B2F25" stroke-width="2"/><ellipse cx="42" cy="56" rx="5" ry="9" fill="#fff" opacity=".45"/></svg>
```

### 회복 물약 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="회복 물약" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><path d="M50 30 H70 V48 Q90 58 88 80 Q86 104 60 104 Q34 104 32 80 Q30 58 50 48Z" fill="#FFFBF0" stroke="#3B2F25" stroke-width="3" stroke-linejoin="round"/><path d="M35 74 Q60 66 85 74 Q86 102 60 102 Q34 102 35 74Z" fill="#7DD3A8"/><rect x="47" y="20" width="26" height="12" rx="4" fill="#C8A06A" stroke="#3B2F25" stroke-width="2.5"/><circle cx="50" cy="84" r="3" fill="#fff" opacity=".8"/><circle cx="66" cy="90" r="2" fill="#fff" opacity=".8"/></svg>
```

### 보물상자 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="보물상자" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><rect x="24" y="56" width="72" height="46" rx="6" fill="#B07A47" stroke="#3B2F25" stroke-width="3"/><path d="M24 58 Q24 32 60 32 Q96 32 96 58Z" fill="#C98D55" stroke="#3B2F25" stroke-width="3" stroke-linejoin="round"/><path d="M24 58 H96" stroke="#3B2F25" stroke-width="3"/><rect x="38" y="32" width="8" height="70" fill="#E0A526" stroke="#3B2F25" stroke-width="2"/><rect x="74" y="32" width="8" height="70" fill="#E0A526" stroke="#3B2F25" stroke-width="2"/><rect x="53" y="52" width="14" height="16" rx="3" fill="#E0A526" stroke="#3B2F25" stroke-width="2.5"/></svg>
```

### 숲 버섯 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="숲 버섯" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><path d="M48 70 Q46 92 44 104 H76 Q74 92 72 70Z" fill="#FFFBF0" stroke="#3B2F25" stroke-width="3" stroke-linejoin="round"/><path d="M20 72 Q20 30 60 28 Q100 30 100 72 Q60 80 20 72Z" fill="#C8553D" stroke="#3B2F25" stroke-width="3" stroke-linejoin="round"/><circle cx="40" cy="54" r="6" fill="#FFFBF0"/><circle cx="64" cy="44" r="7" fill="#FFFBF0"/><circle cx="84" cy="60" r="5" fill="#FFFBF0"/></svg>
```

### 착용 예시 (캐릭터 + 착용 아이템 겹치기)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="말랑 착용 예시" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="110" rx="36" ry="5" fill="#000" opacity=".09"/><path d="M60 30 C80 44 100 62 100 84 C100 102 84 108 60 108 C36 108 20 102 20 84 C20 62 40 44 60 30Z" fill="#B8EBC8" stroke="#3E8E5E" stroke-width="3"/><path d="M60 30 C60 20 64 12 72 8" stroke="#3E8E5E" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M72 8 C84 6 90 14 86 20 C78 22 72 16 72 8Z" fill="#6CC28B" stroke="#3E8E5E" stroke-width="2.5"/><path d="M64 16 C56 8 46 10 46 17 C52 22 60 20 64 16Z" fill="#8ED8A6" stroke="#3E8E5E" stroke-width="2.5"/><ellipse cx="42" cy="66" rx="7" ry="10" transform="rotate(25 42 66)" fill="#fff" opacity=".65"/><ellipse cx="40.0" cy="87.0" rx="6.0" ry="3.6" fill="#F59E9E" opacity=".75"/><ellipse cx="80.0" cy="87.0" rx="6.0" ry="3.6" fill="#F59E9E" opacity=".75"/><path d="M42.0 81.5 Q47.0 75.0 52.0 81.5" fill="none" stroke="#2E3B2F" stroke-width="3.0" stroke-linecap="round"/><path d="M68.0 81.5 Q73.0 75.0 78.0 81.5" fill="none" stroke="#2E3B2F" stroke-width="3.0" stroke-linecap="round"/><path d="M53.0 87.0 Q60.0 99.0 67.0 87.0 Z" fill="#2E3B2F"/><ellipse cx="60.0" cy="92.5" rx="3.6" ry="2.2" fill="#E8616F"/><path d="M98 11 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#E0A526"/><path d="M18 24 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#E0A526"/><path d="M42 50 L40 30 L50 40 L60 26 L70 40 L80 30 L78 50 Z" fill="#E0A526" stroke="#3B2F25" stroke-width="2.5" stroke-linejoin="round"/><circle cx="60" cy="42" r="3.5" fill="#C8553D"/><circle cx="48" cy="45" r="2.5" fill="#6CC28B"/><circle cx="72" cy="45" r="2.5" fill="#6CC28B"/><path d="M30 92 Q60 104 90 92 L94 104 Q60 116 26 104Z" fill="#6CC28B" stroke="#3B2F25" stroke-width="2.5" stroke-linejoin="round"/><path d="M40 100 q4 -6 8 0 M56 103 q4 -6 8 0 M72 100 q4 -6 8 0" stroke="#3E8E5E" stroke-width="2" fill="none"/><circle cx="60" cy="98" r="4.5" fill="#E0A526" stroke="#3B2F25" stroke-width="2"/></svg>
```

## 11. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#F5E8CA; --card:#FFF9EB; --primary:#5A9865; --primary-ink:#FFFFFF; --primary-dark:#355B43;
  --secondary:#A4DFC0; --accent:#E9B84D; --ink:#293D2B; --line:#355B43; --good:#65B76D; --bad:#C76A55;
  --r:12px; --bw:2px; --shadow:0 4px 0 #E3D3AE; --btn-shadow:0 4px 0 #355B43;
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

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class="decor d1" viewBox="0 0 120 80"><path d="M10 70 L30 30 L50 70Z" fill="#6E9E72"/><path d="M40 70 L64 18 L88 70Z" fill="#4E8A5E"/><path d="M78 70 L96 38 L114 70Z" fill="#7DAE7F"/><rect x="60" y="60" width="8" height="12" fill="#8A6A4A"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M10 30 Q40 10 60 26 T110 18" fill="none" stroke="#C8553D" stroke-width="2.5" stroke-dasharray="6 6"/><path d="M104 10 l8 8 m0 -8 l-8 8" stroke="#C8553D" stroke-width="3" stroke-linecap="round"/></svg>
```
