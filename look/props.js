/* The rendered objects of the 2027 look; loaded by look/look.js. Pictures: immutable/look/v1/ (made by tools/look2027/).
   A still picture shows first. The moving strips (up to 1 MB) load after the page has finished, and on a touch
   screen, where nothing can hover, only once the object is tapped. Reduced motion: the still picture only.
   The stethoscope is one picture turned by the graphics chip; books and logo blend between 49 rendered steps; the cabinet loops. */
(function () {
  var root = document.documentElement, calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var KIND = {
    logo: { w: 480, h: 480, n: 49, cols: 7, reach: .85, k: 46, c: 4.6, kick: 5.2 },
    books: { w: 540, h: 440, n: 49, cols: 7, reach: .7, k: 42, c: 4.8, kick: 5 },
    steth: { w: 760, h: 950, turn: 9, pivot: "49.2% 24.5%", reach: .16, k: 17, c: .95, kick: 3.4 },
    cabinet: { pic: "cabinet-big", w: 640, h: 900, n: 16, cols: 4, loop: 9 }
  };
  var BASE = "immutable/look/v1/", hover = matchMedia("(hover: hover)").matches;
  function picture(src) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = BASE + src + ".webp"; }); }   // onload, not decode(): Safari sometimes rejects or never settles decode()
  function prop(holder, name) {
    var K = KIND[name], el, g, sets = {}, stills = {}, asked = {}, cur = null, want = false, raf = 0, last = 0, seen = true, t = 0, fast = 0;
    var shown = false, aim = 0, x = 0, xv = 0, w = 0, wv = 0;             // x glides after the mouse (never overshoots); w is the wobble a click adds
    function mode() { return root.getAttribute("data-theme") === "dark" ? "dark" : "light"; }
    if (K.turn) { el = document.createElement("div"); el.innerHTML = '<img alt="" class="p-peg"><img alt="" class="p-body">'; el.lastChild.style.transformOrigin = K.pivot; }
    else { el = holder.querySelector("canvas") || document.createElement("canvas"); el.width = K.w; el.height = K.h; g = el.getContext("2d"); }
    el.className = "prop prop-" + name; el.setAttribute("aria-hidden", "true"); if (!el.parentNode) holder.prepend(el);
    function load() {
      var d = mode(); if (!el.clientWidth) return;           // the home page holds two marks and shows one
      if (K.turn) { el.lastChild.src = BASE + "steth-" + d + ".webp"; el.firstChild.src = BASE + "peg-" + d + ".webp"; return; }
      if (sets[d]) { cur = sets[d]; return draw(); }
      cur = null;
      stills[d] = stills[d] || picture((K.pic || name) + "-still-" + d);
      stills[d].then(function (i) { if (mode() === d && !cur) { g.clearRect(0, 0, K.w, K.h); g.drawImage(i, 0, 0, K.w, K.h); } }).catch(function () {});
      if (!want || calm || asked[d]) return;
      asked[d] = true;
      Promise.all(["", "-shadow"].map(function (part, p) {   // the crisp object, and its soft shadow at a quarter of the size
        var q = p ? 4 : 1, W = K.w / q, H = K.h / q;
        return picture((K.pic || name) + part + "-" + d).then(function (im) { return Promise.all(Array.from({ length: K.n }, function (_, i) { return createImageBitmap(im, i % K.cols * W, Math.floor(i / K.cols) * H, W, H); })); });   // cut into ready-to-draw pictures once, so no frame waits on it later
      })).then(function (s) { sets[d] = s; if (mode() === d) { cur = s; draw(); kick(); } }).catch(function () { asked[d] = false; });
    }
    function motion() { if (!want) { want = true; load(); } }
    function pos() { var p = x + w; return p > 1 ? 1 : p < -1 ? -1 : p; }
    function draw() {
      if (K.turn) { el.lastChild.style.transform = "rotate(" + (pos() * K.turn).toFixed(3) + "deg)"; return; }
      if (!cur) return; g.clearRect(0, 0, K.w, K.h);
      if (K.loop) { var L = Math.floor(t) % K.n; g.drawImage(cur[1][L], 0, 0, K.w, K.h); g.drawImage(cur[0][L], 0, 0); return; }
      var f = (pos() + 1) / 2 * (K.n - 1), i = Math.min(K.n - 2, Math.floor(f)), a = f - i;
      g.globalCompositeOperation = "lighter"; g.globalAlpha = 1 - a; g.drawImage(cur[0][i], 0, 0); g.globalAlpha = a; g.drawImage(cur[0][i + 1], 0, 0); g.globalAlpha = 1;
      g.globalCompositeOperation = "destination-over"; g.drawImage(cur[1][Math.round(f)], 0, 0, K.w, K.h); g.globalCompositeOperation = "source-over";
    }
    function tick(now) {
      raf = 0; var dt = Math.min(.05, Math.max(0, (now - last) / 1000)); last = now;
      if (K.loop) { var was = Math.floor(t); fast = Math.max(0, fast - dt); t += dt * K.loop * (fast ? 2.2 : 1); if (Math.floor(t) !== was) draw(); return wake(); }
      for (var n = Math.ceil(dt / .004), h = dt / (n || 1); n > 0; n--) { xv += ((aim - x) * 30 - xv * 11) * h; x += xv * h; wv += (-w * K.k - wv * K.c) * h; w += wv * h; }
      if (Math.abs(aim - x) + Math.abs(xv) + Math.abs(w) + Math.abs(wv) > .0015) { draw(); wake(); } else { x = aim; xv = w = wv = 0; draw(); }
    }
    function wake() { if (!raf && !calm && seen && !document.hidden && el.clientWidth) raf = requestAnimationFrame(tick); }
    function kick() { if (!raf) last = performance.now(); wake(); }
    if (!K.loop) addEventListener("pointermove", function (e) { if (e.pointerType === "touch" || !seen) return; var b = holder.getBoundingClientRect(); aim = Math.max(-1, Math.min(1, (e.clientX - b.left - b.width / 2) / 700)) * K.reach; kick(); }, { passive: true });
    el.addEventListener("click", function () { motion(); if (K.loop) fast = 2.5; else wv += (wv || (x > .3 ? -1 : 1)) > 0 ? K.kick : -K.kick; kick(); });
    new MutationObserver(load).observe(root, { attributes: true, attributeFilter: ["data-theme"] }); document.addEventListener("visibilitychange", kick);
    new IntersectionObserver(function (e) { seen = e[0].isIntersecting; if (seen) { if (!shown) { shown = true; load(); } kick(); } }).observe(el);
    load(); kick();
    if (hover || K.loop) { var later = function () { (window.requestIdleCallback || setTimeout)(motion, { timeout: 2500 }); }; document.readyState === "complete" ? later() : addEventListener("load", later); }
    return { state: function () { return { x: pos(), v: xv + wv, t: t, idle: !raf }; } };
  }
  window.__props = [].map.call(document.querySelectorAll("[data-prop]"), function (h) { return prop(h, h.dataset.prop); });
})();
