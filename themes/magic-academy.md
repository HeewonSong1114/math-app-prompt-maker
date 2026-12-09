# 디자인 레퍼런스: 마법 수학 아카데미

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/magic-academy.html

## 1. 콘셉트
햇살과 별빛 마법이 가득한 학교에서는 수학의 원리가 특별한 마법 주문이 된다. 장난꾸러기 어둠의 마법사들이 학교 곳곳에 마법을 걸어 놓자, 학생은 견습 마법사가 되어 수학 문제를 풀고 올바른 주문을 완성해 학교의 평화를 되찾는다.

## 대표 게임 형태: 턴제 RPG 배틀
사용자의 프롬프트가 이 테마의 게임 형태를 따르라고 하면 아래대로 만든다. ‘겉모습만 쓰기’라고 하면 이 절은 무시하고 색·글꼴·그림만 쓴다.
- 한 줄 소개: 주문(문제)을 맞혀 어둠의 마법사와 차례대로 싸우는 턴제 배틀 게임
- 게임 방법:
  1. 어둠의 마법사가 나타나고 체력 막대가 보인다
  2. 학생 차례: 문제를 풀어 주문을 완성하면 마력만큼 상대 체력이 깎인다
  3. 상대 차례: 틀렸으면 상대의 공격으로 주인공 체력이 줄고(보호막이 막아 줌), 맞혔으면 공격을 피한다
  4. 상대 체력이 0이 되면 승리. 코인으로 장비를 사서 다음 상대에게 도전
- 화면 구성:
  - 위: 상대 이름·체력 막대, 상대 그림(오른쪽)
  - 가운데: 주인공 그림(왼쪽)과 체력·마력·보호막
  - 아래: 문제 상자와 보기 버튼(또는 입력칸), 아이템 사용 버튼
- 수학 문제가 들어가는 자리: 아래 문제 상자. 정답이면 주인공 쪽에서 주문 효과가 날아가고, 틀리면 상대 쪽에서 공격 효과
- 규칙:
  - 주인공 체력이 0이면 물약을 쓰거나 같은 유형 새 문제로 재도전(벌점 없음)
  - 상대마다 문제 유형을 다르게(예: 첫 상대는 기본, 마지막 상대는 응용)
  - 데미지·체력 수치는 교사가 바꾸기 쉽게 위쪽 설정에
- 보상: 코인, 승급(견습 → 정식 → 대마법사), 물리친 상대 도감
- 아이템의 게임 속 쓰임: 별빛 고깔모자(지혜+(힌트 횟수)), 초승달 머리핀(마력 조금+), 별자리 망토(보호막+), 마법 쿠키(체력 조금 회복), 무지개 물약(체력 회복), 수정 지팡이(마력+(주는 피해 증가)), 주문서(힌트 1회), 수정 구슬(방 꾸미기 소품), 별 배지(도전 과제 보상)
- 게임용 그림 파일(투명 배경, 그대로 <img>로 사용. ‘빈칸’이 있는 그림은 그 위에 숫자·수식을 HTML 글자로 얹음):
  - 주문 효과(별빛 마법탄, 오른쪽으로): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/game-spell.webp
  - 명중 효과: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/game-hit.webp
  - 상대의 공격(보랏빛 연기, 왼쪽으로): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/game-attack.webp
  - 보호막: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/game-shield.webp
- 잘 맞는 수업: 개념 학습 뒤 적용 문제, 단원 마무리 평가형 활동

## 그림 파일 (가장 먼저 사용)
이 테마에는 그림 파일이 있다. 캐릭터·아이템·등장인물·배경은 아래 주소를 <img src="…">(배경은 CSS background)로 그대로 쓴다.
그림은 학생 기기가 인터넷으로 불러온다. 이미지를 불러오지 못하면(onerror) 아래 ‘SVG 예비 그림’으로 바꿔 보여 준다.
그림 파일이 없는 아이템이나 소품만 테마 분위기에 맞게 새로 그린다.

### 루미 표정 (512×512, 투명 배경. 4장의 크기·위치가 같아서 src만 바꾸면 표정이 바뀜)
- 기본(basic): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/char-basic.webp
- 정답·기쁨(happy): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/char-happy.webp
- 오답·갸웃(confused): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/char-confused.webp
- 응원(cheer): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/char-cheer.webp

### 착용 레이어 (512×512, 투명 배경)
캐릭터 이미지와 같은 크기·같은 위치로 겹치면(부모 position:relative, 레이어 position:absolute; inset:0; width:100%) 착용한 모습이 된다.
‘앞 레이어’는 캐릭터 이미지 위(z-index 높게), ‘뒤 레이어’는 캐릭터 이미지 아래(z-index 낮게)에 깐다.
- 별빛 고깔모자 (앞 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/wear-1.webp
- 별자리 망토 (뒤 레이어): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/wear-3.webp
착용 레이어가 없는 착용 아이템은 아이콘으로 표시하고, 착용 상태는 ‘꾸민 모습’ 이미지로 보여 준다.

### 꾸민 모습: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/dressed.webp

### 아이템 아이콘 (정사각형, 투명 배경)
- 별빛 고깔모자 · 착용(머리) · 게임 속 쓰임: 지혜+(힌트 횟수): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/item-1.webp
- 초승달 머리핀 · 착용(머리) · 게임 속 쓰임: 마력 조금+: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/item-2.webp
- 별자리 망토 · 착용(몸) · 게임 속 쓰임: 보호막+: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/item-3.webp
- 마법 쿠키 · 먹이 · 게임 속 쓰임: 체력 조금 회복: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/item-4.webp
- 무지개 물약 · 먹이 · 게임 속 쓰임: 체력 회복: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/item-5.webp
- 수정 지팡이 · 능력 · 게임 속 쓰임: 마력+(주는 피해 증가): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/item-6.webp
- 주문서 · 능력 · 게임 속 쓰임: 힌트 1회: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/item-7.webp
- 수정 구슬 · 소품 · 게임 속 쓰임: 방 꾸미기 소품: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/item-8.webp
- 별 배지 · 보상 · 게임 속 쓰임: 도전 과제 보상: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/item-9.webp

### 등장인물 (정사각형, 투명 배경)
- 심술콩(어둠의 마법사) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/enemy-1-basic.webp
- 심술콩(어둠의 마법사) 패배: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/enemy-1-defeat.webp
- 그늘몽(어둠의 마법사) 기본: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/enemy-2-basic.webp
- 그늘몽(어둠의 마법사) 패배: https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/enemy-2-defeat.webp

### 배경 (4:3, 가운데가 비어 있음. background-size: cover): https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/scene.webp

### 사용 예
```html
<div class="hero" style="position:relative;width:200px;aspect-ratio:1">
  <img id="heroFace" src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/char-basic.webp" alt="루미" style="position:relative;z-index:1;width:100%">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/wear-1.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:2">
  <img src="https://heewonsong1114.github.io/math-app-prompt-maker/themes/assets/magic-academy/wear-3.webp" alt="" style="position:absolute;inset:0;width:100%;z-index:0">
</div>
```

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 라벤더 밀크 `#F3EDFF`
- 카드: 바닐라 크림 `#FFF8E7`
- 주색: 별빛 라벤더 `#A58AE8`
- 보조: 마법 하늘색 `#92CDED`
- 강조: 금빛 별 `#FFD36B`
- 글자: 딥 플럼 `#352343`
- 선: 진한 보라 `#513568`
- 정답: 마법 민트 `#65C99A`
- 오답: 코랄 레드 `#E87985`

## 3. 글꼴
- 제목: Jua / 본문: Gowun Dodum
- 불러오기: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Dodum&display=swap">`

## 4. 모양 규칙
- 모서리 둥글기 20px, 테두리 2.5px, 카드 그림자 `0 6px 0 #DCCEF7`, 버튼 그림자 `0 5px 0 #7E63C9`
- 배경: `background-color:#F3EDFF;background-image:radial-gradient(#E2D7FB 1.4px, transparent 1.6px);background-size:24px 24px;`

## 5. 꼭 지킬 것
- 라벤더·바닐라 크림 바탕에 금빛 별 포인트
- 둥근 SD 그림체와 진한 보라색 외곽선
- 어둠의 마법사도 무섭지 않고 심술궂게 귀엽게

## 6. 피할 것
- 밤하늘·음산한 성 같은 어두운 배경
- 번개 흉터, 둥근 안경, 기숙사 문장 같은 유명 작품 요소
- 무기·폭력적인 공격 표현

## 7. 세계관 표현 (일반 표현 → 이 테마에서)
- 점수 → 마나 별
- 단계·레벨 → 마법 교실
- 시작하기 → 수업 시작!
- 다음 문제 → 다음 주문
- 정답 → 주문 성공!
- 오답 → 주문이 빗나갔어, 다시!
- 결과 화면 → 오늘의 마법 성적표

## 8. 움직임
- 정답이면 지팡이 끝에서 금빛 별이 퐁 터지고, 어둠의 마법사가 보랏빛 연기와 함께 작은 별로 변함
- 오답이면 지팡이 끝에서 작은 연기가 피어오르고 루미가 고개를 갸웃
- 어둠의 마법사는 화면 위쪽에서 좌우로 천천히 둥실둥실
- 레벨이 오르면 화면 가장자리에 별가루가 반짝이며 내려옴

## 9. 캐릭터: 루미 — SVG 예비 그림
분홍 머리를 양옆으로 묶은 꼬마 견습 마법사. 크림색 원피스에 보라 리본과 금빛 별 브로치, 별 지팡이를 들었고 진한 보라색 외곽선으로 그렸다.
아래 SVG를 그대로 사용한다. 상황에 따라 표정을 바꿔 끼운다(기본 / 정답·기쁨 / 오답·갸웃 / 응원).

### 기본 (basic)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="루미 기본" xmlns="http://www.w3.org/2000/svg"><ellipse cx='60' cy='112' rx='26' ry='4' fill='#000' opacity='.08'/><path d='M84 30 L104 6' stroke='#513568' stroke-width='0' /><line x1='86' y1='94' x2='98' y2='52' stroke='#B97A4A' stroke-width='4' stroke-linecap='round'/><path d='M98 40 l3.5 7 7.5 1 -5.5 5 1.5 7.5 -7 -3.5 -7 3.5 1.5 -7.5 -5.5 -5 7.5 -1z' fill='#FFD36B' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M28 54 C22 72 28 84 36 82 C30 74 32 64 36 58Z M92 54 C98 72 92 84 84 82 C90 74 88 64 84 58Z' fill='#F6A9BD' stroke='#513568' stroke-width='2.5'/><rect x='46' y='98' width='10' height='12' rx='3' fill='#8A5A5A' stroke='#513568' stroke-width='2.5'/><rect x='64' y='98' width='10' height='12' rx='3' fill='#8A5A5A' stroke='#513568' stroke-width='2.5'/><path d='M40 100 L46 76 H74 L80 100Z' fill='#FFF1DC' stroke='#513568' stroke-width='2.5' stroke-linejoin='round'/><circle cx='60' cy='50' r='28' fill='#F6A9BD' stroke='#513568' stroke-width='2.5'/><path d='M36 54 Q36 34 60 32 Q84 34 84 54 Q84 72 60 72 Q36 72 36 54Z' fill='#FFF1E6'/><path d='M34 48 Q40 26 60 24 Q82 26 86 48 Q76 40 70 34 Q66 42 58 40 Q52 34 46 42 Q40 40 34 48Z' fill='#F6A9BD' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M48 78 L60 82 L72 78 L72 88 L60 84 L48 88Z' fill='#B69BEE' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M60 79 l2 4 4.4 .6 -3.2 3 .8 4.4 -4 -2.2 -4 2.2 .8 -4.4 -3.2 -3 4.4 -.6z' fill='#FFD36B'/><ellipse cx='45' cy='57' rx='5' ry='3' fill='#F7A1A8' opacity='.8'/><ellipse cx='75' cy='57' rx='5' ry='3' fill='#F7A1A8' opacity='.8'/><circle cx='50' cy='50' r='3.6' fill='#352343'/><circle cx='51.2' cy='48.8' r='1.1' fill='#fff'/><circle cx='70' cy='50' r='3.6' fill='#352343'/><circle cx='71.2' cy='48.8' r='1.1' fill='#fff'/><path d='M56 57 Q60 61 64 57' stroke='#352343' stroke-width='2.2' fill='none' stroke-linecap='round'/></svg>
```

### 정답·기쁨 (happy)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="루미 정답·기쁨" xmlns="http://www.w3.org/2000/svg"><ellipse cx='60' cy='112' rx='26' ry='4' fill='#000' opacity='.08'/><path d='M84 30 L104 6' stroke='#513568' stroke-width='0' /><line x1='86' y1='94' x2='98' y2='52' stroke='#B97A4A' stroke-width='4' stroke-linecap='round'/><path d='M98 40 l3.5 7 7.5 1 -5.5 5 1.5 7.5 -7 -3.5 -7 3.5 1.5 -7.5 -5.5 -5 7.5 -1z' fill='#FFD36B' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M28 54 C22 72 28 84 36 82 C30 74 32 64 36 58Z M92 54 C98 72 92 84 84 82 C90 74 88 64 84 58Z' fill='#F6A9BD' stroke='#513568' stroke-width='2.5'/><rect x='46' y='98' width='10' height='12' rx='3' fill='#8A5A5A' stroke='#513568' stroke-width='2.5'/><rect x='64' y='98' width='10' height='12' rx='3' fill='#8A5A5A' stroke='#513568' stroke-width='2.5'/><path d='M40 100 L46 76 H74 L80 100Z' fill='#FFF1DC' stroke='#513568' stroke-width='2.5' stroke-linejoin='round'/><circle cx='60' cy='50' r='28' fill='#F6A9BD' stroke='#513568' stroke-width='2.5'/><path d='M36 54 Q36 34 60 32 Q84 34 84 54 Q84 72 60 72 Q36 72 36 54Z' fill='#FFF1E6'/><path d='M34 48 Q40 26 60 24 Q82 26 86 48 Q76 40 70 34 Q66 42 58 40 Q52 34 46 42 Q40 40 34 48Z' fill='#F6A9BD' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M48 78 L60 82 L72 78 L72 88 L60 84 L48 88Z' fill='#B69BEE' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M60 79 l2 4 4.4 .6 -3.2 3 .8 4.4 -4 -2.2 -4 2.2 .8 -4.4 -3.2 -3 4.4 -.6z' fill='#FFD36B'/><ellipse cx='45' cy='57' rx='5' ry='3' fill='#F7A1A8' opacity='.8'/><ellipse cx='75' cy='57' rx='5' ry='3' fill='#F7A1A8' opacity='.8'/><path d='M46 51 Q50 46 54 51' fill='none' stroke='#352343' stroke-width='2.4' stroke-linecap='round'/><path d='M66 51 Q70 46 74 51' fill='none' stroke='#352343' stroke-width='2.4' stroke-linecap='round'/><path d='M55 56 Q60 65 65 56Z' fill='#352343'/><path d='M100 14 l2.5 6 6 2.5 -6 2.5 -2.5 6 -2.5 -6 -6 -2.5 6 -2.5z' fill='#FFD36B'/></svg>
```

### 오답·갸웃 (confused)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="루미 오답·갸웃" xmlns="http://www.w3.org/2000/svg"><ellipse cx='60' cy='112' rx='26' ry='4' fill='#000' opacity='.08'/><path d='M84 30 L104 6' stroke='#513568' stroke-width='0' /><line x1='86' y1='94' x2='98' y2='52' stroke='#B97A4A' stroke-width='4' stroke-linecap='round'/><path d='M98 40 l3.5 7 7.5 1 -5.5 5 1.5 7.5 -7 -3.5 -7 3.5 1.5 -7.5 -5.5 -5 7.5 -1z' fill='#FFD36B' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M28 54 C22 72 28 84 36 82 C30 74 32 64 36 58Z M92 54 C98 72 92 84 84 82 C90 74 88 64 84 58Z' fill='#F6A9BD' stroke='#513568' stroke-width='2.5'/><rect x='46' y='98' width='10' height='12' rx='3' fill='#8A5A5A' stroke='#513568' stroke-width='2.5'/><rect x='64' y='98' width='10' height='12' rx='3' fill='#8A5A5A' stroke='#513568' stroke-width='2.5'/><path d='M40 100 L46 76 H74 L80 100Z' fill='#FFF1DC' stroke='#513568' stroke-width='2.5' stroke-linejoin='round'/><circle cx='60' cy='50' r='28' fill='#F6A9BD' stroke='#513568' stroke-width='2.5'/><path d='M36 54 Q36 34 60 32 Q84 34 84 54 Q84 72 60 72 Q36 72 36 54Z' fill='#FFF1E6'/><path d='M34 48 Q40 26 60 24 Q82 26 86 48 Q76 40 70 34 Q66 42 58 40 Q52 34 46 42 Q40 40 34 48Z' fill='#F6A9BD' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M48 78 L60 82 L72 78 L72 88 L60 84 L48 88Z' fill='#B69BEE' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M60 79 l2 4 4.4 .6 -3.2 3 .8 4.4 -4 -2.2 -4 2.2 .8 -4.4 -3.2 -3 4.4 -.6z' fill='#FFD36B'/><ellipse cx='45' cy='57' rx='5' ry='3' fill='#F7A1A8' opacity='.8'/><ellipse cx='75' cy='57' rx='5' ry='3' fill='#F7A1A8' opacity='.8'/><circle cx='50' cy='50' r='3.6' fill='#352343'/><circle cx='51.2' cy='48.8' r='1.1' fill='#fff'/><circle cx='70' cy='51' r='3.6' fill='#352343'/><circle cx='71.2' cy='49.8' r='1.1' fill='#fff'/><ellipse cx='60' cy='59' rx='2' ry='2.6' fill='#352343'/><text x='100' y='26' font-family='sans-serif' font-weight='700' font-size='20' fill='#A58AE8' text-anchor='middle'>?</text></svg>
```

### 응원 (cheer)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="루미 응원" xmlns="http://www.w3.org/2000/svg"><ellipse cx='60' cy='112' rx='26' ry='4' fill='#000' opacity='.08'/><path d='M84 30 L104 6' stroke='#513568' stroke-width='0' /><line x1='86' y1='94' x2='98' y2='52' stroke='#B97A4A' stroke-width='4' stroke-linecap='round'/><path d='M98 40 l3.5 7 7.5 1 -5.5 5 1.5 7.5 -7 -3.5 -7 3.5 1.5 -7.5 -5.5 -5 7.5 -1z' fill='#FFD36B' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M28 54 C22 72 28 84 36 82 C30 74 32 64 36 58Z M92 54 C98 72 92 84 84 82 C90 74 88 64 84 58Z' fill='#F6A9BD' stroke='#513568' stroke-width='2.5'/><rect x='46' y='98' width='10' height='12' rx='3' fill='#8A5A5A' stroke='#513568' stroke-width='2.5'/><rect x='64' y='98' width='10' height='12' rx='3' fill='#8A5A5A' stroke='#513568' stroke-width='2.5'/><path d='M40 100 L46 76 H74 L80 100Z' fill='#FFF1DC' stroke='#513568' stroke-width='2.5' stroke-linejoin='round'/><circle cx='60' cy='50' r='28' fill='#F6A9BD' stroke='#513568' stroke-width='2.5'/><path d='M36 54 Q36 34 60 32 Q84 34 84 54 Q84 72 60 72 Q36 72 36 54Z' fill='#FFF1E6'/><path d='M34 48 Q40 26 60 24 Q82 26 86 48 Q76 40 70 34 Q66 42 58 40 Q52 34 46 42 Q40 40 34 48Z' fill='#F6A9BD' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M48 78 L60 82 L72 78 L72 88 L60 84 L48 88Z' fill='#B69BEE' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M60 79 l2 4 4.4 .6 -3.2 3 .8 4.4 -4 -2.2 -4 2.2 .8 -4.4 -3.2 -3 4.4 -.6z' fill='#FFD36B'/><ellipse cx='45' cy='57' rx='5' ry='3' fill='#F7A1A8' opacity='.8'/><ellipse cx='75' cy='57' rx='5' ry='3' fill='#F7A1A8' opacity='.8'/><path d='M46 51 Q50 46 54 51' fill='none' stroke='#352343' stroke-width='2.4' stroke-linecap='round'/><circle cx='70' cy='50' r='3.6' fill='#352343'/><circle cx='71.2' cy='48.8' r='1.1' fill='#fff'/><path d='M55 56 Q60 63 65 56' stroke='#352343' stroke-width='2.2' fill='none' stroke-linecap='round'/><path d='M100 26 c-5 -5 -12 0 -6 6 l6 6 6 -6 c6 -6 -1 -11 -6 -6z' fill='#E87985'/></svg>
```

## 10. 아이템 (루미 전용)
상점, 보상, 먹이 주기, 꾸미기에 쓰는 아이템이다. 모두 viewBox 0 0 120 120으로 그렸다.
‘착용’ 아이템은 캐릭터 SVG와 같은 좌표계라서, 캐릭터 SVG 위에 같은 크기·같은 위치로 겹쳐 놓으면(또는 캐릭터 <svg> 안에 내용을 이어 붙이면) 바로 착용한 모습이 된다.
더 필요한 아이템은 이 아이템들과 어울리는 분위기로 새로 그려 추가한다.

### 착용 예시 (캐릭터 + 착용 아이템 겹치기)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="루미 착용 예시" xmlns="http://www.w3.org/2000/svg"><ellipse cx='60' cy='112' rx='26' ry='4' fill='#000' opacity='.08'/><path d='M84 30 L104 6' stroke='#513568' stroke-width='0' /><line x1='86' y1='94' x2='98' y2='52' stroke='#B97A4A' stroke-width='4' stroke-linecap='round'/><path d='M98 40 l3.5 7 7.5 1 -5.5 5 1.5 7.5 -7 -3.5 -7 3.5 1.5 -7.5 -5.5 -5 7.5 -1z' fill='#FFD36B' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M28 54 C22 72 28 84 36 82 C30 74 32 64 36 58Z M92 54 C98 72 92 84 84 82 C90 74 88 64 84 58Z' fill='#F6A9BD' stroke='#513568' stroke-width='2.5'/><rect x='46' y='98' width='10' height='12' rx='3' fill='#8A5A5A' stroke='#513568' stroke-width='2.5'/><rect x='64' y='98' width='10' height='12' rx='3' fill='#8A5A5A' stroke='#513568' stroke-width='2.5'/><path d='M40 100 L46 76 H74 L80 100Z' fill='#FFF1DC' stroke='#513568' stroke-width='2.5' stroke-linejoin='round'/><circle cx='60' cy='50' r='28' fill='#F6A9BD' stroke='#513568' stroke-width='2.5'/><path d='M36 54 Q36 34 60 32 Q84 34 84 54 Q84 72 60 72 Q36 72 36 54Z' fill='#FFF1E6'/><path d='M34 48 Q40 26 60 24 Q82 26 86 48 Q76 40 70 34 Q66 42 58 40 Q52 34 46 42 Q40 40 34 48Z' fill='#F6A9BD' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M48 78 L60 82 L72 78 L72 88 L60 84 L48 88Z' fill='#B69BEE' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M60 79 l2 4 4.4 .6 -3.2 3 .8 4.4 -4 -2.2 -4 2.2 .8 -4.4 -3.2 -3 4.4 -.6z' fill='#FFD36B'/><ellipse cx='45' cy='57' rx='5' ry='3' fill='#F7A1A8' opacity='.8'/><ellipse cx='75' cy='57' rx='5' ry='3' fill='#F7A1A8' opacity='.8'/><path d='M46 51 Q50 46 54 51' fill='none' stroke='#352343' stroke-width='2.4' stroke-linecap='round'/><path d='M66 51 Q70 46 74 51' fill='none' stroke='#352343' stroke-width='2.4' stroke-linecap='round'/><path d='M55 56 Q60 65 65 56Z' fill='#352343'/><path d='M100 14 l2.5 6 6 2.5 -6 2.5 -2.5 6 -2.5 -6 -6 -2.5 6 -2.5z' fill='#FFD36B'/></svg>
```

## 11. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#F3EDFF; --card:#FFF8E7; --primary:#A58AE8; --primary-ink:#352343; --primary-dark:#7E63C9;
  --secondary:#92CDED; --accent:#FFD36B; --ink:#352343; --line:#513568; --good:#65C99A; --bad:#E87985;
  --r:20px; --bw:2.5px; --shadow:0 6px 0 #DCCEF7; --btn-shadow:0 5px 0 #7E63C9;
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
.t-card,.t-choice,.t-chip,.t-bubble{border-color:#CDBDF0}.t-progress span{background:linear-gradient(90deg,#A58AE8,#92CDED)}.t-progress{background:#E6DDFA}
```

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class='decor d1' viewBox='0 0 120 50'><path d='M90 6 l4 9 10 1.5 -7 7 2 10 -9 -5 -9 5 2 -10 -7 -7 10 -1.5z' fill='#FFD36B' stroke='#513568' stroke-width='2' stroke-linejoin='round'/><path d='M40 18 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z' fill='#92CDED'/></svg><svg class='decor d2' viewBox='0 0 120 40'><path d='M20 30 a14 14 0 1 0 14 -18 a11 11 0 1 1 -14 18z' fill='#FFD36B'/><path d='M80 14 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z' fill='#A58AE8'/></svg>
```
