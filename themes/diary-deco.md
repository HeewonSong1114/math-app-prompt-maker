# 디자인 레퍼런스: 다꾸 다이어리

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/diary-deco.html

## 1. 콘셉트
아직 꾸며지지 않은 다이어리 속에 작은 구름 친구 뭉게가 살고 있다. 수학 문제를 해결할 때마다 새로운 스티커와 꾸미기 아이템을 얻으며, 친구들과 함께 세상에 하나뿐인 수학 다이어리를 완성한다.

## 대표 게임 형태: 퍼즐 (짝 맞추기·조각 맞추기)
사용자의 프롬프트가 이 테마의 게임 형태를 따르라고 하면 아래대로 만든다. ‘겉모습만 쓰기’라고 하면 이 절은 무시하고 색·글꼴·그림만 쓴다.
- 한 줄 소개: 뒤집힌 카드를 열어 같은 값끼리 짝을 맞추고, 스티커 조각을 제자리에 붙이는 퍼즐 게임
- 게임 방법:
  1. 다이어리 페이지에 뒤집힌 카드 8~12장이 놓인다
  2. 두 장씩 뒤집어 같은 값을 나타내는 짝(식↔값, 식↔그래프, 용어↔뜻)을 찾는다
  3. 짝이 맞으면 두 카드가 스티커가 되어 페이지에 붙고, 틀리면 잠시 보여 준 뒤 다시 뒤집힌다
  4. 모든 짝을 찾으면 페이지 완성. 다음 페이지는 조각 맞추기(빈칸에 알맞은 식 조각 끌어다 놓기)
- 화면 구성:
  - 위: 페이지 번호, 찾은 짝 수, 뒤집은 횟수
  - 가운데: 모눈 종이 위 카드 격자(3×4 또는 4×4)
  - 아래: 완성한 스티커가 붙는 스티커 띠, 다시 섞기 버튼
- 수학 문제가 들어가는 자리: 카드 앞면의 수·식·그래프·용어. 짝을 이루는 두 카드는 서로 다른 표현(예: 식과 그 값)으로
- 규칙:
  - 시간 제한 없이 생각할 수 있게, 대신 뒤집은 횟수로 별을 매김
  - 같은 카드 세트라도 다시 하면 배치와 수를 바꿈
  - 틀린 짝은 왜 다른지 한 줄 설명을 짧게 보여 줌
- 보상: 완성한 페이지마다 칭찬 도장, 모은 스티커로 다이어리 표지 꾸미기
- 아이템의 게임 속 쓰임: 리본 핀(꾸미기(머리)), 하트 머리띠(꾸미기(머리)), 하트 스티커(꾸미기(몸)), 막대 사탕(카드 한 장 미리 보기), 구름 쿠키(카드 한 장 미리 보기), 반짝 형광펜(아직 못 찾은 짝 하나를 잠깐 반짝여 주는 힌트), 마스킹테이프(페이지 꾸미기 소품), 별 연필(페이지 꾸미기 소품), 꽃 도장(페이지를 완성하면 찍어 주는 보상)
- 게임용 그림 파일(투명 배경, 그대로 <img>로 사용. ‘빈칸’이 있는 그림은 그 위에 숫자·수식을 HTML 글자로 얹음):
  - 카드 뒷면 A: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/game-card-back-a.webp
  - 카드 뒷면 B: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/game-card-back-b.webp
  - 카드 앞면(가운데 빈칸에 수식): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/game-card-front.webp
  - 짝 맞춤 효과: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/game-match.webp
  - 퍼즐 조각 한 쌍(빈칸에 수식): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/game-piece.webp
  - 조각 빈자리(점선): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/game-slot.webp
- 잘 맞는 수업: 개념 연결·정리, 여러 표현(식·값·그래프) 사이 연결, 복습

## 그림 파일 (가장 먼저 사용)
이 테마에는 그림 파일이 있다. 캐릭터·아이템·등장인물·배경은 아래 주소를 <img src="…">(배경은 CSS background)로 그대로 쓴다.
그림은 학생 기기가 인터넷으로 불러온다. 이미지를 불러오지 못하면(onerror) 아래 ‘SVG 예비 그림’으로 바꿔 보여 준다.
그림 파일이 없는 아이템이나 소품만 테마 분위기에 맞게 새로 그린다.

### 뭉게 표정 (512×512, 투명 배경. 4장의 크기·위치가 같아서 src만 바꾸면 표정이 바뀜)
- 기본(basic): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/char-basic.webp
- 정답·기쁨(happy): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/char-happy.webp
- 오답·갸웃(confused): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/char-confused.webp
- 응원(cheer): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/char-cheer.webp

### 착용 레이어 (512×512, 투명 배경)
캐릭터 이미지와 같은 크기·같은 위치로 겹치면(부모 position:relative, 레이어 position:absolute; inset:0; width:100%) 착용한 모습이 된다.
‘앞 레이어’는 캐릭터 이미지 위(z-index 높게), ‘뒤 레이어’는 캐릭터 이미지 아래(z-index 낮게)에 깐다.
- 리본 핀 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/wear-1.webp
- 하트 머리띠 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/wear-2.webp
- 하트 스티커 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/wear-3.webp
착용 레이어가 없는 착용 아이템은 아이콘으로 표시하고, 착용 상태는 ‘꾸민 모습’ 이미지로 보여 준다.

### 꾸민 모습: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/dressed.webp

### 아이템 아이콘 (정사각형, 투명 배경)
- 리본 핀 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/item-1.webp
- 하트 머리띠 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/item-2.webp
- 하트 스티커 · 착용(몸) · 게임 속 쓰임: 꾸미기(몸): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/item-3.webp
- 막대 사탕 · 먹이 · 게임 속 쓰임: 카드 한 장 미리 보기: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/item-4.webp
- 구름 쿠키 · 먹이 · 게임 속 쓰임: 카드 한 장 미리 보기: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/item-5.webp
- 반짝 형광펜 · 능력 · 게임 속 쓰임: 아직 못 찾은 짝 하나를 잠깐 반짝여 주는 힌트: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/item-6.webp
- 마스킹테이프 · 소품 · 게임 속 쓰임: 페이지 꾸미기 소품: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/item-7.webp
- 별 연필 · 소품 · 게임 속 쓰임: 페이지 꾸미기 소품: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/item-8.webp
- 꽃 도장 · 보상 · 게임 속 쓰임: 페이지를 완성하면 찍어 주는 보상: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/item-9.webp

### 등장인물 (정사각형, 투명 배경)
- 냥냥이(친구(크림색 고양이)) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/friend-1-basic.webp
- 냥냥이(친구(크림색 고양이)) 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/friend-1-happy.webp
- 콩콩이(친구(캐러멜색 강아지)) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/friend-2-basic.webp
- 콩콩이(친구(캐러멜색 강아지)) 기쁨: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/friend-2-happy.webp

### 배경 (4:3, 가운데가 비어 있음. background-size: cover): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/scene.webp

### 사용 예
```html
<div class="hero" style="position:relative;width:200px;aspect-ratio:1">
  <img id="heroFace" src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/char-basic.webp" alt="뭉게" style="position:relative;z-index:1;width:100%">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/wear-1.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/wear-2.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/diary-deco/wear-3.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
</div>
```

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 크림 모눈 종이 `#FFF8EB`
- 카드: 스티커 화이트 `#FFFFFF`
- 주색: 솜사탕 하늘색 `#A8DCF5`
- 보조: 레몬 옐로 `#FFE38A`
- 강조: 피치 코랄 `#FF9D98`
- 글자: 진한 먹색 `#34313D`
- 선: 연필 먹색 `#55515B`
- 정답: 민트 그린 `#79C99A`
- 오답: 딸기 레드 `#E8737E`

## 3. 글꼴
- 제목: Gaegu / 본문: Gowun Dodum
- 불러오기: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gaegu:wght@400;700&family=Gowun+Dodum&display=swap">`

## 4. 모양 규칙
- 모서리 둥글기 10px, 테두리 2px, 카드 그림자 `2px 4px 0 rgba(52,49,61,.12)`, 버튼 그림자 `2px 4px 0 #6FB6DC`
- 배경: `background-color:#FFF8EB;background-image:linear-gradient(#F1E2C8 1px, transparent 1px),linear-gradient(90deg,#F1E2C8 1px, transparent 1px);background-size:24px 24px;`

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

## 9. 캐릭터: 뭉게 — SVG 예비 그림
몽실몽실한 하늘색 구름 몸체에 까만 점 눈, 복숭아빛 분홍 볼, 짧고 통통한 팔다리와 두꺼운 흰색 스티커 테두리를 가진 캐릭터.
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
  --bg:#FFF8EB; --card:#FFFFFF; --primary:#A8DCF5; --primary-ink:#34313D; --primary-dark:#6FB6DC;
  --secondary:#FFE38A; --accent:#FF9D98; --ink:#34313D; --line:#55515B; --good:#79C99A; --bad:#E8737E;
  --r:10px; --bw:2px; --shadow:2px 4px 0 rgba(52,49,61,.12); --btn-shadow:2px 4px 0 #6FB6DC;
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
.t-title{font-weight:700;font-size:1.25em}.t-card{position:relative;transform:rotate(-.6deg)}.t-card::before{content:'';position:absolute;top:-10px;left:50%;width:84px;height:22px;transform:translateX(-50%) rotate(-3deg);background:repeating-linear-gradient(45deg,rgba(255,227,138,.85) 0 8px,rgba(255,240,190,.85) 8px 16px);}.t-choice{border-style:dashed}
```

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class="decor d1" viewBox="0 0 120 60"><path d="M60 8 l9 18 20 3 -14 14 3 20 -18 -9 -18 9 3 -20 -14 -14 20 -3z" fill="#FFD86E" stroke="#fff" stroke-width="4"/></svg><svg class="decor d2" viewBox="0 0 120 40"><path d="M20 30 c-10 -10 0 -24 12 -14 c12 -10 22 4 12 14 l-12 10z" fill="#FF9F9F" stroke="#fff" stroke-width="3"/><circle cx="90" cy="20" r="10" fill="#8FC1E3" stroke="#fff" stroke-width="3"/></svg>
```
