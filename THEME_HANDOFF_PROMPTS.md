# 테마 디자인을 다른 AI에게 맡길 때 쓰는 프롬프트

[ ] 안의 내용은 원하는 대로 바꿔서 쓰세요.

---

## 방법 A. GitHub 저장소를 직접 고치는 AI에게 (Gemini CLI, Jules, Codex, Cursor, Claude Code 등)

```
GitHub 저장소 https://github.com/HeewonSong1114/math-app-prompt-maker 의
‘테마 레퍼런스 사이트’ 디자인을 개편해 줘.

[먼저 할 일]
- 저장소의 AGENTS.md 와 THEME_DESIGN_GUIDE.md 를 끝까지 읽고 규칙을 지킬 것.
- 현재 사이트 https://heewonsong1114.github.io/math-app-prompt-maker/themes/ 와
  tools/themes/*.json 을 보고 지금 수준을 파악할 것.

[이 사이트의 역할]
여기 있는 캐릭터·아이템·배경 SVG는 선생님들이 다른 AI로 수학 수업 웹앱을 만들 때
그대로 복사해 쓰는 디자인 원본이다. 그래서 ‘보기 좋은 그림’이면서 ‘코드로 재사용하기 좋은 그림’이어야 한다.

[이번에 원하는 것]
1. 기존 6개 테마의 캐릭터를 더 귀엽고 개성 있게 다시 그리기
   - 표정 4종(기본·정답·오답·응원)은 몸은 같고 표정과 효과만 다르게
   - 지금보다 디테일(하이라이트, 그림자, 질감)을 살리되 SVG 크기는 가이드의 예산 안에서
2. 테마마다 배경 장면(scene, viewBox 0 0 400 300)을 새로 그려 넣기
   - 시작 화면·캐릭터 화면 배경으로 쓰이니 가운데는 차분하게 비워 둘 것
3. 아이템을 테마마다 8개 이상으로 늘리기 (착용 아이템은 캐릭터와 같은 좌표계로)
4. [새 테마 아이디어: 예) 바닷속 연구소, 겨울 눈마을, 공룡 탐험대]를 새 테마로 추가하기
5. [원하는 분위기·참고 사항을 자유롭게]

[지켜야 할 것]
- 고치는 파일은 tools/themes/*.json 이 원칙. themes/ 폴더의 생성 파일은 직접 고치지 말 것.
- 프롬프트 메이커 본체(index.html, app.js, config.js, style.css)는 고치지 말 것.
- 밝은 배경만, 어두운 배경에 흰 글씨 금지. 기존 유명 캐릭터·브랜드를 닮게 그리지 말 것.
- 그림은 전부 SVG 도형으로. 외부 이미지·<image>·<script> 금지.
- 수정 후 python3 tools/build_themes.py 검사를 통과시키고,
  생성된 themes/<id>.html 을 브라우저(데스크톱·휴대폰 너비)로 열어 직접 확인할 것.

[제출 방식]
- 새 브랜치에서 작업하고 Pull Request로 올릴 것(main에 직접 푸시 금지).
- PR 설명에 테마별로 바꾼 점, 새 캐릭터 이름과 설정, 확인한 화면 캡처를 적을 것.
```

---

## 방법 B. 디자인만 만들어 주는 AI에게 (Gemini, ChatGPT 등 대화형)

결과로 받은 JSON 파일은 ① GitHub 저장소의 `tools/themes/` 폴더에 올리거나(자동으로 사이트에 반영됨) ② Claude에게 전달하면 됩니다. 한 번에 테마 하나씩 요청하는 것이 좋습니다.

```
고등학교 수학 수업용 웹앱에 쓸 ‘디자인 테마’ 하나를 만들어 줘.
결과는 아래 형식의 JSON 파일 하나로 줘. 채팅창에 코드를 늘어놓지 말고 캔버스나 내려받을 수 있는 파일로 줄 것.
파일 이름은 <id>.json 으로 할 것.

[테마 주제] [예) 바닷속 연구소 — 잠수정을 타고 해저 연구소를 탐험하며 문제를 푼다]
[원하는 분위기] [예) 맑고 시원한 하늘색·민트, 귀여운 해달 캐릭터]
(참고용 기존 테마: https://heewonsong1114.github.io/math-app-prompt-maker/themes/ — 열 수 없으면 무시해도 됨)

[이 디자인의 용도]
선생님들이 다른 AI에게 수업 웹앱을 만들어 달라고 할 때, 이 JSON 안의 색·글꼴·CSS·캐릭터·아이템 SVG를
그대로 복사해서 쓴다. 그래서 그림은 반드시 SVG 코드로, 재사용하기 좋게 그려야 한다.

[디자인 규칙]
- 밝은 배경만. 어두운 배경에 흰 글씨 금지. 글자색과 배경색의 명도 대비는 4.5 이상.
- 모든 그림은 SVG 도형(path, circle, rect 등)으로 직접 그릴 것. <image>, 외부 이미지 주소, <script> 금지.
- 유명 캐릭터·브랜드·게임 캐릭터를 닮게 그리지 말고 완전히 새로운 캐릭터로.
- 캐릭터와 아이템은 모두 viewBox "0 0 120 120" 좌표계 안에 그리고, JSON에는 <svg> 겉 태그 없이 안쪽 내용만 넣을 것.
- 캐릭터 표정 4종(basic 기본, happy 정답·기쁨, confused 오답·갸웃, cheer 응원)은 몸은 똑같고 표정과 작은 효과만 다르게.
- ‘착용’ 아이템(모자, 스카프 등)은 캐릭터와 같은 좌표에 그려서, 캐릭터 위에 그대로 겹치면 입은 모습이 되게 할 것.
- 배경 장면(scene)은 viewBox "0 0 400 300", 가운데에 글자가 올라가므로 가운데는 차분하게.
- 한글 글꼴은 Google Fonts에서 불러올 수 있는 것만(예: Jua, Gowun Dodum, Gaegu, Do Hyeon, Sunflower).
- JSON 전체는 30KB 이하. 숫자는 소수 첫째 자리까지만, 반복되는 모양은 <g>로 묶기.
- SVG 속성은 작은따옴표로 쓸 것(fill='#fff'). 큰따옴표를 쓰면 JSON이 깨진다.
- 수학 용어는 바꾸지 말 것. vocab(세계관 표현)은 점수·단계·버튼 이름 같은 게임 요소에만.

[JSON 형식 — 필드 이름과 role·from·kind 값은 그대로 쓸 것]
{
 "id": "영어소문자-하이픈",
 "order": 10,
 "name": "테마 이름",
 "short": "한 줄 소개",
 "concept": "세계관 설명 2~3문장",
 "palette": [
  {"role":"배경","name":"색 이름","hex":"#RRGGBB"},
  {"role":"카드","name":"","hex":""}, {"role":"주색","name":"","hex":""}, {"role":"보조","name":"","hex":""},
  {"role":"강조","name":"","hex":""}, {"role":"글자","name":"","hex":""}, {"role":"선","name":"","hex":""},
  {"role":"정답","name":"","hex":""}, {"role":"오답","name":"","hex":""}
 ],
 "primary_ink": "주색 버튼 글자색",
 "primary_dark": "주색보다 진한 색(버튼 테두리·그림자)",
 "fonts": {"head":"제목 글꼴","body":"본문 글꼴","css":"https://fonts.googleapis.com/css2?family=...&display=swap"},
 "radius": "모서리 둥글기 예: 20px",
 "bw": "테두리 두께 예: 2px",
 "shadow": "카드 그림자 CSS",
 "btn_shadow": "버튼 그림자 CSS",
 "bg_css": "화면 배경 CSS (밝은 색 + 점무늬·격자·그라데이션 등)",
 "extra_css": "이 테마만의 추가 CSS(선택). 사용할 수 있는 클래스: .t-card .t-btn .t-choice .t-chip .t-progress .t-bubble .t-title",
 "decor": "<svg class='decor d1' viewBox='0 0 120 50'>…</svg><svg class='decor d2' viewBox='0 0 120 40'>…</svg>",
 "scene": "<g>…배경 장면…</g>",
 "character": {
  "name": "캐릭터 이름",
  "desc": "생김새 설명 한 문장",
  "svg": {"basic":"…","happy":"…","confused":"…","cheer":"…"}
 },
 "items": [
  {"name":"아이템 이름","kind":"착용(머리)","svg":"…"},
  {"name":"","kind":"착용(몸)","svg":""},
  {"name":"","kind":"먹이","svg":""},
  {"name":"","kind":"소품","svg":""}
  (8개 이상, kind는 착용(머리)·착용(몸)·먹이·소품 중 하나)
 ],
 "vocab": [
  {"from":"점수","to":""}, {"from":"단계·레벨","to":""}, {"from":"시작하기","to":""},
  {"from":"다음 문제","to":""}, {"from":"정답","to":""}, {"from":"오답","to":""}, {"from":"결과 화면","to":""}
 ],
 "motion": ["움직임 설명 문장 3~4개"],
 "dos": ["꼭 지킬 디자인 규칙 3개"],
 "donts": ["피할 것 3개"]
}

[마지막 점검]
- JSON 문법이 맞는지(큰따옴표·쉼표) 직접 확인할 것.
- 표정 4종, 착용 아이템을 캐릭터에 겹친 모습, 배경 장면을 미리보기로 한 번 그려 보고 어색한 곳을 고친 뒤 줄 것.
```
