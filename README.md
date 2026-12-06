# 수학 수업 웹앱 프롬프트 메이커

생성형 AI(Claude, ChatGPT, Gemini 등)로 수학 수업용 웹앱을 만들 때, 한 번에 원하는 결과를 얻을 수 있는 프롬프트를 단계별 선택으로 완성해 주는 도구입니다.

사이트 주소: https://heewonsong1114.github.io/math-app-prompt-maker/

## 파일 구성

| 파일 | 내용 | 고칠 일 |
|---|---|---|
| `config.js` | 제목, 안내 문구, 버튼 이름, 선택지, 단원 목록, 예시, 프롬프트에 들어가는 문장 | **문구는 대부분 여기서 수정** |
| `index.html` | 화면 뼈대, [배포 안내]·[활용 팁] 탭의 글 | ✏️ 표시가 있는 부분만 |
| `style.css` | 색, 글자 크기, 배치 | 색을 바꾸고 싶을 때 맨 위 `:root` |
| `app.js` | 동작 코드 | 고칠 필요 없음 |

## 문구 고치는 방법 (GitHub 웹에서)

1. 저장소에서 고칠 파일(예: `config.js`)을 누릅니다.
2. 오른쪽 위 연필 아이콘(Edit this file)을 누릅니다.
3. 따옴표(`"..."`) 안의 글자만 고칩니다. 따옴표, 쉼표, 괄호는 지우지 마세요.
4. `v:"..."`는 프로그램이 쓰는 이름표이므로 바꾸지 않습니다.
5. 오른쪽 위 **Commit changes**를 누르면 1~2분 뒤 사이트에 반영됩니다.

### 자주 고치는 곳 (`config.js`)

- 사이트 제목·부제: `SITE`
- 단계 이름·안내 문장·입력칸 예시: `STEP_LIST`
- 단계 순서: `STEP_ORDER` (목록 순서만 바꾸면 화면 순서가 바뀜)
- 버튼 이름·알림 문구: `TEXT`
- 단원 목록: `UNITS`
- 선택지(수업 형태, 기능 등)와 프롬프트에 들어갈 문장: `FORMS`, `FEATURES` 등의 `req`
- 프롬프트의 공통 문장(역할, 정확성, 점검 항목 등): `PROMPT`
- '예시로 채워 보기' 내용: `SAMPLE`

고친 뒤 화면이 하얗게 나오면 따옴표나 쉼표가 빠진 경우가 대부분입니다. GitHub의 **History**에서 이전 버전으로 되돌릴 수 있습니다.

## 배포
GitHub 저장소의 **Settings → Pages**에서 Source를 `Deploy from a branch`, Branch를 `main / (root)`로 지정하면 공개됩니다.

## 테마 레퍼런스 갤러리 (`themes/`)

- 주소: https://heewonsong1114.github.io/math-app-prompt-maker/themes/
- 테마마다 사람용 미리보기 페이지(`.html`)와 AI용 사양 원문(`.md`)이 있습니다. 프롬프트 메이커에서 테마를 고르면 두 링크와 핵심 사양이 프롬프트에 들어갑니다.
- 테마를 고치거나 추가하려면 `tools/build_themes.py`의 `THEMES`를 고친 뒤 실행합니다.
  - `python3 tools/build_themes.py` → 페이지·사양·갤러리·`themes/themes.js` 생성
  - `python3 tools/make_thumbs.py` → 미리보기 이미지(`themes/thumbs/`) 생성
- `.nojekyll` 파일은 `.md` 사양 파일이 원문 그대로 열리도록 하는 설정이니 지우지 마세요.
