# 비손실용음악학원 홈페이지

정적 사이트 (index.html + assets/ + img/). GitHub Pages로 배포됩니다.

- `data/posts.json` — 네이버 블로그 RSS에서 합격 소식 / 학원 소식 / 실용음악 칼럼을 가져온 데이터. 블로그 자동 발행(08시·13시) 직후 `scripts/update_and_push.sh`가 갱신·푸시합니다.
- 지점 정보·예약 링크는 `index.html`에서 직접 수정합니다.
- 로컬 미리보기: `python3 -m http.server` 후 http://localhost:8000
