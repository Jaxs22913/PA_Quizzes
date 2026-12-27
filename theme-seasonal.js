/* theme-seasonal.js -- the seasonal themes (snow, lights, New Year, Valentine, St. Patrick, PA Week, autumn
   leaves, Halloween, Thanksgiving, July 4th) and the kit they share. Split out of theme.js 2026-10-19 so pages
   do not download and parse ~70 KB that runs only inside a holiday window: theme.js decides which themes are on
   (window.__themeSeason, which also adds each running theme's body class at once so the tint never arrives
   late) and loads this file only when at least one is. Moved verbatim apart from the kit's date logic. */

/* ============================================================
   THEME KIT (2026-10-01) -- the one place the seasonal themes share their plumbing, so a new theme is
   a small config instead of a copy of the last one. window.__themeKit gives every theme:
   - WHEN: kit.on("snow") answers "is this theme running on this page?". All date windows and the
     precedence rules live in RULES / YIELDS below, nowhere else.
   - PREVIEW: ?theme=<name>[,<name>] shows just those themes on any date (sticks for the rest of the
     browser tab via sessionStorage; ?theme=off clears it). Each theme also answers to its own
     ?<name>=1 / ?<name>=0 (?halloween=1, ?paweek=1, ?lights=1 ...). kit.fresh(name) is true only
     when the flag is in THIS url, so one-shot things (welcome cards) replay on a preview click but
     not on every page of a sticky preview.
   - kit.field: a canvas of drifting particles behind the UI (respawn, wrap, paused when the tab is
     hidden, reduced-motion mode).
   - kit.canvas / kit.loop / kit.card / kit.shapes / kit.colors: the pieces kit.field and the bespoke
     themes are built from.
   Rules every theme keeps: behind the content or pointer-events none, no layout shift, nothing runs in
   a hidden tab, reduced motion and the Holiday animations switch respected, calm enough to study beside.
   Themes run on the main screens only: home, the Study Guides list, the Arcade menu (Jaxon, 2026-12-27).
   NO MOUSE OR TOUCH EFFECTS (Jaxon, 2026-10-25: "remove the mouse effects I dont want them on any theme"):
   the cursor scatter and the cursor trails were taken out of every theme; do not add them back. One exception he asked for: the paper planes (newterm).
   ============================================================ */
window.__themeKit = (function () {
  var kit = {}, body = document.body;
  // Which themes run, and the preview flags, are decided by window.__themeSeason in theme.js, so that
  // theme.js can skip loading this file on the ~300 days a year no theme is running.
  var S = window.__themeSeason || { on: {}, fresh: [], previewing: false };
  var on = S.on, fresh = S.fresh;
  kit.previewing = S.previewing;
  kit.on = function (n) { return !!on[n]; };
  kit.fresh = function (n) { return fresh.indexOf(n) >= 0; };
  kit.colors = function (arr) { window.__confettiColors = arr; };

  /* ----- motion preference (the system setting OR the site's Holiday animations switch), tab visibility -----
     kit.reduced(): hold still. kit.calm(): the switch is off, so nothing moving is shown at all (a field that
     would freeze one still frame under reduced motion is removed instead). */
  var rmq = window.matchMedia ? matchMedia("(prefers-reduced-motion: reduce)") : { matches: false };
  kit.calm = function () { return document.documentElement.classList.contains("th-fx-off"); };
  kit.reduced = function () { return rmq.matches || kit.calm(); };
  var motionSubs = [], visSubs = [];
  kit.onMotion = function (fn) { motionSubs.push(fn); };
  kit.onVisible = function (fn) { visSubs.push(fn); };
  function motionChanged() { var r = kit.reduced(); motionSubs.forEach(function (f) { f(r); }); }
  if (rmq.addEventListener) rmq.addEventListener("change", motionChanged); else if (rmq.addListener) rmq.addListener(motionChanged);
  window.addEventListener("themefx", motionChanged);                 // theme.js window.ThemeFx: the switch flipped
  function visChanged() {
    body.classList.toggle("th-paused", document.hidden);            // CSS animations pause with it
    visSubs.forEach(function (f) { f(!document.hidden); });
  }
  document.addEventListener("visibilitychange", visChanged);
  window.addEventListener("pageshow", function (e) { if (e.persisted) visChanged(); });   // back/forward cache restore

  /* ----- a fixed canvas behind the UI, sized to the viewport ----- */
  kit.canvas = function (cls, dprCap) {
    var el = document.createElement("canvas");
    el.className = "th-cv " + cls; el.setAttribute("aria-hidden", "true");
    el.style.cssText = "position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:-1;";
    body.insertBefore(el, body.firstChild);
    var o = { el: el, ctx: el.getContext("2d"), W: 0, H: 0, onSize: null, gone: false };
    function size() {
      var dpr = Math.min(window.devicePixelRatio || 1, dprCap || 2);
      o.W = window.innerWidth; o.H = window.innerHeight;
      el.width = Math.round(o.W * dpr); el.height = Math.round(o.H * dpr);
      o.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      if (o.onSize) o.onSize();
    }
    var t = 0;
    function onResize() { clearTimeout(t); t = setTimeout(function () { if (!o.gone) size(); }, 100); }
    window.addEventListener("resize", onResize);
    o.remove = function () { o.gone = true; window.removeEventListener("resize", onResize); if (el.parentNode) el.parentNode.removeChild(el); };
    size();
    return o;
  };

  /* ----- a requestAnimationFrame loop that stops in a hidden tab (fps: optional cap) ----- */
  kit.loop = function (fn, fps) {
    var raf = 0, last = 0, want = false, gap = fps ? 1000 / fps - 2 : 0;
    function frame(now) {
      raf = requestAnimationFrame(frame);
      if (gap && now - last < gap) return;
      var dt = Math.min(0.05, (now - last) / 1000); last = now;
      fn(now, dt);
    }
    function go() { if (!raf && want && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(frame); } }
    function halt() { cancelAnimationFrame(raf); raf = 0; }
    kit.onVisible(function (vis) { if (vis) go(); else halt(); });
    return { start: function () { want = true; go(); }, stop: function () { want = false; halt(); } };
  };

  /* ----- particles drifting behind the UI -----
     cfg: cls, count (number or function), make(randomY), move(p), gone(p), wrap (px margin), draw(ctx, p),
     begin(ctx) once per frame, after(ctx, still, k) once per frame after the particles, dprCap, fps (cap), onSize(particles, W, H), rad(p) (bounding radius: redraw only the dirty rectangles) + strip() ->
     [y, height] of a band to clear as well + dirty() -> [[x, y, w, h], ...] more rectangles to clear,
     reduced: "run" (ignore the preference), "still" (one frozen frame), "off" (no canvas), first (draw a frame at once).
     The Holiday animations switch (kit.calm()) always means no canvas. */
  kit.field = function (cfg) {
    var cv = null, ps = [], mode = cfg.reduced || "off";
    function frame(still, dt) {
      var ctx = cv.ctx, W = window.innerWidth, H = window.innerHeight, i, p, r;
      var k = cfg.fps && dt ? Math.max(0.5, Math.min(3, dt * 60)) : 1;      // frame-rate scale (1 at 60 fps)
      if (cfg.rad && !still) {                                   // erase only where each particle was (plus the strip, if any)
        for (i = 0; i < ps.length; i++) { p = ps[i]; if (p.bb) ctx.clearRect(p.bb[0], p.bb[1], p.bb[2], p.bb[3]); }
        if (cfg.strip) { r = cfg.strip(); ctx.clearRect(0, r[0], W, r[1]); }
        if (cfg.dirty) { r = cfg.dirty(); for (i = 0; i < r.length; i++) ctx.clearRect(r[i][0], r[i][1], r[i][2], r[i][3]); }
      } else ctx.clearRect(0, 0, W, H);
      if (cfg.begin) cfg.begin(ctx);
      for (i = 0; i < ps.length; i++) {
        p = ps[i];
        if (!still) {
          cfg.move(p, k);
          if (cfg.gone(p)) { ps[i] = cfg.make(false); continue; }
          if (cfg.wrap) {
            if (p.x < -cfg.wrap) p.x = window.innerWidth + cfg.wrap;
            if (p.x > window.innerWidth + cfg.wrap) p.x = -cfg.wrap;
          }
        }
        cfg.draw(ctx, p);
        if (cfg.rad) { r = cfg.rad(p) + 2; p.bb = [Math.floor(p.x - r), Math.floor(p.y - r), Math.ceil(2 * r) + 1, Math.ceil(2 * r) + 1]; }
      }
      if (cfg.after) cfg.after(ctx, still, k);
      ctx.globalAlpha = 1;
    }
    var loop = kit.loop(function (now, dt) { frame(false, dt); }, cfg.fps);
    function apply() {
      if (kit.calm() || (kit.reduced() && mode !== "run")) {
        loop.stop();
        if (mode === "off" || kit.calm()) { if (cv) { cv.remove(); cv = null; } ps = []; }
        else { if (!cv) build(); frame(true); }
      } else { var fresh = !cv; if (fresh) build(); loop.start(); if (fresh && cfg.first) frame(false); }
    }
    function build() {
      cv = kit.canvas(cfg.cls, cfg.dprCap);
      cv.onSize = function () {                                                          // resizing clears a canvas: repaint the frozen frame
        if (cfg.onSize) cfg.onSize(ps, cv.W, cv.H);
        if (kit.reduced() && mode === "still") frame(true);
      };
      var n = typeof cfg.count === "function" ? cfg.count() : cfg.count;
      ps = []; for (var i = 0; i < n; i++) ps.push(cfg.make(true));
    }
    kit.onMotion(apply);
    if (window.MutationObserver) new MutationObserver(function () {                      // the site light/dark switch repaints a frozen frame
      if (cv && kit.reduced() && mode === "still") frame(true);
    }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
    apply();
    return { particles: function () { return ps; }, canvas: function () { return cv; } };
  };

  /* ----- a welcome card, once a day per device on the app-shell pages (preview: every time) -----
     o: key (localStorage), fresh (replay), cls, html, ms, burst [count, spread]. Returns the card or null. */
  kit.isShell = function () {
    var path = location.pathname.replace(/^.*\//, "");
    return body.classList.contains("homepage") || /^(|index\.html|guides\.html|calendar\.html|arcade[\w-]*\.html|group-(join|host)\.html)$/.test(path);
  };
  kit.card = function (o) {
    var seen = false;
    try { seen = !o.fresh && localStorage.getItem(o.key) === "1"; } catch (e) {}
    if (seen) return null;
    try { localStorage.setItem(o.key, "1"); } catch (e) {}
    var card = document.createElement("div");
    card.className = "pa-toast" + (o.cls ? " " + o.cls : ""); card.setAttribute("role", "status");
    card.innerHTML = o.html + '<button type="button" class="pa-toast-x" aria-label="Close">&times;</button>';
    body.appendChild(card);
    function close() { card.classList.add("out"); setTimeout(function () { card.remove(); }, 450); }
    card.querySelector(".pa-toast-x").addEventListener("click", close);
    document.addEventListener("keydown", function esc(e) { if (e.key === "Escape") { document.removeEventListener("keydown", esc); close(); } });
    setTimeout(close, o.ms || 9000);
    if (o.burst && !kit.reduced() && window.burstConfetti) setTimeout(function () { window.burstConfetti(o.burst[0], o.burst[1]); }, 350);
    return card;
  };

  /* ----- a decoration beside/behind the homepage logo (homepage only) -----
     The homepage has two logos: the big one (.brand-mark, desktop) and the small one in the h1 (phones);
     whichever is showing gets the visible copy. Returns the two spans (or null off the homepage). */
  kit.logoMark = function (cls, behind) {
    if (!body.classList.contains("homepage")) return null;
    var bigHost = document.querySelector(".brand-mark"), smallHost = document.querySelector(".page > header h1");
    function mk(host, c) {
      if (!host) return null;
      var el = document.createElement("span");
      el.className = cls + " " + cls + "-" + c; el.setAttribute("aria-hidden", "true");
      host.style.position = "relative"; if (behind) host.style.isolation = "isolate";
      host.insertBefore(el, host.firstChild); return el;
    }
    var big = mk(bigHost, "big"), small = mk(smallHost, "small");
    function which() {
      var desktop = !!(bigHost && bigHost.offsetParent !== null && bigHost.getBoundingClientRect().height > 0);
      if (big) big.classList.toggle("on", desktop); if (small) small.classList.toggle("on", !desktop);
    }
    which(); window.addEventListener("resize", which);
    return [big, small];
  };

  /* ----- outlines the themes share (path only: the caller fills or strokes) ----- */
  kit.shapes = {
    heart: function (ctx, s) {                    // classic two-lobe heart, notch on top, tip at (0, h)
      var w = s * 1.8, h = s * 1.7, top = h * 0.28, mid = (h + top) / 2;
      ctx.beginPath(); ctx.moveTo(0, top);
      ctx.bezierCurveTo(0, 0, -w / 2, 0, -w / 2, top); ctx.bezierCurveTo(-w / 2, mid, 0, mid, 0, h);
      ctx.bezierCurveTo(0, mid, w / 2, mid, w / 2, top); ctx.bezierCurveTo(w / 2, 0, 0, 0, 0, top); ctx.closePath();
    },
    leaf: function (ctx, s) {                     // pointed leaf, tip to tip along y
      ctx.beginPath(); ctx.moveTo(0, -s);
      ctx.quadraticCurveTo(s * 0.9, -s * 0.3, 0, s); ctx.quadraticCurveTo(-s * 0.9, -s * 0.3, 0, -s); ctx.closePath();
    },
    leaflet: function (ctx, s) {                  // one heart-shaped clover leaflet, tip at the origin (no beginPath)
      var w = s * 1.45, h = s * 1.1, top = h * 0.22, mid = (h + top) / 2;
      ctx.moveTo(0, top - h);
      ctx.bezierCurveTo(0, -h, -w / 2, -h, -w / 2, top - h); ctx.bezierCurveTo(-w / 2, mid - h, 0, mid - h, 0, 0);
      ctx.bezierCurveTo(0, mid - h, w / 2, mid - h, w / 2, top - h); ctx.bezierCurveTo(w / 2, -h, 0, -h, 0, top - h);
    },
    clover: function (ctx, s) {                   // four leaflets meeting at the origin
      ctx.beginPath();
      for (var i = 0; i < 4; i++) { ctx.save(); ctx.rotate(i * Math.PI / 2); kit.shapes.leaflet(ctx, s); ctx.restore(); }
      ctx.closePath();
    }
  };
  return kit;
})();

// Seasonal snowfall (added 2026-07-16, brought up to the Halloween standard 2026-10-01) -- December (Dec 1-30;
// Dec 31 is New Year's). Lives here rather than in any one page's HTML so every current page picks it up for free and
// every future page does too, as long as it includes theme.js. A canvas fixed to the viewport and pushed behind all real
// content with z-index:-1 (the same technique index.html's own .edge-decor strips use), built on __themeKit.field.
//   - The bigger flakes are six-armed crystals that spin slowly. Calmed 2026-10-25 (fewer, slower flakes).
//   - Flakes that reach the bottom edge settle into a thin drift (a few pixels at most) that gently melts away.
//   - Light mode draws the flakes with a faint cool outline (white on cream was nearly invisible).
//   - Quiz-completion confetti is icy blue and silver unless the holiday lights set their own. 30 fps, dirty-rect
//     redraw, canvas capped at 2x pixel density, reduced motion: one frozen frame.
(function () {
  var kit = window.__themeKit;
  if (!kit.on("snow")) return;
  document.body.classList.add("xmas-theme");
  if (!kit.on("lights")) kit.colors(["#93c5fd", "#60a5fa", "#bfdbfe", "#a5b4fc", "#cbd5e1"]);
  var windStrength = 0.35, COL = 6, MAXH = 5, heights = [], dark = false, gain = window.innerWidth < 700 ? 0.4 : 0.73;   // the drift: one height per 6px column, in px

  function landed(x) {                                            // a flake settles: bump the columns around it
    var c = Math.floor(x / COL), i, d;
    for (d = -3; d <= 3; d++) {
      i = c + d;
      if (i >= 0 && i < heights.length) heights[i] = Math.min(MAXH, heights[i] + gain * (1 - Math.abs(d) / 4));
    }
  }
  // One draw call per opacity band instead of one per flake: flakes are queued by draw() and flushed in after().
  var dots = [[], [], []], arms = [[], [], []], ALPHA = [0.65, 0.82, 0.97];
  function flush(ctx) {
    var b, i, f, a, dx, dy, r;
    for (b = 0; b < 3; b++) {
      ctx.globalAlpha = ALPHA[b];
      if (dots[b].length) {
        ctx.beginPath();
        for (i = 0; i < dots[b].length; i++) { f = dots[b][i]; ctx.moveTo(f.x + f.r, f.y); ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2); }
        ctx.fill(); if (!dark) ctx.stroke();
      }
      if (arms[b].length) {                                        // six arms = three lines through the center
        ctx.beginPath();
        for (i = 0; i < arms[b].length; i++) {
          f = arms[b][i]; r = f.r * 0.9 * 1.7;
          for (a = 0; a < 3; a++) {
            dx = Math.cos(f.spin + a * Math.PI / 3) * r; dy = Math.sin(f.spin + a * Math.PI / 3) * r;
            ctx.moveTo(f.x - dx, f.y - dy); ctx.lineTo(f.x + dx, f.y + dy);
          }
        }
        ctx.stroke();
      }
      dots[b].length = 0; arms[b].length = 0;
    }
  }
  kit.field({
    cls: "th-snow", dprCap: 1.5, reduced: "still", wrap: 10, fps: 30,
    count: window.innerWidth < 700 ? 28 : 55,                      // lighter on narrow/mobile viewports
    rad: function (f) { return f.r * 1.9 + 2; },
    strip: function () { return [window.innerHeight - MAXH - 4, MAXH + 5]; },
    make: function (randomY) {
      var r = 1.7 + Math.random() * 3.4;
      return {
        x: Math.random() * window.innerWidth,
        y: randomY ? Math.random() * window.innerHeight : -10 - Math.random() * 40,
        r: r, speed: (0.5 + r * 0.45 + Math.random() * 0.4) * 0.5,      // 40-95 px a second (was 75-190)
        drift: Math.random() * Math.PI * 2, driftSpeed: 0.004 + Math.random() * 0.008,
        spin: Math.random() * Math.PI, spinSpeed: (Math.random() - 0.5) * 0.02,
        opacity: 0.6 + Math.random() * 0.4
      };
    },
    move: function (f, k) {
      f.y += f.speed * k; f.drift += f.driftSpeed * k; f.x += Math.sin(f.drift) * (windStrength * 1.6) * k;
      f.spin += f.spinSpeed * k;
    },
    gone: function (f) {
      var H = window.innerHeight;
      if (f.y > H + 10) return true;
      var h = heights[Math.floor(f.x / COL)] || 0;
      if (f.r > 2.2 && f.y > H - h - f.r - 3 && Math.random() < 0.6) { landed(f.x); return true; }   // lands on the drift
      return false;
    },
    begin: function (ctx) {
      var n = Math.ceil(window.innerWidth / COL) + 2;
      if (heights.length !== n) { heights.length = 0; for (var i = 0; i < n; i++) heights.push(0); }
      dark = document.documentElement.getAttribute("data-theme") === "dark";
      ctx.fillStyle = dark ? "#ffffff" : "#f4f8fd";
      ctx.strokeStyle = dark ? "#ffffff" : "rgba(110, 140, 185, .75)"; ctx.lineWidth = dark ? 1 : 0.9; ctx.lineCap = "round";
    },
    draw: function (ctx, f) { (f.r > 3.4 ? arms : dots)[f.opacity < 0.75 ? 0 : (f.opacity < 0.9 ? 1 : 2)].push(f); },
    after: function (ctx, still, k) {
      flush(ctx);
      var H = window.innerHeight, W = window.innerWidth, i, any = false;
      for (i = 0; i < heights.length; i++) {
        if (!still) heights[i] = Math.max(0, heights[i] - (0.0008 * heights[i] + 0.0004) * (k || 1));   // melts: proportional + a little constant
        if (heights[i] > 0.15) any = true;
      }
      if (!any) return;
      ctx.beginPath(); ctx.moveTo(0, H);
      for (i = 0; i < heights.length; i++) ctx.lineTo(i * COL + COL / 2, H - heights[i]);
      ctx.lineTo(W, H); ctx.closePath();
      ctx.globalAlpha = 0.92; ctx.fillStyle = dark ? "#ffffff" : "#f4f8fd"; ctx.fill();
      ctx.globalAlpha = 1; ctx.strokeStyle = dark ? "rgba(255,255,255,0)" : "rgba(110, 140, 185, .6)"; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(0, H - heights[0]);
      for (i = 1; i < heights.length; i++) ctx.lineTo(i * COL + COL / 2, H - heights[i]);
      ctx.stroke();
    }
  });
})();

/* ============================================================
   HOLIDAY LIGHTS (2026-10-01) -- Dec 1-25 (local date, every year), or ?theme=lights to preview.
   A string of bulbs hanging along the top of the page, blinking in a slow wave that travels along it and
   swaying a little. It runs alongside the December snow (which keeps going to Dec 30).
   - Pure CSS animation, no canvas, no JS loop. Bulbs are dealt into 10 wrappers (bulb 1, 11, 21 ... share
     one), each wrapper twinkles (opacity) and sways (a few px sideways) on its own phase, so consecutive
     bulbs are out of step and the blink travels along the string. Ten animations instead of eighty is what
     keeps the main-thread cost (measured) inside the Halloween budget.
   - It hangs from the TOP OF THE DOCUMENT (position:absolute), not the viewport, so it scrolls away with
     the page and never sits over text you are reading. z-index 1: every positioned bar, button, tab strip,
     toast and dialog (z-index 2 and up) paints over it, and it is pointer-events:none, so nothing it
     overlaps can be blocked or hidden. On the guides and reference pages, where the sticky back bar is the first thing
     on the page, it hangs from the bottom edge of that bar instead of behind it.
   - Rebuilt (debounced) on resize; hidden while printing; reduced motion: the bulbs stay lit and still.
   The December cream tint comes from body.xmas-theme, which this also sets.
   ============================================================ */
(function () {
  var kit = window.__themeKit;
  if (!kit.on("lights")) return;
  var body = document.body;
  body.classList.add("lights-theme", "xmas-theme");
  kit.colors(["#dc2626", "#16a34a", "#f59e0b", "#2563eb", "#ec4899"]);

  var COLORS = ["#ef4444", "#f59e0b", "#22c55e", "#3b82f6", "#ec4899"];
  var host = document.createElement("div");
  host.className = "th-lights"; host.setAttribute("aria-hidden", "true");
  body.appendChild(host);
  function firstInFlow(el) {                                  // nothing visible comes before it in the page flow
    for (var e = el; e && e !== body; e = e.parentElement) {
      for (var p = e.previousElementSibling; p; p = p.previousElementSibling) {
        var pos = getComputedStyle(p).position;
        if (p.offsetHeight > 0 && pos !== "fixed" && pos !== "absolute") return false;
      }
    }
    return true;
  }
  function place() {                                          // below the sticky back bar where a page has one
    var bar = document.querySelector(".guide-back-bar");        // (its offsetTop is its stuck position once scrolled, so ask about the flow instead)
    host.style.top = (bar && firstInFlow(bar) ? bar.offsetHeight : 0) + "px";
  }

  function build() {
    var W = window.innerWidth, narrow = W < 700;
    var swags = Math.max(2, Math.round(W / (narrow ? 130 : 200))), sw = W / swags, sag = narrow ? 7 : 10;
    var gap = narrow ? 30 : 36, n = Math.max(6, Math.floor(W / gap)), step = W / n;
    var d = "M0 2", i, html = "";
    for (i = 0; i < swags; i++) d += " Q" + ((i + 0.5) * sw).toFixed(1) + " " + (2 + 2 * sag) + " " + ((i + 1) * sw).toFixed(1) + " 2";
    html = '<svg class="th-wire" width="' + W + '" height="' + (sag + 6) + '" viewBox="0 0 ' + W + " " + (sag + 6) + '"><path d="' + d + '"/></svg>';
    var G = 10, groups = [];                                    // bulbs i, i+G, i+2G ... share one wrapper (and one animation)
    for (i = 0; i < G; i++) groups.push("");
    for (i = 0; i < n; i++) {
      var x = (i + 0.5) * step, k = Math.min(swags - 1, Math.floor(x / sw)), t = (x - k * sw) / sw;
      var y = 2 + 4 * sag * t * (1 - t);
      groups[i % G] += '<i class="th-bulb" style="left:' + x.toFixed(1) + "px;top:" + y.toFixed(1) + "px;--c:" + COLORS[i % COLORS.length] + '"></i>';
    }
    for (i = 0; i < G; i++) html += '<div class="th-grp" style="--d:' + (-(i * 0.3)).toFixed(2) + 's">' + groups[i] + "</div>";
    host.innerHTML = html;
    place();
  }
  build();
  var t = 0, lastW = window.innerWidth;
  window.addEventListener("resize", function () {                // height-only changes (a phone's URL bar) rebuild nothing
    clearTimeout(t);
    t = setTimeout(function () { if (window.innerWidth !== lastW) { lastW = window.innerWidth; build(); } else place(); }, 150);
  });
})();


/* ============================================================
   FIREWORKS ENGINE (2026-10-01) -- shared by the New Year's and July 4 themes: quiet bursts in the
   corners and along the edges, behind the UI. A rocket rises from the bottom edge, bursts into a ring
   of sparks that drift down and fade. At most 1-2 bursts at once, one every 3-6 seconds (calmed
   2026-10-25; it was 2-3 at once every 1-3 seconds), 30 frames a second, one canvas behind
   the UI, redrawn only where something moved, stopped in a hidden tab, none under reduced motion.
   kit.fireworks({ cls, palettes: function (dark) -> [[color, ...], ...], white: "colors that need an
   outline on a light page" }). A palette is one burst's colors.
   ============================================================ */
window.__themeKit.fireworks = function (cfg) {
  var kit = window.__themeKit, cv = null, ctx = null, shows = [], dirty = [], next = 0, clock = 0;
  var loop = kit.loop(function (now, dt) {
    var W = cv.W, H = cv.H, dark = document.documentElement.getAttribute("data-theme") === "dark", i, j;
    for (i = 0; i < dirty.length; i++) ctx.clearRect(dirty[i][0], dirty[i][1], dirty[i][2], dirty[i][3]);
    dirty.length = 0;
    clock += dt;
    var narrow = W < 700;
    if (clock >= next && shows.length < (narrow ? 1 : 2)) {
      var band = narrow ? 0.5 : 0.26, left = Math.random() < 0.5;       // wide screens: the outer quarters only
      var x = narrow ? W * (0.1 + Math.random() * 0.8) : (left ? W * (0.03 + Math.random() * band * 0.85) : W * (1 - 0.03 - Math.random() * band * 0.85));
      var pals = cfg.palettes(dark);
      shows.push({ x: x, by: H * (0.1 + Math.random() * 0.4), y: H + 8, rise: 0, pal: pals[(Math.random() * pals.length) | 0],
        parts: null, age: 0, scale: narrow ? 0.7 : 1 });
      next = clock + 3 + Math.random() * 3;
    }
    for (i = shows.length - 1; i >= 0; i--) {
      var s = shows[i], x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      if (!s.parts) {                                                    // rocket on its way up
        s.rise += dt / 0.6; var e = 1 - Math.pow(1 - Math.min(1, s.rise), 2), ny = H + 8 + (s.by - H - 8) * e;
        var rc = s.pal[0]; if (cfg.white && cfg.white.indexOf(rc) >= 0 && !dark) rc = s.pal[1] || rc;      // a white rocket would vanish on a light page
        ctx.globalAlpha = 0.85; ctx.strokeStyle = rc; ctx.lineWidth = 1.8; ctx.lineCap = "round";
        ctx.beginPath(); ctx.moveTo(s.x, ny + 22); ctx.lineTo(s.x, ny); ctx.stroke();
        dirty.push([Math.floor(s.x - 4), Math.floor(ny - 4), 9, 30]);
        if (s.rise >= 1) {                                               // burst
          var n = 36 + ((Math.random() * 18) | 0), sp0 = (190 + Math.random() * 110) * s.scale;
          s.parts = [];
          for (j = 0; j < n; j++) {
            var a = (j / n) * Math.PI * 2 + Math.random() * 0.2, v = sp0 * (0.55 + Math.random() * 0.45);
            s.parts.push({ x: s.x, y: s.by, vx: Math.cos(a) * v, vy: Math.sin(a) * v, c: s.pal[j % s.pal.length], k: (Math.random() * 9) | 0 });
          }
          s.life = 1.7 + Math.random() * 0.6;
        }
        continue;
      }
      s.age += dt;
      if (s.age >= s.life) { shows.splice(i, 1); continue; }
      var f = s.age / s.life, alpha = (f < 0.12 ? f / 0.12 : 1 - (f - 0.12) / 0.88) * (dark ? 0.95 : 0.85);
      var drag = Math.pow(0.968, dt * 60), fall = 28 * dt, byColor = {}, p, key;
      for (j = 0; j < s.parts.length; j++) {
        p = s.parts[j];
        p.vx *= drag; p.vy = p.vy * drag + fall; p.x += p.vx * dt; p.y += p.vy * dt;
        if (f > 0.5 && ((j + (s.age * 9 | 0) * 3 + p.k) % 5) === 0) continue;       // late sparks twinkle out
        (byColor[p.c] || (byColor[p.c] = [])).push(p);
        if (p.x < x0) x0 = p.x; if (p.x > x1) x1 = p.x; if (p.y < y0) y0 = p.y; if (p.y > y1) y1 = p.y;
      }
      ctx.lineCap = "round";
      for (key in byColor) {
        var arr = byColor[key], white = cfg.white && cfg.white.indexOf(key) >= 0 && !dark;
        if (white) {                                                       // white spark on a light page: a blue halo first
          ctx.globalAlpha = alpha * 0.5; ctx.strokeStyle = "#1e40af"; ctx.lineWidth = 3.6; ctx.beginPath();
          for (j = 0; j < arr.length; j++) { ctx.moveTo(arr[j].x - arr[j].vx * 0.045, arr[j].y - arr[j].vy * 0.045); ctx.lineTo(arr[j].x, arr[j].y); }
          ctx.stroke();
        }
        ctx.globalAlpha = alpha; ctx.strokeStyle = key; ctx.lineWidth = white ? 2 : 2.4; ctx.beginPath();
        for (j = 0; j < arr.length; j++) { ctx.moveTo(arr[j].x - arr[j].vx * 0.045, arr[j].y - arr[j].vy * 0.045); ctx.lineTo(arr[j].x, arr[j].y); }
        ctx.stroke();
      }
      if (x1 > x0) dirty.push([Math.floor(x0 - 18), Math.floor(y0 - 18), Math.ceil(x1 - x0 + 36), Math.ceil(y1 - y0 + 36)]);
    }
    ctx.globalAlpha = 1;
  }, 30);
  function apply() {
    if (kit.reduced()) { loop.stop(); if (cv) { cv.remove(); cv = ctx = null; } shows = []; dirty = []; return; }
    if (!cv) { cv = kit.canvas(cfg.cls, 2); ctx = cv.ctx; cv.onSize = function () { dirty = [[0, 0, cv.W, cv.H]]; }; next = 0.5; clock = 0; }
    loop.start();
  }
  kit.onMotion(apply);
  apply();
};

/* ============================================================
   NEW YEAR'S (2026-10-01) -- Dec 31, Jan 1 and Jan 2 (local date, every year), or ?theme=newyear.
   Takes precedence over the December snow and lights on Dec 31. Quiet gold and silver fireworks in the
   corners and edges behind the UI (kit.fireworks), a champagne light-mode tint (body.newyear-theme),
   gold and silver quiz confetti, and a one-time-per-day splash card with the year that is about to
   begin (Dec 31 shows next year's number; Jan 1-2 the current one) on the app-shell pages.
   ============================================================ */
(function () {
  var kit = window.__themeKit;
  if (!kit.on("newyear")) return;
  document.body.classList.add("newyear-theme");
  kit.colors(["#d4a017", "#f0c040", "#b8c0cc", "#94a3b8", "#e5b73b"]);
  kit.fireworks({
    cls: "th-newyear",
    palettes: function (dark) {
      return dark ? [["#fbbf24", "#fde68a"], ["#e2e8f0", "#cbd5e1"], ["#fcd34d", "#e2e8f0"]]
                  : [["#b8860b", "#d4a017"], ["#64748b", "#94a3b8"], ["#c28a00", "#64748b"]];
    }
  });
  if (!kit.isShell()) return;
  var now = new Date(), year = now.getMonth() >= 6 ? now.getFullYear() + 1 : now.getFullYear();
  var card = kit.card({
    key: "themeCard:newyear:" + now.getFullYear() + "-" + (now.getMonth() + 1) + "-" + now.getDate(), fresh: kit.fresh("newyear"),
    cls: "th-card-ny", burst: [70, 1.2],
    html: '<div class="th-ny-year"></div><div class="pa-toast-txt"><b>Happy New Year!</b><span>Class of 2028: another year closer.</span></div>'
  });
  if (card) card.querySelector(".th-ny-year").textContent = String(year);
})();

/* ============================================================
   FIREWORKS / JULY 4 (2026-10-01) -- Jul 3, 4 and 5 (local date, every year), or ?theme=fireworks.
   The same quiet fireworks as New Year's (kit.fireworks) in red, white and blue behind the UI, a pale
   blue light-mode tint (body.fireworks-theme), patriotic quiz confetti, and a small "Happy 4th" card
   once a day on the app-shell pages.
   ============================================================ */
(function () {
  var kit = window.__themeKit;
  if (!kit.on("fireworks")) return;
  document.body.classList.add("fireworks-theme");
  kit.colors(["#dc2626", "#2563eb", "#1e40af", "#ef4444", "#3b82f6"]);
  kit.fireworks({
    cls: "th-fireworks", white: ["#ffffff"],
    palettes: function (dark) {
      return dark ? [["#f87171", "#ef4444"], ["#60a5fa", "#3b82f6"], ["#ffffff", "#e2e8f0"], ["#f87171", "#ffffff", "#60a5fa"]]
                  : [["#dc2626", "#ef4444"], ["#2563eb", "#3b82f6"], ["#dc2626", "#ffffff", "#2563eb"], ["#ffffff", "#2563eb"]];
    }
  });
  if (!kit.isShell()) return;
  var now = new Date();
  kit.card({
    key: "themeCard:fireworks:" + now.getFullYear() + "-" + (now.getMonth() + 1) + "-" + now.getDate(), fresh: kit.fresh("fireworks"),
    cls: "th-card-4th", burst: [60, 1.2],
    html: '<div class="pa-toast-txt"><b>Happy 4th of July!</b><span>Enjoy the fireworks, then back to the books.</span></div>'
  });
})();

// Seasonal Valentine's theme (added 2026-07-17, brought up to the Halloween standard 2026-10-01) -- Jan 31 - Feb 14.
// Floating hearts behind all UI, plus the light-mode pink tint on the app-shell pages (body.vday-theme).
//   - 2026-10-25: the cursor/tap pop and its sparkle were removed (no mouse effects on any theme) and there are fewer hearts.
//   - On the homepage the logo gets a soft heartbeat glow behind it (CSS only, lub-dub then a rest).
//   - Pink quiz-completion confetti. 30 fps, dirty-rect redraw, canvas capped at 2x, reduced motion: one still frame.
(function () {
  var kit = window.__themeKit;
  if (!kit.on("hearts")) return;
  document.body.classList.add("vday-theme");
  var COLORS = ["#ec4899", "#f472b6", "#f43f5e", "#fb7185", "#e11d48"], speedMul = 0.35;
  kit.colors(["#ec4899", "#f472b6", "#f43f5e", "#fb7185", "#e11d48"]);
  kit.field({
    cls: "th-hearts", dprCap: 1.5, reduced: "still", wrap: 20, fps: 30,
    count: window.innerWidth < 700 ? 9 : 18,
    rad: function (h) { return h.s * 1.9 + 3; },
    make: function (randomY) {
      var s = 6 + Math.random() * 9;
      return {
        x: Math.random() * window.innerWidth,
        y: randomY ? Math.random() * window.innerHeight : window.innerHeight + 10 + Math.random() * 40,
        s: s, speed: (0.35 + s * 0.045) * speedMul,
        drift: Math.random() * Math.PI * 2, driftSpeed: 0.006 + Math.random() * 0.012,
        opacity: 0.3 + Math.random() * 0.35, color: COLORS[(Math.random() * COLORS.length) | 0]
      };
    },
    move: function (h, k) { h.y -= h.speed * k; h.drift += h.driftSpeed * k; h.x += Math.sin(h.drift) * 0.6 * k; },
    gone: function (h) { return h.y < -20; },
    draw: function (ctx, h) {
      ctx.save(); ctx.translate(h.x, h.y); ctx.rotate(Math.sin(h.drift) * 0.25);
      ctx.globalAlpha = h.opacity; ctx.fillStyle = h.color;
      kit.shapes.heart(ctx, h.s); ctx.fill(); ctx.restore();
    }
  });
  kit.logoMark("vd-beat", true);
})();

// Seasonal Fall theme (added 2026-07-17, brought up to the Halloween standard 2026-10-01) -- Oct 17-23
// (Oct 24-31 is Halloween, which takes over; see __themeKit YIELDS). Autumn leaves behind all UI, plus the
// warm light-mode tint (body.fall-theme).
//   - Leaves rock side to side like a pendulum as they fall and flip over (a squashed width), instead of
//     spinning flat. 2026-10-25: no cursor scatter (no mouse effects on any theme) and fewer leaves.
//   - Leaves that reach the bottom edge can land and lie there (a loose litter along the edge, never more than
//     half of them) and fade out after 20-30 seconds.
//   - Quiz-completion confetti in autumn colors. 30 fps, dirty-rect redraw, reduced motion: one still frame.
(function () {
  var kit = window.__themeKit;
  if (!kit.on("leaves")) return;
  document.body.classList.add("fall-theme");
  kit.colors(["#ea580c", "#c2410c", "#ca8a04", "#991b1b", "#b45309"]);
  var COLORS = ["#ea580c", "#c2410c", "#ca8a04", "#a16207", "#991b1b", "#b45309"], speedMul = 0.35;
  var N = window.innerWidth < 700 ? 12 : 24, MAXPILE = Math.round(N * 0.5), resting = 0, F = null;
  F = kit.field({
    cls: "th-leaves", dprCap: 1.5, reduced: "still", wrap: 20, fps: 30, count: N,
    rad: function (l) { return l.s * 2.2; },
    onSize: function (ps, W, H) {                                  // the window grew or shrank: lying leaves go back on the new bottom edge
      for (var i = 0; i < ps.length; i++) if (ps[i].rest) ps[i].y = H - ps[i].s * 0.45 - Math.random() * 3;
    },
    make: function (randomY) {
      var s = 5 + Math.random() * 7;
      return {
        x: Math.random() * window.innerWidth,
        y: randomY ? Math.random() * window.innerHeight : -10 - Math.random() * 40,
        s: s, speed: (0.3 + s * 0.05) * speedMul,
        drift: Math.random() * Math.PI * 2, driftSpeed: 0.008 + Math.random() * 0.014,
        spin: Math.random() * Math.PI * 2, spinSpeed: (Math.random() - 0.5) * 0.016,
        flip: Math.random() * Math.PI * 2, flipSpeed: 0.015 + Math.random() * 0.025,     // a slow tumble (halved 2026-10-25)
        rest: false, restT: 0, restMax: 20 + Math.random() * 10,
        opacity: 0.5 + Math.random() * 0.4, color: COLORS[(Math.random() * COLORS.length) | 0]
      };
    },
    move: function (l, k) {
      if (l.rest) { l.restT += k / 60; return; }
      l.y += l.speed * k; l.drift += l.driftSpeed * k; l.spin += l.spinSpeed * k; l.flip += l.flipSpeed * k;
      l.x += Math.sin(l.drift) * 1.1 * k;
    },
    gone: function (l) {
      var H = window.innerHeight;
      if (l.rest) return l.restT > l.restMax;
      if (l.y > H - l.s * 0.5 && resting < MAXPILE && Math.random() < 0.8) {     // lands on the edge
        l.rest = true; l.restT = 0; l.y = H - l.s * 0.45 - Math.random() * 3; return false;
      }
      return l.y > H + 20;
    },
    begin: function () { if (!F) return; resting = 0; var ps = F.particles(); for (var i = 0; i < ps.length; i++) if (ps[i].rest) resting++; },
    draw: function (ctx, l) {
      ctx.save(); ctx.translate(l.x, l.y);
      var a = l.opacity;
      if (l.rest) {
        ctx.rotate(l.spin); ctx.scale(1, 0.42);                                  // lying flat
        a = Math.min(l.opacity + 0.1, 0.85) * Math.min(1, (l.restMax - l.restT) / 3);
      } else {
        ctx.rotate(Math.cos(l.drift) * 0.5 + l.spin * 0.35);                     // rocks into each swing
        ctx.scale(Math.max(0.18, Math.abs(Math.cos(l.flip))), 1);              // tumbles over
      }
      ctx.globalAlpha = a; ctx.fillStyle = l.color;
      kit.shapes.leaf(ctx, l.s); ctx.fill(); ctx.restore();
    }
  });
})();

/* ============================================================
   HALLOWEEN (2026-10-01; rebuilt 2026-10-25) -- Oct 24-31 inclusive (local date), or ?theme=halloween /
   ?halloween=1 to preview (__themeKit; the autumn leaves yield to it).
   Jaxon, 2026-10-25: the bats were "too distracting", no mouse effects on any theme, "just put some high quality
   cartoon pumpkins that flicker/glow in the bottom left sitting", then "those pumpkins look too good and plastic
   what if the bottom of the screen was like a thin layer of fall leaves piled up also" and "I want something on
   the homepage". So:
   1. A thin pile of fallen leaves along the bottom edge of the window on every page: one canvas behind the content,
      drawn once from a fixed seed (every page shows the same pile), redrawn only when the width changes. Still.
   2. Three carved jack-o'-lanterns, matte (grained skin, no gloss), faces lit from inside with a gentle candle
      flicker. On the homepage they sit on top of the search bar ("just put the pumpkins on the search bar");
      elsewhere in the bottom-left corner of the window on the leaves, sized to the empty corner and left out where
      the content fills the width.
   Layers (SVGs with one viewBox, stacked): glow, pumpkins with unlit carved hollows, one lit face each. Only
   whole-layer opacity animates (theme.css), so the flicker runs on the compositor. The gradients, filters and
   clip paths live once in a 0 x 0 SVG so every copy can share them. Reduced motion or the Holiday animations
   setting: lit and still. body.halloween-theme tints the app-shell pages in light mode (theme.css, arcade.css,
   guides.html, group-join.html, group-host.html).
   ============================================================ */
(function () {
  var kit = window.__themeKit;
  if (!kit.on("halloween")) return;
  var body = document.body, home = body.classList.contains("homepage");
  body.classList.add("halloween-theme");
  kit.colors(["#f97316", "#7c3aed", "#22c55e", "#facc15", "#ea580c"]);

  /* ---------- the pumpkins (each drawn in a 120 x 100 box, base at y = 100, placed with [x, y, scale]) ---------- */
  var PUMPKINS = [
    { at: [8, 26, 1], face: "classic" },
    { at: [146, 55, 0.72], face: "happy" },
    { at: [104, 80, 0.46], face: "cute" }
  ];
  var FACES = {
    classic: "M33 55 L50 55 L44 40 Z M70 55 L87 55 L76 40 Z M55 64 L65 64 L60 57 Z" +
      "M28 67 Q60 100 92 67 L83 71 L80 77 L74 72 L66 74 L63 80 L57 80 L54 74 L46 72 L40 77 L37 71 Z",
    happy: "M32 54 Q41 35 50 54 Q41 49 32 54 Z M70 54 Q79 35 88 54 Q79 49 70 54 Z" +
      "M32 64 Q60 96 88 64 Q81 69 74 69 L71 75 L66 70 L54 70 L49 75 L46 69 Q39 69 32 64 Z",
    cute: "M37 54 L49 54 L43 43 Z M71 54 L83 54 L77 43 Z M56 62 L64 62 L60 56 Z M45 69 Q60 84 75 69 Q60 75 45 69 Z"
  };
  var RIBS = [[30, 61, 28, 36, "o"], [90, 61, 28, 36, "o"], [44, 59, 26, 40, "m"], [76, 59, 26, 40, "m"], [60, 58, 19, 41, "c"]];   // outer ribs first
  function place(p) { return '<g transform="translate(' + p.at[0] + " " + p.at[1] + ") scale(" + p.at[2] + ')">'; }
  function ribs(attrs) {
    return RIBS.map(function (r) { return '<ellipse cx="' + r[0] + '" cy="' + r[1] + '" rx="' + r[2] + '" ry="' + r[3] + '"' + attrs(r) + "/>"; }).join("");
  }
  function pumpkin(p) {
    var o = place(p) + '<ellipse cx="60" cy="99" rx="54" ry="6" fill="url(#hwpk-shadow)"/>';
    o += '<g filter="url(#hwpk-grain)">' + ribs(function (r) { return ' fill="url(#hwpk-' + r[4] + ')" stroke="#7a3412" stroke-width="1.7"'; }) + "</g>";
    o += '<ellipse cx="44" cy="40" rx="34" ry="24" fill="url(#hwpk-light)"/>' +                                    // soft light, no gloss
      '<path d="M2 62 Q3 98 32 98 L88 98 Q117 98 118 62 Q112 93 60 100 Q8 93 2 62 Z" fill="#5c240a" opacity=".22"/>' +  // shade underneath
      '<g class="hw-night" fill="#140600">' + ribs(function () { return ""; }) + "</g>";                              // dimmer at night
    o += '<path d="M66 21 C71 15 79 15 82 20 C85 25 79 29 76 25 C74 22 77 20 79 22" fill="none" stroke="#6b5a2a" stroke-width="1.6" stroke-linecap="round"/>' +
      '<path d="M53 23 C52 16 54 9 58 4 L66 2 C67 9 64 15 66 23 Z" fill="url(#hwpk-stem)" stroke="#3d2c12" stroke-width="1.6" stroke-linejoin="round"/>' +
      '<path d="M57 21 C56 15 57 10 60 5 M62 21 C61 15 62 9 64 4" fill="none" stroke="#3d2c12" stroke-width=".9" opacity=".55"/>' +
      '<ellipse cx="62" cy="3" rx="4.3" ry="1.6" fill="#a89060" stroke="#3d2c12" stroke-width="1"/>';                 // woody stem, cut top
    o += '<path d="' + FACES[p.face] + '" fill="#2e0f04" stroke="#5a2408" stroke-width="1.5" stroke-linejoin="round"/>';   // the hollow, unlit
    return o + "</g>";
  }
  function litFace(p, i) {                                    // candlelight, the cut wall inside each hole, a little light on the skin
    var d = FACES[p.face];
    return place(p) + '<path d="' + d + '" fill="#ffb84a" stroke="#ffa63a" stroke-width="5" stroke-linejoin="round" filter="url(#hwpk-blur)" opacity=".7"/>' +
      '<path d="' + d + '" fill="url(#hwpk-flame)"/>' +
      '<path d="' + d + '" fill="none" stroke="#e8923a" stroke-width="4.5" stroke-linejoin="round" clip-path="url(#hwpk-cut' + i + ')" opacity=".85"/>' +
      '<path d="' + d + '" fill="none" stroke="#5a2408" stroke-width="1.3" stroke-linejoin="round"/>' +
      '<ellipse cx="60" cy="64" rx="46" ry="30" fill="url(#hwpk-bleed)"/></g>';
  }
  function frontLeaves() {                                    // a few leaves lying in front of the pumpkins' feet
    var L = [[22, 126, 7, -23, "#a8431c"], [50, 129, 6, 52, "#c8962e"], [92, 127, 6.5, -69, "#8f2f1f"], [128, 128, 5.5, 17, "#b8642a"],
      [160, 129, 6, -46, "#7d4a22"], [196, 127, 6.5, 63, "#c9612a"], [226, 129, 5, -11, "#a8762e"]];
    return L.map(function (l) {
      return '<g transform="translate(' + l[0] + " " + l[1] + ") scale(1 .55) rotate(" + l[3] + ')"><path d="M0 ' + (-l[2]) + " Q" + (l[2] * 0.75) + " 0 0 " + l[2] +
        " Q" + (-l[2] * 0.75) + " 0 0 " + (-l[2]) + 'Z" fill="' + l[4] + '"/><path d="M0 ' + (-l[2] * 0.8) + " L0 " + (l[2] * 0.85) + '" stroke="#4a2410" stroke-width=".9" opacity=".5"/></g>';
    }).join("");
  }
  var VB = 'viewBox="0 0 240 130" xmlns="http://www.w3.org/2000/svg" focusable="false"';
  var defs = '<svg class="hw-pk-defs" width="0" height="0" aria-hidden="true" focusable="false"><defs>' +
    '<linearGradient id="hwpk-o" x1="0" x2="1"><stop offset="0" stop-color="#8f3a14"/><stop offset=".55" stop-color="#c4602a"/><stop offset="1" stop-color="#93401a"/></linearGradient>' +
    '<linearGradient id="hwpk-m" x1="0" x2="1"><stop offset="0" stop-color="#a84a1c"/><stop offset=".5" stop-color="#d9772f"/><stop offset="1" stop-color="#ad4f1f"/></linearGradient>' +
    '<linearGradient id="hwpk-c" x1="0" x2="1"><stop offset="0" stop-color="#b9581f"/><stop offset=".5" stop-color="#e58a3a"/><stop offset="1" stop-color="#bd5c22"/></linearGradient>' +
    '<radialGradient id="hwpk-light"><stop offset="0" stop-color="#ffd8a6" stop-opacity=".22"/><stop offset="1" stop-color="#ffd8a6" stop-opacity="0"/></radialGradient>' +
    '<linearGradient id="hwpk-stem" x1="0" x2="1"><stop offset="0" stop-color="#7c6a34"/><stop offset=".5" stop-color="#5e5024"/><stop offset="1" stop-color="#43381a"/></linearGradient>' +
    '<radialGradient id="hwpk-flame" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="#fff6d6"/><stop offset=".4" stop-color="#ffe08a"/><stop offset=".8" stop-color="#ffc04a"/><stop offset="1" stop-color="#f59e2a"/></radialGradient>' +
    '<radialGradient id="hwpk-bleed"><stop offset="0" stop-color="#ffd27a" stop-opacity=".14"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>' +
    '<radialGradient id="hwpk-halo"><stop offset="0" stop-color="#fdba74" stop-opacity=".45"/><stop offset=".55" stop-color="#fb923c" stop-opacity=".14"/><stop offset="1" stop-color="#fb923c" stop-opacity="0"/></radialGradient>' +
    '<radialGradient id="hwpk-shadow"><stop offset="0" stop-color="#1c0a02" stop-opacity=".32"/><stop offset="1" stop-color="#1c0a02" stop-opacity="0"/></radialGradient>' +
    '<filter id="hwpk-blur" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="3"/></filter>' +
    '<filter id="hwpk-grain" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7" result="n"/>' +
    '<feColorMatrix in="n" type="matrix" values="0 0 0 0 .32  0 0 0 0 .14  0 0 0 0 .03  0 0 0 .7 -.2" result="s"/>' +
    '<feComposite in="s" in2="SourceGraphic" operator="in" result="g"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="g"/></feMerge></filter>' +
    PUMPKINS.map(function (p, i) { return '<clipPath id="hwpk-cut' + i + '">' + place(p) + '<path d="' + FACES[p.face] + '"/></g></clipPath>'; }).join("") +
    "</defs></svg>";
  var layers = '<svg class="hw-pk-glow" ' + VB + '><ellipse cx="68" cy="90" rx="78" ry="50" fill="url(#hwpk-halo)"/><ellipse cx="189" cy="100" rx="58" ry="38" fill="url(#hwpk-halo)"/></svg>' +
    '<svg class="hw-pk-base" ' + VB + ">" + PUMPKINS.map(pumpkin).join("") + frontLeaves() + "</svg>" +
    PUMPKINS.map(function (p, i) { return '<svg class="hw-pk-lit hw-pk-lit-' + (i + 1) + '" ' + VB + ">" + litFace(p, i) + "</svg>"; }).join("");
  function patch(cls) {
    var d = document.createElement("div");
    d.className = "hw-pk " + cls; d.setAttribute("aria-hidden", "true"); d.innerHTML = layers;
    return d;
  }

  /* ---------- 1. the leaf bed ---------- */
  var bed = document.createElement("canvas");
  bed.className = "hw-leafbed"; bed.setAttribute("aria-hidden", "true");
  var BED_H = 30, bedW = 0;
  function drawBed() {
    var W = window.innerWidth;
    if (W === bedW) return;
    bedW = W;
    var dpr = Math.min(window.devicePixelRatio || 1, 2), ctx = bed.getContext("2d"), H = BED_H;
    bed.width = Math.round(W * dpr); bed.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    var seed = 20261031;                                     // mulberry32: the same pile on every page and every visit
    function rnd() { seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }
    var PAL = ["#a8431c", "#c9612a", "#c8962e", "#7d4a22", "#8f2f1f", "#d9a441", "#7a6a2a", "#b08a5a", "#b8642a", "#9c5a26"];
    var g = ctx.createLinearGradient(0, H, 0, H - 22);       // the ground under the pile
    g.addColorStop(0, "rgba(92, 46, 16, .16)"); g.addColorStop(1, "rgba(92, 46, 16, 0)");
    ctx.fillStyle = g; ctx.fillRect(0, H - 22, W, 22);
    var MAPLE = [[0, -1], [0.28, -0.42], [0.9, -0.55], [0.5, 0.05], [0.72, 0.62], [0.12, 0.38], [0, 0.95], [-0.12, 0.38], [-0.72, 0.62], [-0.5, 0.05], [-0.9, -0.55], [-0.28, -0.42]];
    function leaf(x, y, sz, a, col, kind, shade) {
      ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.5); ctx.rotate(a);          // lying flat, seen from a low angle
      ctx.beginPath();
      if (kind === 0) { ctx.moveTo(0, -sz); ctx.quadraticCurveTo(sz * 0.8, -sz * 0.2, 0, sz); ctx.quadraticCurveTo(-sz * 0.8, -sz * 0.2, 0, -sz); }
      else if (kind === 1) ctx.arc(0, 0, sz * 0.72, 0, Math.PI * 2);
      else { ctx.moveTo(MAPLE[0][0] * sz, MAPLE[0][1] * sz); for (var k = 1; k < MAPLE.length; k++) ctx.lineTo(MAPLE[k][0] * sz, MAPLE[k][1] * sz); }
      ctx.closePath(); ctx.fillStyle = col; ctx.fill();
      if (shade) { ctx.fillStyle = "rgba(40, 18, 6, " + shade + ")"; ctx.fill(); }
      ctx.strokeStyle = "rgba(60, 28, 10, .4)"; ctx.lineWidth = 0.9;
      ctx.beginPath(); ctx.moveTo(0, -sz * 0.85); ctx.lineTo(0, sz * 0.9); ctx.stroke();
      ctx.restore();
    }
    var LAYERS = [[1.1, 0.3], [0.9, 0.15], [0.7, 0]], i, j, n, x;    // back to front: [leaves per 10 px, shade]
    for (i = 0; i < LAYERS.length; i++) {
      n = Math.round(W / 10 * LAYERS[i][0]);
      for (j = 0; j < n; j++) {
        x = (j + rnd()) * (W + 20) / n - 10;                 // spread evenly, so the pile has no bare gaps
        var depth = Math.pow(rnd(), 0.8) * (x < 300 && !home ? 14 + 6 * (1 - x / 300) : 14);   // a little mound under the corner pumpkins
        leaf(x, H - depth + 1, 6 + rnd() * 6, rnd() * Math.PI * 2, PAL[(rnd() * PAL.length) | 0], rnd() < 0.5 ? 0 : (rnd() < 0.7 ? 2 : 1), LAYERS[i][1]);
      }
    }
  }
  body.insertBefore(bed, body.firstChild);
  drawBed();
  var dt = 0;
  window.addEventListener("resize", function () { clearTimeout(dt); dt = setTimeout(drawBed, 150); });

  var defsEl = document.createElement("div");
  defsEl.innerHTML = defs;
  body.insertBefore(defsEl.firstChild, body.firstChild);

  /* ---------- 2a. the homepage: sitting on top of the search bar, at its right end (Jaxon, 2026-10-25: "just put
     the pumpkins on the search bar on the homepage"; the left column covers the corner there). Placed from the bar's
     box, again whenever the page around it changes size (the widgets fill in after load). ---------- */
  if (home) {
    var hero = patch("hw-pk-hero");
    body.appendChild(hero);
    var placeHero = function () {
      var bar = document.querySelector(".search-input-box") || document.getElementById("site-search");
      var r = bar && bar.getBoundingClientRect();
      if (!r || !r.width) { hero.style.display = "none"; return; }
      var w = r.width < 500 ? 96 : 130, h = w * 130 / 240, inset = r.width < 500 ? 6 : 8, top = r.top - h + 3;   // feet on the bar's top edge
      // the right end, unless that would sit on the quotes above the bar (a narrow bar under long quotes): then the left end
      var texts = [];                                         // the lines of text themselves, not their full-width boxes
      [].forEach.call(document.querySelectorAll(".page > header .subtitle"), function (e) {
        var rg = document.createRange(); rg.selectNodeContents(e); texts = texts.concat([].slice.call(rg.getClientRects()));
      });
      function clear(x) { return texts.every(function (t) { return !t.width || t.bottom < top + 4 || t.top > top + h || t.right < x - 4 || t.left > x + w + 4; }); }
      var x = r.right - inset - w;
      if (!clear(x) && clear(r.left + inset)) x = r.left + inset;
      hero.style.display = "";
      hero.style.width = w + "px";
      hero.style.left = Math.round(x + window.scrollX) + "px";
      hero.style.top = Math.round(top + window.scrollY) + "px";
    };
    placeHero();
    window.addEventListener("load", placeHero);
    setTimeout(placeHero, 800);
    var ht = 0, later = function () { clearTimeout(ht); ht = setTimeout(placeHero, 100); };
    window.addEventListener("resize", later);
    if (window.ResizeObserver) { var ro = new ResizeObserver(later); ro.observe(body); }
    return;
  }

  /* ---------- 2b. other pages: the bottom-left corner of the window, on the leaves ----------
     Sized to how wide that corner is before the first box that paints (a background, border, shadow, picture or
     control; fixed chrome and pointer-events:none decoration do not count), and left out below MIN: a pumpkin
     half-hidden behind a card looks broken. */
  var corner = patch("hw-pumpkins"), MIN = 96;
  body.insertBefore(corner, bed.nextSibling);
  function paints(els) {
    for (var i = 0; i < els.length; i++) {
      var e = els[i];
      if (e === body || e === document.documentElement) return false;
      if (/^(img|svg|canvas|video|input|button|select|textarea|iframe)$/i.test(e.tagName)) return true;
      var cs = getComputedStyle(e);
      if (cs.position === "fixed") continue;
      if (cs.backgroundImage !== "none" || !/^(transparent|rgba\(0, 0, 0, 0\))$/.test(cs.backgroundColor) ||
          parseFloat(cs.borderLeftWidth) > 0 || parseFloat(cs.borderTopWidth) > 0 || cs.boxShadow !== "none") return true;
    }
    return false;
  }
  function fit() {
    if (!document.elementsFromPoint) return;
    var H = window.innerHeight, free = window.innerWidth < 700 ? 150 : 230, ys = [H - 8, H - 40, H - 75, H - 110], i, x;
    for (i = 0; i < ys.length; i++) {
      for (x = 4; x < free + 12; x += 8) if (paints(document.elementsFromPoint(x, ys[i]))) { free = x - 12; break; }
    }
    corner.style.width = Math.max(0, free) + "px";
    corner.style.display = free < MIN ? "none" : "";
  }
  fit();
  window.addEventListener("load", fit);
  var ft = 0;
  window.addEventListener("resize", function () { clearTimeout(ft); ft = setTimeout(fit, 200); });
})();

/* ============================================================
   THANKSGIVING (2026-10-01) -- Monday to Friday of Thanksgiving week (the 4th Thursday of November;
   Nov 23-27 in 2026, computed every year by __themeKit), or ?theme=thanksgiving to preview.
   1. Autumn leaves, acorns and wheat drifting down behind the UI (kit.field; the leaf outline is the
      same kit.shapes.leaf the October leaves use). 2026-10-25: fewer of them, and the cursor scatter and
      the acorn cursor trail were removed (no mouse effects on any theme).
   2. Harvest confetti on quiz completion (window.__confettiColors) and the warm light-mode tint on the
      app-shell pages (body.thanksgiving-theme in theme.css, arcade.css, guides.html, group-join.html,
      group-host.html).
   prefers-reduced-motion: one still frame of the drift.
   ============================================================ */
(function () {
  var kit = window.__themeKit;
  if (!kit.on("thanksgiving")) return;
  document.body.classList.add("thanksgiving-theme");
  kit.colors(["#c2410c", "#d97706", "#ca8a04", "#92400e", "#b45309", "#65a30d"]);

  var LEAF = ["#ea580c", "#c2410c", "#ca8a04", "#a16207", "#991b1b", "#b45309"];
  var NUT = ["#a16207", "#92400e", "#b45309"];
  var GRAIN = ["#ca8a04", "#d4a017", "#b8860b"];
  var KINDS = ["leaf", "leaf", "leaf", "acorn", "acorn", "wheat"], speedMul = 0.35;

  function acorn(ctx, s, color) {                   // nut with a dark cap and a short stem, centered on the origin
    ctx.fillStyle = color; ctx.beginPath(); ctx.ellipse(0, s * 0.3, s * 0.55, s * 0.85, 0, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#5b3410"; ctx.beginPath(); ctx.ellipse(0, -s * 0.28, s * 0.68, s * 0.46, 0, Math.PI, 0); ctx.closePath(); ctx.fill();
    ctx.lineWidth = Math.max(1, s * 0.16); ctx.strokeStyle = "#5b3410"; ctx.lineCap = "round";
    ctx.beginPath(); ctx.moveTo(0, -s * 0.7); ctx.lineTo(s * 0.12, -s * 1.05); ctx.stroke();
  }
  function wheat(ctx, s, color) {                   // a stalk with pairs of grains up the top
    ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = Math.max(1, s * 0.13); ctx.lineCap = "round";
    ctx.beginPath(); ctx.moveTo(0, s * 1.5); ctx.lineTo(0, -s * 0.8); ctx.stroke();
    for (var k = 0; k < 4; k++) {
      var y = -s * 0.7 + k * s * 0.4;
      ctx.beginPath(); ctx.ellipse(-s * 0.2, y, s * 0.11, s * 0.3, -0.55, 0, Math.PI * 2); ctx.fill();
      ctx.beginPath(); ctx.ellipse(s * 0.2, y, s * 0.11, s * 0.3, 0.55, 0, Math.PI * 2); ctx.fill();
    }
    ctx.beginPath(); ctx.ellipse(0, -s * 1.15, s * 0.11, s * 0.32, 0, 0, Math.PI * 2); ctx.fill();
  }

  kit.field({
    cls: "th-thanks", dprCap: 1.5, reduced: "still", wrap: 20, fps: 30, rad: function (p) { return p.s * 2.4; },
    count: window.innerWidth < 700 ? 11 : 22,
    make: function (randomY) {
      var kind = KINDS[(Math.random() * KINDS.length) | 0], s = 6 + Math.random() * 6;
      var pal = kind === "leaf" ? LEAF : (kind === "acorn" ? NUT : GRAIN);
      return {
        kind: kind, x: Math.random() * window.innerWidth,
        y: randomY ? Math.random() * window.innerHeight : -10 - Math.random() * 40,
        s: s, speed: (0.3 + s * 0.05) * speedMul,
        drift: Math.random() * Math.PI * 2, driftSpeed: 0.008 + Math.random() * 0.014,
        spin: kind === "wheat" ? (Math.random() - 0.5) * 0.5 : Math.random() * Math.PI * 2,
        spinSpeed: kind === "wheat" ? 0 : (Math.random() - 0.5) * 0.03,
        opacity: 0.5 + Math.random() * 0.4, color: pal[(Math.random() * pal.length) | 0]
      };
    },
    move: function (p, k) {
      p.y += p.speed * k; p.drift += p.driftSpeed * k; p.x += Math.sin(p.drift) * 1.1 * k;
      if (p.kind !== "wheat") p.spin += p.spinSpeed * k;                            // wheat sways instead of tumbling
    },
    gone: function (p) { return p.y > window.innerHeight + 24; },
    draw: function (ctx, p) {
      ctx.save(); ctx.translate(p.x, p.y);
      ctx.rotate(p.kind === "wheat" ? p.spin + Math.sin(p.drift) * 0.35 : p.spin);
      ctx.globalAlpha = p.opacity;
      if (p.kind === "leaf") { ctx.fillStyle = p.color; kit.shapes.leaf(ctx, p.s); ctx.fill(); }
      else if (p.kind === "acorn") acorn(ctx, p.s, p.color);
      else wheat(ctx, p.s * 0.95, p.color);
      ctx.restore();
    }
  });
})();

// Seasonal St. Patrick's theme (added 2026-07-17, brought up to the Halloween standard 2026-10-01) -- Mar 3-17.
// Falling four-leaf clovers behind all UI, plus the green light-mode tint (body.stpatricks-theme).
//   - Clovers spin and tumble over as they fall (the width squashes and flips), and now and then one catches the
//     light with a little golden glint. 2026-10-25: fewer and slower-spinning, and the lucky-sparkle cursor trail
//     was removed (no mouse effects on any theme).
//   - Green and gold quiz-completion confetti. 30 fps, dirty-rect redraw, canvas capped at 2x, reduced motion:
//     one still frame.
(function () {
  var kit = window.__themeKit;
  if (!kit.on("clovers")) return;
  document.body.classList.add("stpatricks-theme");
  kit.colors(["#16a34a", "#22c55e", "#4ade80", "#fbbf24", "#15803d"]);
  var COLORS = ["#16a34a", "#22c55e", "#15803d", "#4ade80", "#166534"], speedMul = 0.35, F = null;
  F = kit.field({
    cls: "th-clovers", dprCap: 1.5, reduced: "still", wrap: 20, fps: 30,
    count: window.innerWidth < 700 ? 9 : 18,
    rad: function (c) { return c.s * 2.6; },
    make: function (randomY) {
      var s = 5 + Math.random() * 7;
      return {
        x: Math.random() * window.innerWidth,
        y: randomY ? Math.random() * window.innerHeight : -10 - Math.random() * 40,
        s: s, speed: (0.3 + s * 0.05) * speedMul,
        drift: Math.random() * Math.PI * 2, driftSpeed: 0.008 + Math.random() * 0.014,
        spin: Math.random() * Math.PI * 2, spinSpeed: (Math.random() - 0.5) * 0.03,
        flip: Math.random() * Math.PI * 2, flipSpeed: 0.015 + Math.random() * 0.02, glint: 0,
        opacity: 0.4 + Math.random() * 0.4, color: COLORS[(Math.random() * COLORS.length) | 0]
      };
    },
    move: function (c, k) {
      c.y += c.speed * k; c.drift += c.driftSpeed * k; c.spin += c.spinSpeed * k; c.flip += c.flipSpeed * k;
      c.x += Math.sin(c.drift) * 1.1 * k;
      if (c.glint > 0) c.glint -= k / 60;
    },
    gone: function (c) { return c.y > window.innerHeight + 24; },
    begin: function () {                                              // now and then one clover catches the light
      if (!F || Math.random() > 0.012) return;
      var ps = F.particles(), c = ps[(Math.random() * ps.length) | 0];
      if (c && c.glint <= 0 && c.y > 0 && c.y < window.innerHeight) c.glint = 0.55;
    },
    draw: function (ctx, c) {
      ctx.save(); ctx.translate(c.x, c.y); ctx.rotate(c.spin);
      ctx.save(); ctx.scale(Math.max(0.3, Math.abs(Math.cos(c.flip))), 1);          // tumbles over
      ctx.globalAlpha = c.opacity; ctx.fillStyle = c.color;
      kit.shapes.clover(ctx, c.s); ctx.fill();
      ctx.beginPath(); ctx.moveTo(0, c.s * 0.1); ctx.lineTo(0, c.s * 1.15);          // the stem
      ctx.lineWidth = Math.max(1, c.s * 0.16); ctx.strokeStyle = "#14532d"; ctx.stroke();
      ctx.restore();
      if (c.glint > 0 && !kit.reduced()) {                                           // a four-point golden glint
        var t = Math.sin(Math.PI * (1 - c.glint / 0.55)), r = c.s * (0.5 + 1.1 * t);
        ctx.rotate(-c.spin); ctx.globalAlpha = 0.9 * t; ctx.fillStyle = "#fde047";
        ctx.beginPath(); ctx.moveTo(0, -r); ctx.quadraticCurveTo(r * 0.12, -r * 0.12, r, 0); ctx.quadraticCurveTo(r * 0.12, r * 0.12, 0, r);
        ctx.quadraticCurveTo(-r * 0.12, r * 0.12, -r, 0); ctx.quadraticCurveTo(-r * 0.12, -r * 0.12, 0, -r); ctx.fill();
      }
      ctx.restore();
    }
  });
})();

/* ============================================================
   PA WEEK (2026-09-30, Jaxon: "a theme for PA week ... Monday through Friday
   next week", "fun animations")
   ------------------------------------------------------------
   Active Mon 5 - Fri 9 October 2026 only (year-specific on purpose: move the dates each
   year), or on any page loaded with ?paweek=1 so it can be previewed outside the window.
   Same architecture as the other seasonal themes: lives here so every page gets it.
   1. A canvas of PA-themed things drifting UP like balloons behind the UI (hearts,
      stethoscopes, medical crosses, pills, little "PA" badges). 2026-10-25: fewer, and the
      cursor scatter and the medical-cross cursor trail were removed (no mouse effects).
   2. body.paweek-theme, which the app-shell pages tint and drift (theme.css, arcade.css,
      guides.html, group-join.html, group-host.html).
   3. A welcome card on the app-shell pages, once a day per device: a heartbeat line that
      keeps drawing, a line for the day of the week, and a burst of PA-coloured confetti.
   4. Quiz-completion confetti in the same colours all week.
   ============================================================ */
(function () {
  var kit = window.__themeKit;
  if (!kit.on("paweek")) return;
  var now = new Date();
  var preview = kit.fresh("paweek");

  document.body.classList.add("paweek-theme");
  var PALETTE = ["#2563eb", "#14b8a6", "#f43f5e", "#f59e0b", "#8b5cf6"];
  kit.colors(PALETTE);

  /* ---------- 1. the drifting shapes (kit.field: one canvas behind the UI, hidden-tab pause) ---------- */
  // heart (the same two-lobe bezier the Valentine's theme uses), stethoscope, cross, pill, PA badge
  var KINDS = ["heart", "heart", "steth", "steth", "cross", "cross", "pill", "badge"];
  function drawShape(ctx, p) {
    var s = p.s, c = p.color;
    ctx.fillStyle = c; ctx.strokeStyle = c;
    if (p.kind === "heart") { ctx.translate(0, -s * 1.7 * 0.5); kit.shapes.heart(ctx, s); ctx.fill(); }
    else if (p.kind === "cross") {
      var a = s * 0.42; ctx.beginPath(); ctx.rect(-a, -s, 2 * a, 2 * s); ctx.rect(-s, -a, 2 * s, 2 * a); ctx.fill();
    } else if (p.kind === "pill") {
      var r = s * 0.72, h = s * 1.05;
      ctx.beginPath(); ctx.moveTo(-h, -r); ctx.lineTo(h, -r); ctx.arc(h, 0, r, -Math.PI / 2, Math.PI / 2); ctx.lineTo(-h, r); ctx.arc(-h, 0, r, Math.PI / 2, Math.PI * 1.5); ctx.closePath();
      ctx.fill();
      ctx.save(); ctx.clip(); ctx.fillStyle = "rgba(255,255,255,.88)"; ctx.fillRect(-h * 2, -r, h * 2, 2 * r); ctx.restore();
      ctx.lineWidth = 1.4; ctx.stroke();
    } else if (p.kind === "steth") {
      ctx.lineWidth = Math.max(1.6, s * 0.2); ctx.lineCap = "round"; ctx.lineJoin = "round";
      ctx.beginPath(); ctx.moveTo(-s * 0.75, -s * 1.05); ctx.quadraticCurveTo(-s * 0.75, s * 0.35, 0, s * 0.35); ctx.quadraticCurveTo(s * 0.75, s * 0.35, s * 0.75, -s * 1.05); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(0, s * 0.35); ctx.bezierCurveTo(0, s * 1.0, s * 0.95, s * 0.6, s * 0.95, s * 1.0); ctx.stroke();
      ctx.beginPath(); ctx.arc(s * 0.95, s * 1.25, s * 0.28, 0, Math.PI * 2); ctx.fill();
      ctx.beginPath(); ctx.arc(-s * 0.75, -s * 1.05, s * 0.14, 0, Math.PI * 2); ctx.arc(s * 0.75, -s * 1.05, s * 0.14, 0, Math.PI * 2); ctx.fill();
    } else {
      ctx.beginPath(); ctx.arc(0, 0, s * 1.15, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#fff"; ctx.font = "800 " + Math.round(s * 1.05) + "px -apple-system, system-ui, sans-serif";
      ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText("PA", 0, s * 0.06);
    }
  }
  function make(randomY) {
    return {
      kind: KINDS[(Math.random() * KINDS.length) | 0], color: PALETTE[(Math.random() * PALETTE.length) | 0],
      s: 8 + Math.random() * 7, x: Math.random() * window.innerWidth,
      y: randomY ? Math.random() * window.innerHeight : window.innerHeight + 30 + Math.random() * 60,
      speed: 0.28 + Math.random() * 0.4, drift: Math.random() * Math.PI * 2, driftSpeed: 0.006 + Math.random() * 0.012,
      tilt: Math.random() * 6, opacity: 0.5 + Math.random() * 0.35
    };
  }
  kit.field({
    cls: "th-paweek", dprCap: 1.5, reduced: "still", wrap: 40, first: true, fps: 30,
    count: window.innerWidth < 700 ? 8 : 14,
    rad: function (p) { return p.s * 2.6; },
    make: make,
    move: function (p, k) { p.y -= p.speed * k; p.drift += p.driftSpeed * k; p.x += Math.sin(p.drift) * 0.9 * k; p.tilt += 0.012 * k; },
    gone: function (p) { return p.y < -60; },
    draw: function (ctx, p) {
      ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(Math.sin(p.tilt) * 0.4);
      ctx.globalAlpha = p.opacity * (0.85 + 0.15 * Math.sin(p.drift * 2));
      drawShape(ctx, p); ctx.restore();
    }
  });

  /* ---------- 2b. the splash text on the logo (homepage only) ----------
     Jaxon: "add the #s that are for PA week on the side like how minecraft has the pulsing in the
     corner". A yellow tilted hashtag that pulses beside the logo and changes every few seconds,
     like the splash text on Minecraft's title screen. Two copies (the big desktop logo and the
     small phone logo); whichever logo is showing gets the visible one. */
  var marks = kit.logoMark("pa-splash");
  if (marks) {
    var TAGS = ["#PAWeek", "#NationalPAWeek", "#PAWeek2026", "#ClassOf2028"], ti = 0, timer = 0;
    marks.forEach(function (el) { if (el) el.textContent = TAGS[0]; });
    var cycle = function () {
      ti = (ti + 1) % TAGS.length;
      marks.forEach(function (el) { if (el) { el.textContent = TAGS[ti]; el.classList.remove("swap"); void el.offsetWidth; el.classList.add("swap"); } });
    };
    var run = function (on) { clearInterval(timer); timer = on ? setInterval(cycle, 3800) : 0; };
    run(!document.hidden); kit.onVisible(run);                      // nothing cycles in a hidden tab
  }

  /* ---------- 3. the welcome card (app-shell pages only, once a day) ---------- */
  if (!kit.isShell()) return;
  var DAYS = {
    1: "Kickoff! This week belongs to physician assistants, and to the one you are becoming.",
    2: "Every heartbeat you learn is a patient you will help someday.",
    3: "Halfway there. Teamwork is at the heart of the PA profession.",
    4: "Fun fact: PAs practice medicine in every specialty.",
    5: "Last day of PA Week. You have earned a little celebration."
  };
  var dow = now.getDay(); if (dow < 1 || dow > 5) dow = 1;
  var card = kit.card({
    key: "paWeekSeen:" + now.getFullYear() + "-" + (now.getMonth() + 1) + "-" + now.getDate(), fresh: preview, burst: [90, 1.4],
    html: '<svg class="pa-ecg" viewBox="0 0 120 32" aria-hidden="true"><path pathLength="1" d="M0 17H22L27 17 31 5 37 28 42 12 46 17H70L75 17 79 7 85 26 89 17H120"/></svg>' +
      '<div class="pa-toast-txt"><b>Happy PA Week, Class of 2028!</b><span></span></div>'
  });
  if (card) card.querySelector("span").textContent = DAYS[dow];
})();


/* ============================================================
   FIRST WEEK OF TERM (2026-12-27) -- the first 7 days of a term (TERM_STARTS in theme.js), or ?theme=newterm.
   HOMEPAGE ONLY. A sunrise over a small campus (light mode) or a starry night (dark mode) with paper planes
   gliding behind the page. The planes can be GRABBED AND THROWN: Jaxon asked for that on this theme, so it is
   the one exception to the no-mouse-effects rule at the top of this file, with "3d looking ... interact with".
   The planes are real 3D meshes (rotated, lit and projected here, no library), the hills and clouds are layers at
   different depths that shift a few pixels with the mouse, and a cloud squashes when poked or flown through.
   A thrown plane is a real glider (lift grows with speed squared), so a hard throw loops the loop.
   Reduced motion: a still picture. Holiday animations off: nothing at all.
   ============================================================ */
(function () {
  var kit = window.__themeKit;
  if (!kit.on("newterm") || !document.body.classList.contains("homepage")) return;
  var root = document.documentElement, body = document.body, TAU = Math.PI * 2;
  kit.colors(["#f59e0b", "#3b82f6", "#ec4899", "#10b981", "#f8fafc"]);
  function dark() { return root.getAttribute("data-theme") === "dark"; }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function seeded(n) { return function () { n = (n * 16807) % 2147483647; return n / 2147483647; }; }

  var W = 0, H = 0, dpr = 1, box = null, sky, sunEl, lands = [], air, front = null, clouds = [], LH = 0, PAD = 30;
  function mkCanvas(parent, cls, w, h) {
    var c = document.createElement("canvas"); c.className = cls;
    parent.appendChild(c); sizeCanvas(c, w, h); return c;
  }
  function sizeCanvas(c, w, h) {
    c.width = Math.round(w * dpr); c.height = Math.round(h * dpr);
    c.style.width = w + "px"; c.style.height = h + "px";
    c.getContext("2d").setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  /* ----- the scenery: painted once, repainted only on a resize or a light/dark switch ----- */
  function paintSky() {
    var c = sky.getContext("2d"), g = c.createLinearGradient(0, 0, 0, H), R = seeded(77), i;
    (dark() ? [[0, "#0a1024"], [.45, "#161d3f"], [.75, "#2f2a55"], [1, "#5a3a5c"]]
            : [[0, "#cfe5fa"], [.38, "#e4effa"], [.62, "#fdeedd"], [.82, "#ffd9b8"], [1, "#ffc9a3"]])
      .forEach(function (s) { g.addColorStop(s[0], s[1]); });
    c.fillStyle = g; c.fillRect(0, 0, W, H);
    if (!dark()) return;
    var n = Math.round(clamp(W * H / 7000, 60, 220));
    for (i = 0; i < n; i++) {
      var y = R() * H * .72;
      c.globalAlpha = (.25 + R() * .65) * (1 - y / (H * .85)); c.fillStyle = R() < .2 ? "#ffe9c4" : "#ffffff";
      c.beginPath(); c.arc(R() * W, y, .5 + R() * 1.1, 0, TAU); c.fill();
    }
    c.globalAlpha = 1;
  }
  function hillY(k, x) {                                            // in screen pixels; each land canvas starts at H - LH
    var u = x / Math.max(W, 700), base = [H * .80, H * .865, H * .93][k], a = Math.min(H * .05, 44);
    return base + a * (Math.sin(u * 5.2 + k * 2.1) * .7 + Math.sin(u * 11 + k * 4.4) * .25);
  }
  function ball(c, x, y, r, hi, lo, wide) {                                 // a lit sphere: light from the upper left
    var g = c.createRadialGradient(x - r * .38, y - r * .42, r * .08, x, y, r * 1.05);
    g.addColorStop(wide || 0, hi); g.addColorStop(1, lo); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill();
  }
  function tree(c, x, y, s, hi, lo, trunk) {
    c.fillStyle = "rgba(10,25,30,.16)"; c.beginPath(); c.ellipse(x + s * .28, y, s * .5, s * .1, 0, 0, TAU); c.fill();
    c.fillStyle = trunk; c.fillRect(x - s * .07, y - s * .5, s * .14, s * .52);
    ball(c, x + s * .25, y - s * .6, s * .29, hi, lo); ball(c, x - s * .25, y - s * .58, s * .29, hi, lo); ball(c, x, y - s * .86, s * .4, hi, lo);
  }
  function school(c, x, y, s) {
    var d = dark(), wall = d ? "#4a3f63" : "#f3b98f", side = d ? "#3b3354" : "#dd9c74", roof = d ? "#2a2543" : "#b4574a", win = d ? "#ffd27a" : "#fff6e0", i;
    c.save(); c.translate(x, y); c.scale(s, s);
    c.fillStyle = "rgba(10,25,30,.18)"; c.beginPath(); c.ellipse(12, 6, 84, 8, 0, 0, TAU); c.fill();
    c.fillStyle = side; c.beginPath(); c.moveTo(62, -34); c.lineTo(76, -42); c.lineTo(76, -2); c.lineTo(62, 6); c.fill();        // the building's far side
    c.fillStyle = roof; c.beginPath(); c.moveTo(-66, -39); c.lineTo(-50, -48); c.lineTo(80, -48); c.lineTo(66, -39); c.fill();
    c.beginPath(); c.moveTo(66, -39); c.lineTo(80, -48); c.lineTo(80, -42); c.lineTo(66, -33); c.fill();
    c.fillStyle = wall; c.fillRect(-62, -34, 124, 40);
    c.fillStyle = roof; c.fillRect(-66, -39, 132, 6);
    c.fillStyle = side; c.fillRect(-17, -58, 34, 64);
    c.fillStyle = "rgba(0,0,0,.14)"; c.fillRect(9, -58, 8, 64);
    c.fillStyle = roof; c.beginPath(); c.moveTo(-22, -57); c.lineTo(0, -78); c.lineTo(22, -57); c.fill();
    c.fillStyle = win; c.beginPath(); c.arc(0, -48, 7, 0, TAU); c.fill();
    c.strokeStyle = roof; c.lineWidth = 1.4; c.beginPath(); c.moveTo(0, -52.5); c.lineTo(0, -48); c.lineTo(3.4, -46.4); c.stroke();
    for (i = 0; i < 3; i++) { c.fillRect(-55 + i * 13, -25, 8, 12); c.fillRect(21 + i * 13, -25, 8, 12); }
    c.fillStyle = roof; c.fillRect(-7, -18, 14, 24);
    c.strokeStyle = d ? "#8b84a8" : "#8a6a5a"; c.beginPath(); c.moveTo(0, -78); c.lineTo(0, -98); c.stroke();
    c.fillStyle = "#3b82f6"; c.beginPath(); c.moveTo(0, -98); c.quadraticCurveTo(8, -102, 17, -96); c.lineTo(17, -87); c.quadraticCurveTo(8, -92, 0, -88); c.fill();
    c.restore();
  }
  function paintLand() {
    var d = dark(), k, x, R = seeded(41), g, c, top = H - LH;
    var hi = d ? ["#353463", "#272b56", "#1b2042"] : ["#c9dfc0", "#a3cd9b", "#7fb981"];
    var lo = d ? ["#20204a", "#171a3a", "#0d1126"] : ["#9cc3a0", "#6ca271", "#467e54"];
    for (k = 0; k < 3; k++) {
      c = lands[k].getContext("2d"); c.clearRect(0, 0, W + PAD * 2, LH + PAD);
      c.save(); c.translate(PAD, -top);
      if (k === 1) { var sx = W < 700 ? W * .78 : Math.max(62, W * .045); school(c, sx, hillY(1, sx) + 2, W < 700 ? .62 : .82); }
      var n = Math.round(clamp(W / 130, 3, 13)), ts = [];
      for (x = 0; x < n; x++) { var tx = (x + R()) / n * W, sz = (14 + k * 9) * (.75 + R() * .6); if (R() < .72) ts.push([tx, sz]); }
      g = c.createLinearGradient(W * .1, H * .76, W * .3, H); g.addColorStop(0, hi[k]); g.addColorStop(1, lo[k]);
      c.save(); c.shadowColor = d ? "rgba(0,0,10,.5)" : "rgba(35,80,60,.30)"; c.shadowBlur = 26 * dpr; c.shadowOffsetY = -7 * dpr;   // lifts each hill off the one behind
      c.fillStyle = g; c.beginPath(); c.moveTo(-PAD, H + PAD);
      for (x = -PAD; x <= W + PAD + 12; x += 12) c.lineTo(x, hillY(k, x));
      c.lineTo(W + PAD, H + PAD); c.fill(); c.restore();
      c.strokeStyle = d ? "rgba(170,180,255,.16)" : "rgba(255,255,240,.55)"; c.lineWidth = 2; c.beginPath();                       // sunlit rim
      for (x = -PAD; x <= W + PAD + 12; x += 12) c.lineTo(x, hillY(k, x) + 1);
      c.stroke();
      ts.forEach(function (t) { tree(c, t[0], hillY(k, t[0]) + 3, t[1], d ? "#3d4478" : ["#c6e2ba", "#a0d097", "#7cc07f"][k], d ? "#14183a" : ["#83b088", "#558f60", "#326b44"][k], d ? "#0f1230" : "#7d5f49"); });
      c.restore();
    }
  }
  function paintCloud(o) {
    var w = o.w, h = w * .46, c, R = seeded(o.seed), i, g;
    sizeCanvas(o.el, w, h); c = o.el.getContext("2d");
    c.clearRect(0, 0, w, h);
    var d = dark(), hi = d ? "#6a6ea6" : "#ffffff", lo = d ? "#34366a" : "#dbe6f4", puffs = [];
    for (i = 0; i < 9; i++) {
      var t = (i + .5) / 9, r = h * (.16 + .22 * Math.sin(t * Math.PI) * (.7 + R() * .5));
      puffs.push([w * (.13 + .74 * t), h * .72 - r * (.35 + R() * .45), r]);
    }
    puffs.sort(function (a, b) { return a[1] - b[1]; });               // back puffs first
    c.fillStyle = lo; c.beginPath(); c.ellipse(w / 2, h * .74, w * .42, h * .12, 0, 0, TAU); c.fill();
    puffs.forEach(function (q) { ball(c, q[0], q[1], q[2], hi, lo, d ? 0 : .5); });
    c.globalCompositeOperation = "source-atop"; g = c.createLinearGradient(0, h * .35, 0, h * .86);
    g.addColorStop(0, d ? "rgba(36,38,80,0)" : "rgba(250,205,180,0)"); g.addColorStop(1, d ? "rgba(28,30,66,.85)" : "rgba(250,205,180,.42)");
    c.fillStyle = g; c.fillRect(0, 0, w, h); c.globalCompositeOperation = "source-over";
  }
  function paintAll() { paintSky(); paintLand(); clouds.forEach(paintCloud); }

  /* ----- planes ----- */
  var PAPER = [["#ffffff", "#dfe7f1", "#b6c3d4"], ["#fff1b8", "#fbd96b", "#dba92f"], ["#cfe4ff", "#93c1fb", "#5a94e0"],
               ["#ffd9e6", "#fba9c6", "#dd7299"], ["#d3f5e2", "#93dfb8", "#57b488"]];
  var planes = [], bits = [], held = null, G = 190, V0 = 185;      // G, V0: gravity (px/s2) and the speed at which lift balances it
  function spawn(p, anywhere) {
    p.s = Math.random() < .6 ? 1 : -1; p.size = rnd(.78, 1.3) * (W < 700 ? .8 : 1);
    p.x = anywhere ? rnd(0, W) : (p.s > 0 ? -50 : W + 50);
    p.base = p.y = rnd(H * .07, H * (W < 700 ? .5 : .7));
    p.th = 0; p.cruise = rnd(42, 78) * p.size; p.v = p.cruise; p.mode = "cruise"; p.over = 0; p.t = 0; p.turn = 0; p.loops = 0;
    p.ph = rnd(0, TAU); p.w = rnd(.45, .8); p.yaw = p.s > 0 ? 0 : Math.PI; p.sway = 0; p.roll = 0; p.spin = 0; p.trail = []; p.gap = 0; p.wait = anywhere ? 0 : rnd(.3, 3.5);
    return p;
  }
  // Every plane flies in its own right-facing frame: th is the climb angle, s mirrors it for a left-facing plane.
  function step(p, dt) {
    var i, n, h, dth, ox = p.x, oy = p.y;
    p.t += dt;
    for (i = p.trail.length - 1; i >= 0; i--) if ((p.trail[i].a -= dt / 2.6) <= 0) p.trail.splice(i, 1);
    if (p.wait > 0) { p.wait -= dt; return; }
    p.yaw += ((p.s > 0 ? 0 : Math.PI) - p.yaw) * (1 - Math.exp(-dt * 7));                 // turning round is a real turn, not a flip
    if (p.spin) { var sp = Math.min(Math.abs(p.spin), dt * 8) * (p.spin > 0 ? 1 : -1); p.spin -= sp; p.roll += sp; if (!p.spin) p.roll = 0; }
    p.sway += ((p.mode === "cruise" && p !== held ? 1 : .25) - p.sway) * (1 - Math.exp(-dt * 1.5));
    if (p === held) {
      var k = 1 - Math.exp(-dt * 22);
      p.x += (p.hx - p.x) * k; p.y += (p.hy - p.y) * k;
      var vx = (p.x - ox) / Math.max(dt, .004), vy = (p.y - oy) / Math.max(dt, .004);
      if (Math.abs(vx) > 90) p.s = vx > 0 ? 1 : -1;
      var aim = Math.hypot(vx, vy) > 60 ? clamp(Math.atan2(-vy, Math.abs(vx)), -1.1, 1.1) : .12;
      p.th += (aim - p.th) * (1 - Math.exp(-dt * 10)); p.over = 1; return;
    }
    if (p.mode === "free") {
      n = Math.max(1, Math.ceil(dt * 120)); h = dt / n;
      for (i = 0; i < n; i++) {
        p.v = Math.max(28, p.v + h * (-G * Math.sin(p.th) - G * p.v * p.v / (V0 * V0) / 7));
        dth = h * G * (p.v / (V0 * V0) - Math.cos(p.th) / p.v); dth = clamp(dth, -9 * h, 9 * h);
        p.th += dth; p.turn += dth;
        p.x += p.s * p.v * Math.cos(p.th) * h; p.y -= p.v * Math.sin(p.th) * h;
      }
      bump(p);
      if (p.turn >= TAU) { p.turn -= TAU; p.th -= TAU; p.loops++; burst(p.x, p.y); }
      if (p.t > 2.2 && p.v < V0 * 1.45 && Math.abs(p.th) < .55) { p.mode = "cruise"; p.base = clamp(p.y - 30, H * .08, H * .72); }
    } else {
      p.v += (p.cruise - p.v) * (1 - Math.exp(-dt * .7));
      var want = .13 * Math.sin(p.t * p.w + p.ph) + clamp((p.y - p.base) / 260, -.3, .3);
      p.th += (want - p.th) * (1 - Math.exp(-dt * 1.8));
      p.x += p.s * p.v * Math.cos(p.th) * dt; p.y -= p.v * Math.sin(p.th) * dt;
      p.over = Math.max(0, p.over - dt / 1.2);                       // slips back behind the page
    }
    p.gap += Math.hypot(p.x - ox, p.y - oy);
    if (p.gap > 13) { p.gap = 0; p.trail.push({ x: p.x - p.s * Math.cos(p.th) * 24 * p.size, y: p.y + Math.sin(p.th) * 24 * p.size, a: 1 }); }
    if (p.x < -70 || p.x > W + 70 || p.y > H + 70) { var tr = p.trail; spawn(p, false); p.trail = tr; }
  }
  function burst(x, y) {
    for (var i = 0; i < 18; i++) {
      var a = rnd(0, TAU), v = rnd(50, 190);
      bits.push({ x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v - 50, r: rnd(0, TAU), w: rnd(-7, 7), a: 1, c: PAPER[i % 5][i % 5 ? 1 : 0] });
    }
  }
  /* The plane: nose along +x, up +y, wings along z. Turned by roll, climb and heading, then seen from a little above. */
  var V = [[31, 0, 0], [-19, 0, -1.6], [-19, 0, 1.6], [-25, 5, -19], [-25, 5, 19], [-17, -11, 0]];
  var F = [[0, 1, 3, 0], [0, 2, 4, 0], [0, 1, 5, 1], [0, 2, 5, 1]];                     // two wings, two sides of the keel
  var CT = Math.cos(.52), ST = Math.sin(.52), LIGHT = [-.42, .74, .52];
  function mix(a, b, t) {
    var x = parseInt(a.slice(1), 16), y = parseInt(b.slice(1), 16);
    function ch(n) { return Math.round((x >> n & 255) + ((y >> n & 255) - (x >> n & 255)) * t); }
    return "rgb(" + ch(16) + "," + ch(8) + "," + ch(0) + ")";
  }
  function drawPlane(c, p, alpha) {
    if (p.wait > 0 || alpha <= 0) return;
    var col = PAPER[p.col], sz = p.size * (p === held ? 1.2 : 1), w = Math.sin(p.t * p.w * 1.3 + p.ph);
    var roll = p.roll + w * .5 * p.sway + (p.s > 0 ? -1 : 1) * Math.sin(p.yaw) * .9, yaw = p.yaw + Math.cos(p.t * p.w * 1.3 + p.ph) * .42 * p.sway;
    var cr = Math.cos(roll), sr = Math.sin(roll), cp = Math.cos(p.th), sp = Math.sin(p.th), cy = Math.cos(yaw), sy = Math.sin(yaw);
    var P = V.map(function (v) {
      var y = v[1] * cr - v[2] * sr, z = v[1] * sr + v[2] * cr, x = v[0] * cp - y * sp; y = v[0] * sp + y * cp;
      var X = x * cy + z * sy; z = -x * sy + z * cy;                   // z points at the viewer
      var Y = y * CT - z * ST, Z = y * ST + z * CT, k = 230 / (230 - Z) * sz;
      return [X * k, -Y * k, Z, X, Y];
    });
    var faces = F.map(function (f) {
      var a = P[f[0]], b = P[f[1]], d = P[f[2]], ux = b[3] - a[3], uy = b[4] - a[4], uz = b[2] - a[2], vx = d[3] - a[3], vy = d[4] - a[4], vz = d[2] - a[2];
      var nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, l = Math.hypot(nx, ny, nz) || 1; if (nz < 0) l = -l;
      var lit = clamp((nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]) / l, 0, 1);
      return { a: a, b: b, d: d, keel: f[3], z: a[2] + b[2] + d[2], lit: lit, area: (b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0]) };
    }).sort(function (m, n) { return m.z - n.z; });
    c.save(); c.globalAlpha = alpha; c.translate(p.x, p.y); c.lineJoin = "round";
    if (p.over > .05) {                                                // its shadow falls on the page underneath
      c.save(); c.shadowColor = "rgba(20,30,60,.30)"; c.shadowBlur = 14 * dpr; c.shadowOffsetY = 20 * dpr; c.shadowOffsetX = 8 * dpr; c.fillStyle = mix(col[0], col[2], .5); c.beginPath();
      faces.forEach(function (f) { var q = f.area > 0 ? [f.a, f.b, f.d] : [f.a, f.d, f.b]; c.moveTo(q[0][0], q[0][1]); c.lineTo(q[1][0], q[1][1]); c.lineTo(q[2][0], q[2][1]); c.closePath(); });
      c.fill(); c.restore();
    }
    faces.forEach(function (f) {
      c.beginPath(); c.moveTo(f.a[0], f.a[1]); c.lineTo(f.b[0], f.b[1]); c.lineTo(f.d[0], f.d[1]); c.closePath();
      var t = clamp(1.08 - f.lit * 1.12 + (f.keel ? .22 : 0), 0, 1);
      c.fillStyle = t < .5 ? mix(col[0], col[1], t * 2) : mix(col[1], col[2], t * 2 - 1); c.fill();
      c.strokeStyle = dark() ? "rgba(10,14,34,.5)" : "rgba(52,70,98,.38)"; c.lineWidth = .8; c.stroke();
      if (f.keel) return;
      c.strokeStyle = "rgba(70,120,190,.30)"; c.lineWidth = .7; c.beginPath();                      // ruled notebook lines, along the wing
      for (var i = 1; i < 4; i++) {
        var m = i / 4, ex = f.b[0] + (f.d[0] - f.b[0]) * m, ey = f.b[1] + (f.d[1] - f.b[1]) * m;
        c.moveTo(f.a[0] + (ex - f.a[0]) * .3, f.a[1] + (ey - f.a[1]) * .3); c.lineTo(ex, ey);
      }
      c.stroke();
    });
    c.restore();
  }
  /* Clouds are soft: a poke, or a thrown plane flying through one, squashes it and knocks out a few wisps. */
  function squash(o, x, y) {
    var now = performance.now(); if (now - (o.hit || 0) < 700) return; o.hit = now;
    if (o.el.animate) o.el.animate([{ scale: "1 1" }, { scale: "1.16 .8", offset: .18 }, { scale: ".93 1.1", offset: .42 }, { scale: "1.04 .97", offset: .68 }, { scale: "1 1" }], { duration: 900, easing: "ease-out" });
    for (var i = 0; i < 7; i++) bits.push({ puff: rnd(4, 9), x: x + rnd(-14, 14), y: y + rnd(-8, 8), vx: rnd(-70, 70), vy: rnd(-60, 10), r: 0, w: 0, a: 1, c: dark() ? "#6a6ea6" : "#ffffff" });
  }
  function cloudAt(x, y) {
    for (var i = clouds.length - 1; i >= 0; i--) { var b = clouds[i].el.getBoundingClientRect(); if (x > b.left + b.width * .1 && x < b.right - b.width * .1 && y > b.top + b.height * .2 && y < b.bottom - b.height * .12) return clouds[i]; }
    return null;
  }
  function bump(p) { if (p.t - (p.looked || 0) < .09 && p.t >= (p.looked || 0)) return; p.looked = p.t; var o = cloudAt(p.x, p.y); if (o) squash(o, p.x, p.y); }
  var wiped = [];
  function wipe(c, x, y, r) { wiped.push([x - r, y - r, r * 2, r * 2]); }
  function draw() {
    var c = air.getContext("2d"), i, j, p, q, up = false, d = dark();
    for (i = 0; i < wiped.length; i++) c.clearRect(wiped[i][0], wiped[i][1], wiped[i][2], wiped[i][3]);
    wiped.length = 0;
    c.fillStyle = d ? "#cdd7ff" : "#5f86b8";
    for (i = 0; i < planes.length; i++) {
      p = planes[i]; if (p.over > 0 && p.wait <= 0) up = true;
      for (j = 0; j < p.trail.length; j++) {
        q = p.trail[j]; c.globalAlpha = q.a * (d ? .42 : .5);
        c.beginPath(); c.arc(q.x, q.y, 1.7, 0, TAU); c.fill(); wipe(c, q.x, q.y, 4);
      }
    }
    for (i = 0; i < planes.length; i++) { p = planes[i]; drawPlane(c, p, p === held ? 0 : 1 - p.over * .999); if (p.wait <= 0) wipe(c, p.x, p.y, 58 * p.size); }
    c.globalAlpha = 1;
    // Held and thrown planes fly OVER the page, on a second canvas that exists only while it is needed.
    if (up || bits.length) {
      if (!front) { front = mkCanvas(body, "th-nt-front", W, H); front.setAttribute("aria-hidden", "true"); }
      c = front.getContext("2d"); c.clearRect(0, 0, W, H);
      for (i = 0; i < bits.length; i++) {
        q = bits[i];
        if (q.puff) { c.globalAlpha = q.a * .8; c.fillStyle = q.c; c.beginPath(); c.arc(q.x, q.y, q.puff * (1.6 - q.a * .6), 0, TAU); c.fill(); continue; }
        c.save(); c.globalAlpha = Math.min(1, q.a * 1.6); c.translate(q.x, q.y); c.rotate(q.r); c.scale(1, Math.cos(q.r * 1.7));
        c.fillStyle = q.c; c.strokeStyle = "rgba(52,70,98,.35)"; c.lineWidth = .7; c.fillRect(-4, -3, 8, 6); c.strokeRect(-4, -3, 8, 6); c.restore();
      }
      for (i = 0; i < planes.length; i++) drawPlane(c, planes[i], planes[i].over);
    } else if (front) { front.remove(); front = null; }
  }
  var owed = 0, loop = kit.loop(function (now, dt) {
    owed += dt;
    if (!held && !front && owed < .031) return;                     // 30 frames a second is plenty until someone plays
    var t = Math.min(owed, .05), i; owed = 0;
    for (i = 0; i < planes.length; i++) step(planes[i], t);
    for (i = bits.length - 1; i >= 0; i--) {
      var q = bits[i]; q.vy += (q.puff ? -10 : 240) * t; q.vx *= 1 - 1.6 * t; q.vy *= 1 - 1.6 * t; q.x += q.vx * t; q.y += q.vy * t; q.r += q.w * t;
      if ((q.a -= t / 1.5) <= 0) bits.splice(i, 1);
    }
    if (Math.abs(aimX - eyeX) + Math.abs(aimY - eyeY) > .002) {        // depth: near layers shift more than far ones
      eyeX += (aimX - eyeX) * (1 - Math.exp(-t * 5)); eyeY += (aimY - eyeY) * (1 - Math.exp(-t * 5));
      depth.forEach(function (d) { d[0].style.transform = "translate3d(" + (-eyeX * d[1]).toFixed(2) + "px," + (-eyeY * d[1] * .45).toFixed(2) + "px,0)"; });
    }
    draw();
  });
  var aimX = 0, aimY = 0, eyeX = 0, eyeY = 0, depth = [];

  /* ----- grab and throw. Only a press ON a plane you can see is taken; every other click, tap, scroll and
     text selection is left alone. ----- */
  var live = false, trackd = [], hovering = false;
  var NOT = "a,button,input,textarea,select,label,summary,video,audio,iframe,[role=button],[role=dialog],[tabindex],[onclick],[contenteditable]";
  function openSky(el) {                                              // nothing solid between the pointer and the scenery
    if (!el || !el.closest || el.closest(NOT)) return false;
    for (; el && el !== body && el !== root; el = el.parentElement) {
      var cs = getComputedStyle(el);
      if (cs.backgroundImage !== "none" || !/^(transparent|rgba\(.*, 0\))$/.test(cs.backgroundColor)) return false;
    }
    return true;
  }
  function planeAt(x, y, el, touch) {
    var best = null, bd = 1e9, i, p, dd;
    for (i = 0; i < planes.length; i++) {
      p = planes[i]; if (p.wait > 0) continue;
      dd = Math.hypot(p.x - x, p.y - y);
      if (dd < Math.max(touch ? 34 : 24, 28 * p.size) && dd < bd) { bd = dd; best = p; }
    }
    if (!best || !el || !el.closest || el.closest(NOT)) return null;
    if (best.over < .5 && !openSky(el)) return null;                  // hidden behind a card: not grabbable
    return best;
  }
  function hover(on) { if (on !== hovering) { hovering = on; root.classList.toggle("th-nt-grab", on); } }
  function grab(p, x, y) {
    held = p; p.hx = x; p.hy = y; p.mode = "held"; p.trail = []; trackd = [[performance.now(), x, y]];
    hover(false); root.classList.add("th-nt-holding");
  }
  function moveTo(x, y) {
    held.hx = x; held.hy = y; var t = performance.now(); trackd.push([t, x, y]);
    while (trackd.length > 2 && t - trackd[0][0] > 90) trackd.shift();
  }
  function release() {
    var p = held, a = trackd[0], b = trackd[trackd.length - 1], t = Math.max(.016, (b[0] - a[0]) / 1000);
    var vx = (b[1] - a[1]) / t, vy = (b[2] - a[2]) / t, sp = Math.hypot(vx, vy);
    held = null; root.classList.remove("th-nt-holding");
    if (performance.now() - b[0] > 120) sp = 0;                       // held still, then let go: it just glides off
    p.mode = "free"; p.t = 0; p.turn = 0;
    if (sp > 70) {
      if (Math.abs(vx) > 20) p.s = vx > 0 ? 1 : -1;
      p.th = Math.atan2(-vy, Math.abs(vx)); p.v = clamp(sp * .55, 120, 680);
      if (sp > 700) p.spin = (Math.random() < .5 ? -1 : 1) * TAU;          // a hard throw also barrel-rolls
    } else { p.th = .05; p.v = V0 * .8; }
  }
  function poke(x, y, el) { var o = openSky(el) && cloudAt(x, y); if (o) squash(o, x, y); }     // never blocks the click itself
  function onDown(e) {
    if (!live || e.button !== 0 || held) return;
    var p = planeAt(e.clientX, e.clientY, e.target, false);
    if (!p) { poke(e.clientX, e.clientY, e.target); return; }
    e.preventDefault(); e.stopPropagation(); grab(p, e.clientX, e.clientY);
  }
  function onMove(e) {
    if (!live) return;
    aimX = e.clientX / W * 2 - 1; aimY = e.clientY / H * 2 - 1;
    if (held) { if (e.buttons === 0) release(); else moveTo(e.clientX, e.clientY); return; }
    hover(!e.buttons && !!planeAt(e.clientX, e.clientY, e.target, false));
  }
  function eatClick(e) { e.preventDefault(); e.stopPropagation(); }
  function onUp(e) {
    if (!held) return; moveTo(e.clientX, e.clientY); release();
    window.addEventListener("click", eatClick, true);                 // the click that ends a throw must not press what is under it
    setTimeout(function () { window.removeEventListener("click", eatClick, true); }, 0);
  }
  var finger = null;
  function touchOf(e) { for (var i = 0; i < e.changedTouches.length; i++) if (e.changedTouches[i].identifier === finger) return e.changedTouches[i]; return null; }
  function onTouch(e) {
    if (!live || held || e.touches.length > 1) return;
    var t = e.changedTouches[0], p = planeAt(t.clientX, t.clientY, e.target, true);
    if (!p) { poke(t.clientX, t.clientY, e.target); return; }
    e.preventDefault(); e.stopPropagation(); finger = t.identifier; grab(p, t.clientX, t.clientY);
  }
  function onTouchMove(e) { var t = held && touchOf(e); if (t) { e.preventDefault(); e.stopPropagation(); moveTo(t.clientX, t.clientY); } }
  function onTouchEnd(e) { var t = held && touchOf(e); if (t) { e.preventDefault(); e.stopPropagation(); finger = null; release(); } }
  window.addEventListener("mousedown", onDown, true);
  window.addEventListener("mousemove", onMove, { passive: true });
  window.addEventListener("mouseup", onUp, true);
  window.addEventListener("blur", function () { if (held) { finger = null; release(); } });
  window.addEventListener("touchstart", onTouch, { capture: true, passive: false });
  window.addEventListener("touchmove", onTouchMove, { capture: true, passive: false });
  window.addEventListener("touchend", onTouchEnd, { capture: true, passive: false });
  window.addEventListener("touchcancel", onTouchEnd, { capture: true, passive: false });

  /* ----- build, resize, switch off ----- */
  function measure() { W = window.innerWidth; H = window.innerHeight; LH = Math.round(H * .36); dpr = Math.min(window.devicePixelRatio || 1, 2); }
  function build() {
    measure();
    box = document.createElement("div"); box.className = "th-nt"; box.setAttribute("aria-hidden", "true");
    sky = mkCanvas(box, "th-nt-sky", W, H);
    var sun = document.createElement("div"); sun.className = "th-nt-sun"; sun.innerHTML = "<i></i><b></b>"; box.appendChild(sun);
    sunEl = document.createElement("div"); sunEl.className = "th-nt-layer"; sunEl.appendChild(sun); box.appendChild(sunEl);
    var far0 = document.createElement("div"), near0 = document.createElement("div"); far0.className = near0.className = "th-nt-layer"; box.appendChild(far0); box.appendChild(near0);
    var n = W < 700 ? 4 : 7; clouds = [];
    for (var i = 0; i < n; i++) {
      var far = i % 2, o = { w: Math.round((far ? rnd(110, 160) : rnd(190, 290)) * (W < 700 ? .7 : 1)), seed: 11 + i * 97 }, dur = far ? rnd(190, 240) : rnd(110, 150);
      o.el = mkCanvas(far ? far0 : near0, "th-nt-cloud", 10, 10); o.el.style.top = (5 + (i * 23) % 56) + "%"; o.el.style.opacity = far ? .6 : .92;
      o.el.style.animationDuration = dur + "s"; o.el.style.animationDelay = -dur * ((i + rnd(.1, .6)) / n) + "s"; clouds.push(o);
    }
    lands = [0, 1, 2].map(function () { return mkCanvas(box, "th-nt-land", W + PAD * 2, LH + PAD); });
    eyeX = eyeY = 0; depth = [[sunEl, 4], [far0, 8], [near0, 15], [lands[0], 6], [lands[1], 13], [lands[2], 24]]; air = mkCanvas(box, "th-nt-air", W, H);
    body.insertBefore(box, body.firstChild); paintAll();
    planes = []; n = W < 700 ? 3 : 6;
    for (i = 0; i < n; i++) planes.push(spawn({ col: i % 5 }, true));
    draw();
  }
  function destroy() {
    loop.stop(); held = null; hover(false); root.classList.remove("th-nt-holding"); bits = []; wiped = [];
    if (box) { box.remove(); box = null; } if (front) { front.remove(); front = null; }
  }
  function apply() {
    if (kit.calm()) { live = false; destroy(); return; }
    if (!box) build();
    live = !kit.reduced(); box.classList.toggle("still", !live);
    if (live) loop.start(); else { if (held) release(); hover(false); loop.stop(); planes.forEach(function (p) { p.over = 0; }); bits = []; draw(); }
  }
  var rt = 0;
  window.addEventListener("resize", function () {
    clearTimeout(rt); rt = setTimeout(function () {
      if (!box || (window.innerWidth === W && Math.abs(window.innerHeight - H) < 130 && window.innerHeight <= H)) return;   // a phone's address bar sliding
      measure(); [sky, air].forEach(function (c) { sizeCanvas(c, W, H); }); lands.forEach(function (c) { sizeCanvas(c, W + PAD * 2, LH + PAD); }); if (front) sizeCanvas(front, W, H);
      wiped = []; paintAll(); planes.forEach(function (p) { if (p.base > H * .72) p.base = H * .5; }); draw();
    }, 120);
  });
  if (window.MutationObserver) new MutationObserver(function () { if (box) { paintAll(); draw(); } })
    .observe(root, { attributes: true, attributeFilter: ["data-theme"] });
  kit.onMotion(apply);
  apply();
  kit.newterm = { planes: function () { return planes; }, clouds: function () { return clouds; } };          // for the browser test

  kit.card({
    key: "themeCard:newterm:2027-1", fresh: kit.fresh("newterm"), cls: "th-card-nt", ms: 11000,
    html: '<svg class="th-nt-icon" viewBox="-30 -20 62 36" aria-hidden="true"><path d="M29 0L-21-15-14-2z" fill="#93c1fb"/><path d="M29 0L-14-2-10 11z" fill="#3f78c4"/><path d="M29 0L-14-2-27 6z" fill="#cfe4ff"/></svg>' +
      '<div class="pa-toast-txt"><b>Welcome back, Class of 2028!</b><span>' + (live ? "New semester, clean slate. Go on, throw a paper plane." : "New semester, clean slate.") + "</span></div>"
  });
})();
