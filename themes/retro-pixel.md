# 디자인 레퍼런스: 레트로 픽셀 게임

이 문서는 수학 수업 웹앱을 만들 때 쓰는 디자인 사양이다. 아래 색, 글꼴, 구성 요소 CSS, 캐릭터 SVG를 그대로 가져다 쓰고,
문제 내용과 기능은 사용자의 프롬프트를 따른다.

- 미리보기 페이지: https://heewonsong1114.github.io/math-app-prompt-maker/themes/retro-pixel.html

## 1. 콘셉트
옛날 휴대용 게임기 화면처럼 각진 픽셀 세계. 모든 상자는 굵은 테두리와 딱 떨어지는 그림자를 가진다. 밝은 연두색 화면 위에서 스테이지를 깨 나간다.

## 2. 색상 팔레트 (역할 · 이름 · 코드)
- 배경: 게임기 화면 `#E9F5D6`
- 카드: 밝은 화면 `#F8FFF0`
- 주색: 도트 초록 `#3A7D44`
- 보조: 코인 노랑 `#F2C14E`
- 강조: 하트 빨강 `#E4572E`
- 글자: 진초록 `#1F3A2B`
- 선: 진초록 테두리 `#1F3A2B`
- 정답: 초록 `#3A7D44`
- 오답: 빨강 `#E4572E`

## 3. 글꼴
- 제목: Galmuri11 / 본문: Galmuri11
- 불러오기: `<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/galmuri@2.40.3/dist/galmuri.css">`

## 4. 모양 규칙
- 모서리 둥글기 0px, 테두리 3px, 카드 그림자 `4px 4px 0 #1F3A2B`, 버튼 그림자 `4px 4px 0 #1F3A2B`
- 배경: `background-color:#E9F5D6;background-image:linear-gradient(rgba(31,58,43,.05) 50%, transparent 50%);background-size:100% 4px;`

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

## 9. 캐릭터: 픽셀이
16×16 픽셀로 그린 연두색 동글이. 진초록 1픽셀 외곽선, 2픽셀 점 눈, 분홍 볼. 모든 도형은 정사각형 픽셀로만.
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

### 픽셀 깃발 · 소품
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀 깃발" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="24" y="8" width="16" height="88" fill="#1F3A2B"/><rect x="40" y="16" width="40" height="8" fill="#E4572E"/><rect x="40" y="24" width="56" height="8" fill="#E4572E"/><rect x="40" y="32" width="72" height="8" fill="#E4572E"/><rect x="40" y="40" width="56" height="8" fill="#E4572E"/><rect x="40" y="48" width="40" height="8" fill="#E4572E"/><rect x="24" y="96" width="32" height="8" fill="#1F3A2B"/><rect x="24" y="104" width="48" height="8" fill="#1F3A2B"/></g></svg>
```

### 착용 예시 (캐릭터 + 착용 아이템 겹치기)
```svg
<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="픽셀이 착용 예시" xmlns="http://www.w3.org/2000/svg"><g shape-rendering="crispEdges"><rect x="102" y="11" width="7" height="7" fill="#F2C14E"/><rect x="32" y="18" width="56" height="7" fill="#1F3A2B"/><rect x="95" y="18" width="7" height="7" fill="#F2C14E"/><rect x="109" y="18" width="7" height="7" fill="#F2C14E"/><rect x="18" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="25" width="56" height="7" fill="#9BD67B"/><rect x="88" y="25" width="14" height="7" fill="#1F3A2B"/><rect x="102" y="25" width="7" height="7" fill="#F2C14E"/><rect x="11" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="32" width="84" height="7" fill="#9BD67B"/><rect x="102" y="32" width="7" height="14" fill="#1F3A2B"/><rect x="18" y="39" width="7" height="7" fill="#9BD67B"/><rect x="25" y="39" width="14" height="7" fill="#D9F5C4"/><rect x="39" y="39" width="63" height="7" fill="#9BD67B"/><rect x="4" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="46" width="14" height="7" fill="#9BD67B"/><rect x="25" y="46" width="7" height="7" fill="#D9F5C4"/><rect x="32" y="46" width="77" height="7" fill="#9BD67B"/><rect x="109" y="46" width="7" height="42" fill="#1F3A2B"/><rect x="11" y="53" width="98" height="7" fill="#9BD67B"/><rect x="11" y="60" width="28" height="7" fill="#9BD67B"/><rect x="39" y="60" width="7" height="7" fill="#1F3A2B"/><rect x="46" y="60" width="28" height="7" fill="#9BD67B"/><rect x="74" y="60" width="7" height="7" fill="#1F3A2B"/><rect x="81" y="60" width="28" height="7" fill="#9BD67B"/><rect x="11" y="67" width="21" height="7" fill="#9BD67B"/><rect x="32" y="67" width="7" height="7" fill="#1F3A2B"/><rect x="39" y="67" width="7" height="7" fill="#9BD67B"/><rect x="46" y="67" width="7" height="14" fill="#1F3A2B"/><rect x="53" y="67" width="14" height="7" fill="#9BD67B"/><rect x="67" y="67" width="7" height="14" fill="#1F3A2B"/><rect x="74" y="67" width="7" height="7" fill="#9BD67B"/><rect x="81" y="67" width="7" height="7" fill="#1F3A2B"/><rect x="88" y="67" width="21" height="7" fill="#9BD67B"/><rect x="11" y="74" width="14" height="7" fill="#9BD67B"/><rect x="25" y="74" width="7" height="7" fill="#F59E9E"/><rect x="32" y="74" width="14" height="7" fill="#9BD67B"/><rect x="53" y="74" width="14" height="7" fill="#E4572E"/><rect x="74" y="74" width="14" height="7" fill="#9BD67B"/><rect x="88" y="74" width="7" height="7" fill="#F59E9E"/><rect x="95" y="74" width="14" height="7" fill="#9BD67B"/><rect x="11" y="81" width="42" height="7" fill="#9BD67B"/><rect x="53" y="81" width="14" height="7" fill="#1F3A2B"/><rect x="67" y="81" width="42" height="7" fill="#9BD67B"/><rect x="11" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="88" width="84" height="7" fill="#9BD67B"/><rect x="102" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="32" y="95" width="56" height="7" fill="#9BD67B"/><rect x="88" y="95" width="14" height="7" fill="#1F3A2B"/><rect x="25" y="102" width="21" height="7" fill="#1F3A2B"/><rect x="53" y="102" width="14" height="7" fill="#1F3A2B"/><rect x="74" y="102" width="21" height="7" fill="#1F3A2B"/></g><g shape-rendering="crispEdges"><rect x="32" y="-3" width="7" height="7" fill="#1F3A2B"/><rect x="53" y="-3" width="14" height="14" fill="#1F3A2B"/><rect x="81" y="-3" width="7" height="7" fill="#1F3A2B"/><rect x="25" y="4" width="7" height="21" fill="#1F3A2B"/><rect x="32" y="4" width="7" height="7" fill="#F2C14E"/><rect x="39" y="4" width="7" height="7" fill="#1F3A2B"/><rect x="74" y="4" width="7" height="7" fill="#1F3A2B"/><rect x="81" y="4" width="7" height="7" fill="#F2C14E"/><rect x="88" y="4" width="7" height="21" fill="#1F3A2B"/><rect x="32" y="11" width="14" height="7" fill="#F2C14E"/><rect x="46" y="11" width="7" height="7" fill="#1F3A2B"/><rect x="53" y="11" width="14" height="7" fill="#F2C14E"/><rect x="67" y="11" width="7" height="7" fill="#1F3A2B"/><rect x="74" y="11" width="14" height="7" fill="#F2C14E"/><rect x="32" y="18" width="21" height="7" fill="#F2C14E"/><rect x="53" y="18" width="7" height="7" fill="#E4572E"/><rect x="60" y="18" width="28" height="7" fill="#F2C14E"/><rect x="25" y="25" width="70" height="7" fill="#1F3A2B"/></g><g shape-rendering="crispEdges"><rect x="11" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="88" width="84" height="7" fill="#E4572E"/><rect x="102" y="88" width="7" height="7" fill="#1F3A2B"/><rect x="18" y="95" width="28" height="7" fill="#1F3A2B"/><rect x="46" y="95" width="14" height="14" fill="#E4572E"/><rect x="60" y="95" width="42" height="7" fill="#1F3A2B"/></g></svg>
```

## 11. CSS (그대로 복사해서 사용)
```css
:root{
  --bg:#E9F5D6; --card:#F8FFF0; --primary:#3A7D44; --primary-ink:#FFFFFF; --primary-dark:#1F3A2B;
  --secondary:#F2C14E; --accent:#E4572E; --ink:#1F3A2B; --line:#1F3A2B; --good:#3A7D44; --bad:#E4572E;
  --r:0px; --bw:3px; --shadow:4px 4px 0 #1F3A2B; --btn-shadow:4px 4px 0 #1F3A2B;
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
.t-chip,.t-bubble,.t-choice{border-radius:0}.t-card,.t-btn,.t-choice,.t-chip,.t-bubble{border-color:#1F3A2B}.t-btn{border-color:#1F3A2B}.t-title{font-size:1.05em;line-height:1.4}.t-progress{border:3px solid #1F3A2B;border-radius:0}.t-progress span{border-radius:0;background:repeating-linear-gradient(90deg,#3A7D44 0 10px,#2F6A38 10px 12px)}.char svg{image-rendering:pixelated}
```

## 12. 배경 장식 SVG (문제 영역 밖, 화면 모서리에 배치)
```html
<svg class="decor d1" viewBox="0 0 120 40" shape-rendering="crispEdges"><g fill="#F2C14E" stroke="#1F3A2B" stroke-width="2"><rect x="10" y="10" width="16" height="16"/><rect x="40" y="10" width="16" height="16"/><rect x="70" y="10" width="16" height="16"/></g></svg><svg class="decor d2" viewBox="0 0 120 40" shape-rendering="crispEdges"><g fill="#E4572E"><rect x="10" y="10" width="6" height="6"/><rect x="22" y="10" width="6" height="6"/><rect x="4" y="16" width="30" height="6"/><rect x="10" y="22" width="18" height="6"/><rect x="16" y="28" width="6" height="6"/></g></svg>
```
