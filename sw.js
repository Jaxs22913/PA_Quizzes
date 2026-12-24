const CACHE_NAME = "pa-quizzes-v1";

/* Precache list, added 2026-07-28. Deliberately tiny: this SW is otherwise
   network-first with runtime caching precisely so there is no big upfront
   list to maintain, and that stays true. The rain recording is the one asset
   that has to be here, because it is the only thing on the site whose whole
   point is working when you are offline and unwinding, and it is fetched
   lazily by relax.html -- so without this it would only be cached AFTER you
   had already played it online at least once, which is exactly backwards. */
const PRECACHE = ["audio/rain-on-window.mp3"];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      // addAll() is all-or-nothing; a single failure would reject the whole
      // install. Cached individually and swallowed so a flaky connection
      // during install can never leave the site without a service worker.
      .then((cache) => Promise.all(
        PRECACHE.map((u) => cache.add(u).catch(() => {}))
      ))
      .catch(() => {})
      .then(() => self.skipWaiting())
  );
});

/* Old versions of THIS cache are cleared on activate -- and only those. Other code on
   the site may keep its own caches in Cache Storage (large downloads a student chose to
   keep, for example); deleting every cache not named CACHE_NAME would wipe them each
   time this file changes. Only names starting with "pa-quizzes-" belong to this worker. */
self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k.indexOf("pa-quizzes-") === 0 && k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
      // error pings (/_e/) cached by the previous version of this file before it learned to skip them
      .then(() => caches.open(CACHE_NAME))
      .then((c) => c.keys().then((reqs) => Promise.all(reqs.filter((r) => r.url.includes("/_e/")).map((r) => c.delete(r)))))
      .catch(() => {})
      // let a page's request start while this worker is still waking up (2026-12-24)
      .then(() => self.registration.navigationPreload && self.registration.navigationPreload.enable())
      .catch(() => {})
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;

  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  /* Video is left to the browser: Range requests and 206 responses do not belong in the
     cache, and Safari is fussy about video served through a service worker. */
  if (/\.(mp4|webm|mov)$/i.test(url.pathname)) return;

  /* Error pings (theme.js, 2026-10-19) are deliberate 404s that Cloudflare counts: never cache them. */
  if (url.pathname.includes("/_e/")) return;

  /* Anything under an immutable/ folder is cache-FIRST: those files are never edited
     in place (a changed file gets a new name), so the copy on disk is always right and
     the network-first path below would only re-download it on every page view. */
  if (url.pathname.includes("/immutable/")) {
    event.respondWith(
      caches.match(req).then((hit) => hit || fetch(req).then((res) => {
        if (res.ok) {
          const copy = res.clone();
          caches.open(CACHE_NAME).then((c) => c.put(req, copy)).catch(() => {});
        }
        return res;
      }))
    );
    return;
  }

  /* Audio is cache-FIRST, unlike everything else. These files are immutable
     and large; the default network-first path would re-download 1.2MB from
     the network every time Rain is selected, even though the copy on disk is
     always correct. Falls through to the network if it is not cached yet. */
  if (url.pathname.includes("/audio/")) {
    event.respondWith(
      caches.match(req).then((hit) => hit || fetch(req).then((res) => {
        if (res.ok) {
          const copy = res.clone();
          caches.open(CACHE_NAME).then((c) => c.put(req, copy)).catch(() => {});
        }
        return res;
      }))
    );
    return;
  }

  // Everything else: network-first, falling back to cache when offline. Every
  // successful online fetch refreshes the cache, so previously-visited
  // pages/images stay usable offline without a big upfront precache list.
  // "no-cache", not "no-store" (2026-10-19): both always ask the server, so a new
  // deploy is seen on the very next load, but "no-cache" lets an unchanged file
  // come back as a tiny 304 instead of a full re-download. With "no-store" every
  // page re-downloaded theme.js (119 KB) and Pip in full, which on slow Wi-Fi
  // left the Start button on screen for seconds before theme.js had run.
  // A page navigation uses the preloaded response when the browser has one; HTML is sent
  // "max-age=0, must-revalidate", so that request asks the server just the same.
  // Only good answers are kept: a 404 or a server error must never replace the saved
  // copy a student may need offline.
  event.respondWith(
    Promise.resolve(event.preloadResponse).catch(() => null)
      .then((pre) => pre || fetch(req, { cache: "no-cache" }))
      .then((res) => {
        if (res.ok) {
          const copy = res.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(req, copy)).catch(() => {});
        }
        return res;
      })
      .catch(() => caches.match(req))
  );
});
