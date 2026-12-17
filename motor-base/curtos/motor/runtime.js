// Motor v4 dos curtos (HyperFrames, vertical 1080x1920). Lê window.SPEC e monta cenas + timeline.
(function () {
const S = window.SPEC, W = 1080, H = 1920;
const tl = gsap.timeline({ paused: true });
const root = document.getElementById("root");
root.setAttribute("data-duration", S.dur);
const $ = (h) => { const t = document.createElement("template"); t.innerHTML = h.trim(); return t.content.firstChild; };
let _sd = 4242; const rng = () => (_sd = (_sd * 16807) % 2147483647) / 2147483647;
const stepEase = (base, dur, fps = 12) => { const e = gsap.parseEase(base); const n = Math.max(1, Math.round(dur * fps)); return p => e(Math.floor(p * n) / n); };
const lerp = (a, b, f) => a + (b - a) * f;
const clamp = (x) => Math.max(0, Math.min(1, x));
const POP = (el, t, d = .35, from = 1.3) => { tl.set(el, { opacity: 1 }, t); tl.fromTo(el, { scale: from, rotation: Math.round((rng() * 6 - 3) * 2) / 2 }, { scale: 1, duration: d, ease: stepEase("back.out(1.8)", d), immediateRender: false }, t); };
const DRAW = (el, t, d = .5) => tl.fromTo(el, { strokeDashoffset: 110 }, { strokeDashoffset: 0, duration: d, ease: stepEase("power2.inOut", d), immediateRender: false }, t);
const BG = { paper: "bg_paper.jpg", black: "bg_black.jpg", lapis: "bg_lapis_d.jpg", terra: "bg_terra.jpg" };
const IMG = (f) => "img/" + f;

// ---------------- mapa (d3, canvas) ----------------
const PAPER = "#efe4cb", SEA = "#9fc1cf", INK = "#3a2f25";
function makeMap(cv, cx, cy) {
  const ctx = cv.getContext("2d");
  const proj = d3.geoOrthographic().translate([cx, cy]).clipAngle(90).precision(.3);
  const path = d3.geoPath(proj, ctx), grat = d3.geoGraticule10();
  const rivers = { type: "FeatureCollection", features: GEO_RIV.features.filter(f => ["Nile", "Jordan", "Euphrates", "Tigris"].includes(f.properties.name)) };
  return { proj, draw(rot, scale, o) {
    proj.rotate(rot).scale(scale); ctx.clearRect(0, 0, W, H);
    const globe = scale < 2200;
    ctx.fillStyle = globe ? "#16120e" : SEA; ctx.fillRect(0, 0, W, H);
    if (globe) { let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; ctx.fillStyle = "rgba(243,234,214,.55)"; for (let i = 0; i < 220; i++) ctx.fillRect(r() * W, r() * H, 2, 2); }
    ctx.beginPath(); path({ type: "Sphere" }); ctx.fillStyle = SEA; ctx.fill();
    ctx.beginPath(); path(grat); ctx.strokeStyle = "rgba(40,60,80,.18)"; ctx.lineWidth = 1.2; ctx.stroke();
    ctx.beginPath(); path(GEO_LAND); ctx.fillStyle = PAPER; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = globe ? 1.4 : 2.6; ctx.stroke();
    if (globe) { const g = ctx.createRadialGradient(cx - scale * .35, cy - scale * .35, scale * .1, cx, cy, scale); g.addColorStop(0, "rgba(255,250,235,.18)"); g.addColorStop(.75, "rgba(0,0,0,0)"); g.addColorStop(1, "rgba(20,10,0,.4)"); ctx.beginPath(); path({ type: "Sphere" }); ctx.fillStyle = g; ctx.fill(); }
    ctx.beginPath(); path(GEO_LAKE); ctx.fillStyle = SEA; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.beginPath(); path(rivers); ctx.strokeStyle = "#2f6f96"; ctx.lineWidth = globe ? 2 : 4.5; ctx.lineJoin = "round"; ctx.lineCap = "round"; ctx.stroke();
    (o.labels || []).forEach(([txt, lon, lat, size, rot, col]) => { const p = proj([lon, lat]); if (!p) return; ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate((rot || 0) * Math.PI / 180); ctx.font = `${size}px Cinzel`; ctx.fillStyle = col || "rgba(60,48,38,.78)"; ctx.textAlign = "center"; ctx.fillText(txt, 0, 0); ctx.restore(); });
    (o.routes || []).forEach(r => { r.end = null; if (r.p <= 0) return; const pts = r.pts.map(q => proj(q)); const L = []; let tot = 0;
      for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); tot += d; }
      let rem = tot * r.p; ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); let end = pts[0], prev = pts[0];
      for (let i = 1; i < pts.length && rem > 0; i++) { const f = Math.min(1, rem / L[i - 1]); prev = pts[i - 1]; end = [pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f]; ctx.lineTo(end[0], end[1]); rem -= L[i - 1]; }
      ctx.strokeStyle = r.col || "#c8372b"; ctx.lineWidth = r.w || 10; ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.setLineDash(r.dash ? [24, 18] : []); ctx.stroke(); ctx.setLineDash([]);
      if (r.head !== false && r.p > .04) { const ang = Math.atan2(end[1] - prev[1], end[0] - prev[0]); ctx.save(); ctx.translate(end[0], end[1]); ctx.rotate(ang); ctx.beginPath(); ctx.moveTo(16, 0); ctx.lineTo(-24, -20); ctx.lineTo(-24, 20); ctx.closePath(); ctx.fillStyle = r.col || "#c8372b"; ctx.fill(); ctx.restore(); }
      r.end = end; });
  } };
}
const PIN_SVG = c => `<svg class="p" viewBox="0 0 68 92"><ellipse cx="34" cy="88" rx="14" ry="4" fill="rgba(0,0,0,.35)"/><path d="M34 2C17 2 4 15 4 32c0 22 30 54 30 54s30-32 30-54C64 15 51 2 34 2z" fill="${c}" stroke="#1c1814" stroke-width="3"/><circle cx="34" cy="31" r="11" fill="#f3ead6"/></svg>`;

// ---------------- elementos sobrepostos ----------------
function addItem(layer, it, sc) {
  const end = it.until != null ? it.until : sc.t + sc.d;
  let el;
  if (it.k === "tag") {
    el = $(`<div class="tag t-${it.style || "dark"}${it.big ? " big" : ""}" style="left:${it.x}px;top:${it.y}px;${it.size ? `font-size:${it.size}px;` : ""}${it.font ? `font-family:${it.font};` : ""}">${it.text}</div>`);
    if (it.center) { el.style.left = "0"; el.style.right = "0"; el.style.margin = "0 auto"; el.style.width = "fit-content"; }
    layer.appendChild(el); tl.set(el, { opacity: 0 }, 0); POP(el, it.at, .35, it.from || 1.3);
  } else if (it.k === "stamp") {
    el = $(`<div class="stamp" style="left:${it.x}px;top:${it.y}px;transform:rotate(${it.rot || -6}deg);${it.size ? `font-size:${it.size}px;` : ""}">${it.text}</div>`);
    if (it.center) { el.style.left = "0"; el.style.right = "0"; el.style.margin = "0 auto"; el.style.width = "fit-content"; }
    layer.appendChild(el); tl.set(el, { opacity: 0 }, 0); POP(el, it.at, .3, 2.0);
  } else if (it.k === "count") {
    el = $(`<div class="tag t-${it.style || "gold"} big" style="left:${it.x}px;top:${it.y}px;${it.size ? `font-size:${it.size}px;` : ""}">${it.fmt.replace("{v}", it.from)}</div>`);
    if (it.center) { el.style.left = "0"; el.style.right = "0"; el.style.margin = "0 auto"; el.style.width = "fit-content"; }
    layer.appendChild(el); tl.set(el, { opacity: 0 }, 0); POP(el, it.at, .3);
    const o = { v: it.from }; tl.to(o, { v: it.to, duration: it.dur || 1.2, ease: stepEase("power2.out", it.dur || 1.2), immediateRender: false, onUpdate: () => { el.textContent = it.fmt.replace("{v}", Math.round(o.v)); } }, it.at);
  } else if (it.k === "credit") {
    el = $(`<div class="credit" data-layout-allow-safe-zone data-layout-ignore style="${it.y != null ? `top:${it.y}px;` : ""}">${it.text}</div>`); layer.appendChild(el);
  } else if (it.k === "sticker") {
    el = $(`<img class="abs sticker" src="${IMG(it.src)}" style="left:${it.x}px;top:${it.y}px;width:${it.w}px;" />`); layer.appendChild(el); tl.set(el, { opacity: 0 }, 0);
    tl.set(el, { opacity: 1 }, it.at);
    if (it.from === "bottom") tl.fromTo(el, { y: 700 }, { y: 0, duration: .55, ease: stepEase("power3.out", .55), immediateRender: false }, it.at);
    else if (it.from === "left") tl.fromTo(el, { x: -900, rotation: -8 }, { x: 0, rotation: -2, duration: .5, ease: stepEase("power3.out", .5), immediateRender: false }, it.at);
    else if (it.from === "right") tl.fromTo(el, { x: 900, rotation: 8 }, { x: 0, rotation: 2, duration: .5, ease: stepEase("power3.out", .5), immediateRender: false }, it.at);
    else POP(el, it.at, .35, 0.2);
    tl.to(el, { scale: 1.04, duration: Math.max(.1, end - it.at - .5), ease: "none" }, it.at + .5);
  } else if (it.k === "circle" || it.k === "arrow" || it.k === "cross") {
    let d;
    if (it.k === "circle") d = `M${it.x + it.rx},${it.y} a${it.rx},${it.ry} 0 1,1 -1,0`;
    else if (it.k === "arrow") d = `M${it.x1},${it.y1} Q${(it.x1 + it.x2) / 2 + (it.bend || 0)},${(it.y1 + it.y2) / 2 - (it.bend || 0)} ${it.x2},${it.y2}`;
    else d = `M${it.x - it.r},${it.y - it.r} L${it.x + it.r},${it.y + it.r} M${it.x + it.r},${it.y - it.r} L${it.x - it.r},${it.y + it.r}`;
    el = $(`<svg class="full" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><path d="${d}" fill="none" stroke="${it.col || (it.k === "circle" ? "#e0b04a" : "#c8372b")}" stroke-width="${it.w || 12}" stroke-linecap="round" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/></svg>`);
    layer.appendChild(el); DRAW(el.querySelector("path"), it.at, it.dur || .5);
  } else if (it.k === "text") { // frase grande palavra a palavra
    el = $(`<div class="bigline" style="top:${it.y}px;${it.size ? `font-size:${it.size}px;` : ""}"></div>`);
    it.words.forEach(([w, t, gold]) => { const s = $(`<span style="display:inline-block;margin:0 12px;${gold ? "color:#e0b04a" : ""}">${w}</span>`); el.appendChild(s); tl.set(s, { opacity: 0 }, 0); tl.fromTo(s, { opacity: 0, y: 30, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: .18, ease: "power4.out", immediateRender: false }, t); });
    layer.appendChild(el);
  }
  if (el && it.until != null) tl.to(el, { opacity: 0, duration: .12 }, it.until - .12);
  return el;
}

// ---------------- cenas ----------------
S.scenes.forEach((sc, i) => {
  const z = 10 + i;
  const clip = $(`<div id="sc${i}" class="clip layer" data-start="${sc.t}" data-duration="${sc.d}" data-track-index="0" style="z-index:${z}"></div>`);
  root.appendChild(clip);
  if (sc.bg) clip.appendChild($(`<img class="full" src="${IMG(BG[sc.bg] || sc.bg)}" style="object-fit:cover"/>`));
  if (sc.color) clip.style.background = sc.color;
  const cam = $(`<div class="layer cam"></div>`); clip.appendChild(cam);
  if (sc.type === "image") {
    const im = $(`<img class="full" src="${IMG(sc.src)}" style="object-fit:cover;object-position:${(sc.focus || [.5, .5]).map(v => v * 100 + "%").join(" ")}"/>`);
    cam.appendChild(im);
    if (sc.duo) im.style.filter = "sepia(.35) contrast(1.08)";
    const z0 = sc.z0 || 1.0, z1 = sc.z1 || 1.12, o = sc.origin || "50% 45%";
    tl.fromTo(im, { scale: z0, transformOrigin: o, x: (sc.pan || [0, 0])[0], y: 0 }, { scale: z1, x: (sc.pan || [0, 0])[1], duration: sc.d, ease: "none", immediateRender: false }, sc.t);
    if (sc.shade) cam.appendChild($(`<div class="layer" style="background:linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,0) 62%,rgba(0,0,0,.55) 100%)"></div>`));
  } else if (sc.type === "card" && sc.src) { // imagem recortada como cartão sobre fundo
    const im = $(`<img class="abs card" src="${IMG(sc.src)}" style="left:${sc.x || 90}px;top:${sc.y || 330}px;width:${sc.w || 900}px;"/>`); cam.appendChild(im);
    tl.fromTo(im, { rotation: sc.rot || -2.5 }, { rotation: (sc.rot || -2.5) + 1.5, duration: sc.d, ease: "none", immediateRender: false }, sc.t);
    tl.fromTo(cam, { scale: 1 }, { scale: 1.06, duration: sc.d, ease: "none", immediateRender: false }, sc.t);
  } else if (sc.type === "map") {
    const cv = $(`<canvas class="full" width="${W}" height="${H}"></canvas>`); cam.appendChild(cv);
    const pins = $(`<div class="layer"></div>`); cam.appendChild(pins);
    const M = makeMap(cv, W / 2, sc.cy || 820);
    const pinEls = (sc.pins || []).map(p => { const d = $(`<div class="pin"><div class="pi" style="position:absolute;left:0;top:0">${PIN_SVG(p.col || "#a8452c")}<div class="lab" style="left:${p.dx != null ? p.dx : 42}px;top:${p.dy != null ? p.dy : -74}px">${p.name}</div></div></div>`); pins.appendChild(d); tl.set(d.firstChild, { opacity: 0 }, 0); POP(d.firstChild, p.at, .35, 1.7); return [d, p.ll]; });
    const walkers = (sc.routes || []).filter(r => r.sticker).map(r => { const im = $(`<img class="abs" src="${IMG(r.sticker)}" style="width:${r.sw || 200}px;opacity:0"/>`); pins.appendChild(im); tl.set(im, { opacity: 1 }, r.t0); return [im, r]; });
    const st = { t: 0 };
    const draw = (t) => {
      const cam0 = sc.cam || [[sc.c0, sc.s0, 0], [sc.c1 || sc.c0, sc.s1 || sc.s0, sc.d]];
      let k = 0; while (k < cam0.length - 2 && t > cam0[k + 1][2]) k++;
      const [ca, sa, ta] = cam0[k], [cb, sb, tb] = cam0[k + 1];
      const f = gsap.parseEase(sc.ease || "power2.inOut")(clamp((t - ta) / Math.max(.01, tb - ta)));
      const lon = lerp(ca[0], cb[0], f), lat = lerp(ca[1], cb[1], f), s = Math.exp(lerp(Math.log(sa), Math.log(sb), f));
      const routes = (sc.routes || []).map(r => Object.assign(r, { p: clamp(gsap.parseEase("power1.inOut")(clamp((sc.t + t - r.t0) / (r.t1 - r.t0)))) }));
      M.draw([-lon, -lat, 0], s, { labels: (sc.labels || []).filter(l => l[6] == null || sc.t + t >= l[6]), routes });
      pinEls.forEach(([el, ll]) => { const p = M.proj(ll); el.style.left = p[0] + "px"; el.style.top = p[1] + "px"; });
      walkers.forEach(([im, r]) => { const e = r.end || M.proj(r.pts[0]); im.style.left = (e[0] - (r.sw || 200) / 2) + "px"; im.style.top = (e[1] - (r.sw || 200) * 1.05) + "px"; });
    };
    tl.to(st, { t: sc.d, duration: sc.d, ease: "none", onUpdate: () => draw(st.t) }, sc.t); draw(0);
  } else if (sc.type === "end") {
    cam.appendChild($(`<img class="abs" src="${IMG(sc.thumb)}" style="left:90px;top:520px;width:900px;border:10px solid #f3ead6;box-shadow:0 20px 50px rgba(0,0,0,.6);transform:rotate(-2deg)"/>`));
    tl.fromTo(cam, { scale: 1.15 }, { scale: 1, duration: .6, ease: "expo.out", immediateRender: false }, sc.t);
  }
  const ov = $(`<div class="layer"></div>`); clip.appendChild(ov);
  (sc.items || []).forEach(it => addItem(ov, it, sc));
  // transição de entrada
  const tr = sc.tr || (i === 0 ? "cut" : ["whip", "zoom", "slide", "iris"][i % 4]);
  if (tr === "whip") tl.fromTo(cam, { x: W, filter: "blur(16px)" }, { x: 0, filter: "blur(0px)", duration: .3, ease: "power3.out", immediateRender: false }, sc.t);
  else if (tr === "zoom") tl.fromTo(clip, { scale: 1.6, opacity: 0 }, { scale: 1, opacity: 1, duration: .35, ease: "expo.out", immediateRender: false }, sc.t);
  else if (tr === "slide") tl.fromTo(clip, { y: -H }, { y: 0, duration: .32, ease: "power3.out", immediateRender: false }, sc.t);
  else if (tr === "iris") tl.fromTo(clip, { clipPath: "circle(0% at 50% 45%)" }, { clipPath: "circle(85% at 50% 45%)", duration: .45, ease: "power2.inOut", immediateRender: false }, sc.t);
  // tremor leve de câmera (12 fps, determinístico)
  if (sc.shake !== false) for (let k = 0; k < sc.d * 6; k++) tl.set(cam, { x: "+=0", rotation: (rng() - .5) * .5 }, sc.t + .35 + k / 6);
});

// ---------------- vinheta do quadro (abertura) ----------------
const Q = S.quadro;
const bump = $(`<div id="bump" class="clip layer" data-start="0" data-duration="${S.bump}" data-track-index="1" style="z-index:60;background:${Q.color}"></div>`);
bump.appendChild($(`<img class="full" src="${IMG("grain.png")}" style="opacity:.35;mix-blend-mode:overlay;object-fit:cover"/>`));
bump.appendChild($(`<div class="qicon">${Q.icon || ""}</div>`));
const qt = $(`<div class="qtitle">${Q.name}</div>`); bump.appendChild(qt);
const qs = $(`<div class="qsub">BÍBLIA EM MAPAS</div>`); bump.appendChild(qs);
root.appendChild(bump);
tl.fromTo(qt, { scale: 2.2, opacity: 0 }, { scale: 1, opacity: 1, duration: .35, ease: stepEase("back.out(1.6)", .35), immediateRender: false }, .05);
tl.fromTo(qs, { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: .25, ease: "power2.out", immediateRender: false }, .3);
tl.to(bump, { clipPath: "inset(0 0 100% 0)", duration: .25, ease: "power3.in" }, S.bump - .25);
// selo do quadro no topo durante o vídeo
const badge = $(`<div id="badge" data-layout-allow-safe-zone class="clip" data-start="${S.bump}" data-duration="${S.dur - S.bump}" data-track-index="1" style="z-index:55"><span style="background:${Q.color}">${Q.name}</span></div>`);
root.appendChild(badge);
tl.fromTo(badge, { y: -120 }, { y: 0, duration: .3, ease: "power3.out", immediateRender: false }, S.bump + .2);
// barra de progresso (retenção)
const bar = $(`<div id="pbar" class="clip" data-start="0" data-duration="${S.dur}" data-track-index="1" style="z-index:56"><div id="pfill" style="background:${Q.color}"></div></div>`);
root.appendChild(bar);
tl.fromTo("#pfill", { scaleX: 0 }, { scaleX: 1, duration: S.dur, ease: "none", immediateRender: false }, 0);

// ---------------- legendas palavra a palavra ----------------
const capL = $(`<div id="captions" class="clip layer" data-start="0" data-duration="${S.dur}" data-track-index="2" style="z-index:50"></div>`); root.appendChild(capL);
const WD = S.words; const groups = []; let g = [];
WD.forEach((w, i) => { g.push(i); const txt = w[0]; const brk = /[.,!?;:]$/.test(txt) || g.length >= 4 || (i + 1 < WD.length && WD[i + 1][1] - w[2] > .35);
  if (brk || i === WD.length - 1) { groups.push(g); g = []; } });
const KEYS = (S.keys || []).map(k => k.toLowerCase());
const norm = s => s.toLowerCase().replace(/[.,!?;:"“”]/g, "");
groups.forEach((gg, gi) => {
  const div = $(`<div class="cg"><span class="chip"></span></div>`); const chip = div.firstChild;
  gg.forEach((i, j) => { const s = $(`<span class="cw">${WD[i][0]}</span>`); if (j) chip.appendChild(document.createTextNode(" ")); chip.appendChild(s);
    const key = KEYS.includes(norm(WD[i][0]));
    tl.to(s, { color: key ? "#e0b04a" : "#ffffff", scale: key ? 1.1 : 1, duration: .06, ease: "none" }, WD[i][1]); });
  capL.appendChild(div);
  const st = WD[gg[0]][1] - .06, nx = gi + 1 < groups.length ? WD[groups[gi + 1][0]][1] - .06 : WD[gg[gg.length - 1]][2] + .8;
  const en = Math.min(nx, WD[gg[gg.length - 1]][2] + .9);
  tl.set(div, { opacity: 0 }, 0);
  tl.fromTo(div, { opacity: 0, y: 14, scale: .92 }, { opacity: 1, y: 0, scale: 1, duration: .1, ease: "power2.out", immediateRender: false }, st);
  tl.set(div, { opacity: 0 }, en);
});

// grão de filme 12 fps + vinheta
const grain = $(`<img id="grain" class="clip" data-start="0" data-duration="${S.dur}" data-track-index="3" src="${IMG("grain.png")}" style="z-index:70" data-layout-ignore />`); root.appendChild(grain);
root.appendChild($(`<div id="vig" class="clip" data-start="0" data-duration="${S.dur}" data-track-index="3" style="z-index:71" data-layout-ignore></div>`));
let gs = 11; const gr = () => (gs = (gs * 48271) % 2147483647) / 2147483647;
for (let k = 0; k < S.dur * 12; k++) tl.set(grain, { x: Math.round(gr() * 40 - 20), y: Math.round(gr() * 40 - 20) }, k / 12);

window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;
})();
