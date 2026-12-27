/* First week of a term, home page (2027 look): a stethoscope writes "welcome back" across the class seal pressed into the
   wall, then its chestpiece hangs from the end and swings, and confetti goes up. A click sends a heartbeat along the tubing.
   One finished picture is uncovered along the pen line, so it moves at full frame rate. Loaded by look/look.js for that
   week only. Pictures and pen line: tools/look2027/ (welcome.sh, pack_welcome.py, path.cjs). */
(function () {
  var host = document.querySelector(".welcome"); if (!host) return;
  var root = document.documentElement, BASE = "immutable/look/v1/", TAU = Math.PI * 2;
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches, off = function () { return calm || root.classList.contains("th-fx-off"); };
  var PATH = {"one":[-1.05,0.62,-0.86,0.57,-0.68,0.54,-0.5,0.57,-0.35,0.68,-0.2,0.81,-0.04,0.91,0.13,0.95,0.23,0.88,0.22,0.71,0.2,0.52,0.2,0.33,0.25,0.16,0.38,0.1,0.53,0.18,0.63,0.33,0.7,0.51,0.76,0.69,0.81,0.83,0.81,0.78,0.79,0.61,0.78,0.42,0.8,0.23,0.89,0.11,1.04,0.12,1.17,0.24,1.26,0.41,1.31,0.6,1.34,0.78,1.39,0.89,1.48,0.83,1.56,0.66,1.63,0.49,1.76,0.41,1.91,0.47,2.06,0.59,2.17,0.74,2.18,0.89,2.07,0.96,1.92,0.89,1.81,0.75,1.74,0.57,1.73,0.38,1.77,0.2,1.89,0.07,2.06,0.06,2.23,0.13,2.38,0.25,2.51,0.39,2.64,0.55,2.75,0.7,2.85,0.87,2.94,1.04,3.03,1.22,3.11,1.4,3.18,1.58,3.23,1.76,3.26,1.96,3.24,2.13,3.14,2.23,3.01,2.17,2.92,2.01,2.86,1.83,2.82,1.64,2.78,1.45,2.75,1.25,2.72,1.06,2.69,0.87,2.65,0.68,2.64,0.48,2.65,0.29,2.72,0.13,2.85,0.08,3.0,0.16,3.14,0.3,3.27,0.44,3.4,0.58,3.53,0.73,3.66,0.86,3.79,0.93,3.85,0.93,3.75,0.95,3.59,0.9,3.46,0.77,3.37,0.61,3.33,0.42,3.35,0.23,3.45,0.09,3.61,0.05,3.78,0.11,3.93,0.23,4.07,0.38,4.2,0.52,4.33,0.66,4.47,0.79,4.58,0.91,4.55,0.95,4.41,0.87,4.29,0.73,4.21,0.56,4.2,0.37,4.25,0.19,4.37,0.08,4.53,0.09,4.68,0.19,4.79,0.35,4.85,0.53,4.84,0.72,4.78,0.87,4.7,0.91,4.73,0.83,4.88,0.8,5.05,0.86,5.21,0.92,5.32,0.86,5.35,0.69,5.33,0.5,5.3,0.31,5.28,0.18,5.29,0.22,5.35,0.38,5.42,0.56,5.5,0.74,5.6,0.88,5.73,0.9,5.81,0.77,5.82,0.58,5.79,0.39,5.76,0.22,5.75,0.17,5.79,0.3,5.85,0.48,5.93,0.66,6.02,0.82,6.14,0.91,6.25,0.84,6.29,0.68,6.26,0.49,6.25,0.3,6.3,0.14,6.42,0.1,6.57,0.2,6.71,0.33,6.87,0.43,7.03,0.54,7.17,0.67,7.23,0.83,7.17,0.95,7.02,0.94,6.89,0.81,6.81,0.65,6.77,0.46,6.78,0.27,6.87,0.12,7.03,0.05,7.21,0.06,7.41,0.1,7.6,0.12,7.79,0.15,7.96,0.22,8.11,0.34,8.24,0.48,8.36,0.64,8.47,0.8,8.56,0.97,8.65,1.15,8.73,1.32,8.81,1.5,8.87,1.69,8.91,1.88,8.92,2.06,8.85,2.21,8.72,2.21,8.61,2.09,8.54,1.91,8.5,1.72,8.45,1.53,8.42,1.34,8.38,1.14,8.35,0.95,8.32,0.76,8.29,0.57,8.29,0.37,8.35,0.2,8.47,0.08,8.62,0.09,8.77,0.2,8.87,0.36,8.92,0.55,8.92,0.73,8.87,0.86,8.81,0.83,8.88,0.73,9.05,0.67,9.24,0.65,9.42,0.69,9.59,0.78,9.69,0.89,9.66,0.95,9.52,0.89,9.39,0.76,9.3,0.59,9.27,0.4,9.3,0.22,9.4,0.1,9.55,0.13,9.68,0.26,9.79,0.42,9.87,0.6,9.93,0.76,9.97,0.81,9.94,0.69,9.9,0.5,9.89,0.31,9.94,0.15,10.05,0.11,10.18,0.21,10.3,0.37,10.42,0.52,10.54,0.67,10.67,0.82,10.8,0.92,10.91,0.93,10.86,0.95,10.71,0.93,10.56,0.83,10.46,0.67,10.4,0.49,10.4,0.3,10.46,0.14,10.61,0.06,10.78,0.08,10.95,0.17,11.09,0.3,11.22,0.45,11.34,0.6,11.45,0.77,11.54,0.93,11.63,1.11,11.72,1.28,11.79,1.46,11.86,1.65,11.9,1.83,11.92,2.03,11.87,2.19,11.75,2.23,11.63,2.12,11.56,1.95,11.51,1.76,11.47,1.57,11.43,1.38,11.4,1.18,11.37,0.99,11.33,0.8,11.3,0.61,11.26,0.42,11.23,0.24,11.24,0.17,11.28,0.28,11.35,0.45,11.44,0.63,11.54,0.79,11.66,0.91,11.8,0.9,11.85,0.77,11.76,0.63,11.62,0.54,11.59,0.43,11.68,0.29,11.78,0.14,11.93,0.06,12.1,0.09,12.27,0.18,12.43,0.29,12.6,0.38,12.78,0.39,12.93,0.31,13.03,0.15,13.08,-0.03,13.09,-0.1],"two":[-1.6,1.5,-1.41,1.47,-1.21,1.44,-1.02,1.41,-0.83,1.38,-0.64,1.33,-0.45,1.28,-0.27,1.22,-0.08,1.16,0.09,1.08,0.21,0.96,0.23,0.78,0.2,0.59,0.19,0.4,0.22,0.22,0.32,0.11,0.47,0.13,0.59,0.27,0.68,0.44,0.74,0.62,0.79,0.79,0.82,0.82,0.8,0.69,0.78,0.5,0.79,0.3,0.84,0.15,0.98,0.1,1.13,0.19,1.23,0.35,1.3,0.53,1.33,0.72,1.37,0.87,1.45,0.87,1.53,0.73,1.6,0.55,1.7,0.42,1.85,0.43,2.01,0.54,2.14,0.68,2.19,0.83,2.12,0.95,1.98,0.94,1.85,0.81,1.76,0.64,1.73,0.45,1.75,0.26,1.83,0.11,1.99,0.05,2.16,0.1,2.32,0.2,2.46,0.34,2.59,0.49,2.71,0.64,2.81,0.81,2.91,0.98,2.99,1.15,3.08,1.33,3.15,1.51,3.21,1.69,3.25,1.88,3.26,2.07,3.19,2.21,3.06,2.21,2.95,2.08,2.88,1.9,2.84,1.71,2.8,1.52,2.76,1.33,2.73,1.14,2.7,0.94,2.67,0.75,2.64,0.56,2.64,0.37,2.69,0.19,2.79,0.08,2.94,0.12,3.09,0.24,3.22,0.38,3.35,0.53,3.48,0.67,3.61,0.82,3.75,0.92,3.85,0.93,3.8,0.95,3.65,0.93,3.5,0.83,3.4,0.67,3.34,0.49,3.34,0.3,3.4,0.14,3.55,0.05,3.72,0.08,3.88,0.18,4.02,0.32,4.15,0.46,4.28,0.61,4.42,0.74,4.55,0.87,4.58,0.95,4.47,0.91,4.33,0.79,4.23,0.63,4.2,0.44,4.22,0.26,4.31,0.11,4.46,0.07,4.63,0.14,4.75,0.28,4.83,0.46,4.85,0.64,4.81,0.82,4.73,0.91,4.7,0.86,4.81,0.8,4.98,0.83,5.15,0.91,5.28,0.9,5.35,0.76,5.34,0.57,5.31,0.38,5.28,0.21,5.28,0.18,5.32,0.31,5.39,0.49,5.46,0.67,5.56,0.84,5.68,0.91,5.79,0.83,5.83,0.66,5.81,0.47,5.77,0.28,5.75,0.17,5.77,0.24,5.83,0.41,5.9,0.59,5.98,0.76,6.09,0.89,6.21,0.89,6.28,0.75,6.27,0.56,6.25,0.37,6.27,0.19,6.37,0.1,6.51,0.15,6.66,0.28,6.81,0.39,6.97,0.5,7.12,0.62,7.22,0.77,7.21,0.91,7.08,0.96,6.94,0.87,6.83,0.71,6.78,0.53,6.77,0.34,6.83,0.17,6.96,0.07,7.14,0.07,7.31,0.13,7.48,0.17,7.6,0.09,7.65,-0.07,7.59,-0.23,7.45,-0.34,7.26,-0.4,7.07,-0.45,6.88,-0.49,6.69,-0.52,6.5,-0.55,6.3,-0.57,6.11,-0.58,5.91,-0.58,5.72,-0.59,5.52,-0.59,5.33,-0.59,5.13,-0.59,4.94,-0.59,4.74,-0.59,4.55,-0.59,4.35,-0.59,4.16,-0.59,3.96,-0.59,3.77,-0.6,3.58,-0.61,3.38,-0.62,3.19,-0.63,2.99,-0.65,2.8,-0.66,2.6,-0.67,2.41,-0.68,2.21,-0.69,2.02,-0.71,1.83,-0.74,1.64,-0.79,1.45,-0.84,1.27,-0.92,1.1,-1.02,0.95,-1.13,0.8,-1.26,0.67,-1.4,0.56,-1.56,0.47,-1.73,0.41,-1.92,0.39,-2.11,0.39,-2.3,0.42,-2.5,0.48,-2.68,0.58,-2.84,0.71,-2.98,0.88,-3.06,1.06,-3.06,1.23,-2.98,1.38,-2.85,1.51,-2.71,1.64,-2.56,1.75,-2.4,1.85,-2.24,1.94,-2.06,2.02,-1.89,2.09,-1.71,2.16,-1.52,2.21,-1.34,2.23,-1.15,2.19,-0.98,2.08,-0.92,1.95,-1.01,1.87,-1.18,1.82,-1.37,1.78,-1.56,1.74,-1.75,1.7,-1.94,1.67,-2.14,1.64,-2.33,1.61,-2.52,1.6,-2.71,1.63,-2.9,1.73,-3.04,1.88,-3.08,2.04,-2.99,2.15,-2.84,2.22,-2.66,2.24,-2.47,2.2,-2.31,2.13,-2.29,2.15,-2.39,2.3,-2.46,2.48,-2.5,2.67,-2.48,2.85,-2.41,2.98,-2.29,3.0,-2.21,2.88,-2.23,2.74,-2.34,2.64,-2.51,2.59,-2.69,2.6,-2.88,2.67,-3.02,2.81,-3.04,2.95,-2.94,3.07,-2.78,3.16,-2.61,3.23,-2.44,3.27,-2.34,3.26,-2.41,3.22,-2.59,3.2,-2.78,3.23,-2.96,3.32,-3.05,3.45,-2.98,3.57,-2.83,3.69,-2.68,3.81,-2.53,3.94,-2.38,4.07,-2.25,4.19,-2.22,4.21,-2.21,4.08,-2.2,3.92,-2.28,3.8,-2.42,3.72,-2.6,3.7,-2.79,3.74,-2.96,3.86,-3.08,4.04,-3.09,4.21,-3.01,4.36,-2.89,4.49,-2.75,4.61,-2.6,4.72,-2.44,4.82,-2.27,4.91,-2.1,5.0,-1.92,5.08,-1.75,5.15,-1.56,5.2,-1.38,5.23,-1.19,5.21,-1.01,5.11,-0.92,4.97,-0.98,4.89,-1.14,4.83,-1.33,4.79,-1.52,4.75,-1.71,4.72,-1.9,4.69,-2.1,4.65,-2.29,4.62,-2.48,4.58,-2.67,4.55,-2.86,4.54,-2.98,4.57,-2.92,4.64,-2.75,4.72,-2.58,4.81,-2.41,4.93,-2.27,5.07,-2.23,5.16,-2.33,5.11,-2.48,4.98,-2.59,4.89,-2.68,4.95,-2.81,5.06,-2.97,5.18,-3.08,5.35,-3.07,5.52,-2.98,5.65,-2.84,5.74,-2.68,5.83,-2.5,5.91,-2.32,5.99,-2.14,6.08,-1.97,6.21,-1.84,6.37,-1.76,6.54,-1.78,6.66,-1.91,6.72,-2.09,6.73,-2.15]};
  // what each picture covers, in letter heights: left, right, top, bottom; `r` and `low` leave room for the chestpiece
  var UP = 1.9;                                                // head room, so the chestpiece is never cut off on a tall letter
  var SET = { one: { pic: "welcome1", l: -3.75, pr: 13.45, r: 14.7, t: 2.62, b: -0.62, low: -3.7 }, two: { pic: "welcome2", l: -1.7, pr: 8.3, r: 8.95, t: 2.62, b: -3.45, low: -5.5 } };
  var el = host.querySelector("canvas"), g = el.getContext("2d"), K, pen, u, W, H, pics = {}, cur = null, layer = [], mask = [], dim = null;
  var at = 0, t = 0, done = false, ang = 0, vel = 0, beats = [], raf = 0, last = 0, seen = true;
  // once per tab; a preview link always plays it
  try { done = !/[?&]look=welcome/.test(location.search) && !!sessionStorage.getItem("welcomed"); } catch (e) {}
  function mk(q) { var c = document.createElement("canvas"); c.width = Math.ceil(W / q); c.height = Math.ceil(H / q); c.getContext("2d").scale(c.width / W, c.height / H); return c; }   // the shadow's mask is tiny on purpose: enlarged, it has a soft edge
  function size() {
    var k = innerWidth <= 640 ? "two" : "one", w = Math.round(el.clientWidth * Math.min(2, devicePixelRatio || 1)); if (!w) return;
    if (K === SET[k] && W === w) return; K = SET[k]; u = w / (K.r - K.l); W = w; H = Math.round((K.t + UP - K.low) * u); el.width = W; el.height = H; el.style.marginTop = -UP * el.clientWidth / (K.r - K.l) + "px";
    pen = []; for (var i = 0; i < PATH[k].length; i += 2) pen.push([(PATH[k][i] - K.l) * u, (K.t + UP - PATH[k][i + 1]) * u]);
    dim = null; layer = [mk(1), mk(1)]; mask = [mk(1), mk(u * 0.3)]; at = 0; if (k === "one") mask.forEach(function (m) { m.getContext("2d").fillRect(0, 0, (-1 - K.l) * u, H); }); load();
  }
  function load() {
    var d = root.getAttribute("data-theme") === "dark" ? "dark" : "light", key = K.pic + d;
    if (!pics[key]) pics[key] = Promise.all([K.pic, K.pic + "-shadow", "piece", "piece-shadow"].map(function (n) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = BASE + n + "-" + d + ".webp"; }); }));   // onload, not decode(): Safari sometimes rejects or never settles decode()
    pics[key].then(function (p) { if (key !== K.pic + (root.getAttribute("data-theme") === "dark" ? "dark" : "light")) return; cur = p; if (off()) done = true; draw(); wake(); }).catch(function () { pics[key] = null; });
  }
  function uncover(to) {                                       // widen both masks along the pen line, from where they were
    [[0.27, 0], [0.8, 0.2]].forEach(function (q, k) { var m = mask[k].getContext("2d"); m.lineWidth = q[0] * u; m.lineCap = m.lineJoin = "round"; m.beginPath(); for (var i = Math.max(0, Math.floor(at) - 1), z = q[1] * u; i <= to; i++) m.lineTo(pen[i][0] + z, pen[i][1] + z); m.stroke(); }); at = to;
  }
  function draw() {
    if (!cur) return; var h = (K.t - K.b) * u, end = pen.length - 1, e = done ? 1 : t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2, i = Math.round(e * end), p = pen[i];
    var rest = loose(p, i); if (!done) uncover(i); g.clearRect(0, 0, W, H);
    [1, 0].forEach(function (k) {
      var c = layer[k].getContext("2d"); c.globalCompositeOperation = "source-over"; c.clearRect(0, 0, W, H);
      if (!done) { c.drawImage(mask[k], 0, 0, W, H); c.globalCompositeOperation = "source-in"; }
      c.drawImage(cur[k], 0, UP * u, (K.pr - K.l) * u, h);
      if (!k) { c.globalCompositeOperation = "source-atop"; beats.forEach(function (b) { if (b.s < 0) return; var q = pen[Math.min(end, Math.round(b.s / 1.15 * end))], r = u * 0.95, s = c.createRadialGradient(q[0], q[1], 0, q[0], q[1], r); s.addColorStop(0, "rgba(255,244,214,.95)"); s.addColorStop(0.35, "rgba(236,190,96,.6)"); s.addColorStop(1, "rgba(236,190,96,0)"); c.fillStyle = s; c.fillRect(q[0] - r, q[1] - r, 2 * r, 2 * r); }); }
      if (k) { g.drawImage(layer[1], 0, 0); hang(3, rest); } else { g.drawImage(layer[0], 0, 0); hang(2, rest); }
    });
  }
  /* paper confetti: shot from both sides when the last letter is finished, and a small burst from the chestpiece after a click */
  var bits = [], sky = null, sc = null, cr = 0, cl = 0;
  function shoot(x, y, dir, n, power) {
    if (off()) return; var dark = root.getAttribute("data-theme") === "dark", C = ["#1747cf", "#5f8bff", "#d9a648", "#f0cd7c", dark ? "#fffdf8" : "#14203f", dark ? "#9ab6ff" : "#fffdf8"];
    if (!sky) { sky = document.createElement("canvas"); sky.className = "welcome-sky"; sky.setAttribute("aria-hidden", "true"); var q = Math.min(2, devicePixelRatio || 1); sky.width = innerWidth * q; sky.height = innerHeight * q; sky.style.cssText = "position:fixed;left:0;top:0;width:100%;height:100%;pointer-events:none;z-index:50"; document.body.appendChild(sky); sc = sky.getContext("2d"); sc.scale(q, q); }
    for (var i = 0; i < n; i++) { var a = dir + (Math.random() - 0.5) * 0.95, v = power * (0.45 + Math.random() * 0.75); bits.push({ x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, w: 5 + Math.random() * 6, h: 8 + Math.random() * 8, r: Math.random() * TAU, vr: (Math.random() - 0.5) * 9, f: Math.random() * TAU, vf: 5 + Math.random() * 9, sway: Math.random() * TAU, c: C[i % C.length], round: i % 7 === 0, age: 0, life: 3.2 + Math.random() * 1.6 }); }
    if (!cr) { cl = performance.now(); cr = requestAnimationFrame(fall); }
  }
  function fall(now) {
    cr = 0; var dt = Math.min(0.04, Math.max(0.001, (now - cl) / 1000)); cl = now; sc.clearRect(0, 0, innerWidth, innerHeight);
    bits = bits.filter(function (b) {
      b.age += dt; var k = Math.exp(-dt * 1.9); b.vx *= k; b.vy = b.vy * k + 520 * dt; if (b.vy > 210) b.vy = 210;      // paper: quick to slow down, then it flutters
      b.sway += dt * 3.2; b.x += (b.vx + Math.sin(b.sway) * 34) * dt; b.y += b.vy * dt; b.r += b.vr * dt; b.f += b.vf * dt;
      if (b.age > b.life || b.y > innerHeight + 20) return false; var c = Math.cos(b.f);
      sc.save(); sc.globalAlpha = Math.min(1, (b.life - b.age) / 0.7); sc.translate(b.x, b.y); sc.rotate(b.r); sc.scale(1, Math.max(0.08, Math.abs(c))); sc.fillStyle = b.c;
      if (b.round) { sc.beginPath(); sc.arc(0, 0, b.w * 0.55, 0, TAU); sc.fill(); } else sc.fillRect(-b.w / 2, -b.h / 2, b.w, b.h);
      if (c < 0) { sc.fillStyle = "rgba(10,16,40,.2)"; b.round ? sc.fill() : sc.fillRect(-b.w / 2, -b.h / 2, b.w, b.h); }     // the far side of the paper is a shade darker
      sc.restore(); return true;
    });
    if (bits.length) cr = requestAnimationFrame(fall); else { sky.remove(); sky = null; }
  }
  function party() { var b = host.getBoundingClientRect(), y = b.top + b.height * 0.75, small = innerWidth <= 640, m = small ? 8 : Math.max(20, innerWidth / 2 - 620), n = small ? 55 : 95, p = small ? 780 : 1250; shoot(m, y, -0.95, n, p); shoot(innerWidth - m, y, Math.PI + 0.95, n, p); }
  function pop() { var b = el.getBoundingClientRect(), q = pen[pen.length - 1], k = b.width / W, c = loose(q, pen.length - 1).pop(); shoot(b.left + (c[0] - Math.sin(ang) * 1.2 * u) * k, b.top + (c[1] + Math.cos(ang) * 1.2 * u) * k, -Math.PI / 2, 34, 620); }
  /* the loose length at the end: it leaves the writing in the writing's own direction and bends evenly down to the
     chestpiece, so there is never a corner. Each point: x, y, direction (0 = straight down). */
  var SLACK = 0.95, CUT = 0.5;                                 // its length; where the chestpiece picture's own bit of tubing is cut
  function loose(p, i) {
    var a = pen[Math.max(0, i - 1)], b = pen[Math.max(1, i)], from = Math.atan2(-(b[0] - a[0]), b[1] - a[1]), turn = Math.atan2(Math.sin(ang - from), Math.cos(ang - from)), n = 30, d = SLACK * u / n, x = p[0], y = p[1], o = [[x, y, from]];
    for (var k = 1; k <= n; k++) { var q = k / n, h = from + turn * q * q * (3 - 2 * q); x -= Math.sin(h) * d; y += Math.cos(h) * d; o.push([x, y, h]); }
    return o;
  }
  function hang(k, c) {
    var im = cur[k], pu = im.width / 2.3, e = c[c.length - 1], top = 0.25 + CUT;
    if (k === 3) {                                             // shadow
      if (!dim) dim = mk(u * 0.2); var z = 0.17 * u, m = dim.getContext("2d"); m.clearRect(0, 0, W, H); m.lineCap = "butt"; m.lineJoin = "round"; m.lineWidth = 0.27 * u; m.strokeStyle = root.getAttribute("data-theme") === "dark" ? "rgba(4,8,28,.5)" : "rgba(58,38,14,.27)";
      m.beginPath(); c.forEach(function (q) { m.lineTo(q[0] + z, q[1] + z); }); m.lineTo(e[0] + z - Math.sin(e[2]) * 0.6 * u, e[1] + z + Math.cos(e[2]) * 0.6 * u); m.stroke(); g.imageSmoothingQuality = "high"; g.drawImage(dim, 0, 0, W, H);   // drawn tiny and enlarged: a soft edge
    } else {                                                   // thin slices of the rendered tubing, laid along the bend
      var n = c.length - 1, d = SLACK * u / n, w0 = c[0], back = 7;
      for (var i = -back; i < n; i++) {                        // it starts a little way up the writing and fades in there, so no seam shows
        var q = i < 0 ? [w0[0] - Math.sin(w0[2]) * d * i, w0[1] + Math.cos(w0[2]) * d * i, w0[2]] : c[i], h = i < 0 ? w0[2] : (q[2] + c[i + 1][2]) / 2, sy = (0.32 + 0.4 * Math.max(0, i) / n) * pu;
        g.save(); g.translate(q[0], q[1]); g.rotate(h); g.globalAlpha = i < 0 ? (i + back + 1) / (back + 2) * 0.5 : 1; if (i < 0) g.drawImage(im, 0.95 * pu, sy, 0.4 * pu, 0.03 * pu, -0.2 * u, 0, 0.4 * u, d); else g.drawImage(im, 0.95 * pu, sy, 0.4 * pu, 0.03 * pu, -0.2 * u, -0.8, 0.4 * u, d + 1.8); g.restore();
      }
      [[-0.042, 0.05, "rgba(150,180,255,.22)"], [0.075, 0.05, "rgba(6,14,60,.22)"]].forEach(function (l) {      // the same light as the lettering: a soft streak on the lit side, shade on the other
        g.lineWidth = l[1] * u; g.strokeStyle = l[2]; g.lineCap = "round"; g.beginPath(); c.slice(0, -1).forEach(function (q) { g.lineTo(q[0] + Math.cos(q[2]) * l[0] * u, q[1] + Math.sin(q[2]) * l[0] * u); }); g.stroke();
      });
    }
    g.save(); g.translate(e[0] + (k === 3 ? 0.16 * u : 0), e[1] + (k === 3 ? 0.16 * u : 0)); g.rotate(e[2]); var skip = k === 3 ? 0.36 : 0; top += skip; g.drawImage(im, 0, top * pu, im.width, im.height - top * pu, -1.15 * u, skip * u - 0.5, 2.3 * u, (3 - top) * u); g.restore();
  }
  function step(dt) {
    var end = pen.length - 1, want = 0;
    if (!done) {
      t += dt / 3; if (t >= 1) { t = 1; uncover(end); done = true; vel += 1.6; party(); try { sessionStorage.setItem("welcomed", 1); } catch (e) {} }
      var i = Math.max(1, Math.min(end, Math.round(at))), j = Math.max(0, i - 2); want = Math.atan2(-(pen[i][0] - pen[j][0]), pen[i][1] - pen[j][1]);
    }
    for (var n = Math.ceil(dt / 0.004), h = dt / n; n > 0; n--) { var d = want - ang; d = Math.atan2(Math.sin(d), Math.cos(d)); vel += (done ? Math.sin(d) * 34 - vel * 1.1 : d * 150 - vel * 17) * h; ang += vel * h; }
    beats = beats.filter(function (b) { var was = b.s; b.s += dt; if (was < 1.15 && b.s >= 1.15) { vel += 2.4; if (b.pop) pop(); } return b.s < 1.2; });
  }
  function tick(now) { raf = 0; var dt = Math.min(0.04, Math.max(0.001, (now - last) / 1000)); last = now; step(dt); draw(); if (!done || beats.length || Math.abs(Math.sin(ang)) + Math.abs(vel) > 0.004) wake(); }
  function wake() { if (raf || !cur || off() || !seen || document.hidden) return; last = performance.now(); raf = requestAnimationFrame(tick); }
  host.addEventListener("click", function () { if (!done || off()) return; beats.push({ s: 0, pop: true }, { s: -0.2 }); wake(); });
  addEventListener("pointermove", function (e) { if (!done || e.pointerType === "touch" || !cur) return; var b = el.getBoundingClientRect(), q = pen[pen.length - 1], k = b.width / W; if (Math.hypot(e.clientX - b.left - q[0] * k, e.clientY - b.top - q[1] * k - 60) < 110) { vel -= Math.max(-1.2, Math.min(1.2, e.movementX * 0.05)); wake(); } }, { passive: true });
  new MutationObserver(load).observe(root, { attributes: true, attributeFilter: ["data-theme"] });
  new IntersectionObserver(function (e) { seen = e[0].isIntersecting; if (seen) size(); wake(); }).observe(host);
  document.addEventListener("visibilitychange", wake); addEventListener("resize", size); size();
  window.__welcome = { pose: function (a) { done = true; ang = a; draw(); }, state: function () { return { t: t, x: ang, done: done }; } };
})();
