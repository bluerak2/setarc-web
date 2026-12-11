# SETARC v0.7 — iPhone / Web PWA (GitHub Pages 전용)

이 폴더의 파일들을 GitHub Public 저장소(예: `setarc-web`) 루트에 올리고 GitHub Pages를 켜면,
아이폰 **Safari**에서 접속해 **공유(□↑) → 홈 화면에 추가**만으로 앱처럼 사용할 수 있습니다.

## 포함 파일
- `index.html`: SETARC v0.7 전체 앱 (iOS 홈 화면 추가 안내 + 오프라인 지원 + 5개 컬러 시스템 최적화)
- `manifest.json` / `sw.js`: GitHub Pages 하위 경로(`./`) 완벽 대응 PWA 매니페스트·서비스 워커
- `icon-180.png`: 아이폰 홈 화면 전용 180×180 고해상도 아이콘
- `icon-192-v14.png`, `icon-512-v14.png`, `badge-96.png`: 웹·PWA 아이콘 에셋
- `.nojekyll`: GitHub Pages 정적 파일 그대로 서빙
