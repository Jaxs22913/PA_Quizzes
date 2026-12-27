// Writes welcome-path.json: the pen line of "welcome back" (one line, and two lines for phones), in x-heights.
// Lettering taken from ../newterm3d/src.js. Run: NODE_PATH=<folder with three> node path.cjs
const THREE = require("three"), fs = require("fs");
const TAU = Math.PI * 2, clamp = (v, a, b) => (v < a ? a : v > b ? b : v), ease = (dt, k) => 1 - Math.exp(-dt * k), mix = (a, b, t) => a + (b - a) * t;

/* ---------- the lettering: one continuous pen line, in x-heights (baseline 0) ---------- */
const PEN = {
  w: { a: 1.52, p: [[0.08, 0.98], [0.1, 0.5], [0.24, 0.08], [0.47, 0.1], [0.62, 0.52], [0.68, 0.94], [0.69, 0.5], [0.82, 0.08], [1.05, 0.1], [1.22, 0.52], [1.2, 0.98], [1.34, 0.86]] },
  e: { a: 0.86, p: [[0.12, 0.36], [0.42, 0.56], [0.58, 0.84], [0.4, 1.02], [0.17, 0.8], [0.12, 0.42], [0.3, 0.06], [0.58, 0.05]] },
  l: { a: 0.74, p: [[0.14, 0.5], [0.45, 1.25], [0.56, 1.9], [0.45, 2.27], [0.25, 2.22], [0.17, 1.8], [0.16, 1.1], [0.2, 0.32], [0.4, 0.02]] },
  c: { a: 0.86, p: [[0.2, 0.6], [0.5, 0.98], [0.66, 0.86], [0.52, 0.99], [0.24, 0.86], [0.12, 0.46], [0.28, 0.07], [0.58, 0.05]] },
  o: { a: 1.02, p: [[0.2, 0.62], [0.52, 1.0], [0.24, 0.86], [0.12, 0.46], [0.36, 0.03], [0.7, 0.2], [0.78, 0.66], [0.56, 1.0], [0.52, 0.82], [0.8, 0.78]] },
  m: { a: 1.56, p: [[0.12, 0.98], [0.24, 0.72], [0.24, 0.06], [0.3, 0.5], [0.5, 0.98], [0.7, 0.8], [0.71, 0.06], [0.77, 0.5], [0.97, 0.98], [1.17, 0.8], [1.18, 0.3], [1.34, 0.03]] },
  b: { a: 1.02, p: [[0.14, 0.5], [0.45, 1.25], [0.56, 1.9], [0.45, 2.27], [0.25, 2.22], [0.17, 1.8], [0.15, 1.1], [0.2, 0.3], [0.44, 0.02], [0.75, 0.26], [0.78, 0.7], [0.66, 0.96], [0.58, 0.78], [0.82, 0.68]] },
  a: { a: 1.12, p: [[0.24, 0.66], [0.56, 0.98], [0.28, 0.9], [0.12, 0.46], [0.32, 0.04], [0.62, 0.3], [0.78, 0.92], [0.76, 0.34], [0.92, 0.03]] },
  k: { a: 1.0, p: [[0.14, 0.5], [0.45, 1.25], [0.56, 1.9], [0.45, 2.27], [0.25, 2.22], [0.17, 1.8], [0.16, 1.1], [0.16, 0.06], [0.24, 0.5], [0.5, 0.98], [0.72, 0.84], [0.62, 0.6], [0.38, 0.5], [0.6, 0.3], [0.78, 0.04]] },
};
const SLANT = 0.17;
function write(word, x0, y0) { const o = []; let x = x0; for (const ch of word) { const g = PEN[ch]; g.p.forEach(([a, b]) => o.push([x + a + b * SLANT, y0 + b])); x += g.a; } o.end = x; return o; }
function sample(pts, step) {                                            // a smooth line through the points, evenly spaced
  const c = new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(p[0], p[1], 0)), false, "centripetal"), n = pts.length * 26, raw = c.getPoints(n), out = [[raw[0].x, raw[0].y]]; let left = step;
  for (let i = 1; i < raw.length; i++) { let a = raw[i - 1], b = raw[i], d = a.distanceTo(b), at = 0; while (d - at >= left) { at += left; const t = at / d; out.push([mix(a.x, b.x, t), mix(a.y, b.y, t)]); left = step; } left -= d - at; }
  for (let k = 0; k < 9; k++) { let a = out[0]; for (let i = 1; i < out.length - 1; i++) { const c = out[i], b = out[i + 1], n = [c[0] * 0.5 + (a[0] + b[0]) * 0.25, c[1] * 0.5 + (a[1] + b[1]) * 0.25]; a = c; out[i] = n; } }   // tubing never turns a sharp corner
  return out;
}
function weave(p, r) {                                                 // where the line crosses itself, the later pass goes over the earlier one
  const n = p.length, z = new Float64Array(n), gap = Math.ceil((r * 4.2) / 0.065), hit = [];
  for (let i = 0; i < n; i++) for (let j = i + gap; j < n; j++) { const d = Math.hypot(p[i][0] - p[j][0], p[i][1] - p[j][1]); if (d < r * 2.3) hit.push([i, j, d]); }
  for (let k = 0; k < 220; k++) {
    for (const [i, j, d] of hit) { const need = Math.sqrt(Math.max(0, r * r * 4.4 - d * d)), e = need - (z[j] - z[i]); if (e > 0) { z[i] -= e * 0.2; z[j] += e * 0.2; } }
    for (let q = 0; q < 2; q++) { let a = z[0]; for (let i = 1; i < n - 1; i++) { const c = z[i]; z[i] = c * 0.5 + (a + z[i + 1]) * 0.25; a = c; } }
    for (let i = 0; i < n; i++) z[i] *= 0.996;
  }
  return z;
}

const R = 0.108, STEP = 0.065, r4 = (v) => Math.round(v * 1e4) / 1e4;
const a = write("welcome", 0, 0), b = write("back", a.end + 0.62, 0), c = write("welcome", 0, 0), d = write("back", 1.35, -3.15);
const one = [[-1.05, 0.62], [-0.55, 0.52], [-0.16, 0.86], ...a, [a.end + 0.1, 0.12], [a.end + 0.42, 0.14], ...b, [b.end + 0.2, 0.14], [b.end + 0.5, 0.38], [b.end + 0.82, 0.4], [b.end + 1.02, 0.12], [b.end + 1.05, -0.12]];
const two = [[-1.6, 1.5], [-0.7, 1.35], [-0.2, 1.2], ...c, [c.end + 0.12, 0.22], [c.end + 0.24, -0.2], [c.end - 0.7, -0.52], [3.4, -0.62], [1.3, -0.9], [0.45, -1.75], [0.5, -2.75], [0.98, -3.1], ...d, [d.end + 0.2, -2.98], [d.end + 0.5, -2.45], [d.end + 0.8, -1.86], [d.end + 1.14, -1.72], [d.end + 1.36, -1.98], [d.end + 1.38, -2.2]];
const out = {}; for (const [k, pts] of [["one", one], ["two", two]]) { const p = sample(pts, STEP), z = weave(p, R); out[k] = p.map((q, i) => [r4(q[0]), r4(q[1]), r4(z[i])]); const X = p.map((q) => q[0]), Y = p.map((q) => q[1]); console.log(k, p.length, Math.min(...X), Math.max(...X), Math.min(...Y), Math.max(...Y)); }
fs.writeFileSync(__dirname + "/welcome-path.json", JSON.stringify(out));
