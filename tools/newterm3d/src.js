/* First week of term: the homepage's 3D scene (2026-12-27). Source of /theme-newterm.js; build with ./build.sh.
   One object, on the page's own paper: a stethoscope whose tubing writes "welcome back". It writes itself when the page
   opens, then the chestpiece (the class monogram engraved on it) drops off the end and swings. The tubing can be pulled
   anywhere and springs back; a press sends a heartbeat along it. Morning window light by day, moonlight by night.
   One world unit is one CSS pixel at depth 0. The canvas sits behind the page; while something is held it is copied to a
   canvas in front. Loaded only by the newterm theme. */
import * as THREE from "three";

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

/* ---------- a tube that is rebuilt from its line each frame ---------- */
class Tube {
  constructor(max, sides, mat) {
    this.max = max; this.sides = sides; const g = (this.g = new THREE.BufferGeometry()), v = max * (sides + 1), ix = [];
    this.p = new Float32Array(v * 3); this.nn = new Float32Array(v * 3); this.c = new Float32Array(v * 3).fill(1);
    g.setAttribute("position", new THREE.BufferAttribute(this.p, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute("normal", new THREE.BufferAttribute(this.nn, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute("color", new THREE.BufferAttribute(this.c, 3).setUsage(THREE.DynamicDrawUsage));
    const w = sides + 1; for (let i = 0; i < max - 1; i++) for (let j = 0; j < sides; j++) { const a = i * w + j, b = a + w; ix.push(a, a + 1, b, b, a + 1, b + 1); }
    g.setIndex(ix); this.m = new THREE.Mesh(g, mat); this.m.frustumCulled = false; this.cs = []; for (let j = 0; j <= sides; j++) this.cs.push([Math.cos((j / sides) * TAU), Math.sin((j / sides) * TAU)]);
  }
  set(X, Y, Z, n, rad, glow) {
    const { p, nn, c, sides, cs } = this; let ux = 0, uy = 0, uz = 1, k = 0;
    for (let i = 0; i < n; i++) {
      const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1); let tx = X[b] - X[a], ty = Y[b] - Y[a], tz = Z[b] - Z[a], l = Math.hypot(tx, ty, tz) || 1; tx /= l; ty /= l; tz /= l;
      let d = ux * tx + uy * ty + uz * tz; ux -= tx * d; uy -= ty * d; uz -= tz * d; l = Math.hypot(ux, uy, uz) || 1; ux /= l; uy /= l; uz /= l;
      const vx = ty * uz - tz * uy, vy = tz * ux - tx * uz, vz = tx * uy - ty * ux, r = rad(i), g = glow ? glow(i) : 0;
      for (let j = 0; j <= sides; j++, k += 3) { const q = cs[j][0], s = cs[j][1], x = ux * q + vx * s, y = uy * q + vy * s, z = uz * q + vz * s; nn[k] = x; nn[k + 1] = y; nn[k + 2] = z; p[k] = X[i] + x * r; p[k + 1] = Y[i] + y * r; p[k + 2] = Z[i] + z * r; c[k] = c[k + 1] = c[k + 2] = 1 + g; }
    }
    this.g.setDrawRange(0, Math.max(0, n - 1) * sides * 6); for (const a of ["position", "normal", "color"]) this.g.attributes[a].needsUpdate = true;
  }
}

/* ---------- the monogram, as engraving on the chestpiece ---------- */
function engraving() {
  const c = document.createElement("canvas"); c.width = c.height = 1024; const x = c.getContext("2d");
  const paint = (bg, line, w) => {
    x.fillStyle = bg; x.fillRect(0, 0, 1024, 1024); x.strokeStyle = line; x.lineJoin = "miter"; x.save(); x.translate(512, 512); x.scale(5.3, 5.3); x.translate(-199, -122);
    x.lineWidth = 6.4 * w; x.stroke(new Path2D("M148 171 L198 88 L218 125 M226 142 L248 172")); x.lineWidth = 7.6 * w; x.stroke(new Path2D("M173 101 L156 72 L216 72 C232 72 241 86 241 102 C241 119 229 129 217 130 L201 130 L180 165")); x.restore();
    x.lineWidth = 3 * w; x.beginPath(); x.arc(512, 512, 452, 0, TAU); x.stroke();
  };
  const tex = () => { const k = document.createElement("canvas"); k.width = k.height = 1024; k.getContext("2d").drawImage(c, 0, 0); const t = new THREE.CanvasTexture(k); t.anisotropy = 8; return t; };
  paint("#ffffff", "#000000", 1); const bump = tex(); { // the turned-steel sheen of a machined disc
    const g = x.createConicGradient(0.5, 512, 512), v = [1, 0.8, 0.97, 0.72, 0.9, 1, 0.78, 0.95, 0.7, 0.92, 1]; v.forEach((q, i) => { const k = Math.round(q * 246); g.addColorStop(i / 10, `rgb(${k},${k + 2},${Math.min(255, k + 7)})`); });
    paint(g, "#16357f", 1);
  } const color = tex(); color.colorSpace = THREE.SRGBColorSpace; return { bump, color };
}

/* opts.logo: the year-round homepage logo. The same stethoscope, small, writes "Pa" inside opts.box() ({left, width, top, bottom} on the screen). */
window.__newterm3d = function (kit, opts = {}) {
  const logo = !!opts.logo;
  const root = document.documentElement, body = document.body, isDark = () => root.getAttribute("data-theme") === "dark";
  let gl;
  try { gl = new THREE.WebGLRenderer({ antialias: true, alpha: false }); } catch (e) { return null; }
  const el = gl.domElement; el.className = "th-nt3"; el.setAttribute("role", "img"); el.setAttribute("aria-label", logo ? "PA, Class of 2028: the letters written with the tubing of a stethoscope" : "Welcome back, written with the tubing of a stethoscope");
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1; gl.autoClear = false; gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.VSMShadowMap;
  body.insertBefore(el, body.firstChild);
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(22, 1, 10, 9000), world = new THREE.Group(); scene.add(world);
  let W = 1, H = 1, dpr = 1, D = 1, small = false, u = 70, ox = 0, oy = 0, dark = isDark(), ledge = 430;

  /* ----- the wall: the page's own paper, with light falling through a window ----- */
  const wu = { uA: { value: new THREE.Color() }, uB: { value: new THREE.Color() }, uL: { value: new THREE.Color() }, uAmt: { value: 1 }, uR: { value: new THREE.Vector2(1, 1) }, uT: { value: 0 }, uS: { value: 0 }, uIn: { value: 0 } };
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({
    uniforms: wu, depthTest: false, depthWrite: false, toneMapped: false, vertexShader: "varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 1., 1.); }",
    fragmentShader: `varying vec2 v; uniform vec3 uA,uB,uL; uniform vec2 uR; uniform float uT,uAmt,uS,uIn;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))) * 43758.5453); }
      float bar(float x, float a, float b, float s){ return smoothstep(a - s, a + s, x) * (1. - smoothstep(b - s, b + s, x)); }
      float leaf(vec2 p, float a, vec2 s, float b){ float c = cos(a), n = sin(a); p = mat2(c, -n, n, c) * p; return 1. - smoothstep(1. - b, 1. + b, length(p / s) + abs(p.y / s.y) * .25); }
      void main(){
        vec2 p = vec2(v.x * uR.x, (1. - v.y) * uR.y + uS) / 900.;                // pixels / 900, from the top of the page
        vec3 c = mix(uA, uB, clamp(p.y * .55 + p.x * .12, 0., 1.));
        vec2 q = p - vec2(uR.x / 900. * .5, .1); q.x += q.y * .62; q.y += q.x * .16; // the slant of low sun
        float s = .020 + .05 * clamp(q.y + .3, 0., 1.), lit = 0.;
        for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) { float x = -.60 + float(i) * .43, y = -.36 + float(j) * .37; lit += bar(q.x, x, x + .385, s) * bar(q.y, y, y + .325, s); }
        float sw = sin(uT * .32) * .02 + sin(uT * .81 + 1.) * .008, f = 0.;            // a branch outside the window, moving a little
        for (int i = 0; i < 9; i++) { float k = float(i); vec2 o = vec2(.62 - k * .075, -.34 + k * .052 + sin(k * 2.1) * .03) + vec2(sw * (1.5 - k * .1), sw * .7 * sin(k)); f = max(f, leaf(q - o, .5 + k * .5 + sw * 5., vec2(.105, .034), .55)); f = max(f, leaf(q - o - vec2(.03, .085), -.9 + k * .36 - sw * 4., vec2(.09, .03), .6)); }
        lit *= 1. - f * .72;
        c = mix(c, uL, clamp(lit, 0., 1.) * uAmt * uIn);
        c += (h(gl_FragCoord.xy) - .5) / 190.;
        gl_FragColor = vec4(c, 1.);
        #include <colorspace_fragment>
      }` }));
  wall.frustumCulled = false; wall.renderOrder = -10; scene.add(wall);
  const catcher = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShadowMaterial({ opacity: 0.2, color: 0x1b2a55 })); catcher.receiveShadow = true; catcher.renderOrder = -5; scene.add(catcher);

  /* ----- light: a low key light that throws the shadow, and a photo studio for the steel to reflect ----- */
  const key = new THREE.DirectionalLight(0xffffff, 2.2), fill = new THREE.HemisphereLight(0xffffff, 0xffffff, 0.5); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 11; key.shadow.blurSamples = 25; key.shadow.bias = -0.0006; key.shadow.normalBias = 1.2; scene.add(key, key.target, fill); [key, fill].forEach((l) => l.layers.enableAll());
  const pm = new THREE.PMREMGenerator(gl);
  function studio() {
    const s = new THREE.Scene(), card = (c, i, x, y, z, w, h) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); };
    s.background = new THREE.Color(dark ? "#151c33" : "#b9bcc4");
    card("#ffffff", dark ? 8 : 13, -6, 10, 8, 10, 1.7); card("#ffffff", dark ? 2.6 : 4, 10, 3, 5, 1.6, 12); card(dark ? "#89a4ff" : "#fff2dc", dark ? 1.6 : 2.2, -12, -1, 3, 4, 12); card("#0c1224", 1, 3, -9, 7, 18, 4); card("#0c1224", 1, 4.5, 5, 10, 1.4, 9); card("#ffffff", dark ? 1 : 2, 0, 0, 14, 5, 2);
    if (scene.environment) scene.environment.dispose(); scene.environment = pm.fromScene(s, 0.012).texture;
  }

  /* ----- materials ----- */
  const rubber = new THREE.MeshPhysicalMaterial({ color: "#1f5cf0", roughness: 0.42, clearcoat: 1, clearcoatRoughness: 0.13, envMapIntensity: 0.95, vertexColors: true, sheen: 0.4, sheenRoughness: 0.5, sheenColor: new THREE.Color("#9dbcff") });
  rubber.onBeforeCompile = (h) => {                                 // at the outline a normal can tip away from the eye and speckle: turn it back
    h.fragmentShader = h.fragmentShader.replace("#include <clearcoat_normal_fragment_maps>", `#include <clearcoat_normal_fragment_maps>
      vec3 eye = normalize(vViewPosition); normal = normalize(normal + eye * max(0., .2 - dot(normal, eye))); clearcoatNormal = normalize(clearcoatNormal + eye * max(0., .2 - dot(clearcoatNormal, eye)));`);
  };
  const steel = new THREE.MeshPhysicalMaterial({ color: "#e9ecf1", metalness: 1, roughness: 0.13, envMapIntensity: 1.15 }), brushed = new THREE.MeshPhysicalMaterial({ color: "#dfe3ea", metalness: 1, roughness: 0.34, envMapIntensity: 1.1 });
  const soft = new THREE.MeshStandardMaterial({ color: "#131a2b", roughness: 0.55, envMapIntensity: 0.7 });
  const cast = (m) => (m.traverse((o) => { if (o.isMesh) o.castShadow = o.receiveShadow = true; }), m);
  const lathe = (pts, mat, n = 96) => { const m = new THREE.Mesh(new THREE.LatheGeometry(pts.map((p) => new THREE.Vector2(p[0], p[1])), n), mat); m.rotation.x = Math.PI / 2; return m; };

  /* ----- the chestpiece: diaphragm forward, bell behind, stem up (radius 1) ----- */
  const piece = new THREE.Group(), en = engraving();
  piece.add(lathe([[0.0, -0.3], [0.3, -0.3], [0.36, -0.27], [0.4, -0.16], [0.52, -0.1], [0.9, -0.06], [0.985, -0.01], [1.0, 0.06], [0.985, 0.12]], steel), lathe([[0.985, 0.06], [1.05, 0.07], [1.075, 0.115], [1.06, 0.17], [1.0, 0.19], [0.945, 0.18], [0.93, 0.15]], soft), lathe([[0.95, 0.14], [0.9, 0.185], [0.875, 0.175], [0.86, 0.15]], steel));
  const face = new THREE.Mesh(new THREE.CircleGeometry(0.87, 96), new THREE.MeshPhysicalMaterial({ color: "#f1f3f7", map: en.color, metalness: 0.75, roughness: 0.32, bumpMap: en.bump, bumpScale: 0.7, envMapIntensity: 1.1, clearcoat: 0.5, clearcoatRoughness: 0.1 })); face.position.z = 0.155; piece.add(face);
  const bell = lathe([[0.0, -0.72], [0.46, -0.72], [0.52, -0.69], [0.5, -0.64], [0.36, -0.5], [0.28, -0.36], [0.28, -0.28]], steel); piece.add(bell);
  { const c = new THREE.CylinderGeometry(0.135, 0.17, 0.62, 28), st = new THREE.Mesh(c, brushed); st.position.set(0, 1.18, -0.16); const col = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.13, 28), steel); col.position.set(0, 0.98, -0.16); const c2 = new THREE.Mesh(new THREE.CylinderGeometry(0.165, 0.165, 0.07, 28), steel); c2.position.set(0, 1.46, -0.16); piece.add(st, col, c2); }
  cast(piece); world.add(piece);

  /* ----- the headset: a yoke, two sprung steel tubes, soft ear tips (in x-heights, origin where the tubing starts) ----- */
  const head = new THREE.Group();
  {
    const yoke = new THREE.Mesh(new THREE.CapsuleGeometry(0.135, 0.3, 8, 24), soft); yoke.rotation.z = Math.PI / 2; yoke.position.x = -0.12; head.add(yoke);
    [1, -1].forEach((s) => {
      const c = new THREE.CatmullRomCurve3([[-0.2, 0.03 * s, 0], [-0.55, 0.2 * s, 0], [-1.05, 0.52 * s, 0.02], [-1.6, 0.66 * s, 0.04], [-2.05, 0.56 * s, 0.05], [-2.36, 0.33 * s, 0.06]].map((p) => new THREE.Vector3(...p)));
      head.add(new THREE.Mesh(new THREE.TubeGeometry(c, 80, 0.055, 18), steel)); const e = c.getPoint(1), t = c.getTangent(1), tip = new THREE.Mesh(new THREE.SphereGeometry(0.135, 32, 24), soft); tip.scale.set(1, 0.86, 0.86); tip.position.copy(e).addScaledVector(t, 0.05); tip.rotation.z = Math.atan2(t.y, t.x); head.add(tip);
      const cl = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.075, 0.1, 20), brushed), a = c.getPoint(0.12), b = c.getTangent(0.12); cl.position.copy(a); cl.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b); head.add(cl);
    });
    cast(head); world.add(head);
  }

  /* ----- the tubing ----- */
  const STEP = 0.065, R = logo ? 0.15 : 0.108; let N = 0, K = 0, home = [], X, Y, Z, VX, VY, PX, PY, flow = false, seg = 1;
  const tube = new Tube(1100, 20, rubber); tube.m.castShadow = tube.m.receiveShadow = true; world.add(tube.m);
  const memo = {};
  function lettering(two) {
    if (memo[two]) return memo[two]; let pts;
    if (logo) {
      const k = 1.5, at = (g, x0) => g.map(([x, y]) => [x0 + x * k + y * k * SLANT, y * k]), p = at([[0.26, 0.98], [0.32, 0.45], [0.27, -0.2], [0.14, -0.66], [-0.05, -0.62], [0.02, -0.24], [0.28, 0.24], [0.44, 0.76], [0.74, 1.0], [1.04, 0.78], [1.04, 0.3], [0.78, 0.02], [0.5, 0.06], [0.54, 0.24], [0.86, 0.16], [1.2, 0.24]], 0.1), a = at(PEN.a.p, 0.1 + 1.2 * k), e = 0.1 + 2.32 * k;
      pts = [[-1.15, 0.72], [-0.75, 0.62], [-0.35, 0.72], [0.02, 1.1], ...p, ...a, [e + 0.26, 0.2], [e + 0.6, 0.62], [e + 0.98, 0.72], [e + 1.26, 0.5], [e + 1.32, 0.2]];
    }
    else if (!two) { const a = write("welcome", 0, 0), b = write("back", a.end + 0.62, 0); pts = [[-1.05, 0.62], [-0.55, 0.52], [-0.16, 0.86], ...a, [a.end + 0.1, 0.12], [a.end + 0.42, 0.14], ...b, [b.end + 0.2, 0.14], [b.end + 0.5, 0.38], [b.end + 0.82, 0.4], [b.end + 1.02, 0.12], [b.end + 1.05, -0.12]]; }
    else { const a = write("welcome", 0, 0), b = write("back", 1.35, -3.15); pts = [[-1.6, 1.5], [-0.7, 1.35], [-0.2, 1.2], ...a, [a.end + 0.12, 0.22], [a.end + 0.24, -0.2], [a.end - 0.7, -0.52], [3.4, -0.62], [1.3, -0.9], [0.45, -1.75], [0.5, -2.75], [0.98, -3.1], ...b, [b.end + 0.2, -2.98], [b.end + 0.5, -2.45], [b.end + 0.8, -1.86], [b.end + 1.14, -1.72], [b.end + 1.36, -1.98], [b.end + 1.38, -2.2]]; }
    const p = sample(pts, STEP); return (memo[two] = { p, z: weave(p, R), x0: Math.min(...p.map((q) => q[0])), x1: Math.max(...p.map((q) => q[0])) });
  }
  let TAIL = 8;                                                     // loose lengths after the last letter, down to the chestpiece
  function layout() {
    W = window.innerWidth; H = window.innerHeight; small = W < 1000; TAIL = small ? 4 : 8; const sy = window.scrollY, bar = document.querySelector(".search-wrap"), hd = document.querySelector(".page > header"), b = bar && bar.getBoundingClientRect(); ledge = !small && b && b.height ? b.top + sy : 430;
    gl.setPixelRatio(dpr); gl.setSize(W, H, false); D = H / 2 / Math.tan((cam.fov * Math.PI) / 360); cam.aspect = W / H; cam.position.set(0, 0, D); cam.far = D + 3000; cam.updateProjectionMatrix(); wu.uR.value.set(W, H);
    const L = lettering(small), old = u; let base;
    if (logo) { const h = opts.box(), left = 3.6, wide = L.x1 + left + 0.7; TAIL = 4; u = Math.min((h.bottom - h.top) / 3.95, (W - 28) / wide); ox = h.left + h.width / 2 - W / 2 - (wide * u) / 2 + left * u; base = h.top + sy + u * 1.86; ledge = h.bottom + sy; }
    else if (small) { u = Math.min((W - 36) / 8.05, 58); ox = -W / 2 + (W - u * 7.75) / 2; base = (hd ? hd.getBoundingClientRect().top + sy : 20) + 40 + u * 2.4; }
    else { u = Math.min((W - 120) / 17.0, (ledge - 60) / 5.05); const w = 16.4 * u; ox = -w / 2 + 3.5 * u; base = 70 + u * 2.36; }
    oy = H / 2 - base; head.visible = logo || !small; const n = L.p.length, fresh = n + TAIL !== N; K = n; N = n + TAIL; seg = STEP * 1.35 * u;
    home = L.p.map((q, i) => [ox + q[0] * u, oy + q[1] * u, L.z[i] * u]);
    if (fresh) { X = new Float64Array(N); Y = new Float64Array(N); Z = new Float64Array(N); VX = new Float64Array(N); VY = new Float64Array(N); PX = new Float64Array(N); PY = new Float64Array(N); }
    if (fresh || old !== u) settle();
    const lx = small ? -W * 0.25 : -W * 0.2; key.position.set(lx - 380, oy + 640, 820); key.target.position.set(0, oy, 0); key.target.updateMatrixWorld(); const c = key.shadow.camera, q = Math.max(W, 700) * 0.62; c.left = -q; c.right = q; c.top = 460; c.bottom = -460; c.near = 60; c.far = 2400; c.updateProjectionMatrix(); key.shadow.needsUpdate = true;
    catcher.scale.set(W * 1.6, H * 2.6, 1); catcher.position.z = -u * 0.34;
  }
  function settle() { for (let i = 0; i < K; i++) { X[i] = home[i][0]; Y[i] = home[i][1]; Z[i] = home[i][2]; VX[i] = VY[i] = 0; } for (let i = K; i < N; i++) { const t = (i - K + 1) / TAIL; X[i] = X[K - 1]; Y[i] = Y[K - 1] - t * TAIL * seg; Z[i] = Z[K - 1]; PX[i] = X[i]; PY[i] = Y[i]; } }

  /* ----- motion ----- */
  let t = 0, pen = 0, wrote = false, held = null, live = true, energy = 1; const beats = [];
  let ang = 0, angv = 0, yaw = 0, yawv = 0;
  function beat(from) { beats.push({ at: from, s: 0 }, { at: from, s: -0.24 }); energy = 1; }
  function step(dt) {
    t += dt; wu.uT.value = t; wu.uIn.value += (1 - wu.uIn.value) * ease(dt, 0.9); wu.uS.value = window.scrollY;
    if (!wrote) { pen += dt / (logo ? 1.7 : 3.1); if (pen >= 1) { pen = 1; wrote = true; for (let i = K; i < N; i++) { X[i] = X[K - 1] + (i - K + 1) * seg * 0.6; Y[i] = Y[K - 1] - (i - K + 1) * seg * 0.7; PX[i] = X[i] - 2; PY[i] = Y[i]; } } }
    const sub = 4, h = dt / sub, hush = !held && energy < 0.4 ? 0.975 : 0.9965; let e = 0;   // the last of a swing dies away, so the page can rest
    const pull = held && held.i < K; let ux = 0, uy = 0, um = 0;
    if (pull) {                                                        // the tip of a pull is a round bend: straighten the handwriting there, square to the pull
      const c = held.i, A = home[Math.max(0, c - 26)], B = home[Math.min(K - 1, c + 26)], px = held.x - home[c][0], py = held.y - home[c][1], d = Math.hypot(px, py) || 1, side = clamp((-py * (B[0] - A[0]) + px * (B[1] - A[1])) / d / (u * 0.5), -1, 1);
      held.s = held.s === undefined ? side : mix(held.s, side, ease(dt, 0.12)); ux = (-py / d) * held.s * STEP * u * 0.8; uy = (px / d) * held.s * STEP * u * 0.8; um = Math.min(1, d / (u * 1.6)); um *= um * (3 - 2 * um);
    }
    for (let s = 0; s < sub; s++) {
      for (let i = 0; i < K; i++) {                                    // the written part: springs home, and tugs its neighbours
        if (pull && Math.abs(i - held.i) < 64) {                       // a pull bends a stretch of tubing, never one point of it
          const c = held.i, n = i - c, m = 9 * Math.tanh(n / 9), g = Math.exp(-Math.pow(n / 25, 2)), f = um * Math.exp(-Math.pow(n / 24, 2)), w = 0.3 * g;
          const x = mix(home[i][0] + (held.x - home[c][0]) * g, held.x + ux * m - (held.x - home[c][0]) * (1 - g), f), y = mix(home[i][1] + (held.y - home[c][1]) * g, held.y + uy * m - (held.y - home[c][1]) * (1 - g), f);
          X[i] += (x - X[i]) * w; Y[i] += (y - Y[i]) * w; VX[i] *= 1 - w; VY[i] *= 1 - w; if (g > 0.5) continue;
        }
        const dx = X[i] - home[i][0], dy = Y[i] - home[i][1], a = i ? i - 1 : i, b = i < K - 1 ? i + 1 : i, k = i < 3 ? 900 : 34, q = 5200;
        const lx = X[a] - home[a][0] + X[b] - home[b][0] - 2 * dx, ly = Y[a] - home[a][1] + Y[b] - home[b][1] - 2 * dy; VX[i] += (lx * q - dx * k - VX[i] * 2.3) * h; VY[i] += (ly * q - dy * k - VY[i] * 2.3) * h;
      }
      for (let i = 0; i < K; i++) { X[i] += clamp(VX[i], -4000, 4000) * h; Y[i] += clamp(VY[i], -4000, 4000) * h; e = Math.max(e, Math.abs(VX[i]) + Math.abs(VY[i])); }
      if (wrote) {                                                     // the loose end: a rope with a steel weight on it
        for (let i = K; i < N; i++) { const vx = (X[i] - PX[i]) * hush, vy = (Y[i] - PY[i]) * hush; PX[i] = X[i]; PY[i] = Y[i]; X[i] += vx; Y[i] += vy - 2300 * h * h; }
        if (held && held.i >= K) { const i = held.i; X[i] += (held.x - X[i]) * 0.5; Y[i] += (held.y - Y[i]) * 0.5; }
        for (let r = 0; r < 14; r++) {
          for (let i = N - 1; i >= K; i--) { const a = i - 1, dx = X[i] - X[a], dy = Y[i] - Y[a], d = Math.hypot(dx, dy) || 1, f = (d - seg) / d, wi = i === N - 1 ? 0.07 : 0.5, wa = a < K ? 0 : 1 - wi; X[i] -= dx * f * (a < K ? 1 : wi); Y[i] -= dy * f * (a < K ? 1 : wi); X[a] += dx * f * wa; Y[a] += dy * f * wa; if (a < K && held && held.i >= K) for (let j = 0; j < 34; j++) { const v = (1 + Math.cos((j / 34) * Math.PI)) * 0.55; VX[a - j] += dx * f * v; VY[a - j] += dy * f * v; } }
          for (let i = K + 1; i < N - 1; i++) { const mx = (X[i - 1] + X[i + 1]) / 2, my = (Y[i - 1] + Y[i + 1]) / 2; X[i] += (mx - X[i]) * 0.16; Y[i] += (my - Y[i]) * 0.16; }   // tubing resists a sharp bend
        }
        e = Math.max(e, Math.hypot(X[N - 1] - PX[N - 1], Y[N - 1] - PY[N - 1]) / h);
      }
    }
    for (let i = K; i < N; i++) Z[i] = mix(Z[K - 1], u * 0.1, Math.min(1, (i - K) / 5));
    for (let i = beats.length - 1; i >= 0; i--) if ((beats[i].s += dt) > 2.6) beats.splice(i, 1);
    energy = Math.max(e / 60, beats.length ? 1 : 0, wrote ? 0 : 1, held ? 1 : 0); pose(dt);
  }
  const DX = new Float64Array(1100), DY = new Float64Array(1100), DW = new Float64Array(1100);
  let give = 0.16;
  function supple(n) {                                                 // rubber never kinks: whatever is away from its place in the word is drawn as one easy curve
    let any = false; for (let i = 0; i < n; i++) { DX[i] = X[i]; DY[i] = Y[i]; const w = i < K ? clamp((Math.hypot(X[i] - home[i][0], Y[i] - home[i][1]) / u - 0.12) / 0.6, 0, 1) * give : 1; DW[i] = i && i < n - 1 ? w * 0.5 : 0; if (w) any = true; }
    if (any) for (let r = 0; r < 110; r++) for (let i = 1; i < n - 1; i++) if (DW[i]) { DX[i] += ((DX[i - 1] + DX[i + 1]) / 2 - DX[i]) * DW[i]; DY[i] += ((DY[i - 1] + DY[i + 1]) / 2 - DY[i]) * DW[i]; }
  }
  function pose(dt) {
    const shown = wrote ? N : Math.max(2, Math.floor(K * (pen < 0.5 ? 2 * pen * pen : 1 - Math.pow(-2 * pen + 2, 2) / 2)));
    const swell = (i) => { let g = 0; for (const b of beats) if (b.s > 0) { const d = (Math.abs(i - b.at) - b.s * 330) / 11; g += Math.exp(-d * d); } return Math.min(1, g); };
    give += ((held && held.i >= K ? 0.5 : 0.16) - give) * ease(dt || 0, 0.25); supple(shown); tube.set(DX, DY, Z, shown, (i) => u * R * (1 + 0.42 * swell(i)), (i) => swell(i) * 1.1);
    const e = shown - 1, a = Math.max(0, e - 3), s = u * (small ? 0.62 : 0.62); let dx = DX[e] - DX[a], dy = DY[e] - DY[a]; const want = Math.atan2(dx, -dy); let d = want - ang; d = Math.atan2(Math.sin(d), Math.cos(d));
    if (dt) { angv += (d * 260 - angv * 15) * dt; ang += angv * dt; yawv += (-yaw * 26 - yawv * 2.2 + clamp(DX[e] - PXl, -30, 30) * 2.2) * dt; yaw += yawv * dt; } PXl = DX[e];
    const lx = Math.sin(ang), ly = -Math.cos(ang), th = beats.length ? Math.max(0, ...beats.map((b) => (b.s > 0 ? Math.exp(-b.s * 9) : 0))) : 0;
    piece.position.set(DX[e] + lx * s * 1.44, DY[e] + ly * s * 1.44, Z[e] + s * 0.16); piece.rotation.set(-0.16, clamp(yaw, -0.7, 0.7) - 0.2, ang, "ZYX"); piece.scale.setScalar(s * (1 + th * 0.05)); piece.visible = true;
    head.position.set(DX[0], DY[0], Z[0]); head.scale.setScalar(u); head.rotation.z = Math.atan2(DY[4] - DY[0], DX[4] - DX[0]) + 0.02;
  }
  let PXl = 0;

  /* ----- drawing ----- */
  let front = null, fx = null;
  function draw() {
    world.position.y = window.scrollY; key.position.y = oy + 640 + window.scrollY; key.target.position.y = oy + window.scrollY; key.target.updateMatrixWorld(); catcher.position.y = window.scrollY;
    if (held || overT > 0) {
      if (!front) { front = document.createElement("canvas"); front.className = "th-nt-front"; front.setAttribute("aria-hidden", "true"); body.appendChild(front); fx = front.getContext("2d"); }
      if (front.width !== el.width || front.height !== el.height) { front.width = el.width; front.height = el.height; }
      world.traverse((o) => o.layers.set(1)); cam.layers.set(1); gl.setClearColor(0, 0); gl.clear(); gl.render(scene, cam); fx.clearRect(0, 0, front.width, front.height); fx.drawImage(el, 0, 0); cam.layers.set(0); world.traverse((o) => o.layers.set(0));
    } else if (front) { front.remove(); front = null; }
    gl.setClearColor(0, 1); gl.clear(); gl.render(scene, cam);
  }
  let overT = 0;
  function paint() {
    dark = isDark(); const s = (k, v) => wu[k].value.set(v);
    if (dark) { s("uA", "#10131c"); s("uB", "#131a2c"); s("uL", "#2b3a63"); wu.uAmt.value = 0.8; } else { s("uA", "#dfe1e5"); s("uB", "#e3e3e6"); s("uL", "#fffdf8"); wu.uAmt.value = 1; }
    key.color.set(dark ? "#cfdcff" : "#fff6e8"); key.intensity = dark ? 2.1 : 2.3; fill.color.set(dark ? "#7f97e0" : "#ffffff"); fill.groundColor.set(dark ? "#0d1220" : "#d9d3cb"); fill.intensity = dark ? 0.5 : 0.75; catcher.material.opacity = dark ? 0.5 : 0.26; catcher.material.color.set(dark ? "#000000" : "#24345f");
    rubber.color.set(dark ? "#3f7bff" : "#1f5cf0"); studio();
  }

  /* ----- touch it. Only a press on the stethoscope is taken; clicks, scrolls and selections elsewhere are left alone ----- */
  const NOT = "a,button,input,textarea,select,label,summary,video,audio,iframe,[role=button],[role=dialog],[tabindex],[onclick],[contenteditable]";
  function openSky(e) { if (!e || !e.closest || e.closest(NOT)) return false; for (; e && e !== body && e !== root; e = e.parentElement) { const c = getComputedStyle(e); if (c.backgroundImage !== "none" || !/^(transparent|rgba\(.*, 0\))$/.test(c.backgroundColor)) return false; } return true; }
  const toX = (x) => x - W / 2, toY = (y) => H / 2 - y - window.scrollY;
  function hit(x, y, e, touch) {
    if (!wrote) return null; const a = toX(x), b = toY(y); let best = -1, bd = touch ? 26 : 15;
    if (Math.hypot(piece.position.x - a, piece.position.y - b) < piece.scale.x * 1.15) best = N - 1; else for (let i = 3; i < N; i++) { const d = Math.hypot(X[i] - a, Y[i] - b); if (d < bd) { bd = d; best = i; } }
    return best >= 0 && openSky(e) ? best : null;
  }
  let hov = false, down = null; const hover = (v) => { if (v !== hov) { hov = v; root.classList.toggle("th-nt-grab", v); } };
  function grab(i, x, y) { held = { i, gx: X[i] - toX(x), gy: Y[i] - toY(y), x: X[i], y: Y[i] }; down = [x, y, performance.now(), 0]; hover(false); root.classList.add("th-nt-holding"); }
  function move(x, y) { let a = toX(x) + held.gx, b = toY(y) + held.gy; if (held.i >= K) { const dx = a - X[K - 1], dy = b - Y[K - 1], d = Math.hypot(dx, dy), m = (held.i - K + 1) * seg + u * 3.4; if (d > m) { a = X[K - 1] + (dx / d) * m; b = Y[K - 1] + (dy / d) * m; } } held.x = a; held.y = b; down[3] = Math.max(down[3], Math.hypot(x - down[0], y - down[1])); }
  function drop() { const h = held; held = null; root.classList.remove("th-nt-holding"); overT = 0.9; if (down[3] < 6 && performance.now() - down[2] < 400) beat(h.i); }
  const eat = (e) => { e.preventDefault(); e.stopPropagation(); }, on = (n, f, o) => window.addEventListener(n, f, o), cap = { capture: true, passive: false };
  on("mousedown", (e) => { if (!live || e.button || held) return; const i = hit(e.clientX, e.clientY, e.target); if (i === null) return; eat(e); grab(i, e.clientX, e.clientY); }, true);
  on("mousemove", (e) => { if (!live) return; if (held) return e.buttons ? move(e.clientX, e.clientY) : drop(); hover(!e.buttons && hit(e.clientX, e.clientY, e.target) !== null); }, { passive: true });
  on("mouseup", (e) => { if (!held) return; move(e.clientX, e.clientY); drop(); window.addEventListener("click", eat, true); setTimeout(() => window.removeEventListener("click", eat, true), 0); }, true);
  on("blur", () => { if (held) { fin = null; down[3] = 99; drop(); } });
  let fin = null; const tof = (e) => [...e.changedTouches].find((x) => x.identifier === fin);
  on("touchstart", (e) => { if (!live || held || e.touches.length > 1) return; const c = e.changedTouches[0], i = hit(c.clientX, c.clientY, e.target, true); if (i === null) return; eat(e); fin = c.identifier; grab(i, c.clientX, c.clientY); }, cap);
  on("touchmove", (e) => { const c = held && tof(e); if (c) { eat(e); move(c.clientX, c.clientY); } }, cap);
  const te = (e) => { const c = held && tof(e); if (c) { eat(e); fin = null; drop(); } }; on("touchend", te, cap); on("touchcancel", te, cap);

  /* ----- running ----- */
  const RX = new Float64Array(1100), RY = new Float64Array(1100);
  function moved() { let m = false; for (let i = 0; i < N && !m; i++) m = Math.abs(X[i] - RX[i]) + Math.abs(Y[i] - RY[i]) > 0.8; if (m) { RX.set(X.subarray(0, N)); RY.set(Y.subarray(0, N)); } return m; }   // by what the eye can see
  let owed = 0, slow = 0, frames = 0, lastY = -1, rest = 0;
  const loop = kit.loop((now, dt) => {
    owed += dt; const sy = window.scrollY; rest = wrote && !hov && !held && !beats.length && energy < 1 && sy === lastY && !moved() ? rest + dt : 0; if (logo && rest > 1.5) { owed = 0; return; }   // still: nothing to draw
    const calm = energy < 0.02 && !hov && sy === lastY; if (calm && owed < 0.09) return; if (sy > ledge + 260 && !held && !front && owed < 0.2 && sy === lastY) return;
    const d = clamp(owed, 0.001, 0.034); owed = 0; lastY = sy; if (!calm) { if (dt > 0.026) slow++; if (++frames === 90) { if (slow > 45 && dpr > 1) { dpr = Math.max(1, dpr - 0.5); layout(); } frames = slow = 0; } }
    overT = Math.max(0, overT - d); step(d); draw();
  });
  function still() { wrote = true; pen = 1; wu.uIn.value = 1; settle(); for (let i = 0; i < 260; i++) step(0.016); draw(); }
  dpr = Math.min(window.devicePixelRatio || 1, 2); layout(); paint(); if (small) wu.uIn.value = 0.2;
  let rt = 0; on("resize", () => { clearTimeout(rt); rt = setTimeout(() => { if (window.innerWidth === W && Math.abs(window.innerHeight - H) < 130 && small) return; layout(); energy = 1; if (!live) still(); }, 120); });
  const again = () => { layout(); energy = 1; if (!live) still(); }; on("load", again); if (document.fonts && document.fonts.ready) document.fonts.ready.then(again);
  on("scroll", () => { if (!live) draw(); }, { passive: true });
  new MutationObserver(() => { if (isDark() !== dark) { paint(); energy = 1; if (!live) still(); } }).observe(root, { attributes: true, attributeFilter: ["data-theme"] });
  return {
    run(v) { live = v; if (v) loop.start(); else { if (held) { down[3] = 99; drop(); } overT = 0; hover(false); loop.stop(); still(); } },
    destroy() { live = false; loop.stop(); el.style.display = "none"; if (front) { front.remove(); front = null; } root.classList.remove("th-nt-grab", "th-nt-holding"); held = null; },
    show() { el.style.display = ""; }, beat, at: (i) => { const k = i < 0 ? N + i : i; return [X[k] + W / 2, H / 2 - Y[k] - window.scrollY]; }, piece: () => [piece.position.x + W / 2, H / 2 - piece.position.y - window.scrollY], state: () => ({ K, N, u, wrote, energy, held: held && held.i, rest }), info: () => gl.info.render,
  };
};
