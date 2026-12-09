# 디자인 레퍼런스: 조선 수학 마을

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/joseon-village.html

## 1. 콘셉트
학생은 조선시대 마을에 간 꼬마 학동이 되어 서당, 장터, 논밭을 다니며 수학 문제로 곤란한 마을 사람들을 돕는다. 문제를 해결할 때마다 엽전을 받고, 마을 사람들에게 수학을 전한다.

## 대표 게임 형태: 방탈출·암호 풀기
사용자의 프롬프트가 이 테마의 게임 형태를 따르라고 하면 아래대로 만든다. ‘겉모습만 쓰기’라고 하면 이 절은 무시하고 색·글꼴·그림만 쓴다.
- 한 줄 소개: 잠긴 서고에서 수학 단서를 풀어 자물쇠 숫자를 맞히고 탈출하는 방탈출 게임
- 게임 방법:
  1. 학동이 잠긴 서고에 들어서고, 문에 숫자 자물쇠(3~4자리)가 걸려 있다
  2. 서고 곳곳(서책, 두루마리, 산가지)을 눌러 단서 문제를 찾는다
  3. 단서 문제의 답이 자물쇠의 한 자리 숫자가 된다. 모든 단서를 풀어 자물쇠에 입력한다
  4. 맞으면 문이 열리고 다음 방으로. 마지막 방을 나오면 탈출 성공
- 화면 구성:
  - 위: 방 번호, 찾은 단서 수(예: 2/3), 걸린 시간
  - 가운데: 서고 장면 그림과 누를 수 있는 사물(반짝임 표시)
  - 아래: 자물쇠 숫자 다이얼과 찾은 단서 목록
- 수학 문제가 들어가는 자리: 사물을 누르면 열리는 단서 카드에 문제. 답은 자연수 한 자리가 되게 만들거나, 답의 일의 자리를 쓰게 안내
- 규칙:
  - 자물쇠 숫자는 단서 순서대로, 각 단서 카드에 몇 번째 자리인지 표시
  - 틀린 번호를 넣으면 어느 자리가 틀렸는지 알려 줌
  - 모둠이 함께 풀 수 있게 큰 화면에서도 보기 좋게
- 보상: 방마다 엽전, 탈출 시간 기록, 마지막 방에서 받는 어사화
- 아이템의 게임 속 쓰임: 어사화 모자(꾸미기(머리)), 꽃 댕기(꾸미기(머리)), 쾌자 조끼(꾸미기(몸)), 약과(단서 하나의 힌트), 꿀떡(단서 하나의 힌트), 산가지 묶음(자물쇠 한 자리 확인), 붓과 벼루(메모장 열기), 서책(단서가 숨어 있는 사물), 엽전 꾸러미(탈출 보상)
- 게임용 그림 파일(투명 배경, 그대로 <img>로 사용. ‘빈칸’이 있는 그림은 그 위에 숫자·수식을 HTML 글자로 얹음):
  - 잠긴 궤짝: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/game-chest-closed.webp
  - 열린 궤짝(잠긴 궤짝과 같은 크기·위치): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/game-chest-open.webp
  - 숫자 다이얼 자물쇠(빈칸 3개에 숫자): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/game-lock.webp
  - 단서 두루마리(빈칸에 단서 문제): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/game-scroll.webp
  - 반짝 표시(누를 수 있는 사물 위): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/game-sparkle.webp
  - 열린 문(탈출): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/game-door.webp
  - 서고 안 배경(4:3, background-size:cover. 가운데 바닥이 비어 있음): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/game-bg.webp
- 잘 맞는 수업: 추론·여러 단계 문제, 모둠 협력, 단원 마무리

## 그림 파일 (가장 먼저 사용)
이 테마에는 그림 파일이 있다. 캐릭터·아이템·등장인물·배경은 아래 주소를 <img src="…">(배경은 CSS background)로 그대로 쓴다.
그림은 학생 기기가 인터넷으로 불러온다. 이미지를 불러오지 못하면(onerror) 아래 ‘SVG 예비 그림’으로 바꿔 보여 준다.
그림 파일이 없는 아이템이나 소품만 테마 분위기에 맞게 새로 그린다.

### 학동 표정 (512×512, 투명 배경. 4장의 크기·위치가 같아서 src만 바꾸면 표정이 바뀜)
- 기본(basic): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/char-basic.webp
- 정답·기쁨(happy): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/char-happy.webp
- 오답·갸웃(confused): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/char-confused.webp
- 응원(cheer): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/char-cheer.webp

### 착용 레이어 (512×512, 투명 배경)
캐릭터 이미지와 같은 크기·같은 위치로 겹치면(부모 position:relative, 레이어 position:absolute; inset:0; width:100%) 착용한 모습이 된다.
‘앞 레이어’는 캐릭터 이미지 위(z-index 높게), ‘뒤 레이어’는 캐릭터 이미지 아래(z-index 낮게)에 깐다.
- 어사화 모자 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/wear-1.webp
- 꽃 댕기 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/wear-2.webp
- 쾌자 조끼 (앞 레이어, 표정마다 다른 파일): 기본 https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/wear-3-basic.webp / 정답·기쁨 https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/wear-3-happy.webp / 오답·갸웃 https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/wear-3-confused.webp / 응원 https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/wear-3-cheer.webp
‘표정마다 다른 파일’인 레이어는 지금 보여 주는 캐릭터 표정과 같은 이름의 파일을 겹친다(손이 앞에 보이도록 표정별로 잘라 둠).
착용 레이어가 없는 착용 아이템은 아이콘으로 표시하고, 착용 상태는 ‘꾸민 모습’ 이미지로 보여 준다.

### 꾸민 모습: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/dressed.webp

### 아이템 아이콘 (정사각형, 투명 배경)
- 어사화 모자 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/item-1.webp
- 꽃 댕기 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/item-2.webp
- 쾌자 조끼 · 착용(몸) · 게임 속 쓰임: 꾸미기(몸): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/item-3.webp
- 약과 · 먹이 · 게임 속 쓰임: 단서 하나의 힌트: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/item-4.webp
- 꿀떡 · 먹이 · 게임 속 쓰임: 단서 하나의 힌트: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/item-5.webp
- 산가지 묶음 · 능력 · 게임 속 쓰임: 자물쇠 한 자리 확인: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/item-6.webp
- 붓과 벼루 · 소품 · 게임 속 쓰임: 메모장 열기: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/item-7.webp
- 서책 · 소품 · 게임 속 쓰임: 단서가 숨어 있는 사물: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/item-8.webp
- 엽전 꾸러미 · 보상 · 게임 속 쓰임: 탈출 보상: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/item-9.webp

### 등장인물 (정사각형, 투명 배경)
- 장터 상인(마을 사람) 고민: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/npc-1-worry.webp
- 장터 상인(마을 사람) 고마움: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/npc-1-thanks.webp
- 농부 할머니(마을 사람) 고민: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/npc-2-worry.webp
- 농부 할머니(마을 사람) 고마움: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/npc-2-thanks.webp

### 배경 (4:3, 가운데가 비어 있음. background-size: cover): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/scene.webp

### 사용 예
```html
<div class="hero" style="position:relative;width:200px;aspect-ratio:1">
  <img id="heroFace" src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/char-basic.webp" alt="학동" style="position:relative;z-index:1;width:100%">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/wear-1.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/wear-2.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/joseon-village/wear-3-basic.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
</div>
```

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 한지 `#FBF5E8`
- 카드: 백지 `#FFFDF7`
- 주색: 쪽빛 `#4F68A8`
- 보조: 연두 솔잎 `#8FB98A`
- 강조: 황금 엽전 `#F2B544`
- 글자: 먹 `#3B2E28`
- 선: 고목 갈색 `#D9C6A8`
- 정답: 초록 `#5FA36E`
- 오답: 단청 빨강 `#D9604F`

## 3. 글꼴
- 제목: Gowun Batang / 본문: Gowun Dodum
- 불러오기: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=Gowun+Dodum&display=swap">`

## 4. 모양 규칙
- 모서리 둥글기 14px, 테두리 2px, 카드 그림자 `0 5px 0 #E8DBC3`, 버튼 그림자 `0 4px 0 #3A4F86`
- 배경: `background-color:#FBF5E8;background-image:radial-gradient(rgba(201,178,140,.18) 1px, transparent 1.4px);background-size:18px 18px;`

## 5. 꼭 지킬 것
- 한지 미색 바탕에 쪽빛·황금·연두 포인트
- 기와, 소나무, 엽전 같은 조선 마을 소품
- 단정한 명조 제목(고운바탕)

## 6. 피할 것
- 실존 인물·사극 장면 흉내
- 인물의 우스꽝스러운 과장이나 비하 표현
- 그림 속 한자·글자

## 7. 세계관 표현 (일반 표현 → 이 테마에서)
- 점수 → 엽전
- 단계·레벨 → 마을
- 시작하기 → 서당 가기
- 다음 문제 → 다음 부탁
- 정답 → 해결했어요!
- 오답 → 다시 셈해 볼까요?
- 결과 화면 → 오늘의 서당 일지

## 8. 움직임
- 정답이면 엽전이 짤랑 튀어 올라 꾸러미로 들어감
- 마을 사람이 고민 표정에서 고마움 표정으로 바뀌며 엄지를 세움
- 오답이면 학동이 턱을 괴고 갸웃
- 화면 전환은 한지 두루마리가 펼쳐지듯

## 9. 캐릭터: 학동 — SVG 예비 그림
곱슬한 갈색 머리에 흰 저고리와 바지를 입은 꼬마 학동. 동그란 얼굴, 까만 점 눈, 분홍 볼, 진한 갈색 외곽선.
아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).

### 기본 (basic)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="학동 기본" xmlns="http://www.w3.org/2000/svg"><ellipse cx='60' cy='113' rx='24' ry='4' fill='#000' opacity='.08'/><rect x='45' y='102' width='12' height='8' rx='4' fill='#4A4048' stroke='#4A3A30' stroke-width='2'/><rect x='63' y='102' width='12' height='8' rx='4' fill='#4A4048' stroke='#4A3A30' stroke-width='2'/><path d='M46 86 H74 L74 104 H46Z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='2.5' stroke-linejoin='round'/><path d='M38 92 L44 74 Q60 68 76 74 L82 92 Z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='2.5' stroke-linejoin='round'/><path d='M54 72 L64 86 M66 72 L58 80' stroke='#4A3A30' stroke-width='2' fill='none'/><path d='M60 82 l6 3 -6 3z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='1.6'/><circle cx='34' cy='54' r='6' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.2'/><circle cx='86' cy='54' r='6' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.2'/><ellipse cx='60' cy='52' rx='26' ry='23' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.5'/><path d='M33 46 Q30 22 52 18 Q58 10 66 16 Q90 18 88 46 Q80 34 72 32 Q70 42 62 38 Q56 30 50 36 Q42 34 33 46Z' fill='#7A4E3C' stroke='#4A3A30' stroke-width='2.2' stroke-linejoin='round'/><ellipse cx='46' cy='59' rx='4.5' ry='2.8' fill='#F4A6A0' opacity='.8'/><ellipse cx='74' cy='59' rx='4.5' ry='2.8' fill='#F4A6A0' opacity='.8'/><circle cx='51' cy='52' r='3.4' fill='#3B2E28'/><circle cx='52.1' cy='50.9' r='1' fill='#fff'/><circle cx='69' cy='52' r='3.4' fill='#3B2E28'/><circle cx='70.1' cy='50.9' r='1' fill='#fff'/><path d='M56 59 Q60 63 64 59' stroke='#3B2E28' stroke-width='2.2' fill='none' stroke-linecap='round'/></svg>
```

### 정답·기쁨 (happy)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="학동 정답·기쁨" xmlns="http://www.w3.org/2000/svg"><ellipse cx='60' cy='113' rx='24' ry='4' fill='#000' opacity='.08'/><rect x='45' y='102' width='12' height='8' rx='4' fill='#4A4048' stroke='#4A3A30' stroke-width='2'/><rect x='63' y='102' width='12' height='8' rx='4' fill='#4A4048' stroke='#4A3A30' stroke-width='2'/><path d='M46 86 H74 L74 104 H46Z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='2.5' stroke-linejoin='round'/><path d='M38 92 L44 74 Q60 68 76 74 L82 92 Z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='2.5' stroke-linejoin='round'/><path d='M54 72 L64 86 M66 72 L58 80' stroke='#4A3A30' stroke-width='2' fill='none'/><path d='M60 82 l6 3 -6 3z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='1.6'/><circle cx='34' cy='54' r='6' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.2'/><circle cx='86' cy='54' r='6' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.2'/><ellipse cx='60' cy='52' rx='26' ry='23' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.5'/><path d='M33 46 Q30 22 52 18 Q58 10 66 16 Q90 18 88 46 Q80 34 72 32 Q70 42 62 38 Q56 30 50 36 Q42 34 33 46Z' fill='#7A4E3C' stroke='#4A3A30' stroke-width='2.2' stroke-linejoin='round'/><ellipse cx='46' cy='59' rx='4.5' ry='2.8' fill='#F4A6A0' opacity='.8'/><ellipse cx='74' cy='59' rx='4.5' ry='2.8' fill='#F4A6A0' opacity='.8'/><path d='M47 53 Q51 48 55 53' fill='none' stroke='#3B2E28' stroke-width='2.4' stroke-linecap='round'/><path d='M65 53 Q69 48 73 53' fill='none' stroke='#3B2E28' stroke-width='2.4' stroke-linecap='round'/><path d='M55 58 Q60 67 65 58Z' fill='#3B2E28'/><path d='M100 16 l2.5 6 6 2.5 -6 2.5 -2.5 6 -2.5 -6 -6 -2.5 6 -2.5z' fill='#F2B544'/></svg>
```

### 오답·갸웃 (confused)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="학동 오답·갸웃" xmlns="http://www.w3.org/2000/svg"><ellipse cx='60' cy='113' rx='24' ry='4' fill='#000' opacity='.08'/><rect x='45' y='102' width='12' height='8' rx='4' fill='#4A4048' stroke='#4A3A30' stroke-width='2'/><rect x='63' y='102' width='12' height='8' rx='4' fill='#4A4048' stroke='#4A3A30' stroke-width='2'/><path d='M46 86 H74 L74 104 H46Z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='2.5' stroke-linejoin='round'/><path d='M38 92 L44 74 Q60 68 76 74 L82 92 Z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='2.5' stroke-linejoin='round'/><path d='M54 72 L64 86 M66 72 L58 80' stroke='#4A3A30' stroke-width='2' fill='none'/><path d='M60 82 l6 3 -6 3z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='1.6'/><circle cx='34' cy='54' r='6' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.2'/><circle cx='86' cy='54' r='6' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.2'/><ellipse cx='60' cy='52' rx='26' ry='23' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.5'/><path d='M33 46 Q30 22 52 18 Q58 10 66 16 Q90 18 88 46 Q80 34 72 32 Q70 42 62 38 Q56 30 50 36 Q42 34 33 46Z' fill='#7A4E3C' stroke='#4A3A30' stroke-width='2.2' stroke-linejoin='round'/><ellipse cx='46' cy='59' rx='4.5' ry='2.8' fill='#F4A6A0' opacity='.8'/><ellipse cx='74' cy='59' rx='4.5' ry='2.8' fill='#F4A6A0' opacity='.8'/><circle cx='51' cy='52' r='3.4' fill='#3B2E28'/><circle cx='52.1' cy='50.9' r='1' fill='#fff'/><circle cx='69' cy='53' r='3.4' fill='#3B2E28'/><circle cx='70.1' cy='51.9' r='1' fill='#fff'/><ellipse cx='60' cy='61' rx='2' ry='2.5' fill='#3B2E28'/><path d='M22 30 q-4 7 0 9 q4 -2 0 -9z' fill='#8EC5E8'/></svg>
```

### 응원 (cheer)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="학동 응원" xmlns="http://www.w3.org/2000/svg"><ellipse cx='60' cy='113' rx='24' ry='4' fill='#000' opacity='.08'/><rect x='45' y='102' width='12' height='8' rx='4' fill='#4A4048' stroke='#4A3A30' stroke-width='2'/><rect x='63' y='102' width='12' height='8' rx='4' fill='#4A4048' stroke='#4A3A30' stroke-width='2'/><path d='M46 86 H74 L74 104 H46Z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='2.5' stroke-linejoin='round'/><path d='M38 92 L44 74 Q60 68 76 74 L82 92 Z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='2.5' stroke-linejoin='round'/><path d='M54 72 L64 86 M66 72 L58 80' stroke='#4A3A30' stroke-width='2' fill='none'/><path d='M60 82 l6 3 -6 3z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='1.6'/><circle cx='34' cy='54' r='6' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.2'/><circle cx='86' cy='54' r='6' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.2'/><ellipse cx='60' cy='52' rx='26' ry='23' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.5'/><path d='M33 46 Q30 22 52 18 Q58 10 66 16 Q90 18 88 46 Q80 34 72 32 Q70 42 62 38 Q56 30 50 36 Q42 34 33 46Z' fill='#7A4E3C' stroke='#4A3A30' stroke-width='2.2' stroke-linejoin='round'/><ellipse cx='46' cy='59' rx='4.5' ry='2.8' fill='#F4A6A0' opacity='.8'/><ellipse cx='74' cy='59' rx='4.5' ry='2.8' fill='#F4A6A0' opacity='.8'/><path d='M47 53 Q51 48 55 53' fill='none' stroke='#3B2E28' stroke-width='2.4' stroke-linecap='round'/><circle cx='69' cy='52' r='3.4' fill='#3B2E28'/><circle cx='70.1' cy='50.9' r='1' fill='#fff'/><path d='M55 58 Q60 65 65 58' stroke='#3B2E28' stroke-width='2.2' fill='none' stroke-linecap='round'/><path d='M100 28 l-4 -10 M106 30 l4 -9 M108 38 l9 -3' stroke='#F2B544' stroke-width='3.5' stroke-linecap='round'/></svg>
```

## 10. 아이템 (학동 전용)
상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.
‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.
더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.

### 착용 예시 (캐릭터 + 착용 아이템 겹치기)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="학동 착용 예시" xmlns="http://www.w3.org/2000/svg"><ellipse cx='60' cy='113' rx='24' ry='4' fill='#000' opacity='.08'/><rect x='45' y='102' width='12' height='8' rx='4' fill='#4A4048' stroke='#4A3A30' stroke-width='2'/><rect x='63' y='102' width='12' height='8' rx='4' fill='#4A4048' stroke='#4A3A30' stroke-width='2'/><path d='M46 86 H74 L74 104 H46Z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='2.5' stroke-linejoin='round'/><path d='M38 92 L44 74 Q60 68 76 74 L82 92 Z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='2.5' stroke-linejoin='round'/><path d='M54 72 L64 86 M66 72 L58 80' stroke='#4A3A30' stroke-width='2' fill='none'/><path d='M60 82 l6 3 -6 3z' fill='#FBF3EA' stroke='#4A3A30' stroke-width='1.6'/><circle cx='34' cy='54' r='6' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.2'/><circle cx='86' cy='54' r='6' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.2'/><ellipse cx='60' cy='52' rx='26' ry='23' fill='#FCE3CF' stroke='#4A3A30' stroke-width='2.5'/><path d='M33 46 Q30 22 52 18 Q58 10 66 16 Q90 18 88 46 Q80 34 72 32 Q70 42 62 38 Q56 30 50 36 Q42 34 33 46Z' fill='#7A4E3C' stroke='#4A3A30' stroke-width='2.2' stroke-linejoin='round'/><ellipse cx='46' cy='59' rx='4.5' ry='2.8' fill='#F4A6A0' opacity='.8'/><ellipse cx='74' cy='59' rx='4.5' ry='2.8' fill='#F4A6A0' opacity='.8'/><path d='M47 53 Q51 48 55 53' fill='none' stroke='#3B2E28' stroke-width='2.4' stroke-linecap='round'/><path d='M65 53 Q69 48 73 53' fill='none' stroke='#3B2E28' stroke-width='2.4' stroke-linecap='round'/><path d='M55 58 Q60 67 65 58Z' fill='#3B2E28'/><path d='M100 16 l2.5 6 6 2.5 -6 2.5 -2.5 6 -2.5 -6 -6 -2.5 6 -2.5z' fill='#F2B544'/></svg>
```

## 11. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#FBF5E8; --card:#FFFDF7; --primary:#4F68A8; --primary-ink:#FFFFFF; --primary-dark:#3A4F86;
  --secondary:#8FB98A; --accent:#F2B544; --ink:#3B2E28; --line:#D9C6A8; --good:#5FA36E; --bad:#D9604F;
  --r:14px; --bw:2px; --shadow:0 5px 0 #E8DBC3; --btn-shadow:0 4px 0 #3A4F86;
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
.t-title{font-weight:700}.t-card{border-top:6px solid #4F68A8}.t-chip{border-color:#F2B544}
```

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class='decor d1' viewBox='0 0 120 50'><path d='M10 30 Q60 6 110 30 L104 34 Q60 14 16 34Z' fill='#4A4F6A'/><rect x='26' y='34' width='68' height='10' fill='#C9A67A'/></svg><svg class='decor d2' viewBox='0 0 120 40'><circle cx='24' cy='22' r='12' fill='#F2B544' stroke='#B8862C' stroke-width='2.5'/><rect x='20' y='18' width='8' height='8' fill='#FBF5E8'/><circle cx='50' cy='26' r='10' fill='#F2B544' stroke='#B8862C' stroke-width='2.5'/><rect x='47' y='23' width='6' height='6' fill='#FBF5E8'/></svg>
```
