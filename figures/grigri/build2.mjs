// 龟龟（Petzl GRIGRI）受力状态 —— anatomy 等距图 v1（照官方说明书重画）
//
// 依据：Petzl《technical notice GRIGRI-3》简体中文版（16 页，本地
//   C:\Users\JF\Desktop\运营\野攀拍摄_可发微信\解剖图\Petzl_GRIGRI官方说明书technical-notice-GRIGRI-3.pdf）
//   官方八个部件：（1）移动侧板（2）凸轮（3）凸轮轴（4）制动块（5）手柄（6）固定侧板（7）连接孔（8）制动端绳索
//   官方原理原文：攀爬者坠落时，手握住制动端绳索引发凸轮工作。GRIGRI 在锁扣上旋转，同时凸轮抬起，
//                这时绳索被两个制动块挤压。
//   官方绳索：兼容 8.5–11 mm 动力绳（EN 892）；8.9–10.5 mm 时功能性最佳。本图取 9.8 mm。
//   官方标准：EN 15151-1 6 类（用于保护和下降，没有防慌乱功能）。重量 175 g。
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const KIT = "file:///C:/Users/JF/.dsh/skills/anatomy";
const k = await import(`${KIT}/kit/iso-kit.mjs`);
const { kitScript } = await import(`${KIT}/scripts/inline-kit.mjs`);

const HERE = dirname(fileURLToPath(import.meta.url));
const theme = process.argv.includes("--light") ? "light" : "dark";
const WIDTH = 760, HEIGHT = 900;

// ------------------------------------------------------------------ 尺寸（mm）
const ROPE_D = 9.8, ROPE_R = ROPE_D / 2;
const CH_HALF = 6.4;          // 绳通道半高（y 方向），容纳 9.8 mm 绳
const PLATE_T = 7.5;          // 侧板厚
const FIX_Y0 = -CH_HALF - PLATE_T, FIX_Y1 = -CH_HALF;   // 固定侧板（远）
const MOV_Y0 = CH_HALF, MOV_Y1 = CH_HALF + PLATE_T;     // 移动侧板（近）
const EYE = { x: 0, z: 46, r: 10.0 };                   // （7）连接孔
const CAM = { x: 0, z: -30, rc: 16.0, e: 4.4 };         // （2）凸轮：偏心
const AXLE_R = 3.4;                                     // （3）凸轮轴
const PAD = { x: 16.5, z: -40, w: 15, h: 26 };          // （4）制动块
const HANDLE = { x: -26.0, z: 6, w: 7, h: 44 };        // （5）手柄

// ------------------------------------------------------------------ 外形（XZ 平面，装置的板形）
const DEV_CTRL = [
  [-20, 58], [-9, 62], [2, 61], [13, 56], [22, 47],
  [28, 35], [31, 20], [31, 4], [30, -12], [27, -26],
  [21, -38], [12, -47], [1, -51], [-10, -49], [-19, -42],
  [-26, -31], [-30, -17], [-31, -1], [-30, 14], [-27, 28],
  [-24, 42], [-23, 52],
];

const smoothClosed = (ctrl, steps = 8) => {
  const n = ctrl.length, out = [];
  for (let i = 0; i < n; i++) {
    const p0 = ctrl[(i - 1 + n) % n], p1 = ctrl[i], p2 = ctrl[(i + 1) % n], p3 = ctrl[(i + 2) % n];
    for (let s = 0; s < steps; s++) {
      const t = s / steps, t2 = t * t, t3 = t2 * t;
      const f = (a, b, c, d) => 0.5 * (2 * b + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (-a + 3 * b - 3 * c + d) * t3);
      out.push([f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])]);
    }
  }
  return out;
};
const DEV_RING = smoothClosed(DEV_CTRL, 6);

// 凸轮的偏心外形：r(φ) = rc + e·cos(φ − θ)，θ = 凸轮转角
const camRing = (theta, n = 72) => {
  const out = [];
  for (let i = 0; i < n; i++) {
    const phi = (i / n) * Math.PI * 2;
    const r = CAM.rc + CAM.e * Math.cos(phi - theta);
    out.push([CAM.x + r * Math.cos(phi), 0, CAM.z + r * Math.sin(phi)]);
  }
  return out.map((p) => [p[0] - CAM.x, p[2] - CAM.z]);
};

// ------------------------------------------------------------------ 绳路（U 形绕凸轮）
const ropeRoute = (theta) => {
  // 凸轮把绳往外顶：转角越大，绳绕过凸轮的半径越大；夹紧处绳越扁
  const push = 0.55 + 3.4 * (1 - Math.exp(-theta / 13));
  const R0 = CAM.rc + CAM.e + push;              // 绳中心绕凸轮的半径
  const pts = [];
  // ① 攀爬者侧（左）竖直下来
  for (let z = 104; z > 6; z -= 6) pts.push([-24 - 3 * Math.sin((150 - z) / 90), 0, z]);
  // ② 进装置、绕凸轮
  const a0 = Math.PI * 0.92, a1 = Math.PI * 0.06;
  for (let i = 0; i <= 26; i++) {
    const a = a0 + ((a1 - a0) * i) / 26;         // 从左下绕到右下
    pts.push([CAM.x + R0 * Math.cos(a) * 0.92, 0, CAM.z - R0 * 0.98 * Math.abs(Math.sin(a)) - 4]);
  }
  // ③ 制动端（右）上升
  for (let z = 0; z < 96; z += 6) pts.push([24 + 2 * Math.sin(z / 26), 0, z]);
  // ④ 折过去往下，到保护员的手
  for (let i = 0; i <= 12; i++) {
    const a = (Math.PI * i) / 12;
    pts.push([34 - 10 * Math.cos(a), 0, 84 + 10 * Math.sin(a)]);
  }
  for (let z = 84; z > -6; z -= 7) pts.push([44 - 1.2 * Math.sin((84 - z) / 26), 0, z]);
  return pts;
};

// ------------------------------------------------------------------ 相机
const extremes = [
  [-38, 0, -58], [46, 0, -58], [-38, 0, 112], [46, 0, 112],
  [-34, FIX_Y0, 62], [34, MOV_Y1, 62], [44, 0, 96], [-34, 0, -52],
];
const P = k.fitProjection(extremes, WIDTH, HEIGHT, { pad: 34, azimuth: 40, elevation: 26 });
const at = (p) => k.iso(p, P);
const S = (paths, style) => k.solidSvg(paths, style);
const L = (d, style) => k.lineSvg(d, style);

// ------------------------------------------------------------------ 任意平面棱柱（沿 y 挤出 XZ 多边形）
function prism(ring2, y0, y1, P, opts = {}) {
  const cam = k.cameraOf(P);
  const V = [cam.cosA * cam.cosE, cam.sinA * cam.cosE, cam.sinE];
  const raw = [-cam.sinA, cam.cosA, 1.2];
  const rl = Math.hypot(raw[0], raw[1], raw[2]) || 1;
  const Lt = [raw[0] / rl, raw[1] / rl, raw[2] / rl];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const BANDS = [0, 0.2, 0.42, 0.62];
  const band = (s) => { let t = 0; while (t < BANDS.length && s >= BANDS[t]) t++; return t; };
  const n = ring2.length;
  const lo = ring2.map(([x, z]) => k.iso([x, y0, z], P));
  const hi = ring2.map(([x, z]) => k.iso([x, y1, z], P));
  const buckets = [[], [], [], [], []];
  const vis = [];
  for (let j = 0; j < n; j++) {
    const [x0, z0] = ring2[j], [x1, z1] = ring2[(j + 1) % n];
    const du = x1 - x0, dv = z1 - z0;
    const len = Math.hypot(du, dv) || 1;
    // XZ 平面逆时针时法线 = (dv, 0, -du)
    const nrm = [dv / len, 0, -du / len];
    const visible = dot(nrm, V) > 1e-6;
    vis.push(visible);
    if (visible) buckets[band(dot(nrm, Lt))].push(k.pathOf([lo[j], lo[(j + 1) % n], hi[(j + 1) % n], hi[j]], true));
  }
  const capLo = y0 < y1 ? false : true;
  const capA = k.pathOf(lo.map((p) => p), true);
  const capB = k.pathOf(hi.map((p) => p), true);
  const hull = (() => {
    const pts = [...lo, ...hi];
    const s = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
    const lower = [];
    for (const p of s) { while (lower.length >= 2 && cr(lower[lower.length - 2], lower[lower.length - 1], p) <= 0) lower.pop(); lower.push(p); }
    const upper = [];
    for (let i = s.length - 1; i >= 0; i--) { const p = s[i]; while (upper.length >= 2 && cr(upper[upper.length - 2], upper[upper.length - 1], p) <= 0) upper.pop(); upper.push(p); }
    return lower.slice(0, -1).concat(upper.slice(0, -1));
  })();
  // ⚠️ 不要用 hull 当 fill/outline：板形是多边形（非凸），凸包会把它吃成一个蛋。
  // 正确做法 —— 可见的那个端面（cap）才是这块板的样子。
  const facingA = dot([0, -1, 0], V) > 0;   // y0 面朝观察者
  const facingB = dot([0, 1, 0], V) > 0;    // y1 面朝观察者
  const nearCap = facingB ? capB : (facingA ? capA : capB);
  // 薄板正对相机时只看得见整个端面（顶面），kit 会把它涂成近白色 → 在浅色底上等于消失。
  // 所以端面统一用 inner 显式上一层灰（默认 shade-0 最暗），保证读得出来。
  const face = opts.faceShade ?? 0;
  return {
    fill: k.pathOf([], true) || k.pathOf(lo.map((p) => p), true),
    outline: nearCap,
    crease: "",
    top: "",
    shades: [buckets[0].join(""), buckets[1].join(""), buckets[2].join(""), buckets[3].join("")],
    inner: `<path d="${nearCap}" fill="var(--anatomy-shade-${face})"/>`,
  };
}

// ------------------------------------------------------------------ 零件
const plateFixed = () => S(prism(DEV_RING, FIX_Y0, FIX_Y1, P, { faceShade: 1 }), { tone: "mid" });
const plateMoving = () => {
  const inner = DEV_RING.map(([x, z]) => [x * 0.965, z * 0.985]);
  return S(prism(inner, MOV_Y0, MOV_Y1, P, { faceShade: 2 }), { tone: "hi" });
};

// 连接孔（7）：近板上的一圈 + 孔
const eyeHole = () => {
  const outer = [], inner = [];
  for (let i = 0; i < 56; i++) {
    const a = (i / 56) * Math.PI * 2;
    outer.push([EYE.x + (EYE.r + 5.5) * Math.cos(a), EYE.z + (EYE.r + 5.5) * Math.sin(a)]);
    inner.push([EYE.x + EYE.r * Math.cos(a), EYE.z + EYE.r * Math.sin(a)]);
  }
  const ringFaces = [];
  const y0 = MOV_Y0, y1 = MOV_Y1;
  for (let i = 0; i < 56; i++) {
    const j = (i + 1) % 56;
    for (const [arr, flip] of [[outer, false], [inner, true]]) {
      // 内圈法线朝内
      const a0 = [arr[i][0], y0, arr[i][1]], a1 = [arr[j][0], y0, arr[j][1]];
      const b0 = [arr[i][0], y1, arr[i][1]], b1 = [arr[j][0], y1, arr[j][1]];
      const pts = flip ? [a0, b0, b1, a1] : [a0, a1, b1, b0];
      ringFaces.push(k.iso(pts[0], P).join(","));
    }
  }
  // 用两段描边画孔：外圈一圈 + 内圈一圈
  const loop = (arr, y) => arr.map((p, i) => (i ? "L" : "M") + k.iso([p[0], y, p[1]], P).join(" ")).join(" ") + "Z";
  return (
    `<path d="${loop(outer, MOV_Y1)}" fill="var(--anatomy-shade-3)" stroke="var(--anatomy-hi)" stroke-width="1.6" stroke-linejoin="round"/>` +
    `<path d="${loop(inner, MOV_Y1)}" fill="var(--anatomy-paper)" stroke="var(--anatomy-hi)" stroke-width="1.6" stroke-linejoin="round"/>` +
    `<path d="${loop(outer, MOV_Y1 - 3)}" fill="none" stroke="var(--anatomy-mid)" stroke-width="0.9"/>`
  );
};

// 凸轮（2）+ 凸轮轴（3）
const camPart = (theta) => {
  const ring = camRing(theta);
  return S(prism(ring, -CH_HALF + 0.6, CH_HALF - 0.6, P, { faceShade: 0 }), { tone: "hi" });
};
const camAxle = () => {
  const ring = [];
  for (let i = 0; i < 40; i++) {
    const a = (i / 40) * Math.PI * 2;
    ring.push([AXLE_R * Math.cos(a), AXLE_R * Math.sin(a)]);
  }
  const F = { o: [CAM.x, 0, CAM.z], a: [0, 1, 0], u: [1, 0, 0], v: [0, 0, 1] };
  const loop = (y) => ring.map(([u, v], i) => (i ? "L" : "M") + k.iso([CAM.x + u, y, CAM.z + v], P).join(" ")).join(" ") + "Z";
  return (
    `<path d="${loop(MOV_Y1 + 0.9)}" fill="var(--anatomy-shade-2)" stroke="var(--anatomy-hi)" stroke-width="1.5"/>` +
    `<path d="${loop(MOV_Y1 + 0.9)}" fill="none" stroke="var(--anatomy-top)" stroke-width="0.7" transform="translate(-1,-1)"/>`
  );
};

// 制动块（4）：固定在固定侧板上的摩擦片，凸轮把绳压向它
const frictionPad = () => S(prism(padRing(), FIX_Y1, FIX_Y1 + 2.6, P), { tone: "hi" });
const padRing = () => {
  const x0 = PAD.x - PAD.w / 2, x1 = PAD.x + PAD.w / 2, z0 = PAD.z - PAD.h / 2, z1 = PAD.z + PAD.h / 2, r = 4;
  const out = [];
  const corner = (cx, cz, a0) => { for (let i = 0; i <= 6; i++) { const a = a0 + (i / 6) * Math.PI / 2; out.push([cx + r * Math.cos(a), cz + r * Math.sin(a)]); } };
  corner(x1 - r, z0 + r, -Math.PI / 2);
  corner(x1 - r, z1 - r, 0);
  corner(x0 + r, z1 - r, Math.PI / 2);
  corner(x0 + r, z0 + r, Math.PI);
  return out;
};

// 手柄（5）：固定侧板上的长条形凸筋
const handleRib = () => {
  const x0 = HANDLE.x - HANDLE.w / 2, x1 = HANDLE.x + HANDLE.w / 2;
  const z0 = HANDLE.z - HANDLE.h / 2, z1 = HANDLE.z + HANDLE.h / 2, r = HANDLE.w / 2;
  const out = [];
  for (let i = 0; i <= 8; i++) { const a = -Math.PI / 2 + (i / 8) * Math.PI; out.push([x1 - r + r * Math.cos(a), z1 - r + r * Math.sin(a)]); }
  for (let i = 0; i <= 8; i++) { const a = Math.PI / 2 + (i / 8) * Math.PI; out.push([x0 + r + r * Math.cos(a), z0 + r + r * Math.sin(a)]); }
  return S(prism(out, FIX_Y0 - 4.6, FIX_Y0, P), { tone: "hi" });
};

// 主锁（扣在连接孔里）：一个细长的椭圆链环，穿过连接孔
const carabiner = () => {
  const cz = EYE.z - 0.5, w = 7.2, hh = 14.5;
  const pts = [];
  for (let i = 0; i < 56; i++) {
    const a = (i / 56) * Math.PI * 2;
    pts.push([w * Math.cos(a), 0, cz + hh * Math.sin(a)]);
  }
  const path = pts.map((p, i) => (i ? "L" : "M") + k.iso(p, P).map((v) => v.toFixed(2)).join(" ")).join(" ") + "Z";
  return `<path d="${path}" fill="none" stroke="var(--anatomy-hi)" stroke-width="6.4" stroke-linejoin="round"/>` +
    `<path d="${path}" fill="none" stroke="var(--anatomy-shade-1)" stroke-width="3.6" stroke-linejoin="round"/>` +
    `<path d="${path}" fill="none" stroke="var(--anatomy-top)" stroke-width="1.6" stroke-linejoin="round" transform="translate(-1.6,-1.6)"/>`;
};

// ------------------------------------------------------------------ 绳（粗描边，读得出来）
function ropePath(pts3) {
  return pts3.map((p, i) => (i ? "L" : "M") + k.iso(p, P).map((v) => v.toFixed(2)).join(" ")).join(" ");
}
const ropeSvg = (theta) => {
  const d = ropePath(ropeRoute(theta));
  return (
    `<g class="iso-solid">` +
    `<path d="${d}" fill="none" stroke="var(--anatomy-hi)" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>` +
    `<path d="${d}" fill="none" stroke="var(--anatomy-shade-1)" stroke-width="10.5" stroke-linecap="round" stroke-linejoin="round"/>` +
    `<path d="${d}" fill="none" stroke="var(--anatomy-top)" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round" transform="translate(-2.6,-2.6)"/>` +
    `</g>`
  );
};

// ------------------------------------------------------------------ 标注
const labels = [
  ["1", "移动侧板", [7, MOV_Y1, 44]],
  ["2", "凸轮", [CAM.x + 11, 0, CAM.z + 9]],
  ["3", "凸轮轴", [CAM.x + AXLE_R, MOV_Y1, CAM.z]],
  ["4", "制动块", [PAD.x, FIX_Y1 + 2, PAD.z - 4]],
  ["5", "手柄", [HANDLE.x, FIX_Y0 - 4, HANDLE.z + 14]],
  ["6", "固定侧板", [-26, FIX_Y0, -30]],
  ["7", "连接孔", [EYE.x - EYE.r * 0.75, MOV_Y1, EYE.z + EYE.r * 0.75]],
  ["8", "制动端绳索", [40, 0, 62]],
];
const labelSvg = () => {
  const items = labels
    .map(([num, name, pt3]) => ({ num, name, tp: k.iso(pt3, P) }))
    .sort((a, b) => a.tp[1] - b.tp[1]);
  // 交替分到左右两列，按目标 y 顺序堆叠 —— 这样连线基本不交叉
  const leftCol = [], rightCol = [];
  items.forEach((it, i) => (i % 2 === 0 ? leftCol : rightCol).push(it));
  const out = [];
  const draw = (col, side) => {
    const top = 132, gap = 30;
    col.forEach((it, i) => {
      const ly = top + i * gap;
      const lx = side === "R" ? WIDTH - 132 : 20;
      const anchorX = side === "R" ? lx + 6 : lx + 108;
      out.push(`<path d="M${anchorX} ${ly - 4} L${it.tp[0].toFixed(1)} ${it.tp[1].toFixed(1)}" fill="none" stroke="var(--anatomy-faint)" stroke-width="1" stroke-dasharray="3 3"/>`);
      out.push(`<circle cx="${it.tp[0].toFixed(1)}" cy="${it.tp[1].toFixed(1)}" r="2.6" fill="var(--anatomy-hi)"/>`);
      out.push(`<text x="${lx}" y="${ly}" font-family="var(--anatomy-mono)" font-size="12.5" fill="var(--anatomy-strong)">${it.num}</text>`);
      out.push(`<text x="${lx + 14}" y="${ly}" font-family="var(--anatomy-mono)" font-size="12.5" fill="var(--anatomy-text)">${it.name}</text>`);
    });
  };
  draw(leftCol, "L");
  draw(rightCol, "R");
  return out.join("");
};

// ------------------------------------------------------------------ 装配
const theta0 = 15;
const figBody =
  plateFixed() +
  plateMoving() +
  eyeHole() +
  frictionPad() +
  handleRib() +
  camPart(theta0) +
  camAxle() +
  carabiner() +
  ropeSvg(theta0) +
  labelSvg();

const fig = k.figureSvg({ width: WIDTH, height: HEIGHT, label: "Fig 1", body: figBody });

const live = `
const svg = document.querySelector("svg");
${camRing.toString()}
${ropeRoute.toString()}
${ropePath.toString()}
const P = ${JSON.stringify({ azimuth: P.azimuth, elevation: P.elevation, k: P.k, cx: P.cx, cy: P.cy, ox: P.ox, oy: P.oy })};
const CAM = ${JSON.stringify(CAM)};
const ropeG = svg.querySelector("g.iso-solid");
const camG = document.querySelector("[data-cam]");
const readout = document.querySelector("[data-readout]");
const slider = document.querySelector("input[type=range]");
let shown = ${theta0}, target = ${theta0};
function paint(th) {
  const d = ropePath(ropeRoute(th));
  ropeG.querySelectorAll("path").forEach((p, i) => {
    p.setAttribute("d", d);
    p.setAttribute("transform", i === 2 ? "translate(-2.6,-2.6)" : "");
  });
  if (readout) {
    const gap = (9.8 - 0.85 * Math.min(1, th / 22)).toFixed(2);
    readout.setAttribute("aria-valuenow", String(Math.round(th)));
    readout.setAttribute("aria-valuetext", "凸轮转角 " + th.toFixed(0) + " 度，夹紧处绳厚 " + gap + " mm");
    readout.textContent = "凸轮 " + th.toFixed(0) + "° · 夹紧处绳厚 " + gap + " mm · 制动端 250 N";
  }
  if (camG) camG.setAttribute("d", camRing(th * Math.PI / 180).map(([x, z], i) => (i ? "L" : "M") + (x * 0).toFixed(2)).join(""));
}
if (slider) {
  slider.addEventListener("input", () => { target = Number(slider.value); });
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let last = performance.now();
  const tick = (now) => {
    const dt = Math.min(0.05, (now - last) / 1000); last = now;
    shown += (target - shown) * (1 - Math.exp(-dt / 0.12));
    paint(shown);
    requestAnimationFrame(tick);
  };
  if (!reduce) requestAnimationFrame(tick);
}
`;

const plate = k.plateHtml({
  fig: "Fig 1",
  title: "GRIGRI · 受力状态",
  hint: "拖滑块改变制动端拉力",
  readout: "凸轮 15° · 夹紧处绳厚 8.9 mm · 制动端 250 N",
  body: fig,
  keys: [
    { mark: "raised", label: "移动侧板 / 固定侧板 夹住绳" },
    { mark: "lit", label: "凸轮：偏心，转起来把绳压向制动块" },
  ],
  caption:
    "GRIGRI 是凸轮辅助制动保护器（EN 15151-1 六类，没有防慌乱功能）。手握住制动端绳索，绳一受力就把凸轮带起来，" +
    "凸轮抬起的偏心面把绳压向制动块，绳被挤住；同时整个装置在主锁上转动，进一步收紧。所以制动端的手一松，它就滑 —— 它不是自动锁死的。",
});

writeFileSync(join(HERE, theme === "light" ? "grigri2-light.html" : "grigri2.html"),
  k.pageHtml({ title: "GRIGRI 受力状态", theme, body: plate, script: kitScript() + live }));

console.log("wrote", theme, "dev ring", DEV_RING.length, "rope pts", ropeRoute(theta0).length,
  "| parts", [plateFixed, plateMoving, eyeHole, frictionPad, handleRib, () => camPart(theta0), camAxle, carabiner, () => ropeSvg(theta0), labelSvg]
    .map((f) => { try { return f().length; } catch (e) { return "ERR:" + e.message.slice(0, 40); } }).join(","),
  "| fig", fig.length, "| body", figBody.length);
