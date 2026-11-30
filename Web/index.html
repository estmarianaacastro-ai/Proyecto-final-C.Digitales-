<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Radar WiFi · Pico 2W</title>
<style>
  :root { --bg:#0b0f0c; --card:#111813; --line:#1f3025; --txt:#d6f5e0; --mut:#6f8f7a; --acc:#3ddc84; }
  * { box-sizing:border-box; }
  body { margin:0; padding:14px; background:var(--bg); color:var(--txt);
         font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace; }
  h1 { font-size:18px; margin:0 0 2px; letter-spacing:1px; color:var(--acc); }
  .sub { color:var(--mut); font-size:12px; margin-bottom:12px; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:10px;
          padding:12px; margin-bottom:12px; }
  .bar { display:flex; gap:8px; flex-wrap:wrap; align-items:center; }
  button, input { padding:8px 12px; border-radius:6px; border:1px solid var(--line);
                  background:#0d140f; color:var(--txt); font:inherit; font-size:13px; }
  button { cursor:pointer; }
  button.primary { background:var(--acc); border-color:var(--acc); color:#04140a; font-weight:700; }
  input { flex:1; min-width:140px; }
  .radarwrap { display:flex; flex-direction:column; align-items:center; }
  canvas { display:block; touch-action:manipulation; cursor:crosshair; }
  .legend { display:flex; gap:12px; flex-wrap:wrap; justify-content:center; font-size:12px;
            color:var(--mut); margin-top:8px; }
  .legend i { display:inline-block; width:10px; height:10px; border-radius:50%; margin-right:4px; vertical-align:-1px; }
  .note { color:var(--mut); font-size:11px; margin-top:8px; text-align:center; line-height:1.5; }
  #sel { min-height:64px; font-size:13px; line-height:1.6; }
  #sel b { color:var(--acc); }
  .tw { overflow-x:auto; }
  table { border-collapse:collapse; width:100%; font-size:12px; }
  th, td { padding:6px 8px; border-bottom:1px solid var(--line); text-align:left; white-space:nowrap; }
  th { cursor:pointer; user-select:none; color:var(--mut); }
  th.sorted::after { content:" ▾"; } th.sorted.asc::after { content:" ▴"; }
  tr.row { cursor:pointer; } tr.row:hover, tr.row.on { background:#16241b; }
  .ok { color:var(--acc); } .bad { color:#ff5d5d; }
  h2 { font-size:13px; margin:0 0 8px; color:var(--mut); letter-spacing:1px; text-transform:uppercase; }
  .power-row { display:grid; grid-template-columns:1fr; gap:5px; margin:10px 0; }
  .power-row label { display:flex; justify-content:space-between; gap:12px; font-size:12px; color:var(--mut); }
  .power-row strong { color:var(--acc); font-weight:700; }
  .power-row input[type=range] { width:100%; min-width:0; padding:0; accent-color:var(--acc); cursor:pointer; }
  .power-footer { justify-content:space-between; }
  .power-footer .note { margin:0; text-align:left; }
  #powerChart { width:100%; height:260px; cursor:default; }
  .chart-legend { display:flex; flex-wrap:wrap; gap:10px; font-size:11px; color:var(--mut); margin-top:8px; }
  .chart-legend span { display:flex; align-items:center; gap:5px; }
  .chart-legend i { display:inline-block; width:12px; height:3px; }

</style>
</head>
<body>

<h1>◉ RADAR WiFi</h1>
<div class="sub"><span id="status">Conectando…</span> · <span id="count">0</span> redes visibles</div>

<div class="card radarwrap">
  <canvas id="radar"></canvas>
  <div class="legend">
    <span><i style="background:#3ddc84"></i>WPA2</span>
    <span><i style="background:#36d6ff"></i>WPA3</span>
    <span><i style="background:#ffb020"></i>WPA/WEP</span>
    <span><i style="background:#ff4d4d"></i>Abierta</span>
    <span><i style="background:#555"></i>Sin señal reciente</span>
  </div>
  <div class="note">
    Distancia al centro = intensidad de señal (RSSI): cerca del centro = más fuerte.<br>
    Ángulo = canal WiFi (1 arriba, en sentido horario), no dirección física.<br>
    Anillo exterior = actividad real del espectro medida con el nRF24L01.
  </div>
</div>


<div class="card" id="powerControls">
  <h2>Rango de potencia visible</h2>
  <div class="power-row">
    <label for="minPower">Potencia mínima <strong id="minPowerValue">-100 dBm</strong></label>
    <input id="minPower" type="range" min="-100" max="-20" step="1" value="-100">
  </div>
  <div class="power-row">
    <label for="maxPower">Potencia máxima <strong id="maxPowerValue">-20 dBm</strong></label>
    <input id="maxPower" type="range" min="-100" max="-20" step="1" value="-20">
  </div>
  <div class="bar power-footer">
    <span class="note" id="powerRangeText">Mostrando señales entre -100 y -20 dBm</span>
    <button id="resetPower">Restablecer rango</button>
  </div>
</div>

<div class="card" id="chartCard">
  <h2>Potencia recibida vs. tiempo</h2>
  <canvas id="powerChart"></canvas>
  <div class="note">Se muestran las redes visibles según el rango de potencia seleccionado. Historial recopilado desde que se abre esta página.</div>
  <div class="chart-legend" id="chartLegend"></div>
</div>
<div class="card" id="sel">Toca un punto del radar para ver sus datos.</div>

<div class="card">
  <div class="bar">
    <button class="primary" id="btnCsv">Descargar CSV</button>
    <button id="btnPause">Pausar</button>
    <button id="btnClear">Limpiar</button>
    <input id="filter" type="search" placeholder="Filtrar por SSID, BSSID, seguridad…">
  </div>
</div>

<div class="card">
  <h2>Lista de redes</h2>
  <div class="tw"><table><thead><tr id="head"></tr></thead><tbody id="body"></tbody></table></div>
</div>

<script>
const $ = id => document.getElementById(id);
const TAU = Math.PI * 2, SWEEP_MS = 4000, SECTORS = 14, STALE_S = 30;
const COLS = [["origin","Origen"],["ssid","SSID"],["bssid","BSSID"],["ch","Canal"],["rssi","RSSI"],["rssi_max","RSSI máx"],
  ["sec","Seguridad"],["hidden","Oculta"],["first","Primera vez"],["last","Última vez"],["n","Detecciones"]];

let data = [], spectrum = new Array(81).fill(0), up = 0, baseMs = 0, paused = false;
let sortKey = "rssi", sortDir = -1, selected = null;
let minPower = -100, maxPower = -20;
const historyByBssid = {};
const HISTORY_SECONDS = 120;
const chartColors = ["#3ddc84","#36d6ff","#ffb020","#ff4d4d","#c792ea","#f78c6c","#82aaff","#e6ee9c","#80cbc4","#f06292"];
const signalPower = d => Number.isFinite(d.rssi_filtered) ? d.rssi_filtered : d.rssi;
const powerVisible = d => signalPower(d) >= minPower && signalPower(d) <= maxPower;
function updatePowerControls() {
  $("minPower").value = minPower; $("maxPower").value = maxPower;
  $("minPowerValue").textContent = minPower + " dBm";
  $("maxPowerValue").textContent = maxPower + " dBm";
  $("powerRangeText").textContent = "Mostrando señales entre " + minPower + " y " + maxPower + " dBm";
}
function setPowerLimit(which, value) {
  value = Number(value);
  if (which === "min") minPower = Math.min(value, maxPower);
  else maxPower = Math.max(value, minPower);
  updatePowerControls();
  syncBlips();
  render();
}

const blips = {};                 // bssid -> {d, r, a, tr}

const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const fmtTime = s => new Date(baseMs + s * 1000).toLocaleString();
const hash = s => { let h = 0; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return (h % 1000) / 1000; };

function secColor(sec) {
  if (sec === "Abierta") return "#ff4d4d";
  if (sec.includes("WPA3")) return "#36d6ff";
  if (sec.includes("WPA2")) return "#3ddc84";
  return "#ffb020";
}

/* ---------------- Radar ---------------- */
const cv = $("radar"), ctx = cv.getContext("2d");
let S = 0, cx = 0, cy = 0, R = 0;

function resize() {
  S = Math.min(cv.parentElement.clientWidth - 8, 700);
  const dpr = window.devicePixelRatio || 1;
  cv.style.width = S + "px"; cv.style.height = S + "px";
  cv.width = S * dpr; cv.height = S * dpr;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  cx = cy = S / 2; R = S / 2 - 34;
}

// Posición esquemática combinada: R1 ocupa la zona interior y R2 la exterior.
// No representa distancia física; los límites se calibran con pruebas.
const clamp01 = x => Math.min(1, Math.max(0, x));
const rssiToR = rssi => R * (0.06 + 0.94 * clamp01((-rssi - 30) / 65));
function combinedRadius(d) {
  const r1 = Number.isFinite(d.rssi_r1) ? d.rssi_r1 : null;
  const r2 = Number.isFinite(d.rssi_r2) ? d.rssi_r2 : null;
  // Si R2 recibe mejor, ubicarlo en su zona exterior para evitar reinicio al centro.
  if (r2 !== null && (r1 === null || r2 > r1)) {
    return R * (0.68 + 0.28 * clamp01((-r2 - 30) / 65));
  }
  if (r1 !== null) return R * (0.06 + 0.58 * clamp01((-r1 - 30) / 65));
  return rssiToR(signalPower(d));
}
const sectorStart = ch => (Math.min(Math.max(ch, 1), 14) - 1) / SECTORS * TAU - Math.PI / 2;

function blipAngle(d) {
  return sectorStart(d.ch) + (0.12 + 0.76 * hash(d.bssid)) * TAU / SECTORS;
}

function sectorActivity(ch) {
  const c = Math.min(7 + 5 * ch, 80);
  let m = 0;
  for (let i = c - 3; i <= c + 3; i++) if (i >= 0 && i <= 80) m = Math.max(m, spectrum[i]);
  return m;
}

function syncBlips() {
  const seen = {};
  data.filter(d => powerVisible(d) && (selected === null || d.bssid === selected)).forEach(d => {
    seen[d.bssid] = 1;
    const tr = combinedRadius(d);
    if (!blips[d.bssid]) blips[d.bssid] = { d, r: tr, tr, a: blipAngle(d) };
    else { blips[d.bssid].d = d; blips[d.bssid].tr = tr; blips[d.bssid].a = blipAngle(d); }
  });
  Object.keys(blips).forEach(k => { if (!seen[k]) delete blips[k]; });
}

function draw(now) {
  ctx.clearRect(0, 0, S, S);

  // fondo
  const bg = ctx.createRadialGradient(cx, cy, 0, cx, cy, R);
  bg.addColorStop(0, "#0c1f12"); bg.addColorStop(1, "#050a07");
  ctx.fillStyle = bg; ctx.beginPath(); ctx.arc(cx, cy, R, 0, TAU); ctx.fill();

  // anillos de dBm
  ctx.lineWidth = 1; ctx.font = "10px monospace";
  [-40, -55, -70, -85].forEach(dbm => {
    const r = rssiToR(dbm);
    ctx.strokeStyle = "#1c4a2c"; ctx.beginPath(); ctx.arc(cx, cy, r, 0, TAU); ctx.stroke();
    ctx.fillStyle = "#3b7a52"; ctx.fillText(dbm + " dBm", cx + 4, cy - r + 11);
  });
  ctx.strokeStyle = "#2a6b40"; ctx.beginPath(); ctx.arc(cx, cy, R, 0, TAU); ctx.stroke();

  // radios por canal + etiquetas
  ctx.textAlign = "center"; ctx.textBaseline = "middle";
  for (let ch = 1; ch <= SECTORS; ch++) {
    const a0 = sectorStart(ch), am = a0 + TAU / SECTORS / 2;
    ctx.strokeStyle = "#143822";
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + R * Math.cos(a0), cy + R * Math.sin(a0)); ctx.stroke();
    ctx.fillStyle = "#6fb88a";
    ctx.fillText("CH" + ch, cx + (R + 24) * Math.cos(am), cy + (R + 24) * Math.sin(am));

    // anillo de espectro (nRF24)
    const act = sectorActivity(ch);
    ctx.strokeStyle = `hsla(${120 - act * 1.2},85%,50%,${0.25 + act / 140})`;
    ctx.lineWidth = 7;
    ctx.beginPath(); ctx.arc(cx, cy, R + 7, a0 + 0.02, a0 + TAU / SECTORS - 0.02); ctx.stroke();
    ctx.lineWidth = 1;
  }
  ctx.textAlign = "left"; ctx.textBaseline = "alphabetic";

  // barrido
  const sweep = ((now % SWEEP_MS) / SWEEP_MS) * TAU - Math.PI / 2;
  const steps = 44, step = 0.028;
  for (let i = 0; i < steps; i++) {
    const a1 = sweep - i * step, a0 = a1 - step;
    ctx.fillStyle = `rgba(61,220,132,${0.28 * (1 - i / steps)})`;
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, R, a0, a1); ctx.closePath(); ctx.fill();
  }
  ctx.strokeStyle = "rgba(120,255,170,.9)"; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + R * Math.cos(sweep), cy + R * Math.sin(sweep)); ctx.stroke();
  ctx.lineWidth = 1;

  // puntos
  const labels = [];
  Object.values(blips).forEach(b => {
    b.r += (b.tr - b.r) * 0.16;
    const x = cx + b.r * Math.cos(b.a), y = cy + b.r * Math.sin(b.a);
    b.x = x; b.y = y;
    const age = ((((sweep - b.a) % TAU) + TAU) % TAU) / TAU;     // 0 = recien barrido
    const stale = (up - b.d.last) > STALE_S;
    const isSel = selected === b.d.bssid;
    const col = isSel ? "#ff3030" : (stale ? "#555555" : secColor(b.d.sec));
    const pulse = isSel ? (0.5 + 0.5 * Math.sin(now / 180)) : 1;
    const alpha = isSel ? 0.45 + 0.55 * pulse : (stale ? 0.5 : 0.3 + 0.7 * (1 - age));
    const size = (isSel ? 7 + 2.5 * pulse : 4.5) + (age < 0.04 ? 2.5 : 0);

    ctx.globalAlpha = alpha * 0.45; ctx.fillStyle = col;
    ctx.beginPath(); ctx.arc(x, y, size + (isSel ? 8 : 5), 0, TAU); ctx.fill();
    ctx.globalAlpha = alpha;
    ctx.fillStyle = col;
    ctx.beginPath(); ctx.arc(x, y, size, 0, TAU); ctx.fill();
    if (isSel) { ctx.strokeStyle = "#ff7777"; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, y, size + 5 + 3 * pulse, 0, TAU); ctx.stroke(); ctx.lineWidth = 1; }
    ctx.globalAlpha = 1;
    if (isSel || (!stale && age < 0.1)) labels.push([b, x, y, isSel]);
  });
  ctx.font = "11px monospace";
  labels.forEach(([b, x, y, isSel]) => {
    const t = b.d.ssid || "(oculta)";
    ctx.fillStyle = isSel ? "#fff" : "rgba(214,245,224,.85)";
    ctx.textAlign = x > cx ? "left" : "right";
    ctx.fillText(t, x + (x > cx ? 10 : -10), y - 8);
  });
  ctx.textAlign = "left";

  // centro
  ctx.fillStyle = "#9dffc0"; ctx.beginPath(); ctx.arc(cx, cy, 3, 0, TAU); ctx.fill();

  requestAnimationFrame(draw);
}

cv.addEventListener("pointerdown", e => {
  const rect = cv.getBoundingClientRect();
  const x = e.clientX - rect.left, y = e.clientY - rect.top;
  let best = null, bd = 22;
  Object.values(blips).forEach(b => {
    const d = Math.hypot(b.x - x, b.y - y);
    if (d < bd) { bd = d; best = b; }
  });
  select(best ? best.d.bssid : null);
});

/* ---------------- Panel, tabla, datos ---------------- */
function select(bssid) {
  selected = bssid;
  syncBlips();
  const d = data.find(x => x.bssid === bssid);
  $("sel").innerHTML = d
    ? `<b>${esc(d.ssid || "(oculta)")}</b><br>
       BSSID ${d.bssid} · Canal ${d.ch} · Seguridad ${esc(d.sec)}<br>
       RSSI ${d.rssi} dBm (máx ${d.rssi_max}) · Detecciones ${d.n}<br>
       Visto: ${fmtTime(d.first)} → ${fmtTime(d.last)}`
    : "Toca un punto del radar para ver sus datos.";
  render();
  drawPowerChart();
}

function buildHead() {
  $("head").innerHTML = COLS.map(([k, t]) =>
    `<th data-k="${k}" class="${k === sortKey ? "sorted" + (sortDir > 0 ? " asc" : "") : ""}">${t}</th>`).join("");
  document.querySelectorAll("th").forEach(th => th.onclick = () => {
    const k = th.dataset.k;
    if (sortKey === k) sortDir = -sortDir; else { sortKey = k; sortDir = 1; }
    buildHead(); render();
  });
}

function render() {
  const q = $("filter").value.toLowerCase();
  const rows = data
    .filter(d => powerVisible(d))
    .filter(d => (d.origin + " " + d.ssid + " " + d.bssid + " " + d.sec).toLowerCase().includes(q))
    .sort((a, b) => (a[sortKey] > b[sortKey] ? 1 : a[sortKey] < b[sortKey] ? -1 : 0) * sortDir);
  $("count").textContent = data.filter(powerVisible).length;
  $("body").innerHTML = rows.map(d => `<tr class="row ${d.bssid === selected ? "on" : ""}" data-b="${d.bssid}">
    <td>${esc(d.origin)}</td><td>${esc(d.ssid || "(no disponible desde R2)")}</td><td>${d.bssid}</td><td>${d.ch}</td><td>${d.rssi}</td>
    <td>${d.rssi_max}</td><td>${esc(d.sec || "No reportada")}</td><td>${d.hidden ? "Sí" : "No"}</td>
    <td>${fmtTime(d.first)}</td><td>${fmtTime(d.last)}</td><td>${d.n}</td></tr>`).join("");
  document.querySelectorAll("tr.row").forEach(tr => tr.onclick = () => select(tr.dataset.b === selected ? null : tr.dataset.b));
}

const chartCanvas = $("powerChart"), chartCtx = chartCanvas.getContext("2d");
function chartColor(i) { return chartColors[i % chartColors.length]; }
function drawPowerChart() {
  const w = chartCanvas.clientWidth || chartCanvas.parentElement.clientWidth;
  const h = 260, dpr = window.devicePixelRatio || 1;
  chartCanvas.style.height = h + "px";
  chartCanvas.width = Math.max(1, Math.floor(w * dpr));
  chartCanvas.height = Math.floor(h * dpr);
  chartCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
  chartCtx.clearRect(0, 0, w, h);
  const left=48,right=12,top=12,bottom=30,pw=w-left-right,ph=h-top-bottom;
  chartCtx.font="11px monospace"; chartCtx.strokeStyle="#1f3025"; chartCtx.fillStyle="#6f8f7a";
  chartCtx.textAlign="right"; chartCtx.textBaseline="middle";
  for(let db=-100;db<=-20;db+=20){
    const y=top+(-20-db)/80*ph;
    chartCtx.beginPath();chartCtx.moveTo(left,y);chartCtx.lineTo(w-right,y);chartCtx.stroke();
    chartCtx.fillText(db+" dBm",left-7,y);
  }
  const now=Date.now()/1000,start=now-HISTORY_SECONDS;
  chartCtx.textAlign="center";chartCtx.textBaseline="top";
  [0,30,60,90,120].forEach(sec=>{
    const x=left+sec/120*pw;
    chartCtx.beginPath();chartCtx.moveTo(x,top);chartCtx.lineTo(x,top+ph);chartCtx.stroke();
    chartCtx.fillText("-"+(120-sec)+"s",x,top+ph+7);
  });
  const devices=data.filter(d => powerVisible(d) && (selected === null || d.bssid === selected)), ids=Object.keys(historyByBssid);
  devices.forEach((d,i)=>{
    const arr=historyByBssid[d.bssid]||[], colorIndex=ids.indexOf(d.bssid);
    chartCtx.strokeStyle=chartColor(colorIndex<0?i:colorIndex);chartCtx.lineWidth=1.8;
    chartCtx.beginPath();let started=false;
    arr.forEach(pt=>{
      if(pt.t<start||pt.t>now||pt.r<minPower||pt.r>maxPower){started=false;return;}
      const x=left+(pt.t-start)/HISTORY_SECONDS*pw,y=top+(-20-pt.r)/80*ph;
      if(!started){chartCtx.moveTo(x,y);started=true;}else chartCtx.lineTo(x,y);
    });
    chartCtx.stroke();
  });
  $("chartLegend").innerHTML=devices.map((d,i)=>{
    const ci=ids.indexOf(d.bssid);
    return `<span><i style="background:${chartColor(ci<0?i:ci)}"></i>${esc(d.ssid||d.bssid)}</span>`;
  }).join("");
}
function recordHistory(devices){
  const now=Date.now()/1000;
  devices.forEach(d=>{
    const arr=historyByBssid[d.bssid]||[];
    const lastN=arr.length?arr[arr.length-1].n:null;
    if(lastN!==d.n) arr.push({t:now,r:signalPower(d),n:d.n});
    while(arr.length&&arr[0].t<now-HISTORY_SECONDS)arr.shift();
    historyByBssid[d.bssid]=arr;
  });
}

async function load() {
  if (paused) return;
  try {
    const r = await fetch("/api", { cache: "no-store" });
    const j = await r.json();
    up = j.up; baseMs = Date.now() - j.up * 1000;
    const byBssid = new Map();
    (j.devices || []).forEach(d => byBssid.set(d.bssid, {
      ...d, origin: "Local R1", rssi_r1: Number(d.rssi_filtered ?? d.rssi), rssi_r2: null
    }));
    (j.remote_devices || []).forEach(d => {
      const existing = byBssid.get(d.bssid);
      if (existing) {
        existing.rssi_r2 = Number(d.rssi);
        existing.origin = "R1 + R2";
        existing.rssi_max = Math.max(Number(existing.rssi_max ?? existing.rssi), Number(d.rssi));
        existing.last = Math.max(Number(existing.last || 0), Number(d.last || 0));
        existing.n = Number(existing.n || 0) + Number(d.n || 0);
      } else {
        byBssid.set(d.bssid, {
          origin: "Remoto R2", ssid: "", bssid: d.bssid, ch: d.ch, rssi: d.rssi,
          rssi_filtered: d.rssi, rssi_r1: null, rssi_r2: Number(d.rssi), rssi_max: d.rssi,
          sec: "", hidden: 0, first: d.first, last: d.last, n: d.n
        });
      }
    });
    data = Array.from(byBssid.values()); spectrum = j.spectrum || new Array(81).fill(0);
    recordHistory(data);
    syncBlips(); render(); drawPowerChart();
    $("status").textContent = new Date().toLocaleTimeString();
  } catch (e) {
    $("status").innerHTML = '<span class="bad">Sin conexión con la Pico</span>';
  }
}

const csvCell = v => '"' + String(v).replace(/"/g, '""') + '"';
function downloadCsv() {
  const head = COLS.map(c => csvCell(c[1])).join(",");
  const rows = data.map(d => [csvCell(d.origin), csvCell(d.ssid || ""), csvCell(d.bssid), d.ch, d.rssi, d.rssi_max, csvCell(d.sec || ""),
    csvCell(d.hidden ? "Sí" : "No"), csvCell(fmtTime(d.first)), csvCell(fmtTime(d.last)), d.n].join(","));
  const blob = new Blob(["\ufeff" + head + "\n" + rows.join("\n")], { type: "text/csv;charset=utf-8" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "wifi_radar_" + new Date().toISOString().slice(0, 19).replace(/[:T]/g, "-") + ".csv";
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

$("btnCsv").onclick = downloadCsv;
$("btnPause").onclick = () => {
  paused = !paused; $("btnPause").textContent = paused ? "Reanudar" : "Pausar";
  if (!paused) load();
};
$("btnClear").onclick = async () => {
  if (confirm("¿Borrar todos los datos acumulados?")) { await fetch("/clear"); selected = null; select(null); load(); }
};
$("filter").oninput = render;
$("minPower").oninput = e => setPowerLimit("min", e.target.value);
$("maxPower").oninput = e => setPowerLimit("max", e.target.value);
$("resetPower").onclick = () => {
  minPower = -100; maxPower = -20; updatePowerControls(); syncBlips(); render(); drawPowerChart();
};

window.addEventListener("resize", resize);

buildHead(); updatePowerControls(); resize(); load();
setInterval(load, 1000);
requestAnimationFrame(draw);
</script>
</body>
</html>
