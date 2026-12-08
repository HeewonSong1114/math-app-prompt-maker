# 디자인 레퍼런스: 포근 동물 마을

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/animal-village.html

## 1. 콘셉트
작은 동물 마을을 여행하며 문제를 풀면 마을이 하나씩 밝아지는 세계. 모든 것이 말랑하고 둥글며, 따뜻한 크림색 바탕에 딸기우유·민트·꿀색이 포인트가 된다.

## 대표 게임 형태: 키우기·꾸미기
사용자의 프롬프트가 이 테마의 게임 형태를 따르라고 하면 아래대로 만든다. ‘겉모습만 쓰기’라고 하면 이 절은 무시하고 색·글꼴·그림만 쓴다.
- 한 줄 소개: 문제를 풀어 코인을 모으고, 먹이와 옷으로 캐릭터를 키우며 마을을 꾸미는 게임
- 게임 방법:
  1. 문제를 풀어 코인과 경험치를 얻는다
  2. 코인으로 상점에서 먹이·옷·소품을 산다
  3. 먹이를 주고 옷을 입히면 표정이 바뀌고 레벨이 오른다
  4. 레벨이 오를 때마다 마을이 한 곳씩 밝아진다
- 화면 구성:
  - 위: 레벨·경험치 막대·코인
  - 가운데: 마을 배경 위의 캐릭터(입힌 옷 그대로)와 놓은 소품
  - 아래: 고정 탭(캐릭터 / 미션 / 상점 / 꾸미기)
- 수학 문제가 들어가는 자리: 미션 탭의 문제 카드. 한 번에 한 문제씩, 풀면 코인이 캐릭터 쪽으로 날아간다
- 규칙:
  - 정답: 코인과 경험치를 얻고 캐릭터가 기뻐한다
  - 오답: 잃는 것 없이 힌트와 함께 다시 풀 수 있다
  - 오래 쉬어도 벌칙 없이 이어 하기
- 보상: 코인, 레벨업, 새 옷·소품 해금, 마을 건물이 하나씩 밝아짐
- 아이템의 게임 속 쓰임: 꽃 머리핀(머리에 다는 꾸미기 아이템), 밀짚모자(머리에 쓰는 꾸미기 아이템), 민트 스카프(몸에 두르는 꾸미기 아이템), 아기 당근(먹이: 주면 기뻐하고 경험치 조금), 딸기우유(먹이: 주면 경험치 조금), 네잎클로버(힌트 1회), 버섯 집(마을에 놓는 소품), 꽃 화분(마을에 놓는 소품), 도토리 배지(단원을 마치면 받는 보상)
- 잘 맞는 수업: 장기간 복습, 개별 맞춤 연습, 수업 외 시간 활용

## 그림 파일 (가장 먼저 사용)
이 테마에는 그림 파일이 있다. 캐릭터·아이템·등장인물·배경은 아래 주소를 <img src="…">(배경은 CSS background)로 그대로 쓴다.
그림은 학생 기기가 인터넷으로 불러온다. 이미지를 불러오지 못하면(onerror) 아래 ‘SVG 예비 그림’으로 바꿔 보여 준다.
그림 파일이 없는 아이템이나 소품만 테마 분위기에 맞게 새로 그린다.

### 몽글이 표정 (512×512, 투명 배경. 4장의 크기·위치가 같아서 src만 바꾸면 표정이 바뀜)
- 기본(basic): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/char-basic.webp
- 정답·기쁨(happy): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/char-happy.webp
- 오답·갸웃(confused): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/char-confused.webp
- 응원(cheer): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/char-cheer.webp

### 착용 레이어 (512×512, 투명 배경)
캐릭터 이미지와 같은 크기·같은 위치로 겹치면(부모 position:relative, 레이어 position:absolute; inset:0; width:100%) 착용한 모습이 된다.
‘앞 레이어’는 캐릭터 이미지 위(z-index 높게), ‘뒤 레이어’는 캐릭터 이미지 아래(z-index 낮게)에 깐다.
- 꽃 머리핀 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/wear-1.webp
- 밀짚모자 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/wear-2.webp
착용 레이어가 없는 착용 아이템은 아이콘으로 표시하고, 착용 상태는 ‘꾸민 모습’ 이미지로 보여 준다.

### 꾸민 모습: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/dressed.webp

### 아이템 아이콘 (정사각형, 투명 배경)
- 꽃 머리핀 · 착용(머리) · 게임 속 쓰임: 머리에 다는 꾸미기 아이템: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/item-1.webp
- 밀짚모자 · 착용(머리) · 게임 속 쓰임: 머리에 쓰는 꾸미기 아이템: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/item-2.webp
- 민트 스카프 · 착용(몸) · 게임 속 쓰임: 몸에 두르는 꾸미기 아이템: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/item-3.webp
- 아기 당근 · 먹이 · 게임 속 쓰임: 먹이: 주면 기뻐하고 경험치 조금: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/item-4.webp
- 딸기우유 · 먹이 · 게임 속 쓰임: 먹이: 주면 경험치 조금: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/item-5.webp
- 네잎클로버 · 능력 · 게임 속 쓰임: 힌트 1회: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/item-6.webp
- 버섯 집 · 소품 · 게임 속 쓰임: 마을에 놓는 소품: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/item-7.webp
- 꽃 화분 · 소품 · 게임 속 쓰임: 마을에 놓는 소품: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/item-8.webp
- 도토리 배지 · 보상 · 게임 속 쓰임: 단원을 마치면 받는 보상: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/item-9.webp

### 등장인물 (정사각형, 투명 배경)
- 다람쥐 친구(친구) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/friend-1-basic.webp
- 다람쥐 친구(친구) 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/friend-1-happy.webp
- 아기 곰 친구(친구) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/friend-2-basic.webp
- 아기 곰 친구(친구) 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/friend-2-happy.webp

### 배경 (4:3, 가운데가 비어 있음. background-size: cover): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/scene.webp

### 사용 예
```html
<div class="hero" style="position:relative;width:200px;aspect-ratio:1">
  <img id="heroFace" src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/char-basic.webp" alt="몽글이" style="position:relative;z-index:1;width:100%">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/wear-1.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/animal-village/wear-2.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
</div>
```

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 크림 `#FFF7EC`
- 카드: 화이트 `#FFFFFF`
- 주색: 딸기우유 `#FF8FAB`
- 보조: 민트 `#7CC6B8`
- 강조: 꿀 `#FFC94D`
- 글자: 코코아 `#4A3B3B`
- 선: 살구 테두리 `#F2D9C9`
- 정답: 새싹 `#5DBB8A`
- 오답: 산호 `#F28B82`

## 3. 글꼴
- 제목: Jua / 본문: Gowun Dodum
- 불러오기: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Dodum&display=swap">`

## 4. 모양 규칙
- 모서리 둥글기 22px, 테두리 2px, 카드 그림자 `0 6px 0 #F1D9C8`, 버튼 그림자 `0 5px 0 #E06A8A`
- 배경: `background-color:#FFF7EC;background-image:radial-gradient(#F6E3D3 1.6px, transparent 1.7px);background-size:22px 22px;`

## 5. 꼭 지킬 것
- 모서리는 20px 이상으로 둥글게
- 카드 아래에 살구색 ‘두께감’ 그림자(0 6px 0)
- 배경에 작은 점무늬와 구름·풀잎 장식

## 6. 피할 것
- 어두운 배경, 회색 기본 버튼
- 날카로운 모서리, 얇은 1px 선만 쓰기
- 캐릭터를 이모지로 대신하기

## 7. 세계관 표현 (일반 표현 → 이 테마에서)
- 점수 → 별
- 단계·레벨 → 마을
- 시작하기 → 여행 떠나기
- 다음 문제 → 다음 집으로
- 정답 → 딩동! 맞았어요
- 오답 → 다시 해 볼까?
- 결과 화면 → 오늘의 마을 일기

## 8. 움직임
- 캐릭터는 평소 3초 주기로 위아래 4px 둥실(float)
- 정답이면 캐릭터가 통통 2번 튀고(bounce) 별이 점수판으로 날아감
- 오답이면 캐릭터가 고개를 좌우로 갸웃(tilt), 화면은 흔들지 않음
- 버튼은 누르면 4px 아래로 쏙 들어감

## 9. 캐릭터: 몽글이 — SVG 예비 그림
분홍빛 토끼 젤리. 긴 귀 두 개, 반질반질 윤기 나는 통통한 몸, 까만 점 눈, 분홍 볼터치. 진한 코코아색 외곽선.
아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).

### 기본 (basic)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="몽글이 기본" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="110" rx="30" ry="5" fill="#000" opacity=".08"/><ellipse cx="42" cy="30" rx="10" ry="24" transform="rotate(-12 42 30)" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="78" cy="30" rx="10" ry="24" transform="rotate(12 78 30)" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="42" cy="32" rx="4.5" ry="15" transform="rotate(-12 42 32)" fill="#FFB3C6"/><ellipse cx="78" cy="32" rx="4.5" ry="15" transform="rotate(12 78 32)" fill="#FFB3C6"/><path d="M22 76 C22 48 40 40 60 40 C80 40 98 48 98 76 C98 98 82 106 60 106 C38 106 22 98 22 76Z" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="44" cy="54" rx="8" ry="5" fill="#fff" opacity=".7"/><ellipse cx="40.0" cy="79.0" rx="6.0" ry="3.6" fill="#FF9EB5" opacity=".75"/><ellipse cx="80.0" cy="79.0" rx="6.0" ry="3.6" fill="#FF9EB5" opacity=".75"/><circle cx="47.0" cy="72.0" r="4.2" fill="#4A3B3B"/><circle cx="48.4" cy="70.6" r="1.3" fill="#fff"/><circle cx="73.0" cy="72.0" r="4.2" fill="#4A3B3B"/><circle cx="74.4" cy="70.6" r="1.3" fill="#fff"/><path d="M55.0 80.0 Q60.0 85.0 65.0 80.0" stroke="#4A3B3B" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
```

### 정답·기쁨 (happy)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="몽글이 정답·기쁨" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="110" rx="30" ry="5" fill="#000" opacity=".08"/><ellipse cx="42" cy="30" rx="10" ry="24" transform="rotate(-12 42 30)" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="78" cy="30" rx="10" ry="24" transform="rotate(12 78 30)" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="42" cy="32" rx="4.5" ry="15" transform="rotate(-12 42 32)" fill="#FFB3C6"/><ellipse cx="78" cy="32" rx="4.5" ry="15" transform="rotate(12 78 32)" fill="#FFB3C6"/><path d="M22 76 C22 48 40 40 60 40 C80 40 98 48 98 76 C98 98 82 106 60 106 C38 106 22 98 22 76Z" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="44" cy="54" rx="8" ry="5" fill="#fff" opacity=".7"/><ellipse cx="40.0" cy="79.0" rx="6.0" ry="3.6" fill="#FF9EB5" opacity=".75"/><ellipse cx="80.0" cy="79.0" rx="6.0" ry="3.6" fill="#FF9EB5" opacity=".75"/><path d="M42.0 73.5 Q47.0 67.0 52.0 73.5" fill="none" stroke="#4A3B3B" stroke-width="3.0" stroke-linecap="round"/><path d="M68.0 73.5 Q73.0 67.0 78.0 73.5" fill="none" stroke="#4A3B3B" stroke-width="3.0" stroke-linecap="round"/><path d="M53.0 79.0 Q60.0 91.0 67.0 79.0 Z" fill="#4A3B3B"/><ellipse cx="60.0" cy="84.5" rx="3.6" ry="2.2" fill="#E8616F"/><path d="M98 11 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#FFC94D"/><path d="M18 24 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#FFC94D"/></svg>
```

### 오답·갸웃 (confused)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="몽글이 오답·갸웃" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="110" rx="30" ry="5" fill="#000" opacity=".08"/><ellipse cx="42" cy="30" rx="10" ry="24" transform="rotate(-12 42 30)" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="78" cy="30" rx="10" ry="24" transform="rotate(12 78 30)" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="42" cy="32" rx="4.5" ry="15" transform="rotate(-12 42 32)" fill="#FFB3C6"/><ellipse cx="78" cy="32" rx="4.5" ry="15" transform="rotate(12 78 32)" fill="#FFB3C6"/><path d="M22 76 C22 48 40 40 60 40 C80 40 98 48 98 76 C98 98 82 106 60 106 C38 106 22 98 22 76Z" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="44" cy="54" rx="8" ry="5" fill="#fff" opacity=".7"/><ellipse cx="40.0" cy="79.0" rx="6.0" ry="3.6" fill="#FF9EB5" opacity=".75"/><ellipse cx="80.0" cy="79.0" rx="6.0" ry="3.6" fill="#FF9EB5" opacity=".75"/><circle cx="47.0" cy="72.0" r="4.2" fill="#4A3B3B"/><circle cx="48.4" cy="70.6" r="1.3" fill="#fff"/><circle cx="73.0" cy="73.0" r="3.2" fill="#4A3B3B"/><circle cx="74.4" cy="71.6" r="1.3" fill="#fff"/><path d="M53.0 83.0 q3.0 -3.5 6.0 0 t6.0 0" stroke="#4A3B3B" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/><text x="98" y="26" font-family="sans-serif" font-weight="700" font-size="24" fill="#4A3B3B" text-anchor="middle">?</text><path d="M92 38 q-4 7 0 9 q4 -2 0 -9z" fill="#9BD4F5"/></svg>
```

### 응원 (cheer)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="몽글이 응원" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="110" rx="30" ry="5" fill="#000" opacity=".08"/><ellipse cx="42" cy="30" rx="10" ry="24" transform="rotate(-12 42 30)" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="78" cy="30" rx="10" ry="24" transform="rotate(12 78 30)" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="42" cy="32" rx="4.5" ry="15" transform="rotate(-12 42 32)" fill="#FFB3C6"/><ellipse cx="78" cy="32" rx="4.5" ry="15" transform="rotate(12 78 32)" fill="#FFB3C6"/><path d="M22 76 C22 48 40 40 60 40 C80 40 98 48 98 76 C98 98 82 106 60 106 C38 106 22 98 22 76Z" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="44" cy="54" rx="8" ry="5" fill="#fff" opacity=".7"/><ellipse cx="40.0" cy="79.0" rx="6.0" ry="3.6" fill="#FF9EB5" opacity=".75"/><ellipse cx="80.0" cy="79.0" rx="6.0" ry="3.6" fill="#FF9EB5" opacity=".75"/><path d="M42.0 73.5 Q47.0 67.0 52.0 73.5" fill="none" stroke="#4A3B3B" stroke-width="3.0" stroke-linecap="round"/><circle cx="73.0" cy="72.0" r="4.2" fill="#4A3B3B"/><circle cx="74.4" cy="70.6" r="1.3" fill="#fff"/><path d="M53.0 79.0 Q60.0 88.0 67.0 79.0" stroke="#4A3B3B" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M98 28 c-6 -6 -14 0 -7 7 l7 7 7 -7 c7 -7 -1 -13 -7 -7z" fill="#FF6B8B"/></svg>
```

## 10. 아이템 (몽글이 전용)
상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.
‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.
더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.

### 꽃 머리핀 · 착용(머리)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="꽃 머리핀" xmlns="http://www.w3.org/2000/svg"><circle cx="43.0" cy="40.0" r="5.2" fill="#FFFFFF" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="49.7" cy="44.8" r="5.2" fill="#FFFFFF" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="47.1" cy="52.7" r="5.2" fill="#FFFFFF" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="38.9" cy="52.7" r="5.2" fill="#FFFFFF" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="36.3" cy="44.8" r="5.2" fill="#FFFFFF" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="43" cy="47" r="4.2" fill="#FFC94D" stroke="#6B4F4F" stroke-width="1.8"/><path d="M50 52 l6 -2" stroke="#7CC6B8" stroke-width="3" stroke-linecap="round"/></svg>
```

### 민트 스카프 · 착용(몸)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="민트 스카프" xmlns="http://www.w3.org/2000/svg"><path d="M28 88 Q60 100 92 88 L93 97 Q60 110 27 97Z" fill="#7CC6B8" stroke="#6B4F4F" stroke-width="2.5" stroke-linejoin="round"/><path d="M74 96 l-4 16 9 -3 3 -12z" fill="#7CC6B8" stroke="#6B4F4F" stroke-width="2.5" stroke-linejoin="round"/><path d="M34 92 h6 M46 96 h6 M58 98 h6 M70 96 h6" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/></svg>
```

### 아기 당근 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="아기 당근" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><path d="M60 104 L42 46 Q60 36 78 46 Z" fill="#FF9F43" stroke="#6B4F4F" stroke-width="3" stroke-linejoin="round"/><path d="M50 60 h8 M54 74 h7 M57 88 h5" stroke="#E57E25" stroke-width="2.5" stroke-linecap="round"/><path d="M60 42 Q52 20 44 18 Q56 24 60 40 Q62 16 70 12 Q66 28 62 42 Q72 26 82 24 Q72 34 64 44Z" fill="#7CC6B8" stroke="#6B4F4F" stroke-width="2.5" stroke-linejoin="round"/></svg>
```

### 딸기우유 · 먹이
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="딸기우유" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><path d="M38 40 L60 24 L82 40 L82 104 L38 104Z" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3" stroke-linejoin="round"/><path d="M38 40 L82 40" stroke="#6B4F4F" stroke-width="3"/><path d="M60 24 L60 40" stroke="#6B4F4F" stroke-width="2"/><rect x="44" y="54" width="32" height="30" rx="8" fill="#FF8FAB"/><path d="M60 64 c-5 -6 -12 0 -6 6 l6 6 6 -6 c6 -6 -1 -12 -6 -6z" fill="#fff"/><path d="M70 24 L76 6" stroke="#6B4F4F" stroke-width="3" stroke-linecap="round"/></svg>
```

### 버섯 집 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="버섯 집" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><rect x="40" y="58" width="40" height="46" rx="8" fill="#FFF7EC" stroke="#6B4F4F" stroke-width="3"/><rect x="54" y="78" width="13" height="26" rx="6" fill="#F2D9C9" stroke="#6B4F4F" stroke-width="2.5"/><circle cx="49" cy="70" r="5" fill="#BDE6F0" stroke="#6B4F4F" stroke-width="2"/><path d="M18 62 Q22 22 60 18 Q98 22 102 62 Z" fill="#FF8FAB" stroke="#6B4F4F" stroke-width="3" stroke-linejoin="round"/><circle cx="42" cy="40" r="6" fill="#fff"/><circle cx="72" cy="32" r="5" fill="#fff"/><circle cx="84" cy="50" r="4" fill="#fff"/></svg>
```

### 꽃 화분 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="꽃 화분" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="108" rx="30" ry="5" fill="#000" opacity=".08"/><path d="M36 72 H84 L78 104 H42Z" fill="#F2B38B" stroke="#6B4F4F" stroke-width="3" stroke-linejoin="round"/><rect x="32" y="66" width="56" height="10" rx="4" fill="#E89C70" stroke="#6B4F4F" stroke-width="3"/><path d="M60 66 V40 M48 66 Q46 52 40 46 M72 66 Q74 52 80 46" stroke="#5DBB8A" stroke-width="3" fill="none"/><circle cx="60.0" cy="27.0" r="5.2" fill="#FF8FAB" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="66.7" cy="31.8" r="5.2" fill="#FF8FAB" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="64.1" cy="39.7" r="5.2" fill="#FF8FAB" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="55.9" cy="39.7" r="5.2" fill="#FF8FAB" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="53.3" cy="31.8" r="5.2" fill="#FF8FAB" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="60" cy="34" r="4.2" fill="#FFC94D" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="38.0" cy="38.5" r="4.1" fill="#FFC94D" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="43.2" cy="42.3" r="4.1" fill="#FFC94D" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="41.2" cy="48.4" r="4.1" fill="#FFC94D" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="34.8" cy="48.4" r="4.1" fill="#FFC94D" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="32.8" cy="42.3" r="4.1" fill="#FFC94D" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="38" cy="44" r="3.3" fill="#fff" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="82.0" cy="38.5" r="4.1" fill="#B9E3D9" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="87.2" cy="42.3" r="4.1" fill="#B9E3D9" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="85.2" cy="48.4" r="4.1" fill="#B9E3D9" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="78.8" cy="48.4" r="4.1" fill="#B9E3D9" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="76.8" cy="42.3" r="4.1" fill="#B9E3D9" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="82" cy="44" r="3.3" fill="#FFC94D" stroke="#6B4F4F" stroke-width="1.8"/></svg>
```

### 착용 예시 (캐릭터 + 착용 아이템 겹치기)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="몽글이 착용 예시" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="110" rx="30" ry="5" fill="#000" opacity=".08"/><ellipse cx="42" cy="30" rx="10" ry="24" transform="rotate(-12 42 30)" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="78" cy="30" rx="10" ry="24" transform="rotate(12 78 30)" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="42" cy="32" rx="4.5" ry="15" transform="rotate(-12 42 32)" fill="#FFB3C6"/><ellipse cx="78" cy="32" rx="4.5" ry="15" transform="rotate(12 78 32)" fill="#FFB3C6"/><path d="M22 76 C22 48 40 40 60 40 C80 40 98 48 98 76 C98 98 82 106 60 106 C38 106 22 98 22 76Z" fill="#FFE0E8" stroke="#6B4F4F" stroke-width="3"/><ellipse cx="44" cy="54" rx="8" ry="5" fill="#fff" opacity=".7"/><ellipse cx="40.0" cy="79.0" rx="6.0" ry="3.6" fill="#FF9EB5" opacity=".75"/><ellipse cx="80.0" cy="79.0" rx="6.0" ry="3.6" fill="#FF9EB5" opacity=".75"/><path d="M42.0 73.5 Q47.0 67.0 52.0 73.5" fill="none" stroke="#4A3B3B" stroke-width="3.0" stroke-linecap="round"/><path d="M68.0 73.5 Q73.0 67.0 78.0 73.5" fill="none" stroke="#4A3B3B" stroke-width="3.0" stroke-linecap="round"/><path d="M53.0 79.0 Q60.0 91.0 67.0 79.0 Z" fill="#4A3B3B"/><ellipse cx="60.0" cy="84.5" rx="3.6" ry="2.2" fill="#E8616F"/><path d="M98 11 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#FFC94D"/><path d="M18 24 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#FFC94D"/><circle cx="43.0" cy="40.0" r="5.2" fill="#FFFFFF" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="49.7" cy="44.8" r="5.2" fill="#FFFFFF" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="47.1" cy="52.7" r="5.2" fill="#FFFFFF" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="38.9" cy="52.7" r="5.2" fill="#FFFFFF" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="36.3" cy="44.8" r="5.2" fill="#FFFFFF" stroke="#6B4F4F" stroke-width="1.8"/><circle cx="43" cy="47" r="4.2" fill="#FFC94D" stroke="#6B4F4F" stroke-width="1.8"/><path d="M50 52 l6 -2" stroke="#7CC6B8" stroke-width="3" stroke-linecap="round"/><path d="M28 88 Q60 100 92 88 L93 97 Q60 110 27 97Z" fill="#7CC6B8" stroke="#6B4F4F" stroke-width="2.5" stroke-linejoin="round"/><path d="M74 96 l-4 16 9 -3 3 -12z" fill="#7CC6B8" stroke="#6B4F4F" stroke-width="2.5" stroke-linejoin="round"/><path d="M34 92 h6 M46 96 h6 M58 98 h6 M70 96 h6" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/></svg>
```

## 11. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#FFF7EC; --card:#FFFFFF; --primary:#FF8FAB; --primary-ink:#FFFFFF; --primary-dark:#E86F8E;
  --secondary:#7CC6B8; --accent:#FFC94D; --ink:#4A3B3B; --line:#F2D9C9; --good:#5DBB8A; --bad:#F28B82;
  --r:22px; --bw:2px; --shadow:0 6px 0 #F1D9C8; --btn-shadow:0 5px 0 #E06A8A;
  --fh:'Jua', 'Gowun Dodum', sans-serif; --fb:'Gowun Dodum', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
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
.t-card{box-shadow:0 6px 0 #F1D9C8}
```

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class="decor d1" viewBox="0 0 120 50"><path d="M20 40 C6 40 6 22 20 22 C22 10 42 8 48 20 C54 6 80 8 80 24 C96 22 98 40 84 40Z" fill="#fff" stroke="#F2D9C9" stroke-width="2"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M0 40 C20 22 40 22 60 32 C80 20 100 22 120 40Z" fill="#CDEBD9"/><path d="M30 30 l4 -12 4 12" fill="#7CC6B8"/><path d="M86 30 l4 -10 4 10" fill="#7CC6B8"/></svg>
```
