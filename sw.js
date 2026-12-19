// 락핏(RAKFIT) 1.0.4 이전 주소 정리용 서비스워커
// 예전 캐시(setarc-* · fitcodex-*)만 지우고 스스로 등록 해제한다. 락핏 캐시(rakfit-*)는 건드리지 않는다.
self.addEventListener('install', function () { self.skipWaiting(); });

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys()
      .then(function (ks) {
        return Promise.all(ks.filter(function (k) { return /^(setarc|fitcodex)/i.test(k); })
          .map(function (k) { return caches.delete(k); }));
      })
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
