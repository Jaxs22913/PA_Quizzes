/* First week of term: the homepage's 3D scene (2026-12-27). Source of /theme-newterm.js; build with ./build.sh.
   Glossy foil balloon letters spell WELCOME BACK, tied by strings to the page's own buttons. Grab and throw them, or
   click one to pop it (a new one inflates). Paper planes can be thrown too, clouds squash when poked.
   One world unit is one CSS pixel at depth 0, so everything lines up with the page. The canvas sits behind the page;
   whatever is held or thrown is copied to a second canvas in front of it. Loaded only by the newterm theme. */
import * as THREE from "three";

const TAU = Math.PI * 2, rnd = (a, b) => a + Math.random() * (b - a), clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
const ease = (dt, k) => 1 - Math.exp(-dt * k);

/* ---------- soft shapes: a signed distance field turned into a smooth mesh (surface nets) ---------- */
const smin = (a, b, k) => { const h = clamp(0.5 + (0.5 * (b - a)) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h); };
function mesh(sdf, lo, hi, step) {
  const n = [0, 1, 2].map((i) => Math.ceil((hi[i] - lo[i]) / step) + 1), [nx, ny, nz] = n, f = new Float32Array(nx * ny * nz);
  const at = (i, j, k) => i + nx * (j + ny * k);
  for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) f[at(i, j, k)] = sdf(lo[0] + i * step, lo[1] + j * step, lo[2] + k * step);
  const vid = new Int32Array(nx * ny * nz).fill(-1), pos = [], nor = [], idx = [], e = step * 0.35;
  for (let k = 0; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
    let c = 0, x = 0, y = 0, z = 0;
    const v = (a, b, d) => f[at(i + a, j + b, k + d)];
    const edge = (a, b, d, A, B, D) => { const p = v(a, b, d), q = v(A, B, D); if (p < 0 !== q < 0) { const t = p / (p - q); x += a + (A - a) * t; y += b + (B - b) * t; z += d + (D - d) * t; c++; } };
    for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) { edge(0, a, b, 1, a, b); edge(a, 0, b, a, 1, b); edge(a, b, 0, a, b, 1); }
    if (!c) continue;
    let X = lo[0] + (i + x / c) * step, Y = lo[1] + (j + y / c) * step, Z = lo[2] + (k + z / c) * step, gx, gy, gz, l;
    for (let r = 0; r < 3; r++) {                                     // settle the vertex exactly on the surface
      gx = sdf(X + e, Y, Z) - sdf(X - e, Y, Z); gy = sdf(X, Y + e, Z) - sdf(X, Y - e, Z); gz = sdf(X, Y, Z + e) - sdf(X, Y, Z - e); l = Math.hypot(gx, gy, gz) || 1;
      const s = sdf(X, Y, Z) * 0.9; if (r < 2) { X -= (gx / l) * s; Y -= (gy / l) * s; Z -= (gz / l) * s; }
    }
    vid[at(i, j, k)] = pos.length / 3; pos.push(X, Y, Z); nor.push(gx / l, gy / l, gz / l);
  }
  const quad = (a, b, c, d, flip) => { if (a < 0 || b < 0 || c < 0 || d < 0) return; flip ? idx.push(a, c, b, a, d, c) : idx.push(a, b, c, a, c, d); };
  for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
    const s = f[at(i, j, k)] < 0, V = (a, b, d) => vid[at(i - a, j - b, k - d)];
    if (s !== f[at(i + 1, j, k)] < 0) quad(V(0, 1, 1), V(0, 0, 1), V(0, 0, 0), V(0, 1, 0), !s);
    if (s !== f[at(i, j + 1, k)] < 0) quad(V(1, 0, 1), V(1, 0, 0), V(0, 0, 0), V(0, 0, 1), !s);
    if (s !== f[at(i, j, k + 1)] < 0) quad(V(1, 1, 0), V(0, 1, 0), V(0, 0, 0), V(1, 0, 0), !s);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3)); g.setIndex(idx);
  return g;
}

/* ---------- the letters, as strokes that get inflated ---------- */
function arc(cx, cy, rx, ry, a0, a1, n) { const o = []; for (let i = 0; i <= n; i++) { const a = ((a0 + ((a1 - a0) * i) / n) * Math.PI) / 180; o.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return o; }
const STROKES = {
  W: [[[-0.5, 0.42], [-0.27, -0.42], [0, 0.2], [0.27, -0.42], [0.5, 0.42]]],
  E: [[[0.28, 0.42], [-0.27, 0.42], [-0.27, -0.42], [0.28, -0.42]], [[-0.27, 0], [0.2, 0]]],
  L: [[[-0.24, 0.42], [-0.24, -0.42], [0.29, -0.42]]],
  C: [arc(0.04, 0, 0.36, 0.42, 48, 312, 14)],
  O: [arc(0, 0, 0.37, 0.42, 0, 360, 20)],
  M: [[[-0.44, -0.42], [-0.4, 0.42], [0, -0.12], [0.4, 0.42], [0.44, -0.42]]],
  B: [[[-0.27, -0.42], [-0.27, 0.42], [0, 0.42], ...arc(0, 0.215, 0.24, 0.205, 80, -80, 6), [-0.2, 0.01]], [[-0.27, -0.42], [0.02, -0.42], ...arc(0.02, -0.205, 0.28, 0.215, -80, 80, 7), [-0.2, 0.01]]],
  A: [[[-0.4, -0.42], [0, 0.42], [0.4, -0.42]], [[-0.2, -0.16], [0.2, -0.16]]],
  K: [[[-0.27, 0.42], [-0.27, -0.42]], [[0.32, 0.42], [-0.2, -0.02], [0.35, -0.42]]],
};
const letterGeo = {};
function letter(ch) {
  if (letterGeo[ch]) return letterGeo[ch];
  const segs = [], R = 0.165;
  STROKES[ch].forEach((s) => { for (let i = 1; i < s.length; i++) segs.push([...s[i - 1], ...s[i]]); });
  const sdf = (x, y, z) => {
    let d = 9;
    for (const [ax, ay, bx, by] of segs) {
      const px = x - ax, py = y - ay, ux = bx - ax, uy = by - ay, h = clamp((px * ux + py * uy) / (ux * ux + uy * uy), 0, 1);
      d = Math.min(d, Math.hypot(px - ux * h, py - uy * h));
    }
    // foil: small soft puckers near the edge, where the two sheets are welded
    const puck = Math.sin((x * 1.3 + y) * 17) * Math.sin((y * 1.2 - x) * 15);
    return Math.hypot(d, z * 0.94) - R - puck * 0.0022 * Math.exp(-(z * z) / 0.02);
  };
  return (letterGeo[ch] = mesh(sdf, [-0.76, -0.66, -0.23], [0.76, 0.66, 0.23], 0.0235));
}
function blob(balls, k, step, wob) {
  const lo = [9e9, 9e9, 9e9], hi = [-9e9, -9e9, -9e9];
  balls.forEach((b) => [0, 1, 2].forEach((i) => { lo[i] = Math.min(lo[i], b[i] - b[3] - k); hi[i] = Math.max(hi[i], b[i] + b[3] + k); }));
  return mesh((x, y, z) => {
    let d = 9e9; for (const b of balls) d = smin(d, Math.hypot(x - b[0], y - b[1], z - b[2]) - b[3], k);
    return d + (wob ? wob * Math.sin(x * 7 + 1) * Math.sin(y * 8) * Math.sin(z * 7 + 2) : 0);
  }, lo, hi, step);
}
const CLOUDS = [
  [[-0.95, -0.12, 0, 0.34], [-0.5, 0.12, 0.05, 0.48], [0.05, 0.34, -0.05, 0.6], [0.6, 0.12, 0.08, 0.46], [1.02, -0.12, 0, 0.32], [0.1, -0.12, 0.3, 0.44], [-0.45, -0.16, 0.25, 0.36]],
  [[-0.7, -0.05, 0, 0.36], [-0.2, 0.2, 0, 0.52], [0.38, 0.06, 0.1, 0.44], [0.8, -0.12, 0, 0.28], [0, -0.14, 0.28, 0.38]],
  [[-1.1, -0.14, 0, 0.28], [-0.68, 0.06, 0.05, 0.42], [-0.18, 0.02, 0.2, 0.4], [0.3, 0.28, -0.05, 0.54], [0.85, 0.04, 0.05, 0.42], [1.25, -0.14, 0, 0.26]],
];

/* ---------- a paper dart: creased wings with a fold line, two-ply keel ---------- */
function dartGeo() {
  const N = [1, 0, 0], T = [-0.72, 0.02, 0], p = [], c = [];
  const tri = (a, b, d, s) => { p.push(...a, ...b, ...d); for (let i = 0; i < 3; i++) c.push(s, s, s); };
  for (const m of [1, -1]) {
    const mid = [-0.78, 0.09, 0.3 * m], tip = [-0.9, 0.13, 0.62 * m], root = [-0.72, 0.03, 0.035 * m], k = [-0.6, -0.32, 0.006 * m], nk = [0.86, -0.035, 0.004 * m], in1 = [0.42, 0.035, 0.05 * m];
    tri(N, root, mid, 1); tri(N, mid, tip, 0.965); tri(N, in1, [-0.1, 0.062, 0.115 * m], 0.93);
    tri(N, root, k, 0.9); tri(N, k, nk, 0.9);
    const up = [-0.94, 0.27, 0.6 * m]; tri(tip, up, [-0.55, 0.115, 0.5 * m], 1);      // a turned-up wing tip
  }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); g.computeVertexNormals();
  return g;
}

window.__newterm3d = function (kit) {
  const root = document.documentElement, body = document.body, isDark = () => root.getAttribute("data-theme") === "dark";
  let gl;
  try { gl = new THREE.WebGLRenderer({ antialias: true, alpha: false, powerPreference: "low-power" }); } catch (e) { return null; }
  const el = gl.domElement; el.className = "th-nt3"; el.setAttribute("aria-hidden", "true");
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1; gl.autoClear = false;
  body.insertBefore(el, body.firstChild);
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(26, 1, 10, 9000), world = new THREE.Group(); scene.add(world);
  let W = 1, H = 1, dpr = 1, D = 1, small = false, ledge = 430, dark = isDark();

  /* ----- sky ----- */
  const skyU = { uTop: { value: new THREE.Color() }, uMid: { value: new THREE.Color() }, uLow: { value: new THREE.Color() }, uGlow: { value: new THREE.Color() }, uSun: { value: new THREE.Vector2(0.2, 0.6) }, uAsp: { value: 1 }, uT: { value: 0 }, uNight: { value: 0 } };
  const sky = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({
    uniforms: skyU, depthTest: false, depthWrite: false, toneMapped: false,
    vertexShader: "varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 1., 1.); }",
    fragmentShader: `varying vec2 v; uniform vec3 uTop,uMid,uLow,uGlow; uniform vec2 uSun; uniform float uAsp,uT,uNight;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))) * 43758.5453); }
      void main(){
        vec3 c = mix(uLow, uMid, smoothstep(0.08, .5, v.y)); c = mix(c, uTop, smoothstep(.42, 1., v.y));
        vec2 d = (v - uSun) * vec2(uAsp, 1.); float r = length(d), a = atan(d.y, d.x);
        float rays = .5 + .5 * sin(a * 9. + uT * .05) * sin(a * 5. - uT * .07);
        c += uGlow * (exp(-r * 5.) * .75 + exp(-r * 1.9) * (.18 + .16 * rays) );
        if (uNight > .5) {
          vec2 g = v * vec2(uAsp, 1.) * 62., id = floor(g); float s = h(id);
          vec2 o = vec2(h(id + 3.), h(id + 7.)) * .7 + .15; float tw = .55 + .45 * sin(uT * (1. + s * 2.) + s * 40.);
          c += smoothstep(.11 * h(id + 5.) + .03, 0., length(fract(g) - o)) * step(.86, s) * tw * smoothstep(.45, .8, v.y);
        }
        c += (h(gl_FragCoord.xy) - .5) / 255.;
        gl_FragColor = vec4(c, 1.);
        #include <colorspace_fragment>
      }` }));
  sky.frustumCulled = false; sky.renderOrder = -10; scene.add(sky);

  /* ----- light, and a studio-like surrounding for the balloons to reflect ----- */
  const sun = new THREE.DirectionalLight(0xffffff, 2.4), hemi = new THREE.HemisphereLight(0xffffff, 0xffffff, 1.3), rim = new THREE.DirectionalLight(0xffffff, 0.9);
  sun.position.set(-600, 800, 900); rim.position.set(700, 200, -500); [sun, hemi, rim].forEach((l) => { l.layers.enableAll(); scene.add(l); });
  const pm = new THREE.PMREMGenerator(gl);
  function studio() {
    const s = new THREE.Scene(), box = (c, i, x, y, z, w, h) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); };
    const g = new THREE.SphereGeometry(30, 32, 16), c = [], P = g.attributes.position, a = new THREE.Color(dark ? "#1a2350" : "#8fc9f7"), b = new THREE.Color(dark ? "#3a2c5e" : "#ffe6cc"), q = new THREE.Color(dark ? "#0b1024" : "#b6c6d6");
    for (let i = 0; i < P.count; i++) { const y = P.getY(i) / 30, t = y > 0 ? b.clone().lerp(a, Math.min(1, y * 1.8)) : b.clone().lerp(q, Math.min(1, -y * 3)); c.push(t.r, t.g, t.b); }
    g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); s.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide })));
    box("#ffffff", dark ? 5 : 9, -9, 11, 9, 8, 5); box("#ffffff", dark ? 2.5 : 5, 12, 5, 8, 2.5, 9); box(dark ? "#8fa4ff" : "#ffd9a8", 3, 0, -9, 10, 14, 3);
    if (scene.environment) scene.environment.dispose();
    scene.environment = pm.fromScene(s, 0.02).texture;
  }

  /* ----- the letters ----- */
  const COL = ["#2f6bff", "#ff5a5f", "#ffb01f", "#12b886", "#8b5cf6", "#ff6fb0", "#19a7f0"], NCOL = COL, TXT = "WELCOMEBACK";
  const letters = [...TXT].map((ch, i) => {
    const m = new THREE.Mesh(letter(ch), new THREE.MeshPhysicalMaterial({ color: COL[(i * 3 + (i > 6 ? 1 : 0)) % 7], metalness: 0.3, roughness: 0.24, clearcoat: 1, clearcoatRoughness: 0.07, envMapIntensity: 0.78 }));
    m.material.onBeforeCompile = (h) => {                             // a normal that tips away from the eye at the outline reflects what is behind it (dark specks): turn it back
      h.fragmentShader = h.fragmentShader.replace("#include <clearcoat_normal_fragment_maps>", `#include <clearcoat_normal_fragment_maps>
        vec3 eye = normalize(vViewPosition); normal = normalize(normal + eye * max(0., .16 - dot(normal, eye))); clearcoatNormal = normalize(clearcoatNormal + eye * max(0., .16 - dot(clearcoatNormal, eye)));`);
    };
    const kx = { W: -0.27, M: -0.44, A: -0.4, K: -0.27, L: 0.02 }[ch] || 0;
    const knot = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.09, 10), m.material); knot.position.set(kx, -0.6, 0); m.add(knot);
    const sg = new THREE.TubeGeometry(new THREE.LineCurve3(new THREE.Vector3(), new THREE.Vector3(0, 1, 0)), 14, 1, 5), str = new THREE.Mesh(sg, new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 0.6 }));
    str.frustumCulled = false; world.add(m, str);
    return { kind: "letter", ch, i, kx, m, str, x: 0, y: -900, z: 0, vx: 0, vy: 0, hx: 0, hy: 0, ax: 0, s: 1, puff: 0, sq: 0, sqv: 0, rz: 0, rzv: 0, ry: 0, ryv: 0, ph: i * 1.7, free: 0, born: 0.25 + i * 0.13, gone: 0, over: 0 };
  });
  const cm = new THREE.CatmullRomCurve3([0, 1, 2, 3].map(() => new THREE.Vector3())), tp = new THREE.Vector3(), tq = new THREE.Vector3();
  function string(o, t) {                                             // a string from the knot to its button, slack and swaying
    const c = Math.cos(o.m.rotation.z), s = Math.sin(o.m.rotation.z), k = o.s * o.puff * 0.63, kx = o.kx * o.s * o.puff, x0 = o.x + s * k + c * kx, y0 = o.y - c * k + s * kx, x1 = o.ax, y1 = -(ledge - H / 2) - 2, P = cm.points;
    const slack = clamp(1 - Math.hypot(x0 - x1, y0 - y1) / (o.s * 1.9), 0, 1) * o.s * 0.32, sw = Math.sin(t * 1.1 + o.ph) * 5 + slack * (o.i % 2 ? 1 : -1);
    P[0].set(x0, y0, o.z); P[1].set(x0 + (x1 - x0) * 0.33 + sw * 0.6, y0 + (y1 - y0) * 0.33, o.z); P[2].set(x0 + (x1 - x0) * 0.68 - sw * 0.7, y0 + (y1 - y0) * 0.68, 0); P[3].set(x1, y1, 0);
    const a = o.str.geometry.attributes.position, n = o.str.geometry.attributes.normal, r = small ? 0.55 : 0.8;
    for (let i = 0; i <= 14; i++) { cm.getPoint(i / 14, tp); for (let j = 0; j <= 5; j++) { const g = (j / 5) * TAU, cx = Math.cos(g), cz = Math.sin(g); a.setXYZ(i * 6 + j, tp.x + cx * r, tp.y, tp.z + cz * r); n.setXYZ(i * 6 + j, cx, 0, cz); } }
    a.needsUpdate = n.needsUpdate = true; o.str.visible = o.puff > 0.3;
  }

  /* ----- clouds ----- */
  const cloudMat = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, envMapIntensity: 0.4 }), cg = CLOUDS.map((c) => blob(c, 0.16, 0.062, 0.012)), clouds = [];
  for (let i = 0; i < 9; i++) {
    const m = new THREE.Mesh(cg[i % 3], cloudMat), o = { kind: "cloud", m, x: 0, y: 0, z: 0, s: 1, v: 0, sq: 0, sqv: 0, u: ((i * 0.37) % 1) + 0.03, ph: i * 2.1 };
    m.rotation.y = rnd(-0.35, 0.35); world.add(m); clouds.push(o);
  }

  /* ----- paper planes ----- */
  const dg = dartGeo(), planes = ["#ffffff", "#ffe27a", "#ffffff", "#ffb3cd", "#a9d4ff"].map((c, i) => {
    const m = new THREE.Mesh(dg, new THREE.MeshStandardMaterial({ color: c, vertexColors: true, side: THREE.DoubleSide, roughness: 0.82, flatShading: true, envMapIntensity: 0.7 }));
    world.add(m); return { kind: "plane", m, x: 0, y: 0, z: 0, vx: 0, vy: 0, vz: 0, free: 0, u: (i / 5) * TAU, w: rnd(0.16, 0.24) * (i % 2 ? -1 : 1), ph: i * 1.9, s: 30, bank: 0, over: 0, spin: 0, q: new THREE.Quaternion() };
  });

  /* ----- a hot-air balloon, far off ----- */
  const hot = new THREE.Group();
  {
    const pts = []; for (let i = 0; i <= 26; i++) { const t = i / 26; pts.push(new THREE.Vector2(Math.max(0.001, t < 0.32 ? 0.2 + 0.62 * Math.sin((t / 0.32) * 1.2) / Math.sin(1.2) * (1) : 0.82 * Math.sqrt(Math.max(0, 1 - Math.pow((t - 0.42) / 0.58, 2) * (t > 0.42 ? 1 : 0)))), -0.95 + t * 1.9)); }
    const g = new THREE.LatheGeometry(pts, 60), c = [], P = g.attributes.position, pal = ["#ff5a5f", "#fff4e0", "#2f6bff", "#fff4e0", "#ffb01f", "#fff4e0"].map((x) => new THREE.Color(x));
    for (let i = 0; i < P.count; i++) { const a = (Math.atan2(P.getX(i), P.getZ(i)) + Math.PI) / TAU, q = pal[Math.floor(a * 11.999) % 6], sc = 1 + 0.035 * Math.abs(Math.sin(a * TAU * 6)); P.setX(i, P.getX(i) * sc); P.setZ(i, P.getZ(i) * sc); c.push(q.r, q.g, q.b); }
    g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); g.computeVertexNormals();
    hot.add(new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, side: THREE.DoubleSide, envMapIntensity: 0.8 })));
    const bk = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.12, 0.2, 14), new THREE.MeshStandardMaterial({ color: "#9a6233", roughness: 0.9 })); bk.position.y = -1.42; hot.add(bk);
    for (let i = 0; i < 4; i++) { const a = (i / 4) * TAU + 0.6, r = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.42, 4), bk.material); r.position.set(Math.cos(a) * 0.16, -1.14, Math.sin(a) * 0.16); hot.add(r); }
    world.add(hot);
  }

  /* ----- the ground: rolling hills and rounded trees at the bottom of the window ----- */
  const land = new THREE.Group(); scene.add(land);
  const hillMat = [0, 1, 2].map(() => new THREE.MeshStandardMaterial({ roughness: 1, envMapIntensity: 0.5 })), hills = hillMat.map((m) => { const x = new THREE.Mesh(new THREE.PlaneGeometry(1, 1, 90, 10), m); land.add(x); return x; });
  const crown = blob([[0, 0.72, 0, 0.36], [-0.24, 0.45, 0.06, 0.28], [0.25, 0.47, -0.02, 0.29], [0.03, 0.4, 0.2, 0.27]], 0.12, 0.06, 0.012), trunk = new THREE.CylinderGeometry(0.05, 0.075, 0.42, 8); trunk.translate(0, 0.08, 0);
  const NT = 34, crowns = new THREE.InstancedMesh(crown, new THREE.MeshStandardMaterial({ roughness: 0.95, envMapIntensity: 0.5 }), NT), trunks = new THREE.InstancedMesh(trunk, new THREE.MeshStandardMaterial({ roughness: 1 }), NT); land.add(crowns, trunks); crowns.frustumCulled = trunks.frustumCulled = false;
  const hy = (k, x) => Math.sin(x * 0.0042 + k * 2.2) * 26 + Math.sin(x * 0.0101 + k * 4.1) * 11, zs = [-420, -230, -60];
  function ground() {
    hills.forEach((h, k) => {
      const w = W * 1.7 + 500, P = (h.geometry.dispose(), (h.geometry = new THREE.PlaneGeometry(w, 1, 110, 8)).attributes.position);
      for (let i = 0; i < P.count; i++) { const x = P.getX(i), t = 0.5 - P.getY(i); P.setXYZ(i, x, hy(k, x) - t * t * 330 - t * 30, zs[k] + t * 210); }
      h.geometry.computeVertexNormals(); h.position.y = -H * (0.29 + k * 0.065) * (1 - zs[k] / D) ;
    });
    const M = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color(); let sd = 7; const R = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
    for (let i = 0; i < NT; i++) {
      const k = i % 3, x = ((i + R()) / NT - 0.5) * W * 1.25, s = (44 + R() * 34) * (1 - k * -0.12); q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), R() * TAU);
      M.compose(new THREE.Vector3(x, hills[k].position.y + hy(k, x) - 6, zs[k] + 20), q, new THREE.Vector3(s, s * (0.9 + R() * 0.3), s)); crowns.setMatrixAt(i, M); trunks.setMatrixAt(i, M);
      crowns.setColorAt(i, c.set(dark ? ["#2b3f6b", "#24406a", "#31386f"][i % 3] : ["#4aa845", "#2b8a4a", "#7cb83e", "#ff9d3c"][i % 11 === 0 ? 3 : i % 3]));
    }
    crowns.instanceMatrix.needsUpdate = trunks.instanceMatrix.needsUpdate = true; crowns.instanceColor.needsUpdate = true;
  }

  /* ----- confetti ----- */
  const NB = 260, conf = new THREE.InstancedMesh(new THREE.PlaneGeometry(9, 6), new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.45, metalness: 0.2 }), NB), bits = []; conf.frustumCulled = false; world.add(conf);
  { const z = new THREE.Matrix4().makeScale(0, 0, 0), c = new THREE.Color(); for (let i = 0; i < NB; i++) { conf.setMatrixAt(i, z); conf.setColorAt(i, c.set(COL[i % 7])); bits.push({ a: 0 }); } }
  let nb = 0;
  function burst(x, y, n, v) { for (let i = 0; i < n; i++) { const b = bits[(nb = (nb + 1) % NB)], a = rnd(0, TAU), q = rnd(0.2, 1) * v; Object.assign(b, { a: rnd(1.6, 2.8), x, y, z: rnd(-20, 60), vx: Math.cos(a) * q, vy: Math.sin(a) * q + v * 0.4, vz: rnd(-60, 90), r: rnd(0, TAU), w: rnd(-9, 9), p: rnd(0, TAU) }); } }

  /* ----- fitting the page ----- */
  let area = [];
  function layout() {
    W = window.innerWidth; H = window.innerHeight; small = W < 1000;
    gl.setPixelRatio(dpr); gl.setSize(W, H, false); D = H / 2 / Math.tan((cam.fov * Math.PI) / 360);
    cam.aspect = W / H; cam.position.set(0, 0, D); cam.far = D + 4000; cam.updateProjectionMatrix(); skyU.uAsp.value = W / H;
    const bar = document.querySelector(".search-wrap"), first = small ? document.querySelector(".brand-mark") : bar, b = first && first.getBoundingClientRect(), sy = window.scrollY;
    ledge = b && b.height ? b.top + sy : 430;
    if (small) { const h = document.querySelector(".page > header"); if (h) ledge = h.getBoundingClientRect().top + sy + 176; }
    const put = (o, x, y, s) => { o.hx = x - W / 2; o.hy = H / 2 - y; o.s = s; o.ax = o.hx + o.kx * s * 0.6 + ((o.i % 3) - 1) * s * 0.1; };
    if (small) {
      const sp = Math.min(56, (W - 44) / 7), s = sp * 1.08;
      letters.forEach((o) => (o.i < 7 ? put(o, W / 2 + (o.i - 3) * sp, 64 + s * 0.5, s) : put(o, W / 2 + (o.i - 8.5) * sp, 64 + s * 1.62, s)));
    } else {
      const gap = 206, room = Math.min(W / 2 - gap - 40, 640), sp = room / 7, s = Math.min(sp * 1.12, ledge * 0.3), x0 = W / 2 - gap - room, x1 = W / 2 + gap, sp2 = Math.min(sp * 1.22, room / 4);
      letters.forEach((o) => { const n = o.i < 7 ? o.i : o.i - 7, c = o.i < 7 ? (n - 3) / 3 : (n - 1.5) / 1.5; put(o, o.i < 7 ? x0 + sp * (n + 0.5) : x1 + room / 2 + sp2 * (n - 1.5), ledge * 0.49 + Math.abs(c) * 16, o.i < 7 ? s : s * 1.16); });
    }
    planes.forEach((p) => (p.s = small ? 21 : 33)); ground();
    clouds.forEach((o, i) => { const far = i % 3; o.z = [-260, -520, -900][far]; o.s = (small ? 46 : 74) * [1, 1.25, 1.7][far] * (0.8 + ((i * 7) % 5) * 0.1); o.v = [9, 6, 4][far]; o.y0 = H / 2 - ledge * [0.2, 0.55, 0.85, 0.12, 0.42, 1.25, 0.72, 0.3, 1.1][i]; });
  }
  function paint() {
    dark = isDark(); const set = (k, v) => skyU[k].value.set(v);
    if (dark) { set("uTop", "#0a1030"); set("uMid", "#1b2257"); set("uLow", "#5a3a72"); set("uGlow", "#5b6bc0"); } else { set("uTop", "#4fa8f0"); set("uMid", "#a9dafb"); set("uLow", "#ffe2bd"); set("uGlow", "#ffd58a"); }
    skyU.uNight.value = dark ? 1 : 0; skyU.uSun.value.set(small ? 0.86 : 0.5, small ? 0.93 : 1.02);
    sun.color.set(dark ? "#b9c6ff" : "#fff9ee"); sun.intensity = dark ? 1.5 : 1.75; hemi.color.set(dark ? "#5a68b5" : "#d9efff"); hemi.groundColor.set(dark ? "#2a1f45" : "#dfe0ee"); hemi.intensity = dark ? 0.8 : 0.62; rim.color.set(dark ? "#ff9fd0" : "#fff0dc"); rim.intensity = dark ? 1.2 : 0.7;
    cloudMat.color.set(dark ? "#6f73a0" : "#ffffff"); cloudMat.emissive.set(dark ? "#23264d" : "#9fc3e6"); cloudMat.emissiveIntensity = dark ? 0.45 : 0.32;
    ["#8fcf6c", "#5fb552", "#3b9950"].forEach((c, i) => hillMat[i].color.set(dark ? ["#2c3568", "#232b59", "#1a2149"][i] : c)); trunks.material.color.set(dark ? "#2a2440" : "#8a5d3b");
    letters.forEach((o) => { o.m.material.emissive.copy(o.m.material.color); o.m.material.emissiveIntensity = dark ? 0.28 : 0.04; o.str.material.color.set(dark ? "#c9d2ff" : "#ffffff"); });
    studio(); ground();
  }

  /* ----- motion ----- */
  let t = 0, held = null, px = 0, py = 0, pvx = 0, pvy = 0, live = true, party = false;
  const up = new THREE.Vector3(0, 1, 0), ma = new THREE.Matrix4(), v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), v3 = new THREE.Vector3(), q1 = new THREE.Quaternion(), roll = new THREE.Quaternion();
  function pose(o, dt) {                                              // face the way it is going, banked into the turn
    v1.set(o.vx, o.vy, o.vz); if (v1.lengthSq() < 1) v1.set(1, 0, 0); v1.normalize();
    v3.crossVectors(v1, up); if (v3.lengthSq() < 0.001) v3.set(0, 0, 1); v3.normalize(); v2.crossVectors(v3, v1); ma.makeBasis(v1, v2, v3); q1.setFromRotationMatrix(ma);
    roll.setFromAxisAngle(v1.set(1, 0, 0), o.bank + o.spin); q1.multiply(roll); o.q.slerp(q1, dt ? ease(dt, 9) : 1);
  }
  function step(dt) {
    t += dt; skyU.uT.value = t;
    const gust = Math.sin(t * 0.37) * Math.sin(t * 0.83 + 1);
    for (const o of letters) {
      if (o.gone > 0) { o.gone -= dt; if (o.gone <= 0) { o.x = o.hx; o.y = o.hy - o.s * 1.2; o.vx = o.vy = 0; o.puff = 0.02; } else { o.puff = 0; continue; } }
      if (o.born > 0) { o.born -= dt; o.x = o.hx; o.y = -(ledge - H / 2) - o.s; o.puff = 0.02; if (o.born <= 0) o.vy = 560; continue; }
      o.puff += (1 - o.puff) * ease(dt, 4.5);
      if (o === held) {
        const k = ease(dt, 26), nx = o.x + (o.tx - o.x) * k, ny = o.y + (o.ty - o.y) * k; o.vx += ((nx - o.x) / dt - o.vx) * 0.4; o.vy += ((ny - o.y) / dt - o.vy) * 0.4; o.x = nx; o.y = ny; o.over = 1; o.z += (70 - o.z) * k;
      } else {
        o.free = Math.max(0, o.free - dt); const k = o.free > 0 ? 2.2 : 13, bx = o.hx + Math.sin(t * 0.7 + o.ph) * 5 + gust * 13, by = o.hy + Math.sin(t * 1.15 + o.ph * 1.4) * 7;
        o.vx += ((bx - o.x) * k - o.vx * (o.free > 0 ? 0.7 : 2)) * dt; o.vy += ((by - o.y) * k - o.vy * (o.free > 0 ? 0.7 : 2.1)) * dt;
        o.x += o.vx * dt; o.y += o.vy * dt; o.z += (Math.sin(t * 0.5 + o.ph) * 10 - o.z) * ease(dt, 3);
        const lim = W / 2 - o.s * 0.4; if (Math.abs(o.x) > lim) { o.x = clamp(o.x, -lim, lim); o.vx *= -0.75; o.sqv += 5; }
        const top = H / 2 - o.s * 0.45; if (o.y > top) { o.y = top; o.vy *= -0.7; o.sqv += 5; }
        if (o.over && !o.free && Math.hypot(o.x - o.hx, o.y - o.hy) < o.s) o.over = 0;
      }
      o.rzv += (-o.rz * 34 - o.rzv * 3.4 - o.vx * 0.055) * dt; o.rz += o.rzv * dt; o.ryv += (-o.ry * 14 - o.ryv * 1.7) * dt; o.ry += o.ryv * dt;
      o.sqv += (-o.sq * 210 - o.sqv * 9) * dt; o.sq = clamp(o.sq + o.sqv * dt, -0.4, 0.4);
    }
    for (let i = 0; i < letters.length; i++) for (let j = i + 1; j < letters.length; j++) {   // balloons bump each other
      const a = letters[i], b = letters[j]; if (a.puff < 0.4 || b.puff < 0.4 || a.born > 0 || b.born > 0) continue;
      const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, m = (a.s + b.s) * 0.405; if (d >= m) continue;
      const nx = dx / d, ny = dy / d, c = (m - d) * 0.5, rv = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny; if (a !== held) { a.x -= nx * c; a.y -= ny * c; } if (b !== held) { b.x += nx * c; b.y += ny * c; }
      if (rv < 0) { const im = -rv * 0.9; if (a !== held) { a.vx -= nx * im; a.vy -= ny * im; } if (b !== held) { b.vx += nx * im; b.vy += ny * im; } if (-rv > 60) { const h = Math.min(6, -rv / 60); a.sqv += h; b.sqv += h; a.ryv -= nx * h * 0.6; b.ryv += nx * h * 0.6; } }
    }
    for (const o of letters) {
      const p = Math.max(0.001, o.puff * o.s); o.m.visible = o.puff > 0.03 && !(o.gone > 0); o.m.position.set(o.x, o.y, o.z); o.m.scale.set(p * (1 + o.sq * 0.8), p * (1 - o.sq), p * (1 + o.sq * 0.8));
      o.m.rotation.set(clamp(o.vy * 0.0007, -0.4, 0.4), o.ry + Math.sin(t * 0.6 + o.ph) * 0.2, clamp(o.rz, -1.2, 1.2)); string(o, t);
    }
    for (const o of planes) {
      const ox = o.x, oy = o.y, oz = o.z;
      if (o === held) { const k = ease(dt, 24); o.x += (o.tx - o.x) * k; o.y += (o.ty - o.y) * k; o.z += (90 - o.z) * k; if (Math.hypot(o.x - ox, o.y - oy) > 0.6) { o.vx = (o.x - ox) / dt; o.vy = (o.y - oy) / dt; o.vz = 0; } o.bank = 0.7; o.over = 1; }
      else if (o.free > 0) {
        o.free -= dt; const n = 3, h = dt / n;
        for (let i = 0; i < n; i++) { const v = Math.hypot(o.vx, o.vy) || 1, s = o.face, L = (210 * v) / 62000 * v / v, lx = -o.vy * s * L, ly = o.vx * s * L, dr = 0.12 + v / 5200; o.vx += (lx - o.vx * dr) * h; o.vy += (ly - 210 - o.vy * dr) * h; o.x += o.vx * h; o.y += o.vy * h; }
        o.z += (40 - o.z) * ease(dt, 2); o.vz = 0; o.bank += (0.55 - o.bank) * ease(dt, 3); o.spin *= 1 - ease(dt, 2.4);
        if (o.free <= 0 || Math.abs(o.x) > W / 2 + 90 || o.y < -H / 2 - 90) { o.free = 0; o.back = 0; }
      } else {
        o.u += o.w * dt; o.back = Math.min(1, (o.back === undefined ? 1 : o.back) + dt / 3.5);
        const rx = W * 0.47, tx = Math.cos(o.u + o.ph) * rx, tz = (small ? -330 : -170) + Math.sin(o.u + o.ph) * 260, ty = H / 2 - ledge * (0.4 + 0.3 * Math.sin(o.u * 2 + o.ph * 3)), k = o.back >= 1 ? 1 : ease(dt, 0.6 + o.back * 3);
        o.x += (tx - o.x) * k; o.y += (ty - o.y) * k; o.z += (tz - o.z) * k; if (dt) { o.vx = (o.x - ox) / dt; o.vy = (o.y - oy) / dt; o.vz = (o.z - oz) / dt; } o.bank += (o.w > 0 ? 0.55 : -0.55 - o.bank) * ease(dt, 1); o.bank = clamp(o.bank, -0.8, 0.8); o.over = Math.max(0, o.over - dt); o.spin *= 0.9;
      }
      pose(o, dt); o.m.position.set(o.x, o.y, o.z); o.m.quaternion.copy(o.q); o.m.scale.setScalar(o.s * (o === held ? 1.15 : 1));
      if (o.free > 0) for (const c of clouds) if (Math.abs(c.sx - o.x) < c.s && Math.abs(c.sy - o.y) < c.s * 0.5 && Math.abs(c.sqv) < 1) c.sqv += 5;
    }
    for (const o of clouds) {
      const span = W * (1 - o.z / D) + o.s * 3; o.u = (o.u + (o.v * dt) / span) % 1; o.x = (o.u - 0.5) * span; const k = 1 - o.z / D; o.sx = o.x / k; o.sy = o.y0; o.y = o.y0 * k + Math.sin(t * 0.3 + o.ph) * 5;
      o.sqv += (-o.sq * 90 - o.sqv * 5) * dt; o.sq += o.sqv * dt; const b = 1 + Math.sin(t * 0.5 + o.ph) * 0.015; o.m.position.set(o.x, o.y, o.z); o.m.scale.set(o.s * (b + o.sq * 0.5), o.s * (b - o.sq * 0.6), o.s);
    }
    { const z = -1250, k = 1 - z / D, x = Math.sin(t * 0.035 + 0.9) * W * 0.42, s = small ? 40 : 66; hot.position.set(x * k, (H / 2 - ledge * (small ? 0.7 : 0.3) + Math.sin(t * 0.4) * 9) * k, z); hot.scale.setScalar(s * k * 0.62); hot.rotation.set(0, t * 0.12, Math.sin(t * 0.5) * 0.04); }
    let any = false; for (let i = 0; i < NB; i++) { const b = bits[i]; if (b.a <= 0) continue; any = true; b.a -= dt; b.vy -= 330 * dt; const g = 1 - 1.7 * dt; b.vx *= g; b.vy *= g; b.x += (b.vx + Math.sin(t * 5 + b.p) * 26) * dt; b.y += b.vy * dt; b.z += b.vz * dt * 0.4; b.r += b.w * dt; q1.setFromEuler(new THREE.Euler(b.r, b.r * 0.7, b.p)); conf.setMatrixAt(i, ma.compose(v1.set(b.x, b.y, b.z), q1, v2.setScalar(b.a > 0.4 ? 1 : Math.max(0, b.a / 0.4)))); } if (any) conf.instanceMatrix.needsUpdate = true;
    if (!party && letters[10].born <= 0 && letters[10].puff > 0.85) { party = true; [letters[1], letters[3], letters[5], letters[8], letters[10]].forEach((o) => burst(o.hx, o.hy, small ? 14 : 30, small ? 240 : 380)); }
  }

  /* ----- drawing: the scene behind the page, then anything held or thrown in front of it ----- */
  let front = null, fx = null, sy = 0;
  function draw() {
    sy = window.scrollY; world.position.y = sy; const on = [...letters, ...planes].filter((o) => o.over > 0 && o.m.visible);
    if (on.length) {
      if (!front) { front = document.createElement("canvas"); front.className = "th-nt-front"; front.setAttribute("aria-hidden", "true"); body.appendChild(front); fx = front.getContext("2d"); }
      if (front.width !== el.width || front.height !== el.height) { front.width = el.width; front.height = el.height; }
      on.forEach((o) => { o.m.traverse((x) => x.layers.set(1)); if (o.str) o.str.layers.set(1); }); cam.layers.set(1); gl.setClearColor(0, 0); gl.clear(); gl.render(scene, cam); fx.clearRect(0, 0, front.width, front.height); fx.drawImage(el, 0, 0);
      cam.layers.set(0);
    } else if (front) { front.remove(); front = null; }
    gl.setClearColor(0, 1); gl.clear(); gl.render(scene, cam);
    on.forEach((o) => { o.m.traverse((x) => x.layers.set(0)); if (o.str) o.str.layers.set(0); });
  }

  /* ----- touch it. Only a press on something you can see is taken; clicks, scrolls and selections elsewhere are left alone ----- */
  const NOT = "a,button,input,textarea,select,label,summary,video,audio,iframe,[role=button],[role=dialog],[tabindex],[onclick],[contenteditable]";
  function openSky(e) { if (!e || !e.closest || e.closest(NOT)) return false; for (; e && e !== body && e !== root; e = e.parentElement) { const c = getComputedStyle(e); if (c.backgroundImage !== "none" || !/^(transparent|rgba\(.*, 0\))$/.test(c.backgroundColor)) return false; } return true; }
  const toX = (x) => x - W / 2, toY = (y) => H / 2 - y - window.scrollY;
  function hit(x, y, e, touch) {
    const X = toX(x), Y = toY(y); let best = null, bd = 1e9;
    for (const o of letters.concat(planes)) { if (!o.m.visible || (o.puff !== undefined && o.puff < 0.6)) continue; const k = o.kind === "plane" ? 1 - o.z / D : 1, d = Math.hypot(o.x / k - X, (o.y + window.scrollY) / k - window.scrollY - Y), r = o.kind === "plane" ? Math.max(o.s, touch ? 32 : 22) : o.s * 0.56; if (d < r && d < bd) { bd = d; best = o; } }
    return best && (best.over > 0 ? !(e && e.closest && e.closest(NOT)) : openSky(e)) ? best : null;
  }
  let hov = false, down = null, tr = [];
  const hover = (v) => { if (v !== hov) { hov = v; root.classList.toggle("th-nt-grab", v); } };
  function grab(o, x, y) { held = o; o.gx = o.kind === "letter" ? o.x - toX(x) : 0; o.gy = o.kind === "letter" ? o.y - toY(y) : 0; o.free = 0; down = [x, y, performance.now(), 0]; tr = [[performance.now(), x, y]]; move(x, y); if (o.kind === "letter") o.sqv += 3; hover(false); root.classList.add("th-nt-holding"); }
  function move(x, y) { held.tx = toX(x) + held.gx; held.ty = toY(y) + held.gy; const n = performance.now(); tr.push([n, x, y]); while (tr.length > 2 && n - tr[0][0] > 90) tr.shift(); down[3] = Math.max(down[3], Math.hypot(x - down[0], y - down[1])); }
  function pop(o) { burst(o.x, o.y, small ? 26 : 44, small ? 260 : 380); o.gone = 1.5; o.puff = 0; o.over = 0; o.m.visible = o.str.visible = false; letters.forEach((b) => { const d = Math.hypot(b.x - o.x, b.y - o.y); if (b !== o && d < o.s * 3) { const f = 190 * (1 - d / (o.s * 3)); b.vx += ((b.x - o.x) / (d || 1)) * f; b.vy += ((b.y - o.y) / (d || 1)) * f; b.sqv += 3; } }); }
  function drop() {
    const o = held, a = tr[0], b = tr[tr.length - 1], s = Math.max(0.016, (b[0] - a[0]) / 1000); let vx = (b[1] - a[1]) / s, vy = -(b[2] - a[2]) / s; if (performance.now() - b[0] > 120) vx = vy = 0;
    held = null; root.classList.remove("th-nt-holding"); const v = Math.hypot(vx, vy), c = Math.min(1, 1500 / (v || 1));
    if (o.kind === "letter") { if (down[3] < 6 && performance.now() - down[2] < 350) return pop(o); o.vx = vx * c * 0.8; o.vy = vy * c * 0.8; o.free = v > 250 ? 1.6 : 0; o.ryv += vx * 0.004; }
    else { if (v < 90) { vx = o.vx > 0 ? 180 : -180; vy = 20; } const k = clamp(v * 0.55, 190, 640) / (Math.hypot(vx, vy) || 1); o.vx = vx * k; o.vy = vy * k; o.face = o.vx >= 0 ? 1 : -1; o.free = 6; o.spin = v > 800 ? TAU * 1.5 * o.face : 0; }
  }
  function poke(x, y, e) { if (!openSky(e)) return; const X = toX(x), Y = toY(y); for (const o of clouds) if (Math.abs(o.sx - X) < o.s * 1.05 && Math.abs(o.sy - Y) < o.s * 0.55) { o.sqv += 7; break; } }
  const eat = (e) => { e.preventDefault(); e.stopPropagation(); };
  const on = (n, f, o) => window.addEventListener(n, f, o), cap = { capture: true, passive: false };
  on("mousedown", (e) => { if (!live || e.button || held) return; const o = hit(e.clientX, e.clientY, e.target); if (!o) return poke(e.clientX, e.clientY, e.target); eat(e); grab(o, e.clientX, e.clientY); }, true);
  on("mousemove", (e) => { if (!live) return; if (held) return e.buttons ? move(e.clientX, e.clientY) : drop(); const n = e.movementX || 0, m = e.movementY || 0; if (Math.abs(n) + Math.abs(m) > 2) { const X = toX(e.clientX), Y = toY(e.clientY); for (const o of letters) { const d = Math.hypot(o.x - X, o.y - Y); if (d < o.s * 0.8) { o.vx += clamp(n, -30, 30) * 1.6; o.vy -= clamp(m, -30, 30) * 1.6; o.ryv += clamp(n, -30, 30) * 0.03; } } } hover(!e.buttons && !!hit(e.clientX, e.clientY, e.target)); }, { passive: true });
  on("mouseup", (e) => { if (!held) return; move(e.clientX, e.clientY); drop(); window.addEventListener("click", eat, true); setTimeout(() => window.removeEventListener("click", eat, true), 0); }, true);
  on("blur", () => { if (held) { fin = null; tr = [[0, 0, 0]]; down[3] = 99; drop(); } });
  let fin = null; const tof = (e) => [...e.changedTouches].find((x) => x.identifier === fin);
  on("touchstart", (e) => { if (!live || held || e.touches.length > 1) return; const c = e.changedTouches[0], o = hit(c.clientX, c.clientY, e.target, true); if (!o) return poke(c.clientX, c.clientY, e.target); eat(e); fin = c.identifier; grab(o, c.clientX, c.clientY); }, cap);
  on("touchmove", (e) => { const c = held && tof(e); if (c) { eat(e); move(c.clientX, c.clientY); } }, cap);
  const te = (e) => { const c = held && tof(e); if (c) { eat(e); fin = null; drop(); } }; on("touchend", te, cap); on("touchcancel", te, cap);

  /* ----- running ----- */
  let slow = 0, frames = 0, skip = 0;
  const loop = kit.loop((now, dt) => {
    const away = window.scrollY > ledge + 60 && !held && !front; if (away && ++skip % 6) return;       // the letters are off screen: a few frames a second is enough
    if (!away && dt > 0.026) slow++; if (++frames === 90) { if (slow > 45 && dpr > 1) { dpr = Math.max(1, dpr - 0.5); layout(); } frames = slow = 0; }
    step(Math.max(0.001, dt)); draw();
  });
  function still() { letters.forEach((o) => { o.born = 0; o.gone = 0; o.puff = 1; o.x = o.hx; o.y = o.hy; o.over = 0; o.free = 0; }); party = true; for (let i = 0; i < 3; i++) step(0.001); draw(); }
  dpr = Math.min(window.devicePixelRatio || 1, 1.75); layout(); paint();
  planes.forEach((o) => { o.back = 1; }); step(0.001);
  let rt = 0; on("resize", () => { clearTimeout(rt); rt = setTimeout(() => { if (window.innerWidth === W && Math.abs(window.innerHeight - H) < 130 && small) return; layout(); if (!live) still(); }, 120); });
  on("load", () => { layout(); if (!live) still(); }); if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { layout(); if (!live) still(); });
  on("scroll", () => { if (!live) draw(); }, { passive: true });
  new MutationObserver(() => { if (isDark() !== dark) { paint(); if (!live) still(); } }).observe(root, { attributes: true, attributeFilter: ["data-theme"] });
  return {
    run(v) { live = v; if (v) loop.start(); else { if (held) { down[3] = 99; drop(); } hover(false); loop.stop(); still(); } },
    destroy() { live = false; loop.stop(); el.style.display = "none"; if (front) { front.remove(); front = null; } root.classList.remove("th-nt-grab", "th-nt-holding"); held = null; },
    show() { el.style.display = ""; }, letters, planes, clouds, info: () => gl.info.render, step, draw,
  };
};
