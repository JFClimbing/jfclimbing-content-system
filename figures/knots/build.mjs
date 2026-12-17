// 绳结教学台 · 八字结 / 优胜美地布林结（anatomy kit）
//
// 坐标约定：KNOTS.points 用「屏幕作者空间」（600×300，x 向右、y 向下），
// 由反投影映射到板面坐标。板面尺寸固定，按绳形包围盒自动定标并居中。
// 渲染：绳身＝墨色带 + 白色斜刻纹（黑白色调），跨压处抬高重绘。
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SKILL = "C:/Users/JF/.dsh/skills/anatomy";
const k = await import(pathToFileURL(`${SKILL}/kit/iso-kit.mjs`).href);
const { kitScript } = await import(pathToFileURL(`${SKILL}/scripts/inline-kit.mjs`).href);

const WIDTH = 1060;
const HEIGHT = 700;

const AZ = 41;
const EL = 31;
const RAD = Math.PI / 180;
const sinA = Math.sin(AZ * RAD);
const cosA = Math.cos(AZ * RAD);
const sinE = Math.sin(EL * RAD);
const cosE = Math.cos(EL * RAD);
const INV = [
  [sinA, cosA / sinE],
  [-cosA, sinA / sinE],
];
const toBoard = (u, v) => [INV[0][0] * u + INV[0][1] * v, INV[1][0] * u + INV[1][1] * v];
const round1 = (v) => Math.round(v * 10) / 10;

const BOARD = { x: -280, y: -200, w: 560, d: 400, r: 20 };
const BOARD_Z = -16;
const BOARD_H = 16;
const ROPE_R = 4.9;
const ROPE_Z = ROPE_R;
const RISE = ROPE_R * 2.5;

// ---------------------------------------------------------------- 绳结数据
const KNOTS = {
  fig8: {
    file: "figure8",
    fig: "Fig 1",
    title: "八字结",
    plate: "八字结 · 打结台",
    steps: ["① 主绳先做一个圈", "② 绳尾绕过主绳", "③ 绳尾从圈里穿回", "④ 拉两端收紧", "⑤ 检查：尾端留够余量"],
    points: [
      [15, 120], [70, 120], [130, 120], [190, 119], [240, 118], [285, 120], [320, 126], [348, 134],
      [353, 112], [342, 88], [318, 68], [285, 56], [250, 55], [218, 66], [192, 86], [176, 112],
      [170, 140], [176, 168], [192, 192], [216, 210], [246, 218], [278, 216], [306, 205], [328, 187],
      [344, 166], [352, 150], [364, 148], [380, 152], [396, 160], [406, 158],
      [426, 142], [460, 128], [497, 132], [527, 153], [543, 184], [540, 210],
      [518, 240], [484, 256], [452, 253], [417, 231], [401, 206], [393, 184], [396, 170],
      [418, 150], [446, 128], [476, 108], [505, 90], [528, 76], [546, 68],
    ],
    crossings: [[7, 1], [12, 2], [25, 2], [28, 2]],
    keys: [
      { mark: "raised", label: "主绳：受力的一端（左侧夹持）" },
      { mark: "lit", label: "绳尾：手里操作的一端" },
      { mark: "dashed", label: "从别的绳段上方跨过（受力后咬紧）" },
    ],
    caption:
      "八字结：主绳上做一个圈，绳尾绕过主绳，再从圈里穿回，拉两端收紧。优点：结构对称、好检查，受力后不易松脱，是 FFME 官方推荐用于绑绳的结。缺点：受力后、绳湿或绳股不平行时很难解开，所以攀岩里只用它做「回穿八字结」的底子。图为打法示意，实打请跟教练现场示范。",
  },
  bowline: {
    file: "bowline",
    fig: "Fig 2",
    title: "优胜美地布林结",
    plate: "布林结 · 打结台",
    ring: [368, 100, 26],
    steps: ["① 主绳上做一个小圈", "② 绳尾穿过安全带环", "③ 绳尾从小圈穿出", "④ 绕到主绳后面", "⑤ 从小圈穿回", "⑥ 收尾加备份"],
    points: [
      [15, 152], [80, 152], [140, 152], [172, 152],
      [180, 134], [190, 116], [206, 102], [226, 96], [246, 102], [256, 118], [258, 134], [250, 148], [236, 156], [220, 158], [206, 154],
      [232, 152], [262, 150], [296, 146], [326, 140],
      [352, 134], [374, 126],
      [396, 118], [408, 104], [408, 88], [396, 78], [376, 74], [352, 78], [332, 88],
      [316, 98], [300, 106], [286, 112],
      [266, 100], [246, 86], [222, 78], [198, 78], [176, 86], [160, 100], [152, 116],
      [150, 132], [156, 148], [168, 158],
      [184, 166], [202, 168], [218, 164],
      [234, 158], [242, 168], [250, 158], [258, 168],
      [272, 164], [288, 158], [302, 152],
    ],
    crossings: [[18, 1], [23, 2], [31, 2], [42, 2]],    crossings: [[18, 1], [23, 2], [31, 2], [42, 2]],
    keys: [
      { mark: "raised", label: "主绳：从上方下来的一端" },
      { mark: "lit", label: "绳尾：手里穿绕的一端" },
      { mark: "dashed", label: "从别的绳段上方跨过（受力后咬紧）" },
    ],
    caption:
      "布林结＋优胜美地收尾：主绳上先做一个小圈，绳尾穿过安全带环，从小圈穿出、绕过主绳、再从小圈穿回；收尾时绳尾绕过绳圈再穿一次小圈，收紧。优点：比八字结好解得多（Petzl 官方对比），受力后仍能解开。缺点：结构不对称、错一步不容易看出来，所以官方要求布林结末尾必须加备份结；优胜美地收尾属通行做法，FFME/Petzl 官方没有条文。图为打法示意，实打请跟教练现场示范。",
  },
};

// ---------------------------------------------------------------- 布局
function layout(def) {
  const raw = def.points.map(([u, v]) => toBoard(u, v));
  const xs = raw.map((p) => p[0]);
  const ys = raw.map((p) => p[1]);
  const minX = Math.min(...xs);
  const maxX = Math.max(...xs);
  const minY = Math.min(...ys);
  const maxY = Math.max(...ys);
  const margin = 34;
  const s = Math.min((BOARD.w - margin * 2) / (maxX - minX), (BOARD.d - margin * 2) / (maxY - minY));
  const cx = (minX + maxX) / 2;
  const cy = (minY + maxY) / 2;
  const pts = raw.map(([x, y]) => [round1((x - cx) * s), round1((y - cy) * s)]);
  let ring = null;
  if (def.ring) {
    const [rx, ry, rr] = def.ring;
    ring = [round1((toBoard(rx, ry)[0] - cx) * s), round1((toBoard(rx, ry)[1] - cy) * s), round1(rr * s)];
  }
  return { pts, ring };
}

function projection(ring) {
  const corners = [...k.boxCorners(BOARD, BOARD_Z - 14, 30)];
  if (ring) corners.push([ring[0], ring[1], 7]);
  return k.fitProjection(corners, WIDTH, HEIGHT, { pad: 18, headroom: 4, azimuth: AZ, elevation: EL });
}

// ---------------------------------------------------------------- 生成
const RAIL_Y = 170;
const railXs = (count) => Array.from({ length: count }, (_, i) => -150 + (i * 300) / (count - 1));

const EXTRA_CSS = `
.iso{--rope-ink:#d8d8d8;--rope-hatch:#141416;--rope-shadow:#000000}
.iso[data-theme="light"]{--rope-ink:#1b1b1d;--rope-hatch:#f7f7f3;--rope-shadow:#000000}
`;

for (const theme of ["dark", "light"]) {
  for (const [key, def] of Object.entries(KNOTS)) {
    const L = layout(def);
    const P = projection(L.ring);
    const parts = [];
    parts.push(boardSvg(P));
    parts.push(clampSvg(P, L.pts[0]));
    if (L.ring) parts.push(ringSvg(P, L.ring));
    parts.push(railSvg(P, def.steps.length));
    parts.push(nameplateSvg(P, def.plate));
    parts.push(`<g data-part="pointer"></g>`);
    parts.push(`<g data-part="rope"></g>`);
    const svg = k.figureSvg({
      width: WIDTH,
      height: HEIGHT,
      label: `${def.title}在打结台上的分步示意：绳子按打法顺序逐步铺出，台面上的拨杆与编号表示当前步骤。`,
      body: parts.join(""),
    });
    const card = k.plateHtml({
      fig: def.fig,
      title: def.title,
      hint: "擦洗换步 · 空格暂停 · ← → 逐步",
      readout: def.steps[0] + "  ·  1/" + def.steps.length,
      keys: def.keys,
      caption: def.caption,
      body: `<div class="iso-stage" tabindex="0" role="slider" aria-label="${def.title}打结步骤：← → 换步，空格暂停，左右擦洗" aria-valuemin="1" aria-valuemax="${def.steps.length}">${svg}</div>`,
    });
    const script = kitScript() + "\n" + liveScript(def, L, P);
    const html = k.pageHtml({ title: def.title, theme, body: card, script, width: 1120 }).replace("</style>", EXTRA_CSS + "</style>");
    const file = join(HERE, theme === "light" ? `${def.file}-light.html` : `${def.file}.html`);
    writeFileSync(file, html);
    console.log(`wrote ${file} (${html.length} B)`);
  }
}

// ---------------------------------------------------------------- 台面

function boardSvg(P) {
  const out = [];
  out.push(k.solidSvg(k.slabOf(BOARD, BOARD_Z, BOARD_H, P, 18, 2.6), { tone: "mid", halo: true }));
  out.push(k.lineSvg(k.planOutline(k.insetPlan(BOARD, 7), 0, P, 18), { tone: "lo" }));
  out.push(k.lineSvg(k.planOutline(k.insetPlan(BOARD, 14), 0, P, 18), { tone: "faint" }));
  for (const [x, y] of k.corners(BOARD, 26)) {
    out.push(k.solidSvg(k.cylinder(x, y, 15, BOARD_Z - 14, 12, P, 26), { tone: "mid" }));
    out.push(k.lineSvg(k.knurl(x, y, 15, BOARD_Z - 13, BOARD_Z - 3, 28, P), { tone: "lo" }));
  }
  out.push(k.dotsSvg(k.dotGrid(BOARD.x + 26, BOARD.y + 26, 15, 11, 36, 0, P), { size: 0.42, tone: "faint" }));
  for (const [x, y] of k.corners(BOARD, 22)) {
    out.push(k.lineSvg(k.ring(x, y, 2.8, 0, P, 14), { tone: "lo" }));
    out.push(k.dotsSvg([k.iso([x, y, 0], P)], { size: 0.55, tone: "lo" }));
  }
  return out.join("");
}

function clampSvg(P, [fx, fy]) {
  const plan = { x: BOARD.x + 18, y: fy - 36, w: 64, d: 72, r: 6 };
  const out = [];
  out.push(k.solidSvg(k.slabOf(plan, 0, 13, P, 6, 1), { tone: "mid" }));
  out.push(k.solidSvg(k.slabOf(k.insetPlan(plan, 5), 13, 8, P, 5, 0.8), { tone: "hi", lit: true }));
  out.push(k.lineSvg(k.lineOnTop([plan.x + 9, plan.y + 36], [plan.x + plan.w - 9, plan.y + 36], 21, P), { tone: "faint" }));
  for (const sx of [plan.x + 16, plan.x + plan.w - 16]) {
    out.push(k.solidSvg(k.cylinder(sx, plan.y + 14, 5.6, 21, 5, P, 24), { tone: "mid" }));
    out.push(k.lineSvg(k.knurl(sx, plan.y + 14, 5.6, 21, 26, 30, P), { tone: "lo" }));
    out.push(k.lineSvg(k.ring(sx, plan.y + 14, 5.6, 26, P, 24), { tone: "hi" }));
  }
  const jaw = { x: plan.x + plan.w - 8, y: fy - 16, w: 28, d: 32, r: 4 };
  out.push(k.solidSvg(k.slabOf(jaw, 0, 9, P, 5, 0.8), { tone: "hi", lit: true }));
  out.push(k.lineSvg(k.lineOnTop([jaw.x + 4, fy], [jaw.x + jaw.w - 4, fy], 9, P), { tone: "lo" }));
  return out.join("");
}

function ringSvg(P, [rx, ry, rr]) {
  const out = [];
  out.push(k.solidSvg(k.cylinder(rx, ry, rr + 8, 0, 4, P, 48, 1.2), { tone: "mid" }));
  out.push(k.lineSvg(k.ring(rx, ry, rr + 8, 4, P, 48), { tone: "lo" }));
  out.push(k.lineSvg(k.ring(rx, ry, rr + 3, 4, P, 48), { tone: "faint" }));
  for (const a of [0.8, 2.4, 4.0, 5.6]) {
    const px = rx + Math.cos(a) * (rr + 5.5);
    const py = ry + Math.sin(a) * (rr + 5.5);
    out.push(k.solidSvg(k.cylinder(px, py, 2.6, 4, 3, P, 16), { tone: "hi", lit: true }));
  }
  return out.join("");
}

function railSvg(P, count) {
  const xs = railXs(count);
  const rail = { x: -186, y: RAIL_Y - 7, w: 372, d: 14, r: 7 };
  const out = [];
  out.push(k.solidSvg(k.slabOf(rail, 0, 4, P, 4, 0.5), { tone: "mid" }));
  out.push(k.lineSvg(k.lineOnTop([rail.x + 6, RAIL_Y], [rail.x + rail.w - 6, RAIL_Y], 4.2, P), { tone: "faint" }));
  xs.forEach((x, i) => {
    out.push(k.solidSvg(k.cylinder(x, RAIL_Y, 7.4, 4, 10, P, 26), { tone: "mid" }));
    out.push(k.lineSvg(k.knurl(x, RAIL_Y, 7.4, 4.8, 13.4, 26, P), { tone: "lo" }));
    out.push(k.lineSvg(k.ring(x, RAIL_Y, 7.4, 14, P, 26), { tone: "hi" }));
    out.push(k.faceTextSvg(k.topMatrix([x, RAIL_Y + 24], 0.6, P, "x"), String(i + 1), { size: 6.4, tone: "lo", anchor: "middle" }));
  });
  return out.join("");
}

function nameplateSvg(P, text) {
  const plan = { x: BOARD.x + 18, y: BOARD.y + 16, w: 220, d: 30, r: 5 };
  const out = [];
  out.push(k.solidSvg(k.slabOf(plan, 0, 1.2, P, 4, 0.3), { tone: "faint" }));
  out.push(k.lineSvg(k.planOutline(k.insetPlan(plan, 3), 1.2, P, 4), { tone: "faint" }));
  out.push(k.faceTextSvg(k.topMatrix([plan.x + 12, plan.y + 20], 1.4, P, "x"), text, { size: 6, tone: "lo", anchor: "start" }));
  return out.join("");
}

// ---------------------------------------------------------------- 交互脚本
function liveScript(def, L, P) {
  const railXsJson = JSON.stringify(railXs(def.steps.length));
  return `
const P = ${JSON.stringify(P)};
const STEPS = ${JSON.stringify(def.steps)};
const PTS = ${JSON.stringify(L.pts)};
const CROSS = ${JSON.stringify(def.crossings)};
const STUDS = ${railXsJson};
const ROPE_R = ${ROPE_R};
const RISE = ${RISE};
const ROPE_Z = ${ROPE_Z};
const LIGHT = [-0.55, -0.83];

const stage = document.querySelector(".iso-stage");
const svg = stage.querySelector("svg");
const ropeGroup = svg.querySelector('[data-part="rope"]');
const pointerGroup = svg.querySelector('[data-part="pointer"]');
const readout = document.querySelector("[data-readout]");
const still = matchMedia("(prefers-reduced-motion: reduce)");

const catmull = (pts, per) => {
  const out = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
    for (let s = 0; s < per; s++) {
      const t = s / per, t2 = t * t, t3 = t2 * t;
      out.push([
        0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
        0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3),
      ]);
    }
  }
  out.push(pts[pts.length - 1]);
  return out;
};
const resample = (pts, n) => {
  const seg = [0];
  for (let i = 1; i < pts.length; i++) seg.push(seg[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const total = seg[seg.length - 1] || 1;
  const out = [];
  let j = 0;
  for (let i = 0; i < n; i++) {
    const d = (i / (n - 1)) * total;
    while (j < seg.length - 2 && seg[j + 1] < d) j++;
    const t = (d - seg[j]) / ((seg[j + 1] - seg[j]) || 1);
    out.push([pts[j][0] + (pts[j + 1][0] - pts[j][0]) * t, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * t]);
  }
  return out;
};
const DENSE = resample(catmull(PTS, 16), 640);
const N = DENSE.length;
const H = new Array(N).fill(0);
for (const pair of CROSS) {
  const at = pair[0], span = pair[1];
  const center = Math.round((at / (PTS.length - 1)) * (N - 1));
  const half = Math.max(3, Math.round((span / (PTS.length - 1)) * (N - 1)));
  for (let i = Math.max(0, center - half); i <= Math.min(N - 1, center + half); i++) H[i] = 1;
}
const HS = H.slice();
for (let pass = 0; pass < 4; pass++) {
  const next = HS.slice();
  for (let i = 1; i < N - 1; i++) next[i] = (HS[i - 1] + HS[i] * 2 + HS[i + 1]) / 4;
  for (let i = 1; i < N - 1; i++) HS[i] = next[i];
}

const K = ${JSON.stringify(k.cameraOf(P).k)};
const RW = ROPE_R * 2 * K;

const project = (i) => {
  const xy = DENSE[i];
  return iso([xy[0], xy[1], ROPE_Z + HS[i] * RISE], P);
};
const polyD = (pts, closed) => pts.map((pt, i) => (i ? "L" : "M") + pt[0].toFixed(1) + " " + pt[1].toFixed(1)).join("") + (closed ? "Z" : "");
const unit = (a, b) => {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const len = Math.hypot(dx, dy) || 1;
  return [dx / len, dy / len];
};
const perp = (pts, off) => pts.map((p, i) => {
  const a = pts[Math.max(0, i - 2)], b = pts[Math.min(pts.length - 1, i + 2)];
  const [tx, ty] = unit(a, b);
  let nx = -ty, ny = tx;
  if (nx * LIGHT[0] + ny * LIGHT[1] > 0) { nx = -nx; ny = -ny; }
  return [p[0] + nx * off, p[1] + ny * off];
});

const ticksFor = (pts) => {
  const out = [];
  const gap = RW * 0.92;
  let walked = gap * 0.5;
  for (let i = 1; i < pts.length - 1; i++) {
    walked += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    if (walked < gap) continue;
    walked = 0;
    const [tx, ty] = unit(pts[Math.max(0, i - 3)], pts[Math.min(pts.length - 1, i + 3)]);
    const nx = -ty, ny = tx;
    const skew = 0.34 * RW;
    out.push([
      [pts[i][0] - nx * RW * 0.44 - tx * skew, pts[i][1] - ny * RW * 0.44 - ty * skew],
      [pts[i][0] + nx * RW * 0.44 + tx * skew, pts[i][1] + ny * RW * 0.44 + ty * skew],
    ]);
  }
  return out;
};

function ropeSvg(pts) {
  const body = polyD(pts, false);
  const hatch = ticksFor(pts).map(([a, b]) => "M" + a[0].toFixed(1) + " " + a[1].toFixed(1) + "L" + b[0].toFixed(1) + " " + b[1].toFixed(1)).join("");
  const shine = polyD(perp(pts, -RW * 0.27), false);
  const shadow = polyD(pts, false);
  const w = RW.toFixed(2);
  return [
    '<path d="' + shadow + '" fill="none" stroke="var(--rope-shadow)" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round" opacity="0.18" transform="translate(' + (RW * 0.05).toFixed(1) + ',' + (RW * 0.2).toFixed(1) + ')"/>',
    '<path d="' + body + '" fill="none" stroke="var(--rope-ink)" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round"/>',
    '<path d="' + hatch + '" fill="none" stroke="var(--rope-hatch)" stroke-width="' + (RW * 0.062).toFixed(2) + '" stroke-linecap="round" opacity="0.82"/>',
    '<path d="' + shine + '" fill="none" stroke="var(--rope-hatch)" stroke-width="' + (RW * 0.05).toFixed(2) + '" stroke-linecap="round" opacity="0.30"/>',
  ].join("");
}

function whipping(pts) {
  const n = pts.length;
  if (n < 10) return "";
  const tip = pts[n - 1];
  const [tx, ty] = unit(pts[Math.max(0, n - 9)], tip);
  const nx = -ty, ny = tx;
  const len = RW * 1.8;
  const base = [tip[0] - tx * len, tip[1] - ty * len];
  const half = RW * 0.56;
  const quad = [
    [base[0] - nx * half, base[1] - ny * half],
    [base[0] + nx * half, base[1] + ny * half],
    [tip[0] + nx * half * 0.86, tip[1] + ny * half * 0.86],
    [tip[0] - nx * half * 0.86, tip[1] - ny * half * 0.86],
  ];
  const bands = [];
  for (let i = 1; i <= 5; i++) {
    const t = i / 6;
    const cx = base[0] + (tip[0] - base[0]) * t;
    const cy = base[1] + (tip[1] - base[1]) * t;
    bands.push("M" + (cx - nx * half * 0.9).toFixed(1) + " " + (cy - ny * half * 0.9).toFixed(1) + "L" + (cx + nx * half * 0.9).toFixed(1) + " " + (cy + ny * half * 0.9).toFixed(1));
  }
  return '<path d="' + polyD(quad, true) + '" fill="var(--rope-ink)"/>' +
    '<path d="' + bands.join("") + '" fill="none" stroke="var(--rope-hatch)" stroke-width="' + (RW * 0.075).toFixed(2) + '" opacity="0.72"/>';
}

function overRuns(pts) {
  const runs = [];
  let start = -1;
  for (let i = 0; i < pts.length; i++) {
    const over = HS[i] > 0.5;
    if (over && start < 0) start = i;
    if ((!over || i === pts.length - 1) && start >= 0) {
      runs.push([Math.max(0, start - 5), Math.min(pts.length - 1, i + 1)]);
      start = -1;
    }
  }
  return runs;
}

function draw(reveal) {
  const upto = Math.max(1, Math.round(reveal * (N - 1)));
  const pts = [];
  for (let i = 0; i <= upto; i++) pts.push(project(i));
  let html = ropeSvg(pts);
  for (const run of overRuns(pts)) {
    if (run[1] - run[0] > 4) html += ropeSvg(pts.slice(run[0], run[1] + 1));
  }
  html += whipping(pts);
  ropeGroup.innerHTML = html;
}

const PHASE = 1 / STEPS.length;
const MOVE = STEPS.map((_, i) => 1.1 + PHASE * 2.6);
const HOLD = 1.7;
const LEAD = 0.6;
const timeline = [];
let clock = LEAD;
STEPS.forEach((_, i) => {
  timeline.push({ from: clock, to: clock + MOVE[i], at0: i * PHASE, at1: (i + 1) * PHASE });
  clock += MOVE[i] + HOLD;
});
const DURATION = clock + 2.4;
const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const revealAt = (t) => {
  if (t <= LEAD) return 0;
  for (const seg of timeline) {
    if (t < seg.from) return seg.at0;
    if (t < seg.to) return seg.at0 + (seg.at1 - seg.at0) * ease((t - seg.from) / (seg.to - seg.from));
    if (t < seg.to + HOLD) return seg.at1;
  }
  return 1;
};
const stepAt = (t) => {
  let index = 0;
  for (let i = 0; i < timeline.length; i++) if (t >= timeline[i].from) index = i;
  return index;
};
const clampV = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
let time = 0;
let playing = !still.matches;
let visible = false;
let frame = 0;
let last = 0;
let idle = 0;

function label(index) {
  const text = STEPS[index] + "  ·  " + (index + 1) + "/" + STEPS.length;
  if (readout.textContent !== text) readout.textContent = text;
  stage.setAttribute("aria-valuenow", String(index + 1));
  stage.setAttribute("aria-valuetext", text);
  pointerGroup.setAttribute("transform", translateAlong(P, [STUDS[Math.min(index, STUDS.length - 1)], 0, 0]));
}
function tick(now) {
  const dt = last ? Math.min((now - last) / 1000, 1 / 20) : 1 / 60;
  last = now;
  if (playing) {
    time += dt;
    if (time > DURATION) time = LEAD + 0.01;
  }
  draw(revealAt(time));
  label(stepAt(time));
  frame = visible && playing ? requestAnimationFrame(tick) : 0;
}
function run() {
  if (!visible) return;
  last = 0;
  if (!frame) frame = requestAnimationFrame(tick);
}
new IntersectionObserver((entries) => {
  visible = entries[entries.length - 1].isIntersecting;
  if (visible) run();
}, { rootMargin: "120px 0px" }).observe(stage);

function seek(clientX) {
  const box = svg.getBoundingClientRect();
  playing = false;
  clearTimeout(idle);
  idle = setTimeout(() => { playing = true; }, 4500);
  time = clampV((clientX - box.left) / box.width, 0, 1) * DURATION;
  draw(revealAt(time));
  label(stepAt(time));
  run();
}
stage.addEventListener("pointermove", (event) => seek(event.clientX));
stage.addEventListener("pointerdown", (event) => {
  seek(event.clientX);
  stage.focus({ preventScroll: true });
});
stage.addEventListener("keydown", (event) => {
  const here = stepAt(time);
  let target = null;
  if (event.key === "ArrowRight" || event.key === "ArrowDown") target = Math.min(timeline.length - 1, here + 1);
  if (event.key === "ArrowLeft" || event.key === "ArrowUp") target = Math.max(0, here - 1);
  if (event.key === "Home") target = 0;
  if (event.key === "End") target = timeline.length - 1;
  if (event.key === " ") {
    playing = !playing;
    event.preventDefault();
    run();
    return;
  }
  if (target === null) return;
  event.preventDefault();
  playing = false;
  clearTimeout(idle);
  time = (timeline[target].from + timeline[target].to) / 2;
  draw(revealAt(time));
  label(stepAt(time));
  run();
});
window.__knot = {
  duration: DURATION,
  setTime(value) {
    playing = false;
    time = clampV(value, 0, DURATION);
    draw(revealAt(time));
    label(stepAt(time));
  },
};
draw(revealAt(0));
label(0);
`;
}
