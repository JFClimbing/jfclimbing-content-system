// 太空空间站 · 等轴测图（极简手写 iso 渲染器，无机依赖）
// 世界单位 ≈ 1 m；x 沿桁架，y 横向，z 向上
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));

// ---------- 投影（2:1 等轴测） ----------
const K = 0.866, CY = 0.5;
const S = 13.6, OX = 1150, OY = 780;
const P = ([x, y, z]) => [OX + (x - y) * K * S, OY + ((x + y) * CY - z) * S];
const depth = ([x, y, z]) => x + y + z;

// ---------- 调色 ----------
const C = {
  bg0: "#090b0f", bg1: "#12161d",
  lo: "#1b2027", mid: "#2c333d", hi: "#3f4a57", lit: "#dfe9f5",
  gold: "#c9a227", cell: "#13213a", cell2: "#2f6bb2",
  earth: "#132a39", earth2: "#1b4055", atmos: "#3d8095",
  ink: "#080a0d", glass: "#4d7590",
};

const out = [];
const poly = (pts, fill, opacity = 1, stroke = null, sw = 0.7) => {
  const d = "M" + pts.map((p) => { const q = P(p); return `${q[0].toFixed(2)} ${q[1].toFixed(2)}`; }).join(" L") + " Z";
  out.push(`<path d="${d}" fill="${fill}"${opacity !== 1 ? ` fill-opacity="${opacity}"` : ""}${stroke ? ` stroke="${stroke}" stroke-width="${sw}"` : ""}/>`);
};
const line = (a, b, stroke, w = 0.8, opacity = 1, dash = null) => {
  const p = P(a), q = P(b);
  out.push(`<line x1="${p[0].toFixed(2)}" y1="${p[1].toFixed(2)}" x2="${q[0].toFixed(2)}" y2="${q[1].toFixed(2)}" stroke="${stroke}" stroke-width="${w}" stroke-opacity="${opacity}"${dash ? ` stroke-dasharray="${dash}"` : ""}/>`);
};
const dot = ([x, y, z], r, fill, opacity = 1) => {
  const p = P([x, y, z]);
  out.push(`<circle cx="${p[0].toFixed(2)}" cy="${p[1].toFixed(2)}" r="${r}" fill="${fill}" fill-opacity="${opacity}"/>`);
};
const rings = (cx, cy, cz, n, rad, fill, opacity) => {
  const p = P([cx, cy, cz]);
  out.push(`<circle cx="${p[0].toFixed(2)}" cy="${p[1].toFixed(2)}" r="${(rad * S).toFixed(2)}" fill="${fill}" fill-opacity="${opacity}" stroke="${C.lit}" stroke-opacity="0.35" stroke-width="1.2"/>`);
};

// 沿某轴的棱柱（0=x,1=y,2=z），只画朝向观察者的面
function prism(c, axis, len, r, sides, tones) {
  const [cx, cy, cz] = c, half = len / 2;
  const ring = (t) => Array.from({ length: sides }, (_, i) => {
    const a = (i / sides) * Math.PI * 2 + Math.PI / sides, co = Math.cos(a) * r, si = Math.sin(a) * r;
    if (axis === 0) return [cx + t, cy + co, cz + si];
    if (axis === 1) return [cx + co, cy + t, cz + si];
    return [cx + co, cy + si, cz + t];
  });
  const A = ring(-half), B = ring(half);
  const faces = [];
  for (let i = 0; i < sides; i++) {
    const j = (i + 1) % sides;
    const m = A[i].map((v, k) => (v + A[j][k]) / 2);
    const base = axis === 0 ? [cx - half, cy, cz] : axis === 1 ? [cx, cy - half, cz] : [cx, cy, cz - half];
    const n = [m[0] - base[0], m[1] - base[1], m[2] - base[2]];
    if (n[0] + n[1] + n[2] <= 0) continue;
    faces.push({ d: depth(m), draw: () => poly([A[i], A[j], B[j], B[i]], tones.side) });
  }
  const capC = axis === 0 ? [cx + half, cy, cz] : axis === 1 ? [cx, cy + half, cz] : [cx, cy, cz + half];
  faces.push({ d: depth(capC) + 500, draw: () => poly(B, tones.cap) });
  faces.sort((a, b) => a.d - b.d).forEach((f) => f.draw());
  for (let i = 0; i < sides; i += 3) line(A[i], B[i], C.ink, 0.5, 0.28);
}

function box(c, size, tones, { top = true } = {}) {
  const [x, y, z] = c, [w, d, h] = size;
  const x0 = x - w / 2, x1 = x + w / 2, y0 = y - d / 2, y1 = y + d / 2, z0 = z - h / 2, z1 = z + h / 2;
  poly([[x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1]], tones.x ?? tones.side);
  poly([[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], tones.y ?? tones.side);
  if (top) poly([[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], tones.top ?? tones.cap);
}

function sphere(c, r, tone, hiTone) {
  const p = P(c);
  out.push(`<circle cx="${p[0].toFixed(2)}" cy="${p[1].toFixed(2)}" r="${(r * S).toFixed(2)}" fill="${tone}"/>`);
  out.push(`<circle cx="${(p[0] - r * S * 0.28).toFixed(2)}" cy="${(p[1] - r * S * 0.3).toFixed(2)}" r="${(r * S * 0.62).toFixed(2)}" fill="${hiTone}" fill-opacity="0.55"/>`);
}

// ---------- 背景 ----------
function drawEarth() {
  const cx = 2260, cy = 1900, r = 940;
  out.push(`<circle cx="${cx}" cy="${cy}" r="${r + 30}" fill="${C.atmos}" fill-opacity="0.08"/>`);
  out.push(`<circle cx="${cx}" cy="${cy}" r="${r + 14}" fill="${C.atmos}" fill-opacity="0.14"/>`);
  out.push(`<circle cx="${cx}" cy="${cy}" r="${r}" fill="${C.earth}"/>`);
  out.push(`<circle cx="${cx - 150}" cy="${cy - 80}" r="${r - 110}" fill="${C.earth2}" fill-opacity="0.5"/>`);
  for (let i = 0; i < 6; i++)
    out.push(`<ellipse cx="${cx - 420 + i * 150}" cy="${cy - 330 + i * 46}" rx="${180 - i * 14}" ry="${24 - i * 2}" fill="#cfe4ee" fill-opacity="0.07"/>`);
}

function drawStars() {
  let seed = 20261125;
  const rnd = () => ((seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);
  for (let i = 0; i < 240; i++) {
    const x = rnd() * 2400, y = rnd() * 1600, r = 0.4 + rnd() * 1.0;
    out.push(`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(2)}" fill="#dfe7f0" fill-opacity="${(0.10 + rnd() * 0.45).toFixed(2)}"/>`);
  }
}

// ---------- 站体 ----------
function drawTruss() {
  const L = 42;
  box([0, 0, 0], [L, 3.2, 3.2], { x: C.mid, y: C.lo, top: C.hi });
  for (let x = -L / 2 + 2; x <= L / 2 - 2; x += 4) {
    line([x, -1.65, 1.7], [x + 4, 1.65, 1.7], C.lit, 0.9, 0.32);
    line([x, -1.65, -1.7], [x + 4, 1.65, -1.7], C.lit, 0.9, 0.2);
    line([x, 1.7, -1.6], [x, 1.7, 1.6], C.lit, 0.75, 0.22);
  }
  for (let x = -L / 2; x <= L / 2; x += 4) line([x, -1.7, 1.7], [x, 1.7, 1.7], C.lit, 0.7, 0.16);
  [-L / 2, L / 2].forEach((x) => {
    box([x, 0, 0], [1.8, 4.4, 4.4], { x: C.gold, y: C.mid, top: C.hi });
    dot([x, 0, 2.4], 0.9, C.lit, 0.5);
  });
}

function drawModules() {
  // 沿 y 展开的舱段，避免在屏幕上互相遮挡
  const mods = [
    { y: -15, r: 3.5, len: 13, tone: C.mid },
    { y: 15, r: 3.3, len: 12, tone: C.mid },
  ];
  mods.forEach((m) => {
    prism([0, m.y, 0], 1, m.len, m.r, 16, { side: m.tone, cap: C.hi });
    // 加强环
    [-m.len / 2 + 1.3, m.len / 2 - 1.3].forEach((t) => {
      for (let i = 0; i < 16; i++) {
        const a0 = (i / 16) * Math.PI * 2, a1 = ((i + 1) / 16) * Math.PI * 2;
        line([Math.cos(a0) * (m.r + 0.2), m.y + t, Math.sin(a0) * (m.r + 0.2)],
             [Math.cos(a1) * (m.r + 0.2), m.y + t, Math.sin(a1) * (m.r + 0.2)], C.lit, 0.7, 0.2);
      }
    });
    // 舷窗 + 舱外设备
    dot([Math.cos(0.5) * m.r * 0.92, m.y + m.len / 2 - 3.2, Math.sin(0.5) * m.r * 0.92 + 0.4], 2.0, C.glass, 0.9);
    dot([Math.cos(0.5) * m.r * 0.92, m.y + m.len / 2 - 3.2, Math.sin(0.5) * m.r * 0.92 + 0.4], 1.1, "#e6f4ff", 0.6);
    box([0, m.y - 2.5, m.r + 0.7], [2.2, 2.2, 1.2], { x: C.mid, y: C.lo, top: C.hi });
    box([0, m.y + 3.0, m.r + 0.7], [2.6, 1.6, 1.0], { x: C.mid, y: C.lo, top: C.hi });
  });
  // 中心节点球 + 朝 +x 的实验舱
  sphere([0, 0, 0], 4.3, C.hi, "#5b6a7b");
  prism([7.5, 0, 0], 0, 11, 3.0, 14, { side: C.mid, cap: C.hi });
  prism([13.6, 0, 0], 0, 2.6, 2.2, 12, { side: C.lo, cap: C.mid });
  prism([15.4, 0, 0], 0, 1.4, 1.7, 12, { side: C.mid, cap: C.hi });
  // 节点上的小窗
  [0.6, 2.2, 3.7].forEach((a) => dot([Math.cos(a) * 4.2, Math.sin(a) * 4.2, 0.6], 1.3, C.glass, 0.75));
}

function drawWings() {
  // 四片太阳翼：桁架 ±x 两端，各向 ±y 伸出
  [-1, 1].forEach((sx) => {
    const x0 = sx * 20;
    [-1, 1].forEach((sy) => {
      const yc = sy * 22.5, w = 30, d = 11, fx = x0 + 0.75;
      // 桅杆：从桁架端延伸到板中心
      prism([x0, sy * 11, 0], 1, 22, 1.05, 8, { side: C.hi, cap: C.mid });
      box([x0, sy * 20.2, 0], [3.0, 2.6, 2.8], { x: C.mid, y: C.lo, top: C.hi });
      for (let t = 0; t <= 5; t += 1.6) dot([x0, sy * (3.4 + t * 3.4), 1.15], 0.45, C.lit, 0.4);
      // 桅杆外露段（画在板前面，读得出"板挂在杆上"）
      line([x0, sy * 2.0, 0.9], [x0, sy * 22.5, 0.9], "#04060a", 6.4, 0.85);
      line([x0, sy * 2.0, 0.9], [x0, sy * 22.5, 0.9], C.hi, 3.4);
      line([x0, sy * 2.0, 1.15], [x0, sy * 22.5, 1.15], C.lit, 1.0, 0.28);
      // 板体
      box([x0, yc, 0], [1.5, w, d], { x: C.cell, y: C.lo, top: C.lo });
      poly([[fx, yc - w / 2 + 0.7, -d / 2 + 0.7], [fx, yc + w / 2 - 0.7, -d / 2 + 0.7],
            [fx, yc + w / 2 - 0.7, d / 2 - 0.7], [fx, yc - w / 2 + 0.7, d / 2 - 0.7]], C.cell, 0.96);
      // 电池栅格
      for (let t = -w / 2 + 1.6; t <= w / 2 - 1.6; t += 1.9)
        line([fx + 0.02, yc + t, -d / 2 + 0.9], [fx + 0.02, yc + t, d / 2 - 0.9], C.cell2, 0.45, 0.5);
      for (let t = -d / 2 + 1.5; t <= d / 2 - 1.5; t += 1.9)
        line([fx + 0.02, yc - w / 2 + 0.9, t], [fx + 0.02, yc + w / 2 - 0.9, t], C.cell2, 0.45, 0.5);
      // 斜向高光
      poly([[fx + 0.03, yc - w / 2 + 3, d / 2 - 1.4], [fx + 0.03, yc - w / 2 + 11, -d / 2 + 1.4],
            [fx + 0.03, yc - w / 2 + 14, -d / 2 + 1.4], [fx + 0.03, yc - w / 2 + 6, d / 2 - 1.4]], "#9cc3ea", 0.06);
      // 金框 + 分片缝
      const fr = [[fx + 0.05, yc - w / 2, -d / 2], [fx + 0.05, yc + w / 2, -d / 2],
                  [fx + 0.05, yc + w / 2, d / 2], [fx + 0.05, yc - w / 2, d / 2]];
      for (let i = 0; i < 4; i++) line(fr[i], fr[(i + 1) % 4], C.gold, 1.1, 0.9);
      for (let i = 1; i < 4; i++)
        line([fx + 0.06, yc - w / 2, -d / 2 + (d * i) / 4], [fx + 0.06, yc + w / 2, -d / 2 + (d * i) / 4], C.gold, 0.7, 0.55);
      // 电池片分组横线（沿板长方向）
      for (let i = 1; i < 6; i++)
        line([fx + 0.07, yc - w / 2, -d / 2 + (d * i) / 6], [fx + 0.07, yc + w / 2, -d / 2 + (d * i) / 6], "#0b1526", 1.0, 0.5);
    });
  });
}

function drawRadiators() {
  [-1, 1].forEach((s) => {
    const x = s * 9.0;
    box([x, 0, -7.2], [5.2, 9.0, 0.7], { x: C.lo, y: C.lo, top: C.hi });
    line([x, -4.4, -2.4], [x, -4.4, -7.0], C.hi, 1.5);
    line([x, 4.4, -2.4], [x, 4.4, -7.0], C.hi, 1.5);
    for (let t = -2.8; t <= 2.8; t += 1.4) line([x + t, -4.8, -6.9], [x + t, 4.8, -6.9], C.lit, 0.5, 0.24);
  });
}

function drawArm() {
  const A = [2.0, 0.0, 4.4], B = [-3.2, -5.0, 9.2], Cc = [-9.4, -3.2, 5.2];
  const tube = (a, b, w) => { line(a, b, "#05070a", w + 5.2, 0.92); line(a, b, C.mid, w + 2.6); line(a, b, C.lit, 1.2, 0.3); };
  tube(A, B, 4.2); tube(B, Cc, 3.6);
  dot(A, 3.0, C.mid); dot(A, 1.4, C.lit, 0.4);
  dot(B, 2.9, C.gold); dot(B, 1.3, "#f6ebbc", 0.8);
  dot(Cc, 2.4, C.mid); dot(Cc, 1.0, C.lit, 0.35);
  // 末端夹持器 + 抓到的载荷
  box([Cc[0] - 0.6, Cc[1] - 0.4, Cc[2] - 1.6], [1.5, 1.5, 2.6], { x: C.gold, y: C.mid, top: C.hi });
  box([-9.6, -3.0, 2.2], [2.2, 2.2, 1.6], { x: C.mid, y: C.lo, top: C.hi });
}

function drawDish() {
  const px = 0, py = 15, pz0 = 3.2, pz1 = 7.4;
  line([px, py, pz0], [px, py, pz1], C.ink, 5.0, 0.9); line([px, py, pz0], [px, py, pz1], C.hi, 2.6);
  const cz = pz1 + 1.6;
  // 实心抛物面：由外到内叠椭圆，越内越亮
  for (let i = 4; i >= 1; i--) {
    const r = i * 0.95;
    const pts = [];
    for (let k = 0; k < 26; k++) {
      const a = (k / 26) * Math.PI * 2;
      pts.push([px + Math.cos(a) * r, py + Math.sin(a) * r * 0.62, cz + i * i * 0.16 - 1.4]);
    }
    poly(pts, i === 4 ? "#4a5866" : i === 3 ? "#586777" : i === 2 ? "#6a7a8b" : "#7d8fa1", 1, C.ink, 0.6);
  }
  // 馈源
  line([px, py, cz - 0.2], [px, py, cz + 2.6], C.lit, 0.9, 0.8);
  dot([px, py, cz + 2.7], 0.75, C.gold);
}

function drawGreebles() {
  // 舱外设备箱
  [[-9, 2.4, 3.0], [-9, -2.4, 3.0], [3.5, 3.0, 3.6], [9.5, 2.6, 3.2], [-16, -2.6, 2.8], [16, -2.2, 2.8]]
    .forEach((p) => box(p, [2.2, 1.6, 1.4], { x: C.mid, y: C.lo, top: C.hi }));
  // 桁架上的扶手
  [-13, 13].forEach((x) => line([x, 0, 3.6], [x + 4, 0, 3.6], C.lit, 0.8, 0.4));
  // 尾部推进器
  [-1, 1].forEach((s) => {
    box([-22.4, s * 1.5, 0], [1.8, 1.5, 1.5], { x: C.gold, y: C.mid, top: C.hi });
    dot([-23.4, s * 1.5, 0], 1.1, C.gold, 0.45);
  });
  // 信标
  dot([0, 0, 4.9], 2.6, C.gold, 0.1);
  dot([0, 0, 4.9], 1.0, C.gold, 0.95);
}

function build() {
  drawEarth();
  drawStars();
  drawTruss();
  drawModules();
  drawWings();
  drawRadiators();
  drawArm();
  drawDish();
  drawGreebles();
}
build();

const svgBody = `<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="1600" viewBox="0 0 2400 1600">\n${out.join("\n")}\n</svg>`;

const html = `<!doctype html><meta charset="utf-8"><title>轨道空间站</title>
<style>
  html,body{margin:0;background:${C.bg0};}
  .wrap{width:2400px;height:1600px;position:relative;overflow:hidden;
    background:radial-gradient(1250px 850px at 32% 18%, ${C.bg1}, ${C.bg0} 72%);}
  svg{position:absolute;inset:0}
  .card{position:absolute;inset:56px;border:1px solid #ffffff12;border-radius:14px;}
  .tag{position:absolute;left:86px;top:88px;font:600 30px/1.2 "Noto Sans SC",system-ui,sans-serif;color:#8ea1b8;letter-spacing:.2em}
  .ttl{position:absolute;right:86px;top:82px;text-align:right;font:700 48px/1.12 "Noto Sans SC",system-ui,sans-serif;color:#eaf1f8}
  .sub{position:absolute;right:86px;top:156px;text-align:right;font:400 26px/1.5 "Noto Sans SC",system-ui,sans-serif;color:#93a5ba}
  .hint{position:absolute;left:86px;bottom:98px;font:400 24px/1.6 "Noto Sans SC",system-ui,sans-serif;color:#7f93a8}
  .ro{position:absolute;right:86px;bottom:94px;text-align:right;font:600 26px/1.75 ui-monospace,monospace;color:#c3d2e2}
  .ro b{color:#f0d67a;font-weight:700}
</style>
<div class="wrap">
  <svg viewBox="0 0 2400 1600">${out.join("\n")}</svg>
  <div class="card"></div>
  <div class="tag">FIG 01</div>
  <div class="ttl">轨道空间站</div>
  <div class="sub">109 m 翼展 · 420 t · 408 km</div>
  <div class="hint">等轴测 · 主桁架 42 m · 四片太阳翼 · 加压舱与节点球<br/>机械臂 CDR 7 m · 抛物面天线 · 散热板下置</div>
  <div class="ro">v <b>7.66</b> km/s<br/>T <b>92.9</b> min<br/>i <b>51.6</b>°</div>
</div>`;

writeFileSync(join(HERE, "station.html"), html, "utf8");
writeFileSync(join(HERE, "station.svg"), svgBody, "utf8");
console.log("ok");
