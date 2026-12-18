/* statistical-concepts.js
   All charts are driven by real statistics computed from
   ev_adoption_analysis_dataset_4000.csv (4 000 rows).
   No external libraries — pure HTML5 Canvas.
*/

// ─── Real statistics from the CSV ────────────────────────────────────────────
const STATS = {
  ex_showroom_price_inr_lakhs: {
    label: "Ex-showroom Price (₹ Lakhs)", unit: "₹L",
    n: 4000, mean: 6.6513, median: 1.52, mode: 1.34, std: 7.9788,
    min: 0.79, max: 45.27, q1: 1.33, q3: 9.372, iqr: 8.042,
    skew: 1.9795, kurt: 4.9806, outliers: 171,
    wlo: 0.79, whi: 21.36, hi_fence: 21.44,
    hist_counts: [2088,27,360,0,0,6,206,413,27,8,86,29,14,101,221,156,58,13,34,59,21,1,0,0,0,0,0,0,0,0,0,0,0,0,8,12,18,19,10,5],
    hist_edges:  [0.79,1.9,3.01,4.13,5.24,6.35,7.46,8.57,9.69,10.8,11.91,13.02,14.13,15.25,16.36,17.47,18.58,19.69,20.81,21.92,23.03,24.14,25.25,26.37,27.48,28.59,29.7,30.81,31.93,33.04,34.15,35.26,36.37,37.49,38.6,39.71,40.82,41.93,43.05,44.16,45.27]
  },
  battery_capacity_kwh: {
    label: "Battery Capacity (kWh)", unit: "kWh",
    n: 4000, mean: 16.44, median: 4.4, mode: 3.4, std: 18.37,
    min: 2.0, max: 91.6, q1: 3.7, q3: 25.6, iqr: 21.9,
    skew: 1.5668, kurt: 2.3689, outliers: 72,
    wlo: 2.0, whi: 56.5, hi_fence: 58.45,
    hist_counts: [1844,244,218,169,0,0,25,184,32,118,303,110,3,0,0,0,26,194,206,42,84,24,55,45,2,0,0,0,0,0,0,0,0,0,1,1,8,20,24,18],
    hist_edges:  [2,4.24,6.48,8.72,10.96,13.2,15.44,17.68,19.92,22.16,24.4,26.64,28.88,31.12,33.36,35.6,37.84,40.08,42.32,44.56,46.8,49.04,51.28,53.52,55.76,58,60.24,62.48,64.72,66.96,69.2,71.44,73.68,75.92,78.16,80.4,82.64,84.88,87.12,89.36,91.6]
  },
  driving_range_km: {
    label: "Driving Range (km)", unit: "km",
    n: 4000, mean: 251.17, median: 185.0, mode: 155.0, std: 147.16,
    min: 85, max: 787, q1: 149, q3: 341, iqr: 192,
    skew: 1.214, kurt: 0.4607, outliers: 70,
    wlo: 85, whi: 624, hi_fence: 629,
    hist_counts: [211,69,301,633,568,329,404,89,43,107,48,4,20,76,166,139,43,0,2,4,25,80,118,171,148,96,31,2,1,0,2,1,4,6,8,17,16,11,3,4],
    hist_edges:  [85,102.6,120.1,137.7,155.2,172.8,190.3,207.9,225.4,243,260.5,278.1,295.6,313.2,330.7,348.3,365.8,383.4,400.9,418.5,436,453.6,471.1,488.7,506.2,523.8,541.3,558.9,576.4,593.9,611.5,629.1,646.6,664.2,681.7,699.3,716.8,734.4,751.9,769.5,787]
  },
  buyer_satisfaction_score: {
    label: "Buyer Satisfaction Score", unit: "/5",
    n: 4000, mean: 4.1626, median: 4.2, mode: 4.2, std: 0.4412,
    min: 2.6, max: 5.0, q1: 3.9, q3: 4.5, iqr: 0.6,
    skew: -0.286, kurt: -0.1922, outliers: 19,
    wlo: 3.0, whi: 5.0, hi_fence: 5.4,
    hist_counts: [2,3,3,11,0,16,18,53,70,87,0,110,139,185,0,228,266,334,367,0,378,342,314,273,0,238,193,139,100,131],
    hist_edges:  [2.6,2.68,2.76,2.84,2.92,3.0,3.08,3.16,3.24,3.32,3.4,3.48,3.56,3.64,3.72,3.8,3.88,3.96,4.04,4.12,4.2,4.28,4.36,4.44,4.52,4.6,4.68,4.76,4.84,4.92,5.0]
  },
  govt_subsidy_inr: {
    label: "Govt Subsidy (₹)", unit: "₹",
    n: 4000, mean: 46849, median: 21200, mode: 10800, std: 52438,
    min: 5600, max: 444400, q1: 11900, q3: 67600, iqr: 55700,
    skew: 2.3839, kurt: 8.1948, outliers: 201,
    wlo: 5600, whi: 151100, hi_fence: 151150,
    hist_counts: [1537,697,155,364,150,151,190,177,106,54,75,61,66,53,31,24,22,21,19,11,4,2,2,0,0,2,4,0,1,3,3,3,3,4,3,1,0,0,0,1],
    hist_edges:  [5600,16570,27540,38510,49480,60450,71420,82390,93360,104330,115300,126270,137240,148210,159180,170150,181120,192090,203060,214030,225000,235970,246940,257910,268880,279850,290820,301790,312760,323730,334700,345670,356640,367610,378580,389550,400520,411490,422460,433430,444400]
  },
  petrol_price_per_liter_inr: {
    label: "Petrol Price (₹/L)", unit: "₹/L",
    n: 4000, mean: 101.88, median: 103.96, mode: 106.48, std: 7.996,
    min: 69.55, max: 111.49, q1: 100.73, q3: 106.34, iqr: 5.61,
    skew: -2.1314, kurt: 4.362, outliers: 349,
    wlo: 83.3, whi: 111.49, hi_fence: 114.75,
    hist_counts: [18,21,22,27,16,24,22,34,48,50,51,16,0,0,0,0,38,57,56,43,85,278,313,445,556,588,544,288,214,146],
    hist_edges:  [69.55,70.95,72.35,73.74,75.14,76.54,77.94,79.34,80.73,82.13,83.53,84.93,86.33,87.72,89.12,90.52,91.92,93.32,94.71,96.11,97.51,98.91,100.31,101.7,103.1,104.5,105.9,107.3,108.69,110.09,111.49]
  },
  annual_co2_saved_tons: {
    label: "Annual CO₂ Saved (tons)", unit: "t",
    n: 4000, mean: 1.489, median: 0.88, mode: 0.85, std: 1.017,
    min: 0.4, max: 4.49, q1: 0.64, q3: 2.26, iqr: 1.62,
    skew: 0.8634, kurt: -0.1413, outliers: 0,
    wlo: 0.4, whi: 4.49, hi_fence: 4.69,
    hist_counts: [560,593,539,396,0,0,0,104,127,155,140,120,162,155,169,176,150,108,34,37,23,19,26,31,28,31,36,26,20,35],
    hist_edges:  [0.4,0.54,0.67,0.81,0.95,1.08,1.22,1.35,1.49,1.63,1.76,1.9,2.04,2.17,2.31,2.45,2.58,2.72,2.85,2.99,3.13,3.26,3.4,3.54,3.67,3.81,3.94,4.08,4.22,4.35,4.49]
  }
};

// ─── Colour palette ────────────────────────────────────────────────────────────
const C = {
  blue: "#3b82f6", blueLight: "rgba(59,130,246,0.18)", blueMid: "rgba(59,130,246,0.38)",
  orange: "#f59e0b", orangeLight: "rgba(245,158,11,0.18)",
  green: "#10b981", greenLight: "rgba(16,185,129,0.15)",
  red: "#ef4444",
  ink: "#1e293b", muted: "#718096", line: "#e8edf3",
};

// ─── Canvas helper ─────────────────────────────────────────────────────────────
function getCtx(id) {
  const canvas = document.getElementById(id);
  if (!canvas) return null;
  const dpr = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();
  const cw = rect.width  || 500;
  const ch = rect.height || 220;
  canvas.width  = cw * dpr;
  canvas.height = ch * dpr;
  const ctx = canvas.getContext("2d");
  ctx.scale(dpr, dpr);
  return { ctx, w: cw, h: ch };
}

function mapX(v, vMin, vMax, L, R) { return L + (v - vMin) / (vMax - vMin) * (R - L); }
function mapY(v, vMin, vMax, B, T) { return B - (v - vMin) / (vMax - vMin) * (B - T); }

function drawGrid(ctx, L, R, T, B, rows = 4) {
  ctx.save();
  ctx.strokeStyle = C.line; ctx.lineWidth = 1;
  for (let i = 0; i <= rows; i++) {
    const y = B - (i / rows) * (B - T);
    ctx.beginPath(); ctx.moveTo(L, y); ctx.lineTo(R, y); ctx.stroke();
  }
  ctx.restore();
}

// ─── 1. Histogram (generic) ────────────────────────────────────────────────────
function drawHistogram(canvasId, colKey, opts = {}) {
  const cv = getCtx(canvasId);
  if (!cv) return;
  const { ctx, w, h } = cv;
  const d = STATS[colKey];
  const PAD = { l: 46, r: 16, t: 22, b: 42 };
  const L = PAD.l, R = w - PAD.r, T = PAD.t, B = h - PAD.b;

  ctx.clearRect(0, 0, w, h);

  const counts = d.hist_counts;
  const edges  = d.hist_edges;
  const xMin = edges[0], xMax = edges[edges.length - 1];
  const yMax = Math.max(...counts) * 1.1;

  drawGrid(ctx, L, R, T, B);

  // Bars
  counts.forEach((cnt, i) => {
    if (cnt === 0) return;
    const x0 = mapX(edges[i],   xMin, xMax, L, R);
    const x1 = mapX(edges[i+1], xMin, xMax, L, R);
    const y0 = mapY(cnt, 0, yMax, B, T);
    ctx.fillStyle = opts.color || C.blueLight;
    ctx.strokeStyle = opts.stroke || C.blue;
    ctx.lineWidth = 0.8;
    ctx.fillRect(x0 + 0.5, y0, x1 - x0 - 1, B - y0);
    ctx.strokeRect(x0 + 0.5, y0, x1 - x0 - 1, B - y0);
  });

  // Mean line
  const meanX = mapX(d.mean, xMin, xMax, L, R);
  const medX  = mapX(d.median, xMin, xMax, L, R);
  [[meanX, C.blue, `Mean ${fmtV(d.mean, d.unit)}`],
   [medX,  C.green, `Median ${fmtV(d.median, d.unit)}`]].forEach(([px, col, lbl], i) => {
    if (px < L || px > R) return;
    ctx.save(); ctx.setLineDash([5, 3]); ctx.strokeStyle = col; ctx.lineWidth = 1.8;
    ctx.beginPath(); ctx.moveTo(px, T); ctx.lineTo(px, B); ctx.stroke();
    ctx.restore();
    ctx.fillStyle = col; ctx.font = "bold 10px DM Sans,sans-serif"; ctx.textAlign = "center";
    ctx.fillText(lbl, px, T + 10 + i * 14);
  });

  // X axis ticks (5 evenly spaced)
  ctx.fillStyle = C.muted; ctx.font = "10px DM Sans,sans-serif"; ctx.textAlign = "center";
  for (let i = 0; i <= 4; i++) {
    const v = xMin + (xMax - xMin) * i / 4;
    const px = mapX(v, xMin, xMax, L, R);
    ctx.fillText(fmtV(v, d.unit), px, B + 14);
  }

  // Y axis ticks
  ctx.textAlign = "right"; ctx.fillStyle = C.muted;
  for (let i = 0; i <= 4; i++) {
    const v = yMax * i / 4;
    ctx.fillText(Math.round(v), L - 4, mapY(v, 0, yMax, B, T) + 4);
  }

  // Label
  ctx.fillStyle = C.muted; ctx.font = "10px DM Sans,sans-serif"; ctx.textAlign = "center";
  ctx.fillText(d.label, (L + R) / 2, B + 32);
}

// ─── 2. Skewness comparison (3 columns side-by-side) ──────────────────────────
function drawSkewComparison() {
  const cv = getCtx("chart-skew-compare");
  if (!cv) return;
  const { ctx, w, h } = cv;
  const PAD = { l: 16, r: 16, t: 28, b: 36 };
  const L = PAD.l, R = w - PAD.r, T = PAD.t, B = h - PAD.b;

  ctx.clearRect(0, 0, w, h);

  // Three columns: price (pos), satisfaction (neg), range (mild pos)
  const cols = [
    { key: "ex_showroom_price_inr_lakhs", label: "EV Price", color: C.blue,   fill: C.blueLight },
    { key: "buyer_satisfaction_score",    label: "Satisfaction", color: C.green,  fill: C.greenLight },
    { key: "petrol_price_per_liter_inr",  label: "Petrol Price", color: C.orange, fill: C.orangeLight },
  ];

  const colW = (R - L) / 3;

  cols.forEach((c, ci) => {
    const d = STATS[c.key];
    const cL = L + ci * colW + 4;
    const cR = L + (ci + 1) * colW - 4;
    const cT = T + 20, cB = B;
    const counts = d.hist_counts, edges = d.hist_edges;
    const xMin = edges[0], xMax = edges[edges.length - 1];
    const yMax = Math.max(...counts) * 1.12;

    // Mini grid
    ctx.save(); ctx.strokeStyle = C.line; ctx.lineWidth = 0.8;
    for (let i = 0; i <= 3; i++) {
      const y = cB - (i / 3) * (cB - cT);
      ctx.beginPath(); ctx.moveTo(cL, y); ctx.lineTo(cR, y); ctx.stroke();
    }
    ctx.restore();

    counts.forEach((cnt, i) => {
      if (cnt === 0) return;
      const x0 = mapX(edges[i],   xMin, xMax, cL, cR);
      const x1 = mapX(edges[i+1], xMin, xMax, cL, cR);
      const y0 = mapY(cnt, 0, yMax, cB, cT);
      ctx.fillStyle = c.fill; ctx.strokeStyle = c.color; ctx.lineWidth = 0.6;
      ctx.fillRect(x0, y0, Math.max(1, x1 - x0 - 0.5), cB - y0);
      ctx.strokeRect(x0, y0, Math.max(1, x1 - x0 - 0.5), cB - y0);
    });

    // Mean & median markers
    [[d.mean, c.color], [d.median, C.muted]].forEach(([v, col]) => {
      const px = mapX(v, xMin, xMax, cL, cR);
      if (px < cL || px > cR) return;
      ctx.save(); ctx.setLineDash([4, 3]); ctx.strokeStyle = col; ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(px, cT); ctx.lineTo(px, cB); ctx.stroke();
      ctx.restore();
    });

    // Skew badge
    const sk = d.skew;
    const skLabel = sk > 0.5 ? "▶ Right skew" : sk < -0.5 ? "◀ Left skew" : "≈ Symmetric";
    const skColor = sk > 0.5 ? C.blue : sk < -0.5 ? C.orange : C.green;
    ctx.font = "bold 10px DM Sans,sans-serif"; ctx.fillStyle = skColor; ctx.textAlign = "center";
    ctx.fillText(`${skLabel} (${sk.toFixed(2)})`, (cL + cR) / 2, cT - 6);

    // Column label
    ctx.font = "10px DM Sans,sans-serif"; ctx.fillStyle = C.muted; ctx.textAlign = "center";
    ctx.fillText(c.label, (cL + cR) / 2, cB + 16);

    // Min / Max
    ctx.fillStyle = C.muted; ctx.font = "9px DM Sans,sans-serif";
    ctx.textAlign = "left";  ctx.fillText(fmtV(xMin, ""), cL, cB + 28);
    ctx.textAlign = "right"; ctx.fillText(fmtV(xMax, ""), cR, cB + 28);
  });
}

// ─── 3. Kurtosis comparison ────────────────────────────────────────────────────
function drawKurtosisComparison() {
  const cv = getCtx("chart-kurt-compare");
  if (!cv) return;
  const { ctx, w, h } = cv;
  const PAD = { l: 16, r: 16, t: 28, b: 36 };
  const L = PAD.l, R = w - PAD.r, T = PAD.t, B = h - PAD.b;

  ctx.clearRect(0, 0, w, h);

  // govt_subsidy (high kurt 8.19 — leptokurtic)
  // buyer_satisfaction (kurt -0.19 — platykurtic)
  // driving_range (kurt 0.46 — near normal)
  const cols = [
    { key: "govt_subsidy_inr",         label: "Govt Subsidy",   color: C.blue,   fill: C.blueLight },
    { key: "driving_range_km",         label: "Driving Range",  color: C.green,  fill: C.greenLight },
    { key: "buyer_satisfaction_score", label: "Satisfaction",   color: C.orange, fill: C.orangeLight },
  ];

  const colW = (R - L) / 3;

  cols.forEach((c, ci) => {
    const d = STATS[c.key];
    const cL = L + ci * colW + 4;
    const cR = L + (ci + 1) * colW - 4;
    const cT = T + 20, cB = B;
    const counts = d.hist_counts, edges = d.hist_edges;
    const xMin = edges[0], xMax = edges[edges.length - 1];
    const yMax = Math.max(...counts) * 1.12;

    ctx.save(); ctx.strokeStyle = C.line; ctx.lineWidth = 0.8;
    for (let i = 0; i <= 3; i++) {
      const y = cB - (i / 3) * (cB - cT);
      ctx.beginPath(); ctx.moveTo(cL, y); ctx.lineTo(cR, y); ctx.stroke();
    }
    ctx.restore();

    counts.forEach((cnt, i) => {
      if (cnt === 0) return;
      const x0 = mapX(edges[i],   xMin, xMax, cL, cR);
      const x1 = mapX(edges[i+1], xMin, xMax, cL, cR);
      const y0 = mapY(cnt, 0, yMax, cB, cT);
      ctx.fillStyle = c.fill; ctx.strokeStyle = c.color; ctx.lineWidth = 0.6;
      ctx.fillRect(x0, y0, Math.max(1, x1 - x0 - 0.5), cB - y0);
      ctx.strokeRect(x0, y0, Math.max(1, x1 - x0 - 0.5), cB - y0);
    });

    const kv = d.kurt;
    const kLabel = kv > 1 ? "Leptokurtic" : kv < -0.5 ? "Platykurtic" : "Mesokurtic";
    const kColor = kv > 1 ? C.blue : kv < -0.5 ? C.orange : C.green;
    ctx.font = "bold 10px DM Sans,sans-serif"; ctx.fillStyle = kColor; ctx.textAlign = "center";
    ctx.fillText(`${kLabel} (${kv.toFixed(2)})`, (cL + cR) / 2, cT - 6);

    ctx.font = "10px DM Sans,sans-serif"; ctx.fillStyle = C.muted; ctx.textAlign = "center";
    ctx.fillText(c.label, (cL + cR) / 2, cB + 16);
  });
}

// ─── 4. Box plot for a selected column ────────────────────────────────────────
function drawBoxplot(colKey) {
  const cv = getCtx("chart-boxplot");
  if (!cv) return;
  const { ctx, w, h } = cv;
  const d = STATS[colKey];
  const PAD = { l: 48, r: 20, t: 28, b: 44 };
  const L = PAD.l, R = w - PAD.r, T = PAD.t, B = h - PAD.b;

  ctx.clearRect(0, 0, w, h);

  const xMin = d.wlo - (d.whi - d.wlo) * 0.08;
  const xMax = Math.min(d.max, d.hi_fence * 1.4);
  function px(v) { return mapX(Math.min(v, xMax), xMin, xMax, L, R); }

  const midY = (T + B) / 2;
  const boxH = 44;

  // Grid lines
  ctx.save(); ctx.strokeStyle = C.line; ctx.lineWidth = 1;
  for (let i = 0; i <= 4; i++) {
    const x = L + (R - L) * i / 4;
    ctx.setLineDash([3, 3]);
    ctx.beginPath(); ctx.moveTo(x, T); ctx.lineTo(x, B); ctx.stroke();
  }
  ctx.setLineDash([]);
  ctx.restore();

  // X ticks
  ctx.fillStyle = C.muted; ctx.font = "10px DM Sans,sans-serif"; ctx.textAlign = "center";
  for (let i = 0; i <= 4; i++) {
    const v = xMin + (xMax - xMin) * i / 4;
    ctx.fillText(fmtV(v, d.unit), L + (R - L) * i / 4, B + 14);
  }

  // Whisker line
  ctx.strokeStyle = C.ink; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(px(d.wlo), midY); ctx.lineTo(px(d.whi), midY); ctx.stroke();
  [d.wlo, d.whi].forEach(v => {
    ctx.beginPath(); ctx.moveTo(px(v), midY - 10); ctx.lineTo(px(v), midY + 10); ctx.stroke();
  });

  // IQR box
  ctx.fillStyle = C.blueLight;
  ctx.fillRect(px(d.q1), midY - boxH / 2, px(d.q3) - px(d.q1), boxH);
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2;
  ctx.strokeRect(px(d.q1), midY - boxH / 2, px(d.q3) - px(d.q1), boxH);

  // Median line
  ctx.strokeStyle = C.green; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(px(d.median), midY - boxH / 2); ctx.lineTo(px(d.median), midY + boxH / 2); ctx.stroke();

  // Mean marker
  const meanPx = px(d.mean);
  if (meanPx >= L && meanPx <= R) {
    ctx.beginPath(); ctx.arc(meanPx, midY, 5, 0, 2 * Math.PI);
    ctx.fillStyle = C.orange; ctx.fill();
    ctx.strokeStyle = "white"; ctx.lineWidth = 1.5; ctx.stroke();
  }

  // Fence line
  const fpx = px(d.hi_fence);
  if (fpx <= R) {
    ctx.save(); ctx.setLineDash([5, 4]); ctx.strokeStyle = C.red; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(fpx, T + 4); ctx.lineTo(fpx, B - 4); ctx.stroke();
    ctx.restore();
    ctx.fillStyle = C.red; ctx.font = "10px DM Sans,sans-serif"; ctx.textAlign = "center";
    ctx.fillText("Upper fence", fpx, T + 14);
  }

  // Outlier count badge
  if (d.outliers > 0) {
    const ox = Math.min(fpx + 30, R - 20);
    ctx.fillStyle = C.red; ctx.font = "bold 10px DM Sans,sans-serif"; ctx.textAlign = "left";
    ctx.fillText(`${d.outliers} outliers →`, fpx + 4, midY - 6);
  }

  // Labels
  ctx.font = "bold 10px DM Sans,sans-serif"; ctx.textAlign = "center";
  [[d.q1, "Q1", C.blue], [d.median, "Median", C.green], [d.q3, "Q3", C.blue]].forEach(([v, lbl, col]) => {
    const x = px(v);
    ctx.fillStyle = col;
    ctx.fillText(lbl, x, midY - boxH / 2 - 6);
    ctx.fillText(fmtV(v, d.unit), x, midY + boxH / 2 + 14);
  });

  // Mean label
  if (meanPx >= L && meanPx <= R) {
    ctx.fillStyle = C.orange; ctx.textAlign = "center";
    ctx.fillText(`Mean ${fmtV(d.mean, d.unit)}`, meanPx, T + 10);
  }

  // X-axis label
  ctx.fillStyle = C.muted; ctx.font = "10px DM Sans,sans-serif"; ctx.textAlign = "center";
  ctx.fillText(d.label, (L + R) / 2, B + 32);
}

// ─── 5. Percentile chart ───────────────────────────────────────────────────────
function drawPercentile(colKey, pct) {
  const cv = getCtx("chart-percentile");
  if (!cv) return;
  const { ctx, w, h } = cv;
  const d = STATS[colKey];
  const PAD = { l: 46, r: 16, t: 22, b: 42 };
  const L = PAD.l, R = w - PAD.r, T = PAD.t, B = h - PAD.b;

  ctx.clearRect(0, 0, w, h);

  const counts = d.hist_counts, edges = d.hist_edges;
  const xMin = edges[0], xMax = edges[edges.length - 1];
  const yMax = Math.max(...counts) * 1.15;

  // Find pct value via cumulative count
  const total = counts.reduce((a, b) => a + b, 0);
  const target = total * pct / 100;
  let cumul = 0, pctVal = xMin;
  for (let i = 0; i < counts.length; i++) {
    cumul += counts[i];
    if (cumul >= target) {
      pctVal = edges[i + 1] ?? xMax;
      break;
    }
  }

  drawGrid(ctx, L, R, T, B);

  counts.forEach((cnt, i) => {
    if (cnt === 0) return;
    const x0 = mapX(edges[i],   xMin, xMax, L, R);
    const x1 = mapX(edges[i+1], xMin, xMax, L, R);
    const y0 = mapY(cnt, 0, yMax, B, T);
    const isFilled = edges[i + 1] <= pctVal;
    ctx.fillStyle   = isFilled ? C.blueMid : "rgba(59,130,246,0.07)";
    ctx.strokeStyle = isFilled ? C.blue    : "rgba(59,130,246,0.3)";
    ctx.lineWidth = 0.8;
    ctx.fillRect(x0 + 0.5, y0, x1 - x0 - 1, B - y0);
    ctx.strokeRect(x0 + 0.5, y0, x1 - x0 - 1, B - y0);
  });

  // Percentile line
  const ppx = mapX(pctVal, xMin, xMax, L, R);
  if (ppx >= L && ppx <= R) {
    ctx.save(); ctx.setLineDash([5, 3]); ctx.strokeStyle = C.green; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(ppx, T); ctx.lineTo(ppx, B); ctx.stroke();
    ctx.restore();
    ctx.fillStyle = C.green; ctx.font = "bold 11px DM Sans,sans-serif"; ctx.textAlign = "center";
    ctx.fillText(`P${pct} = ${fmtV(pctVal, d.unit)}`, ppx, T + 12);
    ctx.fillStyle = C.blue; ctx.font = "10px DM Sans,sans-serif";
    ctx.fillText(`${pct}% of EVs below`, ppx, T + 24);
  }

  // X-axis ticks
  ctx.fillStyle = C.muted; ctx.font = "10px DM Sans,sans-serif"; ctx.textAlign = "center";
  for (let i = 0; i <= 4; i++) {
    const v = xMin + (xMax - xMin) * i / 4;
    ctx.fillText(fmtV(v, d.unit), mapX(v, xMin, xMax, L, R), B + 14);
  }
  ctx.textAlign = "right";
  for (let i = 0; i <= 4; i++) {
    const v = yMax * i / 4;
    ctx.fillStyle = C.muted;
    ctx.fillText(Math.round(v), L - 4, mapY(v, 0, yMax, B, T) + 4);
  }
  ctx.fillStyle = C.muted; ctx.textAlign = "center"; ctx.font = "10px DM Sans,sans-serif";
  ctx.fillText(d.label, (L + R) / 2, B + 32);
}

// ─── Normal distribution chart for a column ───────────────────────────────────
function drawNormalCurve(colKey) {
  const cv = getCtx("chart-normal");
  if (!cv) return;
  const { ctx, w, h } = cv;
  const d = STATS[colKey];
  const PAD = { l: 46, r: 16, t: 22, b: 42 };
  const L = PAD.l, R = w - PAD.r, T = PAD.t, B = h - PAD.b;

  ctx.clearRect(0, 0, w, h);

  const mu = d.mean, sigma = d.std;
  const xMin = mu - 3.5 * sigma, xMax = mu + 3.5 * sigma;
  const N = 300;
  const xs = Array.from({length: N}, (_, i) => xMin + (xMax - xMin) * i / (N - 1));
  function npdf(x) { return Math.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * Math.sqrt(2 * Math.PI)); }
  const ys = xs.map(npdf);
  const yMax = Math.max(...ys) * 1.15;

  drawGrid(ctx, L, R, T, B);

  // ±1σ shade
  ctx.fillStyle = "rgba(59,130,246,0.1)";
  ctx.beginPath();
  ctx.moveTo(mapX(mu - sigma, xMin, xMax, L, R), B);
  xs.forEach((x, i) => {
    if (x < mu - sigma || x > mu + sigma) return;
    ctx.lineTo(mapX(x, xMin, xMax, L, R), mapY(ys[i], 0, yMax, B, T));
  });
  ctx.lineTo(mapX(mu + sigma, xMin, xMax, L, R), B);
  ctx.closePath(); ctx.fill();

  // Curve
  ctx.strokeStyle = C.blue; ctx.lineWidth = 2.5;
  ctx.beginPath();
  xs.forEach((x, i) => {
    const px2 = mapX(x, xMin, xMax, L, R);
    const py2 = mapY(ys[i], 0, yMax, B, T);
    i === 0 ? ctx.moveTo(px2, py2) : ctx.lineTo(px2, py2);
  });
  ctx.stroke();

  // σ markers
  [-2,-1,0,1,2].forEach(k => {
    const v = mu + k * sigma;
    const px2 = mapX(v, xMin, xMax, L, R);
    const py2 = mapY(npdf(v), 0, yMax, B, T);
    ctx.save(); ctx.setLineDash([4,3]);
    ctx.strokeStyle = k === 0 ? C.green : C.muted; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(px2, py2); ctx.lineTo(px2, B); ctx.stroke();
    ctx.restore();
    ctx.fillStyle = k === 0 ? C.green : C.muted;
    ctx.font = "9px DM Sans,sans-serif"; ctx.textAlign = "center";
    ctx.fillText(k === 0 ? "μ" : `${k>0?"+":""}${k}σ`, px2, B + 13);
  });

  // 68% label
  ctx.fillStyle = C.blue; ctx.font = "bold 11px DM Sans,sans-serif"; ctx.textAlign = "center";
  ctx.fillText("68%", mapX(mu, xMin, xMax, L, R), T + 14);

  ctx.fillStyle = C.muted; ctx.font = "10px DM Sans,sans-serif"; ctx.textAlign = "center";
  ctx.fillText(d.label, (L + R) / 2, B + 32);
}

// ─── Format helper ─────────────────────────────────────────────────────────────
function fmtV(v, unit) {
  if (unit === "₹L")  return `₹${v.toFixed(1)}L`;
  if (unit === "₹")   return `₹${Math.round(v).toLocaleString("en-IN")}`;
  if (unit === "/5")  return v.toFixed(2);
  if (unit === "kWh") return `${v.toFixed(1)} kWh`;
  if (unit === "km")  return `${Math.round(v)} km`;
  if (unit === "t")   return `${v.toFixed(2)} t`;
  if (unit === "₹/L") return `₹${v.toFixed(1)}`;
  return v.toLocaleString("en-IN", {maximumFractionDigits: 2});
}

// ─── Wiring: column selectors & sliders ───────────────────────────────────────
let currentNormalCol = "ex_showroom_price_inr_lakhs";
let currentBpCol     = "ex_showroom_price_inr_lakhs";
let currentPctCol    = "buyer_satisfaction_score";
let currentPct       = 75;

document.getElementById("nd-col")?.addEventListener("change", e => {
  currentNormalCol = e.target.value;
  updateNormalInfo();
  drawNormalCurve(currentNormalCol);
});

document.getElementById("bp-col")?.addEventListener("change", e => {
  currentBpCol = e.target.value;
  updateBoxplotInfo();
  drawBoxplot(currentBpCol);
});

document.getElementById("pct-col")?.addEventListener("change", e => {
  currentPctCol = e.target.value;
  updatePercentile();
});
document.getElementById("pct-k")?.addEventListener("input", e => {
  currentPct = +e.target.value;
  document.getElementById("pct-k-val").textContent = `${currentPct}th`;
  updatePercentile();
});

function updatePercentile() {
  drawPercentile(currentPctCol, currentPct);
}
function updateBoxplotInfo() {
  const d = STATS[currentBpCol];
  const el = document.getElementById("bp-info");
  if (el) el.innerHTML = `
    Q1 = <strong>${fmtV(d.q1, d.unit)}</strong> &nbsp;|&nbsp;
    Median = <strong>${fmtV(d.median, d.unit)}</strong> &nbsp;|&nbsp;
    Q3 = <strong>${fmtV(d.q3, d.unit)}</strong> &nbsp;|&nbsp;
    IQR = <strong>${fmtV(d.iqr, d.unit)}</strong> &nbsp;|&nbsp;
    Outliers = <strong style="color:#ef4444">${d.outliers}</strong>
  `;
}
function updateNormalInfo() {
  const d = STATS[currentNormalCol];
  const el = document.getElementById("nd-info");
  if (el) el.innerHTML = `
    μ = <strong>${fmtV(d.mean, d.unit)}</strong> &nbsp;|&nbsp;
    σ = <strong>${fmtV(d.std, d.unit)}</strong> &nbsp;|&nbsp;
    Skew = <strong>${d.skew.toFixed(2)}</strong> &nbsp;|&nbsp;
    Kurtosis = <strong>${d.kurt.toFixed(2)}</strong>
  `;
}

// ─── Practice question reveal ─────────────────────────────────────────────────
document.querySelectorAll(".sc-reveal-btn").forEach(btn => {
  btn.addEventListener("click", () => {
    const p = btn.nextElementSibling;
    if (!p) return;
    if (p.hidden) {
      p.textContent = btn.dataset.answer;
      p.hidden = false;
      btn.textContent = "Hide answer";
    } else {
      p.hidden = true;
      btn.textContent = "Show answer";
    }
  });
});

// ─── Nav pills (smooth scroll) ────────────────────────────────────────────────
document.querySelectorAll(".sc-pill").forEach(pill => {
  pill.addEventListener("click", () => {
    document.querySelectorAll(".sc-pill").forEach(p => p.classList.remove("active"));
    pill.classList.add("active");
    document.getElementById(pill.dataset.target)?.scrollIntoView({ behavior: "smooth", block: "start" });
  });
});

// ─── Initial render ────────────────────────────────────────────────────────────
function renderAll() {
  drawNormalCurve(currentNormalCol);
  updateNormalInfo();
  drawSkewComparison();
  drawKurtosisComparison();
  drawBoxplot(currentBpCol);
  updateBoxplotInfo();
  drawPercentile(currentPctCol, currentPct);
  drawHistogram("chart-co2", "annual_co2_saved_tons");
}

if (typeof ResizeObserver !== "undefined") {
  const ro = new ResizeObserver(() => renderAll());
  document.querySelectorAll("canvas").forEach(c => ro.observe(c));
}
requestAnimationFrame(() => setTimeout(renderAll, 60));
