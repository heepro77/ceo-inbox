# 업무 의견 입력 (ceo-inbox)

업무 항목마다 직접 글로 의견·지시를 적어 저장하고, **작성한 의견을 한 번에 모아서 복사**해 밤이쿠에게 전달하는 독립 웹앱(PWA).

- 배포: https://heepro77.github.io/ceo-inbox/
- 홈 화면에 추가(PWA) 지원 — 오프라인에서도 열림
- 하단 탭(아이콘 없는 글자만): **미작성 · 작성됨 · 전체**
- 색상: 아직 의견을 적지 않은 카드는 은은한 붉은색, 저장하면 초록색으로 전환 (액션 버튼은 민트/파랑 계열)
- 카드는 **제목 + 한 줄 요약**만 보이게 접혀 있고, 누르면 상세 내용 · 상태 버튼(진행/보류/중단) · 큰 입력칸 · 저장 · 이 건만 복사가 열림
- 상단 `+ 새 업무 추가`로 목록에 없는 업무도 직접 추가 가능
- 입력 내용은 기기 브라우저의 `localStorage`(`ceo-inbox:data:v1`)에 저장 — 서버 없음, 비용 0원
- URL 해시(`#tab=…`, `#item=…`, `#new`) + `history.pushState`/`popstate` 기반이라 안드로이드 뒤로 가기로 앱이 꺼지지 않고 목록/이전 탭으로 돌아감

## 복사 형식

작성한 항목마다 한 줄씩:

```
[제목] (상태) 의견 내용
```

여러 건은 빈 줄 하나로 구분해 붙습니다. `navigator.clipboard`를 못 쓰는 환경에서는 `execCommand('copy')` fallback을 사용합니다.

## 파일

- `index.html` — 앱 전체(화면·스타일·로직, 빌드 없음)
- `manifest.webmanifest`, `sw.js` — PWA 설치·오프라인 캐시
- `icons/` — SVG 원본 + PNG 아이콘들
- `tools/make_icons.py` — 아이콘 재생성 (`python3 tools/make_icons.py`)

## 캐시

`sw.js`의 `CACHE` 이름(`ceo-inbox-v2`)을 올리면 기기에 저장된 옛 버전이 교체됩니다.

## 오프라인 (2026-12-29 · ceo-inbox-v2)
- 오프라인 배지(`오프라인 · 기기 저장본 표시 중`)를 띄우고, 저장하지 않은 편집 내용(초안)과 새 업무 작성 중 내용도 localStorage(`ceo-inbox:drafts:v1`·`ceo-inbox:newdraft:v1`)에 임시 저장해 앱을 다시 열어도 남습니다.
