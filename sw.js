// SETARC(old setarc-web) → FITCODEX 1.0 이전 안내용 서비스워커 정리 스크립트
// 예전 캐시(setarc-v5.*)를 전부 지우고 스스로 등록 해제한다. 네트워크 요청은 항상 최신을 받는다.
self.addEventListener('install', function () { self.skipWaiting(); });

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys()
      .then(function (ks) { return Promise.all(ks.map(function (k) { return caches.delete(k); })); })
      .then(function () { return self.registration.unregister(); })
      .then(function () { return self.clients.claim(); })
  );
});

self.addEventListener('message', function (e) {
  if (e.data && e.data.type === 'SKIP_WAITING') self.skipWaiting();
});

self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET') return;
  e.respondWith(
    fetch(new Request(e.request, { cache: 'no-store' })).catch(function () {
      return caches.match('./index.html').then(function (r) { return r || new Response('offline', { status: 503 }); });
    })
  );
});
