# 테마 레퍼런스 디자인 가이드

수학 수업 웹앱 프롬프트 메이커의 **테마 레퍼런스 사이트**(`themes/`)를 디자인하는 사람과 AI를 위한 안내서입니다.
이 사이트의 캐릭터·아이템·배경은 다른 생성형 AI가 수업 웹앱을 만들 때 **그대로 복사해 쓰는 디자인 원본**입니다.
그래서 예쁘기만 해서는 안 되고, 아래 규칙을 지켜야 합니다.

- 사이트: https://heewonsong1114.github.io/math-app-prompt-maker/themes/
- 프롬프트 메이커: https://heewonsong1114.github.io/math-app-prompt-maker/

---

## 1. 구조: 테마 하나 = JSON 파일 하나

```
tools/themes/<id>.json      ← 디자인 원본 (여기만 고치거나 추가)
tools/build_themes.py       ← JSON을 검사하고 페이지를 만드는 프로그램
tools/make_thumbs.py        ← 미리보기 이미지(PNG)를 찍는 프로그램
themes/                     ← 자동 생성 결과물 (직접 고치지 말 것)
  <id>.html   사람용 미리보기 페이지
  <id>.md     AI용 사양 문서
  thumbs/<id>.png, index.html, themes.json, themes.js
```

`main` 브랜치에 `tools/themes/*.json`이 올라가면 **GitHub Actions(테마 자동 빌드)**가 검사, 페이지 생성, 미리보기 이미지 생성, 커밋을 자동으로 합니다.
그래서 JSON 파일만 GitHub 웹에서 올려도 몇 분 뒤 사이트와 프롬프트 메이커에 반영됩니다.

직접 확인하려면:

```bash
python3 tools/build_themes.py     # 검사 + 페이지 생성 (검사 실패 시 ✗ 항목 출력 후 중단)
python3 tools/make_thumbs.py      # 미리보기 이미지 (pip install playwright pillow && python -m playwright install chromium)
```

## 2. 고쳐도 되는 것 / 고치면 안 되는 것

| 고쳐도 됨 | 고치면 안 됨 |
|---|---|
| `tools/themes/*.json` 수정·추가·삭제 | `themes/` 안의 생성 파일 직접 수정 |
| 필요하면 `tools/build_themes.py`의 페이지 모양(CSS·배치) 개선 | JSON 필드 이름, 팔레트 역할 이름, 세계관 표현 키, 아이템 종류 이름 변경 |
| | `themes.js` 항목 이름(`v, label, desc, character, page, spec, summary, specText`) 변경 |
| | `index.html`, `app.js`, `config.js`, `style.css`(프롬프트 메이커 본체) |
| | `BASE_URL`, 테마 `id`(이미 공유된 링크가 깨짐) |

## 3. 디자인 규칙 (검사 프로그램이 일부를 자동으로 확인합니다)

1. **밝은 배경만.** 어두운 배경에 흰 글씨 조합은 쓰지 않습니다. 배경 밝기와 글자 대비(4.5 이상)는 자동 검사합니다.
2. **그림은 전부 SVG 도형으로 직접 그립니다.** `<image>`, 외부 이미지 주소, `<script>`는 쓸 수 없습니다. 생성된 앱이 인터넷 없이도 그림을 보여야 하기 때문입니다.
3. **기존 저작물 금지.** 유명 캐릭터, 브랜드 로고, 게임 캐릭터를 닮게 그리지 않습니다. 완전히 새로운 캐릭터만 그립니다.
4. **캐릭터는 표정 4종**(`basic` 기본, `happy` 정답·기쁨, `confused` 오답·갸웃, `cheer` 응원)을 그립니다. 몸은 같고 표정과 작은 효과(반짝이, 물음표, 하트 등)만 바뀌어야 합니다.
5. **캐릭터와 아이템은 모두 `viewBox="0 0 120 120"` 좌표계**로 그리고, JSON에는 `<svg>` 겉 태그 없이 **안쪽 내용만** 넣습니다(겉 태그가 있으면 자동으로 떼어 냄).
6. **착용 아이템은 캐릭터와 같은 좌표에 그립니다.** 캐릭터 SVG 위에 같은 크기로 겹치면 바로 입은 모습이 되어야 합니다(모자는 머리 위치, 스카프는 몸 위치). 사이트의 ‘착용 예시’에서 확인할 수 있습니다.
7. **크기 예산.** JSON 하나는 30KB 이하를 권장합니다. 이 사양이 다른 AI의 프롬프트에 그대로 들어가기 때문입니다. 같은 모양은 `<g>`로 묶고, 숫자는 소수 첫째 자리까지만 씁니다.
8. **수학 용어는 바꾸지 않습니다.** 세계관 표현(`vocab`)은 점수·단계·버튼 이름 같은 게임 요소에만 씁니다.
9. **한글 글꼴**은 Google Fonts(또는 jsdelivr)에서 불러올 수 있는 것만 씁니다. 예: Jua, Gowun Dodum, Gaegu, Do Hyeon, Sunflower, Gowun Batang, Galmuri11

## 4. JSON 형식

기존 테마 파일(예: `tools/themes/animal-village.json`)을 복사해서 시작하면 가장 쉽습니다.

| 필드 | 내용 |
|---|---|
| `id` | 영어 소문자·숫자·하이픈. 파일 이름과 같아야 함 (예: `ocean-lab`) |
| `order` | 갤러리 표시 순서 (숫자) |
| `name` / `short` / `concept` | 테마 이름 / 한 줄 소개 / 세계관 설명 2~3문장 |
| `palette` | `{role, name, hex}` 9개. role은 반드시 `배경, 카드, 주색, 보조, 강조, 글자, 선, 정답, 오답` |
| `primary_ink`, `primary_dark` | 주색 버튼의 글자색, 주색 버튼 테두리·그림자용 진한 색 |
| `fonts` | `{head, body, css}` 제목 글꼴, 본문 글꼴, 불러올 CSS 주소 |
| `radius`, `bw`, `shadow`, `btn_shadow` | 모서리 둥글기, 테두리 두께, 카드 그림자, 버튼 그림자 (CSS 값) |
| `bg_css` | 화면 배경 CSS (점무늬·격자·그라데이션 등, 밝게) |
| `extra_css` | 이 테마만의 추가 CSS (선택) |
| `decor` | 화면 모서리에 놓는 작은 장식 SVG 2개 (`class="decor d1"`, `class="decor d2"`) |
| `scene` | **(선택) 배경 장면 SVG**, `viewBox="0 0 400 300"`. 시작 화면·캐릭터 화면 전체 배경. 가운데는 글자가 올라가므로 차분하게 비워 둘 것. 있으면 `decor` 대신 시작 화면에 쓰임 |
| `character` | `{name, desc, svg:{basic, happy, confused, cheer}}` |
| `items` | `{name, kind, svg 또는 img, use}` 6개 이상. kind는 `착용(머리)`, `착용(몸)`, `먹이`, `능력`, `소품`, `보상` 중 하나. `use`는 대표 게임 속 쓰임(예: “생명 1 회복”) |
| `game` | 대표 게임 형태. `genre`(영문 id), `label`, `emoji`, `pitch`(한 줄 소개), `loop`(게임 방법 단계), `layout`(화면 구성), `math`(문제가 들어가는 자리), `rules`, `rewards`, `extra_art`(그림 파일에 없어 AI가 그릴 것), `fits`(잘 맞는 수업). 테마마다 서로 다른 장르로 |
| `vocab` | `{from, to}` 목록. from에 반드시 `점수, 단계·레벨, 시작하기, 다음 문제, 정답, 오답, 결과 화면` 포함 |
| `motion`, `dos`, `donts` | 움직임 설명, 꼭 지킬 것, 피할 것 (문장 목록) |

JSON 안의 SVG에서 큰따옴표는 `\"`로 써야 합니다. 작은따옴표 속성(`fill='#fff'`)을 쓰면 더 편합니다.

## 5. 작업 순서

1. 기존 테마 페이지와 사양(`themes/<id>.md`)을 보고 현재 수준을 확인합니다.
2. `tools/themes/`에서 JSON을 고치거나 새로 만듭니다.
3. `python3 tools/build_themes.py`로 검사를 통과시킵니다.
4. `themes/<id>.html`을 브라우저로 열어 캐릭터 표정 4종, 착용 예시, 아이템, 미리보기 화면을 눈으로 확인합니다. 휴대폰 너비(390px)도 확인합니다.
5. 가능하면 `python3 tools/make_thumbs.py`로 미리보기 이미지를 만듭니다(못 해도 GitHub Actions가 만듭니다).
6. 새 브랜치에서 커밋하고 Pull Request로 올립니다. PR 설명에 바꾼 테마와 새 캐릭터 소개를 적습니다.
