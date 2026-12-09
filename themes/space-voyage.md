# 디자인 레퍼런스: 반짝 우주 여행

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/space-voyage.html

## 1. 콘셉트
학생은 우주복을 입은 꼬마 우주비행사가 되어, 장난꾸러기 외계인들이 쏘는 젤리 광선과 운석을 피하며 수학 문제를 풀고 우주선을 다음 행성으로 보낸다. 밝은 낮의 우주, 레트로 장난감 우주선 느낌의 민트·코랄·크림색 세계.

## 대표 게임 형태: 슈팅 아케이드
사용자의 프롬프트가 이 테마의 게임 형태를 따르라고 하면 아래대로 만든다. ‘겉모습만 쓰기’라고 하면 이 절은 무시하고 색·글꼴·그림만 쓴다.
- 한 줄 소개: 정답이 적힌 외계인과 운석을 쏘아 맞히며 우주를 나아가는 아케이드 게임
- 게임 방법:
  1. 화면 위쪽에 문제가 뜨고, 보기 숫자를 단 외계인·운석이 위에서 천천히 내려온다
  2. 학생은 아래쪽 우주선을 좌우로 움직여(방향키·버튼·터치) 정답이 적힌 대상을 쏜다
  3. 정답을 맞히면 폭발 효과와 함께 점수, 오답을 맞히거나 정답을 놓치면 생명이 하나 준다
  4. 몇 문제를 맞히면 웨이브를 넘기고 다음 행성으로 간다. 마지막에 보스 외계인
- 화면 구성:
  - 위: 문제 띠(크게), 점수, 남은 생명(하트 3개), 웨이브 번호
  - 가운데: 보기를 단 외계인·운석이 내려오는 공간(보기 3~4개)
  - 아래: 주인공 우주선과 좌우 이동·발사 버튼(터치 화면용)
- 수학 문제가 들어가는 자리: 화면 위 문제 띠에 문제, 내려오는 외계인·운석에 보기(수·식). 보기는 겹치지 않게 간격을 두고 충분히 크게
- 규칙:
  - 내려오는 속도는 느리게 시작해 웨이브마다 조금씩 빨라지게, 교사 설정으로 속도 조절
  - 생명 3개, 다 잃으면 같은 웨이브를 다시 도전(벌점 없음)
  - 정답을 놓쳐 바닥에 닿으면 생명 1 감소
  - 손이 느린 학생을 위해 ‘일시정지’와 ‘느리게’ 버튼
- 보상: 점수, 웨이브 클리어 별 1~3개, 보스를 물리치면 행성 배지
- 아이템의 게임 속 쓰임: 별 고글(꾸미기(머리)), 안테나 머리띠(꾸미기(머리)), 제트팩(우주선 이동 속도 증가), 우주식 튜브(생명 1 회복), 별사탕 젤리(생명 1 회복), 방어막 비눗방울(오답 1회 막기), 순간이동 부스터(보기 하나를 지워 주는 힌트), 미니 우주선 장난감(우주선 모양 바꾸기), 행성 배지(보스를 물리치면 받는 보상)
- 게임용 그림 파일(투명 배경, 그대로 <img>로 사용. ‘빈칸’이 있는 그림은 그 위에 숫자·수식을 HTML 글자로 얹음):
  - 우주선(주인공이 탐): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/game-ship.webp
  - 발사하는 우주선(우주선과 같은 크기·위치): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/game-ship-fire.webp
  - 별빛 총알: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/game-bullets.webp
  - 별 폭발 효과(명중): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/game-boom.webp
  - 운석 A(가운데 빈칸에 보기 숫자): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/game-rock-a.webp
  - 운석 B(가운데 빈칸에 보기 숫자): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/game-rock-b.webp
- 잘 맞는 수업: 계산·공식 적용 연습, 빠른 판단이 필요한 반복 연습, 수업 마무리 5~10분

## 그림 파일 (가장 먼저 사용)
이 테마에는 그림 파일이 있다. 캐릭터·아이템·등장인물·배경은 아래 주소를 <img src="…">(배경은 CSS background)로 그대로 쓴다.
그림은 학생 기기가 인터넷으로 불러온다. 이미지를 불러오지 못하면(onerror) 아래 ‘SVG 예비 그림’으로 바꿔 보여 준다.
그림 파일이 없는 아이템이나 소품만 테마 분위기에 맞게 새로 그린다.

### 꼬마 우주비행사 표정 (512×512, 투명 배경. 4장의 크기·위치가 같아서 src만 바꾸면 표정이 바뀜)
- 기본(basic): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/char-basic.webp
- 정답·기쁨(happy): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/char-happy.webp
- 오답·갸웃(confused): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/char-confused.webp
- 응원(cheer): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/char-cheer.webp

### 착용 레이어 (512×512, 투명 배경)
캐릭터 이미지와 같은 크기·같은 위치로 겹치면(부모 position:relative, 레이어 position:absolute; inset:0; width:100%) 착용한 모습이 된다.
‘앞 레이어’는 캐릭터 이미지 위(z-index 높게), ‘뒤 레이어’는 캐릭터 이미지 아래(z-index 낮게)에 깐다.
- 별 고글 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/wear-1.webp
- 안테나 머리띠 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/wear-2.webp
- 제트팩 (뒤 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/wear-3.webp
착용 레이어가 없는 착용 아이템은 아이콘으로 표시하고, 착용 상태는 ‘꾸민 모습’ 이미지로 보여 준다.

### 꾸민 모습: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/dressed.webp

### 아이템 아이콘 (정사각형, 투명 배경)
- 별 고글 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/item-1.webp
- 안테나 머리띠 · 착용(머리) · 게임 속 쓰임: 꾸미기(머리): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/item-2.webp
- 제트팩 · 착용(몸) · 게임 속 쓰임: 우주선 이동 속도 증가: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/item-3.webp
- 우주식 튜브 · 먹이 · 게임 속 쓰임: 생명 1 회복: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/item-4.webp
- 별사탕 젤리 · 먹이 · 게임 속 쓰임: 생명 1 회복: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/item-5.webp
- 방어막 비눗방울 · 능력 · 게임 속 쓰임: 오답 1회 막기: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/item-6.webp
- 순간이동 부스터 · 능력 · 게임 속 쓰임: 보기 하나를 지워 주는 힌트: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/item-7.webp
- 미니 우주선 장난감 · 소품 · 게임 속 쓰임: 우주선 모양 바꾸기: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/item-8.webp
- 행성 배지 · 보상 · 게임 속 쓰임: 보스를 물리치면 받는 보상: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/item-9.webp

### 등장인물 (정사각형, 투명 배경)
- 젤리 외계인(장난꾸러기 외계인) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/enemy-1-basic.webp
- 젤리 외계인(장난꾸러기 외계인) 패배: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/enemy-1-defeat.webp
- UFO 외계인(장난꾸러기 외계인) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/enemy-2-basic.webp
- UFO 외계인(장난꾸러기 외계인) 패배: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/enemy-2-defeat.webp

### 배경 (4:3, 가운데가 비어 있음. background-size: cover): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/scene.webp

### 사용 예
```html
<div class="hero" style="position:relative;width:200px;aspect-ratio:1">
  <img id="heroFace" src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/char-basic.webp" alt="꼬마 우주비행사" style="position:relative;z-index:1;width:100%">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/wear-1.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/wear-2.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/space-voyage/wear-3.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:0">
</div>
```

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 복숭아 크림 `#FFF1E6`
- 카드: 화이트 `#FFFFFF`
- 주색: 코랄 로켓 `#F2786B`
- 보조: 민트 연료 `#7CCFC0`
- 강조: 별 노랑 `#FFD25A`
- 글자: 우주 남색 `#2E3550`
- 선: 살구 테두리 `#F3D9C7`
- 정답: 초록 `#5DBE8C`
- 오답: 빨강 `#E86A6A`

## 3. 글꼴
- 제목: Do Hyeon / 본문: Gowun Dodum
- 불러오기: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Do+Hyeon&family=Gowun+Dodum&display=swap">`

## 4. 모양 규칙
- 모서리 둥글기 20px, 테두리 2.5px, 카드 그림자 `0 6px 0 #F6DCCB`, 버튼 그림자 `0 5px 0 #D95F53`
- 배경: `background-color:#FFF1E6;background-image:radial-gradient(#FFE0CC 1.6px, transparent 1.8px),radial-gradient(#E3F5F1 1.6px, transparent 1.8px);background-size:28px 28px,28px 28px;background-position:0 0,14px 14px;`

## 5. 꼭 지킬 것
- 밝은 낮의 우주, 복숭아·민트·코랄 색
- 장난감 같은 둥근 우주선과 행성 소품
- 외계인과 공격은 귀엽고 위협적이지 않게

## 6. 피할 것
- 검은 우주 배경에 흰 글씨
- 무서운 외계인, 폭발·무기 표현
- 네온 색과 강한 빛번짐

## 7. 세계관 표현 (일반 표현 → 이 테마에서)
- 점수 → 별 연료
- 단계·레벨 → 행성
- 시작하기 → 발사!
- 다음 문제 → 다음 행성으로
- 정답 → 피했다! 정답!
- 오답 → 젤리에 맞았어, 다시!
- 결과 화면 → 우주 항해 일지

## 8. 움직임
- 외계인이 화면 위쪽에서 좌우로 둥실둥실 움직이며 가끔 젤리 광선을 쏨
- 정답이면 우주비행사가 젤리 광선을 쏙 피하고 별 연료가 차오름
- 오답이면 젤리가 철퍼덕 묻었다가 금방 사라짐(아프지 않게)
- 외계인을 물리치면 눈이 빙글빙글 도는 패배 그림으로 바뀜

## 9. 캐릭터: 꼬마 우주비행사 — SVG 예비 그림
안테나 달린 크림색 헬멧과 우주복, 코랄색 귀마개와 장화를 착용한 분홍 머리 꼬마 우주비행사. 진한 남색 외곽선.
아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).

### 기본 (basic)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="꼬마 우주비행사 기본" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/><line x1="60" y1="14" x2="60" y2="24" stroke="#F2786B" stroke-width="3" stroke-linecap="round"/><circle cx="60" cy="11" r="5" fill="#FFB86B"/><rect x="38" y="80" width="44" height="28" rx="14" fill="#FFFFFF" stroke="#F2786B" stroke-width="3"/><circle cx="60" cy="94" r="5" fill="#7CCFC0"/><circle cx="60" cy="58" r="36" fill="#FFFFFF" stroke="#F2786B" stroke-width="3.5"/><rect x="32" y="38" width="56" height="44" rx="22" fill="#E6F7F3" stroke="#F2786B" stroke-width="2.5"/><path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="43.8" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><ellipse cx="76.2" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><circle cx="50.1" cy="58.0" r="3.8" fill="#2F2A4A"/><circle cx="51.4" cy="56.7" r="1.2" fill="#fff"/><circle cx="69.9" cy="58.0" r="3.8" fill="#2F2A4A"/><circle cx="71.2" cy="56.7" r="1.2" fill="#fff"/><path d="M55.5 65.2 Q60.0 69.7 64.5 65.2" stroke="#2F2A4A" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
```

### 정답·기쁨 (happy)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="꼬마 우주비행사 정답·기쁨" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/><line x1="60" y1="14" x2="60" y2="24" stroke="#F2786B" stroke-width="3" stroke-linecap="round"/><circle cx="60" cy="11" r="5" fill="#FFB86B"/><rect x="38" y="80" width="44" height="28" rx="14" fill="#FFFFFF" stroke="#F2786B" stroke-width="3"/><circle cx="60" cy="94" r="5" fill="#7CCFC0"/><circle cx="60" cy="58" r="36" fill="#FFFFFF" stroke="#F2786B" stroke-width="3.5"/><rect x="32" y="38" width="56" height="44" rx="22" fill="#E6F7F3" stroke="#F2786B" stroke-width="2.5"/><path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="43.8" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><ellipse cx="76.2" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><path d="M45.6 59.4 Q50.1 53.5 54.6 59.4" fill="none" stroke="#2F2A4A" stroke-width="2.7" stroke-linecap="round"/><path d="M65.4 59.4 Q69.9 53.5 74.4 59.4" fill="none" stroke="#2F2A4A" stroke-width="2.7" stroke-linecap="round"/><path d="M53.7 64.3 Q60.0 75.1 66.3 64.3 Z" fill="#2F2A4A"/><ellipse cx="60.0" cy="69.2" rx="3.2" ry="2.0" fill="#E8616F"/><path d="M98 11 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#FFB86B"/><path d="M18 24 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#FFB86B"/></svg>
```

### 오답·갸웃 (confused)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="꼬마 우주비행사 오답·갸웃" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/><line x1="60" y1="14" x2="60" y2="24" stroke="#F2786B" stroke-width="3" stroke-linecap="round"/><circle cx="60" cy="11" r="5" fill="#FFB86B"/><rect x="38" y="80" width="44" height="28" rx="14" fill="#FFFFFF" stroke="#F2786B" stroke-width="3"/><circle cx="60" cy="94" r="5" fill="#7CCFC0"/><circle cx="60" cy="58" r="36" fill="#FFFFFF" stroke="#F2786B" stroke-width="3.5"/><rect x="32" y="38" width="56" height="44" rx="22" fill="#E6F7F3" stroke="#F2786B" stroke-width="2.5"/><path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="43.8" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><ellipse cx="76.2" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><circle cx="50.1" cy="58.0" r="3.8" fill="#2F2A4A"/><circle cx="51.4" cy="56.7" r="1.2" fill="#fff"/><circle cx="69.9" cy="58.9" r="2.9" fill="#2F2A4A"/><circle cx="71.2" cy="57.6" r="1.2" fill="#fff"/><path d="M53.7 67.9 q2.7 -3.1 5.4 0 t5.4 0" stroke="#2F2A4A" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><text x="98" y="26" font-family="sans-serif" font-weight="700" font-size="24" fill="#2F2A4A" text-anchor="middle">?</text><path d="M92 38 q-4 7 0 9 q4 -2 0 -9z" fill="#9BD4F5"/></svg>
```

### 응원 (cheer)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="꼬마 우주비행사 응원" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/><line x1="60" y1="14" x2="60" y2="24" stroke="#F2786B" stroke-width="3" stroke-linecap="round"/><circle cx="60" cy="11" r="5" fill="#FFB86B"/><rect x="38" y="80" width="44" height="28" rx="14" fill="#FFFFFF" stroke="#F2786B" stroke-width="3"/><circle cx="60" cy="94" r="5" fill="#7CCFC0"/><circle cx="60" cy="58" r="36" fill="#FFFFFF" stroke="#F2786B" stroke-width="3.5"/><rect x="32" y="38" width="56" height="44" rx="22" fill="#E6F7F3" stroke="#F2786B" stroke-width="2.5"/><path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="43.8" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><ellipse cx="76.2" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><path d="M45.6 59.4 Q50.1 53.5 54.6 59.4" fill="none" stroke="#2F2A4A" stroke-width="2.7" stroke-linecap="round"/><circle cx="69.9" cy="58.0" r="3.8" fill="#2F2A4A"/><circle cx="71.2" cy="56.7" r="1.2" fill="#fff"/><path d="M53.7 64.3 Q60.0 72.4 66.3 64.3" stroke="#2F2A4A" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M98 28 c-6 -6 -14 0 -7 7 l7 7 7 -7 c7 -7 -1 -13 -7 -7z" fill="#FF6B8B"/></svg>
```

## 10. 아이템 (꼬마 우주비행사 전용)
상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.
‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.
더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.

### 착용 예시 (캐릭터 + 착용 아이템 겹치기)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="꼬마 우주비행사 착용 예시" xmlns="http://www.w3.org/2000/svg"><ellipse cx="60" cy="112" rx="26" ry="4.5" fill="#000" opacity=".08"/><line x1="60" y1="14" x2="60" y2="24" stroke="#F2786B" stroke-width="3" stroke-linecap="round"/><circle cx="60" cy="11" r="5" fill="#FFB86B"/><rect x="38" y="80" width="44" height="28" rx="14" fill="#FFFFFF" stroke="#F2786B" stroke-width="3"/><circle cx="60" cy="94" r="5" fill="#7CCFC0"/><circle cx="60" cy="58" r="36" fill="#FFFFFF" stroke="#F2786B" stroke-width="3.5"/><rect x="32" y="38" width="56" height="44" rx="22" fill="#E6F7F3" stroke="#F2786B" stroke-width="2.5"/><path d="M40 48 q6 -8 16 -8" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="43.8" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><ellipse cx="76.2" cy="64.3" rx="5.4" ry="3.2" fill="#FFA8C5" opacity=".75"/><path d="M45.6 59.4 Q50.1 53.5 54.6 59.4" fill="none" stroke="#2F2A4A" stroke-width="2.7" stroke-linecap="round"/><path d="M65.4 59.4 Q69.9 53.5 74.4 59.4" fill="none" stroke="#2F2A4A" stroke-width="2.7" stroke-linecap="round"/><path d="M53.7 64.3 Q60.0 75.1 66.3 64.3 Z" fill="#2F2A4A"/><ellipse cx="60.0" cy="69.2" rx="3.2" ry="2.0" fill="#E8616F"/><path d="M98 11 l2.6 6.4 6.4 2.6 -6.4 2.6 -2.6 6.4 -2.6 -6.4 -6.4 -2.6 6.4 -2.6z" fill="#FFB86B"/><path d="M18 24 l1.8 4.4 4.4 1.8 -4.4 1.8 -1.8 4.4 -1.8 -4.4 -4.4 -1.8 4.4 -1.8z" fill="#FFB86B"/></svg>
```

## 11. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#FFF1E6; --card:#FFFFFF; --primary:#F2786B; --primary-ink:#2E3550; --primary-dark:#D95F53;
  --secondary:#7CCFC0; --accent:#FFD25A; --ink:#2E3550; --line:#F3D9C7; --good:#5DBE8C; --bad:#E86A6A;
  --r:20px; --bw:2.5px; --shadow:0 6px 0 #F6DCCB; --btn-shadow:0 5px 0 #D95F53;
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
.t-progress span{background:linear-gradient(90deg,#F2786B,#FFD25A)}
```

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class='decor d1' viewBox='0 0 120 60'><circle cx='70' cy='30' r='18' fill='#9FE0D3' stroke='#2E3550' stroke-width='2.5'/><ellipse cx='70' cy='32' rx='32' ry='7' fill='none' stroke='#FFD25A' stroke-width='4' transform='rotate(-12 70 32)'/></svg><svg class='decor d2' viewBox='0 0 120 40'><path d='M20 10 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z' fill='#FFD25A'/><path d='M60 16 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z' fill='#F2786B'/></svg>
```
