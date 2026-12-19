# setarc-web → 락핏(RAKFIT) 1.0.4 이전 안내

이 저장소는 **락핏(RAKFIT) 1.0.4** 공식 주소로 이동하는 안내 페이지만 남깁니다.

- 새 공식 주소: https://bluerak2.github.io/rakfit/
- 같은 도메인(`bluerak2.github.io`)이라 `localStorage`/`IndexedDB` 데이터가 그대로 이어집니다.
- `index.html`은 `<meta http-equiv="refresh">` + JS + 클릭 링크로 새 주소로 자동 이동합니다.
- `sw.js`는 예전 캐시(`setarc-*`·`fitcodex-*`)만 지우고 스스로 등록 해제하는 정리 스크립트입니다(락핏 캐시 `rakfit-*` 유지).
