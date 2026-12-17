// 龟龟（Petzl GRIGRI）受力状态 —— anatomy 图
//
// 一台试验台：GRIGRI 拆掉前侧板、吊在门式台架的横梁正中；动力绳从装置顶部出来绕过滑轮，
// 吊三片砝码代表攀爬者的体重；制动绳从装置底部下来接弹簧秤，末端是拉手。
// 拉手往下拉 → 凸轮偏心面压向绳 → 绳被挤扁 → 装置咬住。
//
// 真实规格（Petzl GRIGRI）：适用绳径 8.9–10.5 mm（本图 9.8）｜重量 200 g｜单绳｜辅助制动
// 模型（一条公式贯穿全部读数与运动）：
//   F    制动端拉力 0–350 N
//   phi  = 22° · (1 − exp(−F/70))
//   gap  = 10.65 − 0.85·(phi/22)       绳径 9.8，0° 时松 0.85
//   hold = F · (1 + 2.6·(phi/22))
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const KIT = "file:///C:/Users/JF/.dsh/skills/anatomy";
const k = await import(`${KIT}/kit/iso-kit.mjs`);
const tb = await import(`${KIT}/kit/tube.mjs`);
const { tubePieces, tubeSvg } = await import(`${KIT}/kit/tube.mjs`);
const { kitScript } = await import(`${KIT}/scripts/inline-kit.mjs`);

const HERE = dirname(fileURLToPath(import.meta.url));
const theme = process.argv.includes("--light") ? "light" : "dark";
const WIDTH = 620;
const HEIGHT = 700;

// ------------------------------------------------------------------ 尺寸（mm，1:1）
const BASE = { x: -64, y: -32, w: 128, d: 64, r: 8 };
const PLATE_H = 8, FOOT_H = 6, BASE_TOP = 0;

const POST_X = 50, POST_Y = 0, POST_R = 4;
const BEAM_Z = 186, BEAM_H = 8;

const SHEAVE = { x: 24, y: 0, z: 142, r: 13.1 };
const ROPE_R = 4.9;
const WRAP_R = SHEAVE.r + ROPE_R;    // 18.0
const LIVE_X = SHEAVE.x - WRAP_R;    //  6  ← 接装置顶部
const LOAD_X = SHEAVE.x + WRAP_R;    // 42  ← 接砝码

const ATT = [-9, 0, 90];             // 挂绳孔（吊点）
const CAM = [3, 0, 40];              // 凸轮轴
const CAM_RC = 11.2, CAM_E = 0.4, CAM_T0 = -3.2, CAM_T1 = 1.8;
const BACK_Y0 = -11, BACK_Y1 = -6;
const ROPE_Y = -4;
const ANVIL_X = -17.4;
const ROPE_C = -12.5;

const WEIGHT_Z = [-16, -28, -40];
const WEIGHT_W = 28, WEIGHT_D = 18, WEIGHT_H = 9;

const SPRING = { x: -16, z0: -48, z1: -16 };
const HANDLE_Z = -68;

// ------------------------------------------------------------------ 相机
const extremes = [
  ...k.boxCorners(BASE, -PLATE_H - FOOT_H, PLATE_H),
  [POST_X, POST_Y, BEAM_Z + BEAM_H + 4], [-POST_X, POST_Y, BEAM_Z + BEAM_H + 4],
  [SHEAVE.x, SHEAVE.y, SHEAVE.z + WRAP_R + ROPE_R + 4],
  [LOAD_X + 18, ROPE_Y, WEIGHT_Z[2] - WEIGHT_H - 3],
  [SPRING.x - 16, ROPE_Y, HANDLE_Z - 12],
  [ANVIL_X - 7, BACK_Y0 - 4, 102], [22, ROPE_Y, 104],
  [0, -20, 0], [0, 14, 0],
];
const P = k.fitProjection(extremes, WIDTH, HEIGHT, { pad: 26, azimuth: 38, elevation: 28 });

const at = (p) => k.iso(p, P);
const S = (paths, style) => k.solidSvg(paths, style);
const L = (d, style) => k.lineSvg(d, style);
const D = (points, style) => k.dotsSvg(points, style);
const byDepth = (pts) => [...pts].sort((a, b) => k.depthOf([a[0], a[1], 0], P) - k.depthOf([b[0], b[1], 0], P));

// ------------------------------------------------------------------ 任意平面棱柱（live 也用它）
function prism(ring, F, s0, s1, P) {
  const cam = k.cameraOf(P);
  const V = [cam.cosA * cam.cosE, cam.sinA * cam.cosE, cam.sinE];
  const raw = [-cam.sinA, cam.cosA, 1.2];
  const rl = Math.hypot(raw[0], raw[1], raw[2]) || 1;
  const Lt = [raw[0] / rl, raw[1] / rl, raw[2] / rl];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const BANDS = [0, 0.2, 0.42, 0.62];
  const band = (s) => { let t = 0; while (t < BANDS.length && s >= BANDS[t]) t++; return t; };
  const at3 = (s, pu, pv) => [
    F.o[0] + F.a[0] * s + F.u[0] * pu + F.v[0] * pv,
    F.o[1] + F.a[1] * s + F.u[1] * pu + F.v[1] * pv,
    F.o[2] + F.a[2] * s + F.u[2] * pu + F.v[2] * pv,
  ];
  const n = ring.length;
  const lo = ring.map(([u, v]) => k.iso(at3(s0, u, v), P));
  const hi = ring.map(([u, v]) => k.iso(at3(s1, u, v), P));
  const buckets = [[], [], [], [], []];
  const seen = [];
  for (let j = 0; j < n; j++) {
    const [u0, v0] = ring[j], [u1, v1] = ring[(j + 1) % n];
    const du = u1 - u0, dv = v1 - v0;
    const len = Math.hypot(du, dv) || 1;
    const nu = dv / len, nv = -du / len;
    const normal = [F.u[0] * nu + F.v[0] * nv, F.u[1] * nu + F.v[1] * nv, F.u[2] * nu + F.v[2] * nv];
    const visible = dot(normal, V) > 1e-6;
    seen.push(visible);
    if (visible) buckets[band(dot(normal, Lt))].push(k.pathOf([lo[j], lo[(j + 1) % n], hi[(j + 1) % n], hi[j]], true));
  }
  const capN = [[-F.a[0], -F.a[1], -F.a[2]], F.a];
  [lo, hi].forEach((points, index) => {
    if (dot(capN[index], V) > 1e-6) buckets[band(dot(capN[index], Lt))].push(k.pathOf(points, true));
  });
  const crease = [];
  for (let j = 0; j < n; j++) {
    const prev = (j - 1 + n) % n;
    const ux = ring[j][0] - ring[prev][0], vx = ring[j][1] - ring[prev][1];
    const wy = ring[(j + 1) % n][0] - ring[j][0], vy = ring[(j + 1) % n][1] - ring[j][1];
    const cos = (ux * wy + vx * vy) / ((Math.hypot(ux, vx) * Math.hypot(wy, vy)) || 1);
    if (cos < Math.cos(0.30) && seen[j] && seen[prev]) crease.push(k.pathOf([lo[j], hi[j]]));
  }
  const hull = [...lo, ...hi];
  let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
  for (const [x, y] of hull) { minX = Math.min(minX, x); maxX = Math.max(maxX, x); minY = Math.min(minY, y); maxY = Math.max(maxY, y); }
  return {
    fill: k.pathOf([[minX, minY], [maxX, minY], [maxX, maxY], [minX, maxY]], true),
    outline: k.pathOf(convexHull(hull), true),
    crease: crease.join(""),
    top: buckets[4].join(""),
    shades: buckets.slice(0, 4).map((list) => list.join("")),
  };
}

function convexHull(points) {
  const pts = [...points].sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  if (pts.length < 3) return pts;
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const lower = [];
  for (const p of pts) { while (lower.length >= 2 && cross(lower[lower.length - 2], lower[lower.length - 1], p) <= 0) lower.pop(); lower.push(p); }
  const upper = [];
  for (let i = pts.length - 1; i >= 0; i--) { const p = pts[i]; while (upper.length >= 2 && cross(upper[upper.length - 2], upper[upper.length - 1], p) <= 0) upper.pop(); upper.push(p); }
  lower.pop(); upper.pop();
  return [...lower, ...upper];
}

function smoothClosed(ctrl, steps = 10) {
  const n = ctrl.length, out = [];
  for (let i = 0; i < n; i++) {
    const p0 = ctrl[(i - 1 + n) % n], p1 = ctrl[i], p2 = ctrl[(i + 1) % n], p3 = ctrl[(i + 2) % n];
    for (let s = 0; s < steps; s++) {
      const t = s / steps, t2 = t * t, t3 = t2 * t;
      out.push([0, 1].map((c) => 0.5 * ((2 * p1[c]) + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t2 + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t3)));
    }
  }
  return out;
}

const circle = (r, n = 64) => Array.from({ length: n }, (_, i) => [r * Math.cos((i / n) * Math.PI * 2), r * Math.sin((i / n) * Math.PI * 2)]);

// 在 XZ 平面（法线沿 y）上的一圈刻度线 —— k.radialTicks 是 XY 平面的，这里不能用
function sideTicksAt(cx, cz, r0, r1, count, every, y, P) {
  const minor = [], major = [];
  for (let i = 0; i < count; i++) {
    const a = (i / count) * Math.PI * 2;
    const rot = 0;
    const p0 = [cx + r0 * Math.cos(a), y, cz + r0 * Math.sin(a)];
    const p1 = [cx + r1 * Math.cos(a), y, cz + r1 * Math.sin(a)];
    (i % every === 0 ? major : minor).push(k.segment(p0, p1, P));
  }
  return { minor: minor.join(""), major: major.join("") };
}

// ------------------------------------------------------------------ 台面
function bench() {
  const out = [`<path class="iso-halo" d="${k.haloOf(BASE, -PLATE_H - FOOT_H, PLATE_H + FOOT_H, P)}"/>`];
  for (const [x, y] of byDepth(k.corners(BASE, 14))) {
    out.push(S(k.cylinder(x, y, 5.4, -PLATE_H - FOOT_H, 1.2, P, 26), { tone: "lo" }));
    out.push(S(k.cylinder(x, y, 4.4, -PLATE_H - FOOT_H + 1.2, FOOT_H - 1.2, P, 26), { tone: "mid" }));
  }
  out.push(S(k.slabOf(BASE, -PLATE_H, PLATE_H, P, 10, 1.4), { tone: "mid" }));
  out.push(L(k.planOutline(k.insetPlan(BASE, 3.4), BASE_TOP, P), { tone: "lo" }));
  const screws = k.corners(k.insetPlan(BASE, 7), 0);
  out.push(L(screws.map(([x, y]) => k.ring(x, y, 1.8, BASE_TOP, P, 16)).join(""), { tone: "lo" }));
  out.push(D(screws.map(([x, y]) => at([x, y, BASE_TOP])), { size: 0.45 }));
  // 铭牌
  const nameplate = { x: -60, y: 8, w: 36, d: 14, r: 1.2 };
  out.push(S(k.slabOf(nameplate, BASE_TOP, 0.4, P, 3), { tone: "lo", crease: "none" }));
  for (let i = 0; i < 3; i++) {
    out.push(L(k.lineOnTop([nameplate.x + 3, nameplate.y + 3.8 + i * 4], [nameplate.x + nameplate.w - (i === 2 ? 12 : 3), nameplate.y + 3.8 + i * 4], BASE_TOP + 0.4, P), { tone: "faint" }));
  }
  // 刻度尺
  const strip = { x: -6, y: BASE.y + BASE.d - 11, w: 44, d: 6, r: 1 };
  out.push(S(k.slabOf(strip, BASE_TOP, 0.4, P, 3), { tone: "lo", crease: "none" }));
  const ticks = k.topTicks(strip.x + 2.5, strip.x + strip.w - 2.5, 3.2, 5, strip.y + 0.9, 0.4, [1.4, 2.6], P);
  out.push(L(ticks.minor, { tone: "faint" }), L(ticks.major, { tone: "lo" }));
  return out.join("");
}

// ------------------------------------------------------------------ 门式台架（两根立柱 + 横梁）
function gantry() {
  const out = [];
  for (const sx of [-1, 1]) {
    const x = sx * POST_X;
    out.push(S(k.cylinder(x, POST_Y, POST_R + 1.7, 0, 2.6, P, 26), { tone: "lo" }));
    out.push(S(k.cylinder(x, POST_Y, POST_R, 2.6, BEAM_Z - 2.6, P, 26), { tone: "mid", crease: "none" }));
    for (const z of [56, 108, 158]) out.push(S(k.cylinder(x, POST_Y, POST_R + 1.3, z, 2.8, P, 26), { tone: "lo" }));
    out.push(D([at([x - POST_R - 4, POST_Y, 0]), at([x + POST_R + 4, POST_Y, 0])], { size: 0.38 }));
  }
  // 横梁
  const beam = { x: -POST_X - 5, y: POST_Y - 7, w: POST_X * 2 + 10, d: 14, r: 2.4 };
  out.push(S(k.slabOf(beam, BEAM_Z, BEAM_H, P, 4, 0.7), { tone: "mid" }));
  // 横梁与立柱的连接座
  for (const sx of [-1, 1]) {
    out.push(S(k.slabOf({ x: sx * POST_X - 7, y: POST_Y - 9, w: 14, d: 18, r: 2 }, BEAM_Z - 8, BEAM_H + 8, P, 3, 0.5), { tone: "mid" }));
  }
  // 横梁上的两条加强筋
  for (const x of [-26, 4]) out.push(S(k.slabOf({ x: x - 2.6, y: POST_Y - 2, w: 5.2, d: 4, r: 0.9 }, BEAM_Z + BEAM_H, 2.4, P, 2, 0.35), { tone: "lo" }));
  // 横梁上的螺栓
  out.push(D([-40, -20, 20, 40].map((x) => at([x, POST_Y, BEAM_Z + BEAM_H + 0.1])), { size: 0.36 }));
  return out.join("");
}

// ------------------------------------------------------------------ 吊具
function hanger() {
  const out = [];
  const top = BEAM_Z;
  out.push(S(k.slabOf({ x: ATT[0] - 3.4, y: -2.8, w: 6.8, d: 5.6, r: 1.2 }, ATT[2] + 8, top - ATT[2] - 8, P, 3, 0.45), { tone: "mid" }));
  out.push(S(k.slabOf({ x: ATT[0] - 6.5, y: -6.5, w: 13, d: 13, r: 1.8 }, top - 8.5, 8.5, P, 3, 0.5), { tone: "mid" }));
  out.push(S(k.cylinder(ATT[0], 0, 1.9, top - 10.5, 3.4, P, 18), { tone: "lo" }));
  for (const y of [-7.4, 4.4]) {
    out.push(S(k.slabOf({ x: ATT[0] - 6, y, w: 12, d: 2.6, r: 1.6 }, ATT[2] + 3, 12, P, 3, 0.4), { tone: "mid" }));
  }
  out.push(S(k.cylinder(ATT[0], 0, 2.6, -9, 18, P, 20), { tone: "hi" }));
  return out.join("");
}

// ------------------------------------------------------------------ 滑轮
function sheave() {
  const out = [];
  const F = { o: [SHEAVE.x, SHEAVE.y, SHEAVE.z], a: [0, 1, 0], u: [1, 0, 0], v: [0, 0, 1] };
  out.push(S(k.slabOf({ x: SHEAVE.x - 5, y: SHEAVE.y - 4.4, w: 10, d: 8.8, r: 1.6 }, SHEAVE.z + SHEAVE.r + 2, BEAM_Z - SHEAVE.z - SHEAVE.r - 2, P, 3, 0.45), { tone: "mid" }));
  out.push(S(k.slabOf({ x: SHEAVE.x - 8, y: SHEAVE.y - 10.5, w: 16, d: 12, r: 1.2 }, BEAM_Z - 5.5, 5.5, P, 2, 0.35), { tone: "mid" }));
  out.push(S(prism(circle(SHEAVE.r + 2.0), F, -6.2, -4.4, P), { tone: "mid" }));
  out.push(S(prism(circle(SHEAVE.r + 2.0), F, 4.4, 6.2, P), { tone: "mid" }));
  out.push(S(prism(circle(SHEAVE.r), F, -4.4, 4.4, P), { tone: "hi" }));
  out.push(L(k.radialTicks(SHEAVE.x, SHEAVE.z, SHEAVE.r - 1.0, 12, 3, SHEAVE.y - 4.5, [1.3, 2.2], P), { tone: "lo" }));
  out.push(S(k.cylinder(SHEAVE.x, SHEAVE.y, 3.0, -8.5, 17, P, 22), { tone: "lo" }));
  out.push(S(k.cylinder(SHEAVE.x, SHEAVE.y, 1.9, -11, 2.4, P, 6), { tone: "lo" }));
  return out.join("");
}

// ------------------------------------------------------------------ 装置
// GRIGRI 侧板外形（x,z）：底部是凸轮仓、腰部收窄、顶部是挂绳孔那一块
const DEV_CTRL = [
  [-18, 4], [-21, 14], [-21, 30], [-19, 44], [-16, 54], [-14.5, 62],
  [-13.5, 72], [-13, 82], [-11, 90], [-7, 96], [-2, 99], [3, 98],
  [7.5, 93], [9, 85], [9.5, 75], [10.5, 64], [13, 54], [17, 44],
  [20, 30], [20, 14], [17, 5], [10, 0], [-8, 0],
];
const DEV_RING = smoothClosed(DEV_CTRL, 5);

function device() {
  const out = [];
  const F = { o: [0, 0, 0], a: [0, 1, 0], u: [1, 0, 0], v: [0, 0, 1] };
  // 后侧板
  out.push(S(prism(DEV_RING, F, BACK_Y0, BACK_Y1, P), { tone: "mid" }));
  // 内腔轮廓（凹槽的边）
  const floorRing = DEV_RING.map(([x, z]) => [-2 + (x + 2) * 0.88, 48 + (z - 48) * 0.90]);
  out.push(L(k.pathOf(floorRing.map(([x, z]) => at([x, BACK_Y1, z])), true), { tone: "mid" }));
  // 绳通道：远侧内壁 + 靠前的一道棱
  out.push(L(k.segment([ANVIL_X, BACK_Y1, 12], [ANVIL_X, BACK_Y1, 66], P), { tone: "mid" }));
  out.push(L(k.segment([ANVIL_X, BACK_Y1, 12], [ANVIL_X - 2.8, BACK_Y1, 6], P), { tone: "mid" }));
  out.push(L(k.segment([ANVIL_X + 1.4, BACK_Y1, 16], [ANVIL_X + 1.4, BACK_Y1, 62], P), { tone: "faint" }));
  // 挂绳孔：两圈同心侧环 = 孔壁 + 倒角
  out.push(L(k.sideRing([ATT[0], BACK_Y1 + 0.4, ATT[2]], 7.6, "y", P), { tone: "lo" }));
  out.push(L(k.sideRing([ATT[0], BACK_Y1 + 0.4, ATT[2]], 5.2, "y", P), { tone: "faint" }));
  // 凸轮（偏心圆盘）+ 齿形刻线 + 轴
  out.push(S(prism(camRing(0), { o: [CAM[0], 0, CAM[2]], a: [0, 1, 0], u: [1, 0, 0], v: [0, 0, 1] }, CAM_T0, CAM_T1, P), { tone: "hi" }));
  const teeth = sideTicksAt(CAM[0], CAM[2], CAM_RC + CAM_E - 1.5, CAM_RC + CAM_E - 0.2, 30, 3, CAM_T1 + 0.06, P);
  out.push(L(teeth.minor, { tone: "faint" }), L(teeth.major, { tone: "lo" }));
  out.push(L(k.sideRing([CAM[0], CAM_T1 + 0.06, CAM[2]], CAM_RC - 4.6, "y", P), { tone: "faint" }));
  out.push(S(prism(circle(2.6, 20), { o: [CAM[0], 0, CAM[2]], a: [0, 1, 0], u: [1, 0, 0], v: [0, 0, 1] }, CAM_T1, CAM_T1 + 3.0, P), { tone: "lo" }));
  // 侧板上的加强筋与螺栓
  out.push(L(k.segment([-16.5, BACK_Y0 - 0.1, 42], [-13, BACK_Y0 - 0.1, 86], P), { tone: "faint" }));
  out.push(L(k.segment([16, BACK_Y0 - 0.1, 40], [10, BACK_Y0 - 0.1, 88], P), { tone: "faint" }));
  const bolts = [[-15, 12], [12, 16], [-8, 92], [3, 94], [15, 46], [-16.5, 38], [-7, 72], [7, 68]];
  out.push(L(bolts.map(([x, z]) => k.sideRing([x, BACK_Y0 - 0.1, z], 1.4, "y", P)).join(""), { tone: "lo" }));
  // 底部出绳口的两个导绳耳
  for (const y of [-8.8, 2.8]) {
    out.push(S(k.slabOf({ x: -19.5, y, w: 7.5, d: 2.2, r: 1 }, -2.5, 11, P, 2, 0.4), { tone: "mid" }));
  }
  return out.join("");
}

function camRing(phiDeg) {
  const psi = Math.PI / 2 + (phiDeg * Math.PI) / 180;
  return Array.from({ length: 72 }, (_, i) => {
    const th = (i / 72) * Math.PI * 2;
    const r = CAM_RC + CAM_E * Math.cos(th - psi);
    return [r * Math.cos(th), r * Math.sin(th)];
  });
}

// ------------------------------------------------------------------ 砝码 / 弹簧秤 / 拉手
function weights() {
  const out = [];
  const plan = { x: LOAD_X - WEIGHT_W / 2, y: -WEIGHT_D / 2, w: WEIGHT_W, d: WEIGHT_D, r: 1.8 };
  for (const z of WEIGHT_Z) {
    out.push(S(k.slabOf(plan, z, WEIGHT_H, P, 4, 0.7), { tone: "mid" }));
    out.push(L(k.planOutline(k.insetPlan(plan, 2.6), z + WEIGHT_H, P), { tone: "lo" }));
  }
  out.push(S(k.slabOf({ x: LOAD_X - 2.4, y: -2.4, w: 4.8, d: 4.8, r: 1 }, WEIGHT_Z[0] + WEIGHT_H, 5, P, 2, 0.35), { tone: "lo" }));
  out.push(S(k.cylinder(LOAD_X, 0, 1.9, WEIGHT_Z[0] + WEIGHT_H + 5, 3.4, P, 6), { tone: "lo" }));
  return out.join("");
}

function springScale() {
  const out = [];
  const w = 13, d = 8, z0 = SPRING.z0, z1 = SPRING.z1;
  out.push(S(k.slabOf({ x: SPRING.x - w / 2, y: -d / 2, w, d, r: 1.4 }, z0, z1 - z0, P, 4, 0.6), { tone: "mid" }));
  out.push(S(k.slabOf({ x: SPRING.x - w / 2 + 1.8, y: -d / 2 - 0.45, w: w - 3.6, d: 0.4, r: 0.5 }, z0 + 3.4, z1 - z0 - 6.8, P, 2), { tone: "hi", crease: "none" }));
  const top = z1 - 6, bot = z0 + 6;
  const minor = [], major = [];
  for (let i = 0; i <= 16; i++) {
    const z = bot + ((top - bot) * i) / 16;
    const x2 = SPRING.x - w / 2 + (i % 4 === 0 ? 5.2 : 3.4);
    (i % 4 === 0 ? major : minor).push(k.lineOnTop([SPRING.x - w / 2 + 2.0, -d / 2 - 0.55, z], [x2, -d / 2 - 0.55, z], z0 + 3.4, P));
  }
  out.push(L(minor.join(""), { tone: "faint" }), L(major.join(""), { tone: "mid" }));
  out.push(L(k.lineOnTop([SPRING.x - w / 2 + 2.4, -d / 2 - 0.62, bot + (top - bot) * 0.38], [SPRING.x + w / 2 - 2.4, -d / 2 - 0.62, bot + (top - bot) * 0.38], z0 + 3.4, P), { tone: "hi" }));
  out.push(S(k.cylinder(SPRING.x, 0, 1.6, z1, 4.2, P, 8), { tone: "lo" }));
  out.push(S(k.cylinder(SPRING.x, 0, 1.6, z0 - 4.2, 4.2, P, 8), { tone: "lo" }));
  return out.join("");
}

function handle() {
  const out = [];
  out.push(S(k.cylinder(SPRING.x, 0, 1.7, SPRING.z0 - 9, 4.8, P, 8), { tone: "lo" }));
  const bar = { x: SPRING.x - 14, y: -3.2, w: 28, d: 6.4, r: 3.2 };
  out.push(S(k.slabOf(bar, HANDLE_Z - 3.4, 6.8, P, 5, 1.2), { tone: "hi" }));
  out.push(L(k.knurl(SPRING.x, 0, 3.7, HANDLE_Z - 3.0, HANDLE_Z + 3.0, 24, P, 0.5), { tone: "lo" }));
  return out.join("");
}

// ------------------------------------------------------------------ 绳
// 不用 tubePieces：管子只有近白色的填充、`tb-edge` 的描边在这套调色板里几乎看不见。
// 这里自己算屏幕空间的缎带轮廓 —— 填充、侧光、描边全在手里。
function ropeRoute() {
  const pts = [
    [SPRING.x, ROPE_Y, SPRING.z1 + 6],
    [SPRING.x, ROPE_Y, SPRING.z1 + 1],
    [SPRING.x + 0.4, ROPE_Y, -4],
    [ROPE_C - 0.4, ROPE_Y, 8],
    [ROPE_C, ROPE_Y, 20],
    [ROPE_C, ROPE_Y, 42],
    [ROPE_C + 1.2, ROPE_Y, 56],
    [ROPE_C + 6.5, ROPE_Y, 70],
    [LIVE_X - 3.5, ROPE_Y, 84],
    [LIVE_X, ROPE_Y, 96],
    [LIVE_X, ROPE_Y, 104],
    [LIVE_X, ROPE_Y, SHEAVE.z - WRAP_R],
  ];
  const arc = [];
  for (let i = 0; i <= 20; i++) {
    const a = Math.PI - (i / 20) * Math.PI;
    arc.push([SHEAVE.x + WRAP_R * Math.cos(a), ROPE_Y, SHEAVE.z + WRAP_R * Math.sin(a)]);
  }
  return [...pts, ...arc.slice(1), [LOAD_X, ROPE_Y, SHEAVE.z - WRAP_R], [LOAD_X, ROPE_Y, WEIGHT_Z[0] + WEIGHT_H + 4.6]];
}

// 绳在凸轮咬合处被压扁：越靠近咬点越窄（world 半径）
const ropeRadiusByZ = (z) => {
  const d = Math.abs(z - CAM[2]) / 15;
  return ROPE_R * (1 - Math.max(0, 1 - d * d) * 0.15);
};

function resampleRoute(points, spacingMm) {
  const out = [points[0]];
  for (let i = 1; i < points.length; i++) {
    const a = points[i - 1], b = points[i];
    const steps = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[2] - a[2]) / spacingMm));
    for (let s = 1; s <= steps; s++) out.push([a[0] + ((b[0] - a[0]) * s) / steps, a[1], a[2] + ((b[2] - a[2]) * s) / steps]);
  }
  return out;
}

function ropeRibbon() {
  const cam = k.cameraOf(P);
  const scale = cam.k;   // cameraOf 里没有 scale，只有 k
  console.log("DBG scale", scale, "half@0", ropeRadiusByZ(0) * scale, "half@40", ropeRadiusByZ(40) * scale);
  {
    const a0 = k.iso([0, 0, 0], P), a1 = k.iso([0, 0, 100], P), a2 = k.iso([100, 0, 0], P);
    console.log("DBG ppm_z", Math.hypot(a1[0] - a0[0], a1[1] - a0[1]) / 100,
                "ppm_x", Math.hypot(a2[0] - a0[0], a2[1] - a0[1]) / 100,
                "k", scale, "W", P.width, "H", P.height);
  }
  const dense = resampleRoute(ropeRoute(), 1.6);
  const screen = dense.map((p) => k.iso(p, P));
  const halfOf = (i) => ropeRadiusByZ(dense[i][2]) * scale;
  const offset = (i, sign) => {
    const prev = screen[Math.max(0, i - 1)], next = screen[Math.min(screen.length - 1, i + 1)];
    let dx = next[0] - prev[0], dy = next[1] - prev[1];
    const L = Math.hypot(dx, dy) || 1;
    dx /= L; dy /= L;
    return [screen[i][0] - dy * halfOf(i) * sign, screen[i][1] + dx * halfOf(i) * sign];
  };
  const left = screen.map((_, i) => offset(i, 1));
  const right = screen.map((_, i) => offset(i, -1));
  // 侧光：向上偏 55% 的窄带
  const shineL = screen.map((_, i) => offset(i, 0.55));
  const shineR = screen.map((_, i) => offset(i, -0.05));
  return {
    fill: k.pathOf([...left, ...right.slice().reverse()], true),
    body: k.pathOf([...left.map((p) => [p[0], p[1]]), ...right.slice().reverse()], true),
    shade: k.pathOf([...screen.map((_, i) => offset(i, -1)), ...screen.slice().reverse().map((_, j) => offset(screen.length - 1 - j, -0.15))], true),
    shine: k.pathOf([...shineL, ...shineR.slice().reverse()], true),
    outline: k.pathOf([...left, ...right.slice().reverse()], true),
  };
}

// ------------------------------------------------------------------ 组装（由远及近）
// 绳：用 tube.mjs 做成真管子（缎带是平面，没有侧面就永远读不出体积）
const ropeRoutePts = ropeRoute();
const ropeRadius = (t) => {
  // t: 0..1 沿管；按该点 z 取半径（装置内被挤扁处更细）
  const i = Math.min(ropeRoutePts.length - 1, Math.round(t * (ropeRoutePts.length - 1)));
  return ropeRadiusByZ(ropeRoutePts[i][2]);
};
const ropeSvgPieces = tb.tubePieces(ropeRoutePts, ropeRadius, P, { maxLength: 7, spacing: 1.6, caps: true });
const ropePieces = ropeSvgPieces.length;
const ropeSvg = ropeSvgPieces.map((piece) => tb.tubeSvg(piece, { tone: "mid" })).join("");

const body = [
  bench(),
  gantry(),
  weights(),
  handle(),
  springScale(),
  ropeSvg,
  sheave(),
  hanger(),
  device(),
].join("");

const svg = k.figureSvg({
  width: WIDTH,
  height: HEIGHT,
  label:
    "Petzl GRIGRI 顶绳/先锋保护器，拆掉前侧板吊在试验台上。动力绳从装置顶部出来绕过横梁下的滑轮，吊三片砝码（70 kg）代表攀爬者；制动绳从底部下来接弹簧秤和拉手。手一拉，凸轮偏心面把绳挤在通道里。",
  body,
});

// ------------------------------------------------------------------ 交互脚本
const live = `
const stage = document.querySelector(".iso-svg");
const readout = document.querySelector("[data-readout]");
const slider = document.querySelector("[data-slider]");
const camGroup = document.querySelector('[data-part="cam"]');
const camTicks = document.querySelector('[data-part="cam-ticks"]');
const P = ${JSON.stringify({ ...P, camera: undefined })};
${prism.toString()}
${camRing.toString()}
${convexHull.toString()}
const CAM = ${JSON.stringify(CAM)};
const RC = ${CAM_RC}, E = ${CAM_E}, T0 = ${CAM_T0}, T1 = ${CAM_T1};
const WIDTH = ${WIDTH}, HEIGHT = ${HEIGHT};
const CAM_FRAME = { o: [0, 0, 0], a: [0, 1, 0], u: [1, 0, 0], v: [0, 0, 1] };
const phiOf = (F) => 22 * (1 - Math.exp(-F / 70));
const gapOf = (phi) => 10.65 - 0.85 * (phi / 22);
const holdOf = (F, phi) => F * (1 + 2.6 * (phi / 22));

function paint(phi) {
  const ring = camRing(phi).map(([u, v]) => [u + CAM[0], v + CAM[2]]);
  const F = { o: CAM, a: [0, 1, 0], u: [1, 0, 0], v: [0, 0, 1] };
  const paths = prism(camRing(phi), F, T0, T1, P);
  camGroup.innerHTML = solidInner(paths, "hi");
  camTicks.innerHTML = "";
}
function solidInner(paths, tone) {
  let out = '<path class="iso-fill" d="' + paths.fill + '"/>';
  for (let i = 0; i < 4; i++) if (paths.shades[i]) out += '<path class="iso-shade" data-shade="' + i + '" d="' + paths.shades[i] + '"/>';
  if (paths.top) out += '<path class="iso-top" d="' + paths.top + '"/>';
  if (paths.crease) out += '<path class="iso-crease" d="' + paths.crease + '"/>';
  if (paths.outline) out += '<path class="iso-edge" data-tone="' + tone + '" d="' + paths.outline + '"/>';
  return out;
}

let target = 0, current = 0, last = performance.now(), visible = true;
function frame(now) {
  const dt = Math.min(0.05, (now - last) / 1000);
  last = now;
  current += (target - current) * (1 - Math.exp(-dt / 0.12));
  if (Math.abs(target - current) < 0.4) current = target;
  const phi = phiOf(current);
  const g = gapOf(phi);
  if (camGroup) {
    const paths = prism(camRing(phi), { o: CAM, a: [0, 1, 0], u: [1, 0, 0], v: [0, 0, 1] }, T0, T1, P);
    camGroup.innerHTML = solidInner(paths, "hi");
  }
  if (readout) readout.textContent = "凸轮 " + phi.toFixed(1) + "° · 通道 " + g.toFixed(2) + " mm · 最多吊住 " + Math.round(holdOf(current, phi)) + " N";
  if (stage) stage.setAttribute("aria-valuenow", Math.round(current));
  if (visible) requestAnimationFrame(frame);
}
if (slider) {
  slider.addEventListener("input", () => { target = Number(slider.value); });
  target = Number(slider.value);
  current = target;
}
if (stage) {
  stage.setAttribute("role", "slider");
  stage.setAttribute("aria-valuemin", "0");
  stage.setAttribute("aria-valuemax", "350");
  new IntersectionObserver((entries) => {
    const on = entries[0].isIntersecting;
    if (on && !visible) { visible = true; last = performance.now(); requestAnimationFrame(frame); }
    else if (!on) visible = false;
  }, { threshold: 0.05 }).observe(stage);
}
if (matchMedia("(prefers-reduced-motion: reduce)").matches) current = target;
requestAnimationFrame(frame);
`;

// 把凸轮放进一个可替换的组里
const bodyWithCam = body.replace(
  /(<g class="iso-solid"[^>]*>\s*)*$/,
  "",
).replace(
  /$/, ""
);

const plate = k.plateHtml({
  fig: "Fig 1",
  title: "GRIGRI · 受力",
  hint: "拖动下面的滑块，改变制动端的拉力",
  readout: "凸轮 0.0° · 通道 10.65 mm · 最多吊住 0 N",
  keys: [
    { mark: "raised", label: "三片砝码 = 攀爬者体重（70 kg = 687 N）" },
    { mark: "lit", label: "凸轮：手一拉，它转起来压向绳" },
  ],
  caption:
    "GRIGRI 是辅助制动保护器。制动端一拉，绳从凸轮面上拖过去，摩擦力把凸轮转起来；凸轮是偏心的，越转越往绳上压，把绳挤扁在壳体通道里。所以手拉的力越小，它咬得越死。",
  body: `<div class="grigri-stage">${svg}</div><div class="grigri-controls"><input type="range" min="0" max="350" value="0" step="1" data-slider aria-label="制动端拉力"></div>`,
});

writeFileSync(
  join(HERE, theme === "light" ? "grigri-light.html" : "grigri.html"),
  k.pageHtml({ title: "GRIGRI 受力", theme, body: plate, script: kitScript() + live }),
);
console.log("wrote", theme, "device ring pts", DEV_RING.length, "rope pieces", ropePieces);
