// REEL THEME: one fixed set of colours and fonts. Change them here and every reel follows.
const THEME = {
  W: 1080, H: 1920, fps: 30,
  color: {
    bg: '#F7FAFD', bg2: '#DDEAF9',                    // light background
    text: '#06163C', mute: '#536079', card: '#FFFFFF', line: '#D5E5F8',
    blue: '#1650C4', blueDark: '#0B3D91',             // brand, solution, relief
    coral: '#E3575F', coralSoft: '#FFF0F1',           // the ONE key phrase, warning, loss
    navy: '#04122F', navy2: '#0A2A55'                 // dramatic moment only
  },
  font: '"Manrope","Anek Devanagari",sans-serif',
  safe: { l: 90, r: 960, t: 250, b: 1500 }            // clear of Instagram's buttons
};
const C = THEME.color, W = THEME.W, H = THEME.H;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = {
  out: x => 1 - Math.pow(1 - x, 4), inOut: x => x < .5 ? 8 * x ** 4 : 1 - Math.pow(-2 * x + 2, 4) / 2,
  in: x => x ** 3, back: x => 1 + 2.4 * Math.pow(x - 1, 3) + 1.4 * Math.pow(x - 1, 2), lin: x => x
};
const P = (t, at, d = .5, e = 'out') => ease[e](clamp((t - at) / d));
const mix = (a, b, p) => a + (b - a) * p;
let g;
const use = ctx => { g = ctx };
function at(x, y, s, r, fn, alpha = 1) {
  g.save(); g.translate(x, y); g.rotate(r || 0); g.scale(s, s); g.globalAlpha *= clamp(alpha); fn(); g.restore();
}
function rr(x, y, w, h, r, fill, stroke, lw = 6) {
  g.beginPath(); g.roundRect(x, y, w, h, r);
  if (fill) { g.fillStyle = fill; g.fill() } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw; g.stroke() }
}
const setFont = (s, w = 800) => { g.font = `${w} ${s}px ${THEME.font}` };
function text(s, x, y, size, color = C.text, align = 'left', weight = 800, max = 0) {
  setFont(size, weight);
  if (max) { const w = g.measureText(s).width; if (w > max) setFont(size * max / w, weight) }
  g.textAlign = align; g.textBaseline = 'alphabetic'; g.fillStyle = color; g.fillText(s, x, y);
}
// Headline line: words rise one after another. mark: true = coral key phrase, 'blue' = solution.
function line(s, x, y, size, t, start, { color = C.text, align = 'left', mark = false, max = 870, stagger = .07 } = {}) {
  setFont(size); let w = g.measureText(s).width;
  if (w > max) { size *= max / w; setFont(size); w = g.measureText(s).width }
  const x0 = align === 'center' ? x - w / 2 : x;
  if (mark) color = mark === 'blue' ? C.blue : C.coral;   // key phrase in one brand colour
  let cx = x0; const sp = g.measureText(' ').width;
  s.split(' ').forEach((wd, i) => {
    const p = P(t, start + i * stagger, .4);
    setFont(size); const ww = g.measureText(wd).width;
    if (p > 0) at(cx, y + (1 - p) * size * .5, 1, 0, () => text(wd, 0, 0, size, color), p * 1.4);
    cx += ww + sp;
  });
}
function background(T, dark = false) {
  const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, dark ? C.navy2 : C.bg); gr.addColorStop(1, dark ? C.navy : C.bg2);
  g.fillStyle = gr; g.fillRect(0, 0, W, H);
  // the website's dashed network ring, turning slowly
  g.save(); g.translate(860, 1180); g.rotate(T * .03); g.strokeStyle = dark ? 'rgba(255,255,255,.12)' : 'rgba(22,80,196,.17)'; g.lineWidth = 4; g.setLineDash([16, 20]);
  for (const r of [520, 800]) { g.beginPath(); g.arc(0, 0, r, 0, 7); g.stroke() } g.restore();
}
function blueFill(x, y, w, h) { const q = g.createLinearGradient(x, y + h, x + w, y); q.addColorStop(0, C.blueDark); q.addColorStop(1, C.blue); return q }
function header(tag, dark = false) {
  setFont(40); const w = g.measureText(tag).width + 56;
  rr(90, 160, w, 72, 36, dark ? 'rgba(255,255,255,.12)' : C.coralSoft, dark ? null : '#F4D5D8', 3); text(tag, 90 + w / 2, 210, 40, dark ? '#fff' : C.coral, 'center');
}
function shadow(fn, y = 18, b = 40) { g.save(); g.shadowColor = 'rgba(11,61,145,.24)'; g.shadowBlur = b; g.shadowOffsetY = y; fn(); g.restore() }
// ---- Objects ----
function packBase(name, max = 340) {      // shared pouch: centred, about 400 x 540
  shadow(() => rr(-200, -270, 400, 540, 22, C.navy2));
  g.fillStyle = C.navy; g.fillRect(-200, -240, 400, 12); g.fillRect(-200, 228, 400, 12);
  g.strokeStyle = 'rgba(255,255,255,.22)'; g.lineWidth = 4;
  for (let x = -180; x < 200; x += 24) for (const [a, b] of [[-263, -247], [247, 263]]) { g.beginPath(); g.moveTo(x, a); g.lineTo(x, b); g.stroke() }
  name.forEach((n, k) => text(n, 0, (name.length > 1 ? -146 : -118) + k * 82, name.length > 1 ? 90 : 104, '#fff', 'center', 800, max));
  rr(-160, 160, 320, 54, 10, '#fff'); text('SHELF LIFE: खत्म', 0, 199, 34, C.coral, 'center', 800, 290);
}
function chip(x, y, r, s = 1) {           // one wavy potato chip
  g.save(); g.translate(x, y); g.rotate(r); g.scale(s, s); g.beginPath();
  for (let i = 0; i <= 48; i++) { const a = i * Math.PI / 24, w = 1 + .045 * Math.sin(a * 9); g[i ? 'lineTo' : 'moveTo'](78 * w * Math.cos(a), 56 * w * Math.sin(a)) }
  g.closePath(); g.fillStyle = '#F7C948'; g.fill(); g.strokeStyle = '#D99A1C'; g.lineWidth = 6; g.stroke(); g.clip(); g.lineWidth = 5; g.strokeStyle = 'rgba(217,154,28,.55)';
  for (let k = -48; k <= 48; k += 24) { g.beginPath(); g.moveTo(k - 14, -60); g.quadraticCurveTo(k + 14, 0, k - 14, 60); g.stroke() } g.restore();
}
function packet() { packBase(['Chips']); chip(-66, 0, -.5); chip(70, -6, .45); chip(2, 78, .05, 1.08) }
function chocoPack() { packBase(['Chocolates']); g.save(); g.translate(0, 34); g.scale(1.25, 1.25); ICON.chocolate(); g.restore() }
function fmcgPack() {                     // intro only: a general FMCG pack with several products on it
  packBase(['FMCG', 'Products']);
  chip(-108, 62, -.4, .62);
  g.save(); g.translate(0, 58); g.scale(.62, .62); ICON.chocolate(); g.restore();
  chip(110, 62, .4, .62);
}
function ticket(on = true) {              // centred, 300 x 160; on=false is the greyed, blocked credit
  shadow(() => { g.fillStyle = on ? blueFill(-150, -80, 300, 160) : '#C9D8EA'; g.beginPath(); g.moveTo(-150, -80); g.lineTo(150, -80); g.lineTo(150, -24); g.arc(150, 0, 24, -Math.PI / 2, Math.PI / 2, true);
    g.lineTo(150, 80); g.lineTo(-150, 80); g.lineTo(-150, 24); g.arc(-150, 0, 24, Math.PI / 2, -Math.PI / 2, true); g.closePath(); g.fill() }, 10, 24);
  g.save(); g.setLineDash([10, 10]); g.strokeStyle = on ? 'rgba(255,255,255,.55)' : 'rgba(6,22,60,.3)'; g.lineWidth = 4; g.beginPath(); g.moveTo(-88, -66); g.lineTo(-88, 66); g.stroke(); g.restore();
  text('ITC', 28, 32, 92, on ? '#fff' : C.mute, 'center');
}
function stamp(s, x, y, t, start, { size = 104, rot = -.2, color = C.coral, fill = null } = {}) {
  if (t < start) return; const p = P(t, start, .16, 'in');
  at(x, y, mix(2.6, 1, p), rot, () => { setFont(size); const w = g.measureText(s).width + 70, h = size * 1.5;
    rr(-w / 2, -h / 2, w, h, 16, fill || '#fff', color, 12); rr(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 8, null, color, 4);
    text(s, 0, size * .34, size, color, 'center') }, p * 2);
}
function bubble(s, x, y, t, start, { col = C.card, tc = C.text, size = 60, tail = 'left' } = {}) {
  const p = P(t, start, .45, 'back'); if (t < start) return;
  setFont(size); const w = g.measureText(s).width + 80, h = size * 2.05;
  at(x, y, Math.max(.01, p), 0, () => { const ox = tail === 'left' ? 0 : -w; rr(ox, -h, w, h, 34, col); g.beginPath();
    if (tail === 'left') { g.moveTo(50, -4); g.lineTo(20, 38); g.lineTo(110, -4) } else { g.moveTo(-50, -4); g.lineTo(-20, 38); g.lineTo(-110, -4) }
    g.fillStyle = col; g.fill(); text(s, ox + 40, -h / 2 + size * .34, size, tc) });
}
function tick(x, y, s, p, col = C.blue) {
  if (p <= 0) return; g.save(); g.translate(x, y); g.scale(s, s); g.strokeStyle = col; g.lineWidth = 13; g.lineCap = g.lineJoin = 'round'; g.setLineDash([120]); g.lineDashOffset = 120 * (1 - p);
  g.beginPath(); g.moveTo(-30, 2); g.lineTo(-8, 25); g.lineTo(34, -25); g.stroke(); g.restore();
}
function padlock(open, col) {             // centred on the body, open 0..1
  g.save(); g.translate(82 , -70); g.rotate(open * .5); g.translate(-82, -open * 34);
  g.strokeStyle = C.navy2; g.lineWidth = 34; g.beginPath(); g.moveTo(-82, 10); g.lineTo(-82, -60); g.arc(0, -60, 82, Math.PI, 0); g.lineTo(82, 10); g.stroke(); g.restore();
  shadow(() => rr(-140, -80, 280, 220, 30, col)); g.fillStyle = '#fff'; g.beginPath(); g.arc(0, 10, 28, 0, 7); g.fill(); g.fillRect(-11, 20, 22, 62);
}
function drawReel(ctx, R, T) {
  use(ctx); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1;
  background(T); let s = 0; const n = R.scenes.length;
  for (let i = 0; i < n; i++) {
    const sc = R.scenes[i], e = s + sc.dur, hard = x => x && (x.enter === 'wipe' || x.enter === 'cut'), inW = hard(sc), next = R.scenes[i + 1], outW = hard(next), k = .2;
    const a = i ? (inW ? s : s - k) : 0, b = next ? (outW ? e : e + k) : e + 1;
    if (T >= a && T < b) {
      let y = 0; if (i && !inW) y += H * (1 - P(T, s - k, 2 * k, 'inOut')); if (next && !outW) y -= H * P(T, e - k, 2 * k, 'inOut');
      g.save(); g.translate(0, y); g.beginPath(); g.rect(0, 0, W, H); g.clip(); if (sc.dark) background(T, true); sc.draw(T - (i ? s : 0), sc.dur, T); g.restore();
    }
    s = e;
  }
  let q0 = 0, dk; for (const sc of R.scenes) { if (T >= q0) dk = sc.dark || (dk && T < q0 + .2 && sc.enter !== 'cut'); q0 += sc.dur }
  if (!R.hideHeader || !R.hideHeader(T)) header(R.tag, dk);
  s = 0; for (const sc of R.scenes) { if (sc.enter === 'wipe') { const q = (T - s + .28) / .56; if (q > 0 && q < 1) {
    const l = mix(-300, W + 300, ease.inOut(clamp(q * 2 - 1))), r = mix(-300, W + 300, ease.inOut(clamp(q * 2)));
    g.fillStyle = blueFill(0, 0, W, H); g.beginPath(); g.moveTo(l + 150, 0); g.lineTo(r + 150, 0); g.lineTo(r - 150, H); g.lineTo(l - 150, H); g.fill() } } s += sc.dur }
}

// ---- Icons: 200 x 200 line-and-fill, centred. Used inside tile() ----
const ic = (c, w = 11) => { g.strokeStyle = c; g.fillStyle = c; g.lineWidth = w; g.lineCap = g.lineJoin = 'round' };
const pl = (...p) => { g.beginPath(); p.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)) };
const ICON = {
  factory(t) { ic(C.blue); pl([-80, 70], [-80, -5], [-30, -38], [-30, -5], [20, -38], [20, 70]); g.closePath(); g.fill(); g.fillStyle = C.blueDark; g.fillRect(34, -62, 44, 132); g.fillStyle = '#fff'; for (const x of [-62, -28, 6 - 14]) g.fillRect(x, 20, 20, 22);
    for (let i = 0; i < 3; i++) { const q = (t * .6 + i / 3) % 1; g.globalAlpha = (1 - q) * .55; g.fillStyle = C.mute; g.beginPath(); g.arc(56 + q * 26, -72 - q * 40, 8 + q * 15, 0, 7); g.fill() } },
chocolate() { const b = '#6B3A22', d = '#4E2816'; g.save(); g.rotate(.14); g.beginPath(); g.roundRect(-52, -86, 104, 130, 10); g.fillStyle = b; g.fill(); g.strokeStyle = d; g.lineWidth = 6;
    for (const x of [-26, 26]) for (const y of [-60, -20]) { g.beginPath(); g.roundRect(x - 19, y - 16, 38, 32, 5); g.fillStyle = '#84492C'; g.fill(); g.stroke() }
    g.fillStyle = C.coral; g.beginPath(); g.moveTo(-60, 0); for (let i = 0; i < 6; i++) { g.lineTo(-50 + i * 20, i % 2 ? 0 : -14) } g.lineTo(60, 0); g.lineTo(60, 88); g.lineTo(-60, 88); g.closePath(); g.fill(); g.fillStyle = '#fff'; g.fillRect(-60, 28, 120, 26); g.restore() },
  soap() { ic(C.blue); g.beginPath(); g.roundRect(-76, -18, 152, 82, 34); g.fill(); g.strokeStyle = '#fff'; g.lineWidth = 7; g.beginPath(); g.roundRect(-46, 2, 92, 42, 20); g.stroke(); g.strokeStyle = '#8DB4F0'; for (const [x, y, r] of [[-30, -48, 14], [12, -62, 20], [50, -42, 11]]) { g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke() } },
  clock(t) { ic(C.coral); g.beginPath(); g.arc(0, 0, 72, 0, 7); g.stroke(); g.rotate(t * 5); pl([0, 0], [0, -50]); g.stroke(); g.rotate(-t * 4.4); pl([0, 0], [32, 0]); g.stroke() },
  bin() { ic(C.coral); pl([-52, -34], [-42, 74], [42, 74], [52, -34]); g.closePath(); g.fill(); g.fillRect(-68, -58, 136, 16); g.fillRect(-20, -76, 40, 16); g.strokeStyle = '#fff'; g.lineWidth = 8; for (const x of [-20, 0, 20]) { pl([x, -14], [x * .9, 54]); g.stroke() } },
  gst() { text('GST', 0, 28, 78, C.blue, 'center') },
  box() { ic(C.blue); g.beginPath(); g.roundRect(-64, -46, 128, 114, 10); g.fill(); g.fillStyle = C.blueDark; g.fillRect(-74, -66, 148, 34); g.fillStyle = '#fff'; g.fillRect(-14, -66, 28, 62) },
  gear(t) { ic(C.blue); g.rotate(t); for (let i = 0; i < 8; i++) { g.rotate(Math.PI / 4); g.fillRect(-13, -78, 26, 40) } g.beginPath(); g.arc(0, 0, 54, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(0, 0, 22, 0, 7); g.fill() },
  machine(t) { ic(C.blueDark); g.beginPath(); g.roundRect(-78, 14, 156, 56, 10); g.fill(); g.fillStyle = C.blue; g.fillRect(-60, -70, 34, 86); g.fillRect(-60, -70, 104, 26); const d = 14 * Math.abs(Math.sin(t * 5)); g.fillStyle = C.coral; g.fillRect(18, -46 + d, 24, 42); g.fillStyle = '#fff'; for (const x of [-46, 0, 46]) { g.beginPath(); g.arc(x, 42, 10, 0, 7); g.fill() } },
  person() { ic(C.blue); g.beginPath(); g.arc(0, -30, 36, 0, 7); g.fill(); g.beginPath(); g.arc(0, 78, 68, Math.PI, 0); g.closePath(); g.fill() },
  share() { ic('#fff', 12); pl([-66, 6], [70, -62], [18, 72], [-8, 20]); g.closePath(); g.fill(); g.strokeStyle = C.blue; g.lineWidth = 8; pl([-8, 20], [66, -58]); g.stroke() },
  heart() { ic(C.coral); g.beginPath(); g.moveTo(0, 64); g.bezierCurveTo(-120, -10, -60, -90, 0, -34); g.bezierCurveTo(60, -90, 120, -10, 0, 64); g.fill() },
  save() { ic(C.blue); pl([-46, -72], [46, -72], [46, 72], [0, 34], [-46, 72]); g.closePath(); g.fill() },
  comment() { ic(C.blue); g.beginPath(); g.roundRect(-72, -62, 144, 100, 28); g.fill(); pl([-40, 30], [-50, 74], [4, 34]); g.closePath(); g.fill(); g.fillStyle = '#fff'; for (const x of [-32, 0, 32]) { g.beginPath(); g.arc(x, -12, 9, 0, 7); g.fill() } },
  reverse(t) { ic(C.coral, 18); g.beginPath(); g.arc(0, 0, 56, -.6, 3.9); g.stroke(); g.save(); g.rotate(-.6); g.beginPath(); g.moveTo(24, 6); g.lineTo(88, 6); g.lineTo(56, -40); g.closePath(); g.fill(); g.restore() }
};
// White app-style tile: springs in, then floats gently so the screen never feels still.
function tile(name, x, y, t, start, { s = 1, label = '', from = [0, 160], rot = 0, out = 1e9, bg = C.card } = {}) {
  if (t < start) return; const p = P(t, start, .45, 'back'), q = P(t, out, .25, 'in'); if (q >= 1) return;
  const fl = Math.sin(t * 2.6 + x) * 7;
  at(x + from[0] * (1 - p), y + from[1] * (1 - p) + fl, Math.max(.01, p * (1 - q)) * s, rot + Math.sin(t * 1.9 + y) * .025, () => {
    shadow(() => rr(-115, -115, 230, label ? 290 : 230, 46, bg)); g.save(); ICON[name](t); g.restore(); if (label) text(label, 0, 150, 44, bg === C.card ? C.text : '#fff', 'center', 800, 205) }, p * 2);
}
// Finger tap with ripple, for share / follow moments
function tap(x, y, t, when) {
  const p = P(t, when - .5, .45), o = P(t, when + .55, .25); if (p <= 0 || o >= 1) return;
  const r = P(t, when, .5); if (r > 0 && r < 1) { g.save(); g.globalAlpha *= 1 - r; g.strokeStyle = C.coral; g.lineWidth = 10; g.beginPath(); g.arc(x, y, 30 + r * 110, 0, 7); g.stroke(); g.restore() }
  const press = t > when - .08 && t < when + .12 ? .86 : 1;
  at(x + 14 + (1 - p) * 200, y + 14 + (1 - p) * 220, 1.15 * press, -.3, () => { shadow(() => { rr(-22, -10, 44, 130, 22, '#fff', C.navy2, 7); rr(-48, 74, 118, 104, 36, '#fff', C.navy2, 7); rr(-18, 60, 36, 50, 0, '#fff') }, 8, 16) }, p * (1 - o) * 1.5);
}
// Caption pill. list = [[startTime, 'plain *key* plain'], ...]; key = colour of the *marked* words
function captions(list, u, y = 1490, key = C.coral) {
  let c = null; for (const l of list) if (u >= l[0]) c = l; if (!c || !c[1]) return;
  let size = 74; const parts = c[1].split('*').map((s, i) => [s, i % 2]); const width = () => { setFont(size); return parts.reduce((a, [s]) => a + g.measureText(s).width, 0) };
  if (width() > 800) size *= 800 / width(); const w = width(), p = P(u, c[0], .18, 'back');
  (window.LOG ||= {}).cap = [525 - w / 2 - 36, y - 76, w + 72, 116];
  at(525, y, mix(.88, 1, p), 0, () => { shadow(() => rr(-w / 2 - 36, -76, w + 72, 116, 30, 'rgba(255,255,255,.97)'), 8, 24); let x = -w / 2; for (const [s, k] of parts) { text(s, x, 8, size, k ? key : C.text); setFont(size); x += g.measureText(s).width } });
}
// Sir on screen, in his real room. A steady soft-edged wash hides the room, so no cutout edge can flicker. bg: 'room' (softened office), 'ice' or 'navy'. behind() draws between the background and sir.
const wash = document.createElement('canvas'); wash.width = W / 2; wash.height = H / 2;
let presenter = function (V, { bg = 'room', zoom = 1, y = 330, x = 0, behind = () => {}, T = 0 } = {}) {
  const w = W * zoom, h = H * zoom, ox = (W - w) / 2 + x, oy = y, navy = bg === 'navy';
  background(T, navy); g.drawImage(V.full, ox, oy, w, h);
  const c = wash.getContext('2d'); c.setTransform(.5, 0, 0, .5, 0, 0); c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, W, H);
  const q = c.createLinearGradient(0, oy, 0, oy + 900), f = clamp(oy / H), k = (navy ? [[10, 4], [42, 18], [85, 47]] : [[247, 221], [250, 234], [253, 249]]).map(([a, b]) => Math.round(mix(a, b, f))).join();
  q.addColorStop(0, `rgba(${k},1)`); q.addColorStop(.3, `rgba(${k},${navy ? .96 : .9})`); q.addColorStop(1, `rgba(${k},${navy ? .9 : .5})`); c.fillStyle = q; c.fillRect(0, oy - 4, W, H);
  c.globalCompositeOperation = 'destination-out'; c.drawImage(V.soft, ox, oy, w, h); g.drawImage(wash, 0, 0, W, H);
  const e = g.createLinearGradient(0, oy - 4, 0, oy + 120); e.addColorStop(0, `rgba(${k},1)`); e.addColorStop(1, `rgba(${k},0)`); g.fillStyle = e; g.fillRect(0, oy - 4, W, 124);
  if (navy) { g.save(); g.globalCompositeOperation = 'multiply'; g.fillStyle = '#3F78E8'; g.fillRect(0, oy + 100, W, H); const z = g.createLinearGradient(0, oy, 0, oy + 100); z.addColorStop(0, '#fff'); z.addColorStop(1, '#3F78E8'); g.fillStyle = z; g.fillRect(0, oy, W, 100); g.restore() }   // turns the glow around him brand blue
  behind(); g.drawImage(V.cut, ox, oy, w, h);   // same pixels as the room frame: only visible where a graphic passes behind him
};
// Information banner that rides on top while sir keeps talking
function banner(a, b, t, start, col = 'blue') {
  const p = P(t, start, .4, 'back'); if (t < start) return; const h = b ? 168 : 112;
  at(525, 255 + h / 2, mix(.7, 1, p), 0, () => { shadow(() => rr(-435, -h / 2, 870, h, 34, col === 'blue' ? blueFill(-435, -h / 2, 870, h) : C.coral), 10, 26); text(a, 0, b ? -8 : 24, 70, '#fff', 'center', 800, 800); if (b) text(b, 0, 58, 46, '#fff', 'center', 700, 800) }, p * 2);
}
// ---- One uncut take: smooth camera, smooth light/dark change, graphics ease out instead of cutting ----
let TAKE = null;   // set per frame by a reel: { u, zoom, navy 0..1, out 0..1 }
const cutPresenter = presenter, layer = document.createElement('canvas'); layer.width = W; layer.height = H;
function room(V, navy, z, T) {
  const w = W * z, h = H * z, ox = (W - w) / 2, oy = 415 - 620 * (z - 1), f = clamp(oy / H), c = wash.getContext('2d');
  (window.LOG ||= {}).room = [V.n, ox, oy, w, h]; background(T, navy); g.drawImage(V.full, ox, oy, w, h);
  const k = (navy ? [[10, 4], [42, 18], [85, 47]] : [[247, 221], [250, 234], [253, 249]]).map(([p, q]) => Math.round(mix(p, q, f))).join();
  c.setTransform(.5, 0, 0, .5, 0, 0); c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, W, H);
  const q = c.createLinearGradient(0, oy, 0, oy + 900); q.addColorStop(0, `rgba(${k},1)`); q.addColorStop(.3, `rgba(${k},${navy ? .96 : .9})`); q.addColorStop(1, `rgba(${k},${navy ? .9 : .5})`); c.fillStyle = q; c.fillRect(0, oy - 4, W, H);
  c.globalCompositeOperation = 'destination-out'; c.drawImage(V.soft, ox, oy, w, h); g.drawImage(wash, 0, 0, W, H);
  const e = g.createLinearGradient(0, oy - 4, 0, oy + 120); e.addColorStop(0, `rgba(${k},1)`); e.addColorStop(1, `rgba(${k},0)`); g.fillStyle = e; g.fillRect(0, oy - 4, W, 124);
  if (navy) { g.save(); g.globalCompositeOperation = 'multiply'; g.fillStyle = '#3F78E8'; g.fillRect(0, oy + 100, W, H); const m = g.createLinearGradient(0, oy, 0, oy + 100); m.addColorStop(0, '#fff'); m.addColorStop(1, '#3F78E8'); g.fillStyle = m; g.fillRect(0, oy, W, 100); g.restore() }
  return [ox, oy, w, h];
}
presenter = function (V, o = {}) {
  if (!TAKE) return cutPresenter(V, o);
  const { zoom: z, navy: n, u } = TAKE; let r;
  if (n < 1) r = room(V, false, z, u);
  if (n > 0) { const main = g; g = layer.getContext('2d'); r = room(V, true, z, u); g = main; g.save(); g.globalAlpha = n; g.drawImage(layer, 0, 0); g.restore() }
  g.save(); g.globalAlpha = 1 - TAKE.out; (o.behind || (() => {}))(); g.restore();
  g.drawImage(V.cut, ...r); g.globalAlpha = 1 - TAKE.out;
};
Object.assign(ICON, {
  rupee() { ic(C.blue); g.beginPath(); g.arc(0, 0, 78, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,255,255,.5)'; g.lineWidth = 5; g.beginPath(); g.arc(0, 0, 62, 0, 7); g.stroke(); text('₹', 0, 32, 92, '#fff', 'center') },
  store() { ic(C.blue); pl([-84, -22], [0, -78], [84, -22], [84, 74], [-84, 74]); g.closePath(); g.fill(); g.fillStyle = '#fff'; g.fillRect(-56, -4, 112, 78); g.fillStyle = C.coral; for (const [x, y] of [[-46, 38], [-10, 38], [26, 38], [-28, 6], [8, 6]]) g.fillRect(x, y, 30, 28) }
});
// Calendar whose pages flip and land on the date
function calendar(x, y, s, t, start, months, day, year) {
  const p = P(t, start, .4, 'back'); if (t < start) return; const i = Math.min(months.length - 1, Math.floor(clamp((t - start - .3) / .9) * months.length)), done = i === months.length - 1, fl = done ? 0 : ((t - start) * months.length / .9 % 1);
  at(x, y, Math.max(.01, p) * s * (done ? mix(1.12, 1, P(t, start + 1.2, .3)) : 1), Math.sin(t * 1.7) * .02, () => {
    shadow(() => rr(-190, -190, 380, 400, 40, C.card)); g.save(); g.beginPath(); g.roundRect(-190, -190, 380, 400, 40); g.clip(); g.fillStyle = C.coral; g.fillRect(-190, -190, 380, 118); g.restore();
    text(months[i], 0, -106, 72, '#fff', 'center', 800, 330); g.save(); g.scale(1, 1 - fl * .5); text(done ? day : String(28 - i * 3), 0, 98, 190, C.text, 'center'); g.restore(); text(year, 0, 176, 58, C.mute, 'center');
    for (const k of [-100, 100]) rr(k - 11, -222, 22, 66, 11, C.navy2) });
}

Object.assign(ICON, {
  chips() { g.save(); g.fillStyle = C.blue; g.beginPath(); g.roundRect(-62, -88, 124, 170, 10); g.fill(); g.fillStyle = C.blueDark; g.fillRect(-62, -76, 124, 8); g.fillRect(-62, 62, 124, 8); text('CHIPS', 0, -32, 32, '#fff', 'center'); chip(-20, 14, -.4, .44); chip(22, 16, .4, .44); g.restore() },
  book() { ic(C.blue); for (const k of [-1, 1]) { g.beginPath(); g.moveTo(0, -42); g.quadraticCurveTo(k * 40, -74, k * 84, -52); g.lineTo(k * 84, 54); g.quadraticCurveTo(k * 40, 34, 0, 64); g.closePath(); g.fillStyle = k < 0 ? C.blue : C.blueDark; g.fill() } g.strokeStyle = '#fff'; g.lineWidth = 6; for (const y of [-22, 2, 26]) for (const k of [-1, 1]) { pl([k * 18, y], [k * 66, y - 12]); g.stroke() } },
  cap() { ic(C.navy2); pl([-46, 0], [-46, 44], [46, 44], [46, 0]); g.closePath(); g.fill(); pl([0, -58], [92, -16], [0, 26], [-92, -16]); g.closePath(); g.fillStyle = C.blue; g.fill(); g.strokeStyle = C.coral; g.lineWidth = 8; pl([0, -16], [70, 2], [70, 46]); g.stroke(); g.fillStyle = C.coral; g.beginPath(); g.arc(70, 54, 12, 0, 7); g.fill() }
});
// Classroom board: slides up, then GST is written on it stroke by stroke with a pointer following
function board(x, y, t, start) {
  if (t < start) return; const p = P(t, start, .4, 'back');
  at(x, y + (1 - p) * 300, Math.max(.01, p), Math.sin(t * 1.6) * .008, () => {
    shadow(() => rr(-300, -190, 600, 380, 26, '#C08A4C')); rr(-276, -166, 552, 332, 14, C.navy2);
    const w = P(t, start + .3, .7, 'lin'), q = P(t, start + 1, .5, 'lin');
    g.save(); g.beginPath(); g.rect(-276, -166, 40 + 512 * w, 200); g.clip(); text('GST', 0, 12, 190, '#fff', 'center'); g.restore();
    g.save(); g.beginPath(); g.rect(-276, 30, 40 + 512 * q, 130); g.clip(); text('CGST + SGST + IGST', 0, 112, 50, '#BFD5F7', 'center', 700, 500); g.restore();
    g.strokeStyle = C.coral; g.lineWidth = 9; g.lineCap = 'round'; const u = P(t, start + 1.4, .35); if (u > 0) { pl([-150, 44], [-150 + 300 * u, 44]); g.stroke() }
    const k = q > 0 ? q : w, px = -236 + 480 * k, py = q > 0 ? 100 : -40 + 34 * Math.sin(t * 28); if (t < start + 1.5) { g.strokeStyle = '#fff'; g.lineWidth = 16; pl([px, py], [px + 34, py + 46]); g.stroke() } }, p * 2);
}

// Realistic picture made in ChatGPT and saved with reel.py add-image as images/<name>.png. s=1 fits a 420 px box.
const IMG = {};
function photo(name, x, y, t, start, { s = 1, label = '', from = [0, 200], rot = 0, out = 1e9, still = false } = {}) {
  if (t < start) return; const p = P(t, start, .45, 'back'), q = P(t, out, .25, 'in'); if (q >= 1) return;
  const im = IMG[name]; if (!im && window.STRICT) throw Error('missing picture images/' + name + '.png');
  const k = im ? 420 / Math.max(im.width, im.height) : 1, w = im ? im.width * k : 360, h = im ? im.height * k : 360, fl = still ? 0 : Math.sin(t * 2.6 + x) * 7;
  at(x + from[0] * (1 - p), y + from[1] * (1 - p) + fl, Math.max(.01, p * (1 - q)) * s, rot + (still ? 0 : Math.sin(t * 1.9 + y) * .02), () => {
    if (im) shadow(() => g.drawImage(im, -w / 2, -h / 2, w, h), 16, 34);
    else { g.save(); g.setLineDash([18, 14]); rr(-w / 2, -h / 2, w, h, 40, 'rgba(255,255,255,.8)', C.coral, 8); g.restore(); text('picture:', 0, -10, 44, C.mute, 'center'); text(name, 0, 46, 48, C.coral, 'center', 800, 330) }
    if (label) { setFont(46); const lw = Math.min(400, g.measureText(label).width) + 44; rr(-lw / 2, h / 2 + 10, lw, 72, 24, C.card); text(label, 0, h / 2 + 62, 46, C.text, 'center', 800, 400) } }, p * 2);
}
