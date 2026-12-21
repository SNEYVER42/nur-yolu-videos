// Siyer 29 sn — minyatür stili, yatay. Peygamber Efendimiz: beyaz cübbe + sarık, yüz yerine nur (cast.js spec.nur).
export const meta = { fps: 30, w: 1920, h: 1080, tail: 1.9, capStyle: { size: 34, y: 0.84 } };

// [ilk kare, ad, x ofseti, kart]
const SH = [[0, "vadi", 0, null], [80, "ev", 300, ["571", "Mekke"]], [180, "carsi", 600, ["el-Emin", "Güvenilir"]],
  [250, "hira", 900, ["610", "Hira"]], [366, "hicret", 1200, ["622", "Hicret"]], [460, "fetih", 1500, ["630", "Mekke'nin Fethi"]],
  [614, "medine", 1800, ["632", "Medine"]], [718, "bugun", 2100, ["Bugün", ""]]];
const shotAt = (f) => { let i = 0; while (i < SH.length - 1 && f >= SH[i + 1][0]) i++; return { i, f0: SH[i][0], f1: (SH[i + 1] || [880])[0], t: f - SH[i][0], x: SH[i][2], card: SH[i][3] }; };
const R = {};
const NEBI = { nur: true, shirt: "#f6f1e4", dress: "#f6f1e4", pants: "#efe8d6", shoes: "#8a5a1a", hat: "turban", hatCol: "#fbf8f0", skin: "#efe2c8", seed: 5 };
const KAFTAN = ["#2f6b8a", "#c4473a", "#7a3a6e", "#3a6e3a", "#b8862e", "#8a5a36"];

export function build(E) {
  const { S, T } = E, M = (c, o) => E.mat(c, o);
  const sand = T.sand ? T.sand("#d9b878") : T.dirt("#d9b878");
  const plaster = (c) => M(c, { map: T.plaster(c) });
  const house = (x, z, w, h, d, c = "#d8b98a") => { E.box(w, h, d, plaster(c), [x, 0, z]); E.box(w + 0.2, 0.18, d + 0.2, M("#b8955f"), [x, h, z]); E.box(0.7, 1.4, 0.05, M("#6b4428"), [x, 0, z + d / 2 + 0.01]); };
  const town = (x0, z0, n, seed, spread = 14) => { let s = seed; const r = () => ((s = (s * 9301 + 49297) % 233280) / 233280); for (let i = 0; i < n; i++) house(x0 + (r() - 0.5) * spread * 2, z0 - r() * spread, 2 + r() * 2.5, 2 + r() * 2, 2 + r() * 2, ["#d8b98a", "#e3c89a", "#cfae7c"][i % 3]); };
  const kaaba = (x, z, s = 1) => { E.box(3 * s, 3.4 * s, 3 * s, M("#26221f"), [x, 0, z]); E.box(3.06 * s, 0.32 * s, 3.06 * s, M("#d9a830", { emissive: "#6a4a10" }), [x, 2.3 * s, z]); };
  const beam = (x, z, r = 0.9, y0 = 0, h = 60) => { const m = E.cyl(r * 0.6, r, h, E.flat("#fff1bf", { transparent: true, opacity: 0.42, fog: false }), [x, y0, z], { seg: 24 }); m.userData.noink = true; m.castShadow = false; return m; };
  const mount = (x, z, r, h, c = "#b08a5a") => E.cone(r, h, M(c, { map: T.stone(c) }), [x, 0, z], { seg: 7 });
  const camel = (x, z) => { const g = E.group(null, [x, 0, z]); const c = M("#c49a5a");
    E.sphere(0.75, c, [0, 1.75, 0], { parent: g, scale: [1.5, 0.8, 0.7] }); E.sphere(0.45, c, [0, 2.3, 0], { parent: g });
    E.box(0.9, 0.15, 0.95, M("#c4473a"), [0, 2.05, 0], { parent: g });
    const n = E.cyl(0.16, 0.2, 1.1, c, [1.15, 1.8, 0], { parent: g }); n.rotation.z = -0.6; E.box(0.55, 0.3, 0.3, c, [1.65, 2.6, 0], { parent: g });
    for (const [lx, lz] of [[-0.7, -0.25], [-0.7, 0.25], [0.7, -0.25], [0.7, 0.25]]) E.cyl(0.09, 0.11, 1.4, c, [lx, 0, lz], { parent: g }); return g; };
  const flag = (x, z) => { E.cyl(0.04, 0.05, 4.2, M("#6b4428"), [x, 0, z]); E.plane(1.3, 0.8, E.mat("#ffffff", { side: 2 }), [x + 0.66, 3.6, z]); };

  E.ground(sand, 4000, 0.06);
  // vadi (0)
  for (const [x, z, r, h] of [[-18, -30, 12, 16], [16, -32, 13, 18], [-34, -40, 14, 14], [32, -44, 15, 15], [0, -60, 18, 12]]) mount(x, z, r, h);
  town(0, -6, 18, 3, 12); beam(0, -12, 1.2); S.tree(-6, -4, { type: "palm" }); S.tree(7, -8, { type: "palm" });
  // ev (300)
  town(300, -4, 22, 7, 14); house(300, 2, 5, 3.2, 4, "#e3c89a"); R.doorGlow = E.box(0.8, 1.5, 0.06, E.flat("#fff4cc", { fog: false }), [300, 0, 4.03]);
  kaaba(305, -16, 1.2); mount(285, -30, 14, 14); mount(318, -34, 14, 15); S.tree(296, 3, { type: "palm" });
  R.ray = beam(301, 1, 0.5, 0, 30); R.ray.rotation.z = -0.35;
  // çarşı (600)
  for (const [x, c] of [[-5, "#c4473a"], [-1.5, "#2f6b8a"], [2, "#b8862e"], [5.5, "#3a6e3a"]]) { S.counter(600 + x, -3, { w: 2.6, col: "#8a5a36", top: "#d9cbb3" }); E.box(3, 0.08, 2, M(c), [600 + x, 2.6, -3.2]); }
  for (let i = 0; i < 6; i++) S.sack(596 + i * 1.6, -1.6, 0.8);
  town(600, -9, 12, 11, 10); S.tree(592, -6, { type: "palm" }); S.tree(609, -7, { type: "palm" }); camel(593, 1.5);
  // hira (900)
  mount(900, -6, 9, 11, "#a07a50"); mount(889, -14, 10, 13, "#8f6f4a"); mount(913, -16, 11, 12, "#9a7650");
  E.box(2.4, 2.6, 1.2, M("#2a2018"), [900, 0, 1.6]); beam(900, 2.2, 0.9);
  // hicret (1200)
  for (let i = 0; i < 9; i++) E.sphere(6 + (i % 3) * 2, M("#d9b878", { map: sand }), [1185 + i * 5, -4, -14 - (i % 4) * 4], { scale: [1.6, 0.6, 1] });
  town(1215, -40, 8, 5, 6); S.tree(1210, -38, { type: "palm" }); S.tree(1222, -39, { type: "palm" });
  R.camelH = camel(1203, 0.5); R.camelH.rotation.y = Math.PI;
  // fetih (1500)
  town(1500, -8, 20, 13, 14); kaaba(1500, -18, 1.4);
  for (const x of [-5, -2.5, 2.5, 5]) flag(1500 + x, 1.5);
  // medine (1800)
  const palmT = M("#8a6a3a", { map: T.wood("#8a6a3a") });
  for (const [x, z] of [[-4, -3], [0, -3], [4, -3], [-4.5, 1], [4.5, 1]]) E.cyl(0.22, 0.26, 3.6, palmT, [1800 + x, 0, z]);
  E.box(10, 0.25, 6, M("#5f8a3a", { map: T.planks("#6f8a3a") }), [1800, 3.6, -1]);
  E.box(11, 2.2, 0.3, plaster("#d8b98a"), [1800, 0, -5]); S.tree(1792, -7, { type: "palm" }); S.tree(1808, -8, { type: "palm" }); town(1800, -14, 8, 17, 10);
  // bugün (2100)
  kaaba(2100, 0, 1.6);
  const white = M("#f4f1ea");
  for (let ring = 0; ring < 7; ring++) { const rr = 5 + ring * 1.6, n = Math.floor(rr * 4.2); for (let k = 0; k < n; k++) { const a = (k / n) * Math.PI * 2 + ring; E.cyl(0.18, 0.2, 0.75, ring % 3 ? white : M("#3a3530"), [2100 + Math.cos(a) * rr, 0, Math.sin(a) * rr], { seg: 6 }); } }
  for (let k = 0; k < 28; k++) { const a = (k / 28) * Math.PI * 2; E.box(2.6, 4, 2.6, plaster("#efe6d2"), [2100 + Math.cos(a) * 22, 0, Math.sin(a) * 22]); }
  for (const a of [0.6, 2.2, 3.8, 5.3]) E.cyl(0.6, 0.8, 14, M("#efe6d2"), [2100 + Math.cos(a) * 26, 0, Math.sin(a) * 26]);
  beam(2100, 0, 1.1, 3, 70);
  // karakterler
  E.actor("nebi", NEBI);
  KAFTAN.forEach((c, i) => E.actor("m" + i, { shirt: c, dress: c, pants: "#3b3f52", hat: i % 2 ? "turban" : "kavuk", hatCol: i % 2 ? "#f1ead8" : "#e8e0cc", beard: ["#2a1d16", "#4a3426", "#6b6b6b"][i % 3], skin: ["#e8c39a", "#d6a77a", "#c99a6e"][i % 3], seed: 10 + i }));
}

const nebiSt = (f, E, o = {}) => ({ face: "neutral", arms: o.arms || "cross", legs: o.legs || "stand", phase: o.phase || 0, ...E.idle(f, 5), headTilt: o.headTilt ?? 0 });
const man = (id, pos, f, E, o = {}) => ({ id, pos, st: { face: o.face || "happy", arms: o.arms || "hang", legs: o.legs || "stand", blink: E.blink(f, id.length), ...E.idle(f, id.charCodeAt(1)) }, yaw: o.yaw });

export function frame(f, E) {
  const s = shotAt(f), X = s.x, u = Math.min(1, s.t / (s.f1 - s.f0));
  const lerp = (a, b) => a.map((v, i) => v + (b[i] - v) * E.X.smooth(u));
  let cam, light = "minyatur", actors = [], fx = [];
  const P = (x, y, z) => [X + x, y, z];
  switch (s.i) {
    case 0: cam = { pos: lerp(P(0, 22, 40), P(0, 16, 30)), look: P(0, 4, -12), fov: 26 }; light = "minyGece";
      fx.push({ kind: "sparkle", pos: P(0, 8, -12), size: 3, t: (f % 40) / 40 }); break;
    case 1: cam = { pos: lerp(P(-4, 14, 26), P(-1, 10, 19)), look: P(1, 2, 0), fov: 26 }; light = "minyGece";
      R.doorGlow.material.color.setScalar(0.85 + 0.15 * Math.sin(f / 6)); break;
    case 2: cam = { pos: lerp(P(-3, 6, 15), P(-1, 4.5, 10.5)), look: P(0, 1.8, -1), fov: 26 };
      actors = [{ id: "nebi", pos: P(0, 0, 0.5), st: nebiSt(f, E) }, man("m0", P(-3.2, 0, 1.8), f, E), man("m1", P(3.4, 0, 1.6), f, E, { arms: "present" }),
        man("m2", P(-5, 0, -0.6), f, E), man("m3", P(5.2, 0, -0.4), f, E, { face: "smug" })]; break;
    case 3: cam = { pos: lerp(P(0, 9, 24), P(0, 6, 15)), look: P(0, 2.5, 1), fov: 26 }; light = "minyGece";
      actors = [{ id: "nebi", pos: P(0, 0, 2.6), st: nebiSt(f, E, { legs: "sit", arms: "hang", headTilt: -6 }) }];
      fx.push({ kind: "sparkle", pos: P(0, 5, 2), size: 2.2, t: (f % 30) / 30 }); break;
    case 4: { const wx = 6 - u * 7; cam = { pos: lerp(P(-1, 7, 18), P(-3, 5, 14)), look: P(wx - 1, 1.8, 0), fov: 26 }; light = "minyGece";
      R.camelH.position.set(X + wx + 2.6, 0.05 * Math.abs(Math.sin(f / 5)), 0.3);
      actors = [{ id: "nebi", pos: P(wx, 0, 1), st: nebiSt(f, E, { legs: "walk", phase: f / 22, arms: "hang" }), flip: true },
        man("m4", P(wx + 5.5, 0, -0.3), f, E, { legs: "walk", face: "neutral" })]; actors[1].st.phase = f / 22; actors[1].flip = true; break; }
    case 5: { const wz = -2 - u * 5; cam = { pos: lerp(P(0, 8, 18), P(0, 6, 12)), look: P(0, 2, -6), fov: 28 }; light = ["minyatur", "golden", 0.25];
      actors = [{ id: "nebi", pos: P(0, 0, wz), st: nebiSt(f, E, { legs: "walk", phase: f / 26, arms: "hang", headTilt: -10 }) }];
      for (let i = 0; i < 6; i++) actors.push(man("m" + i, P((i % 2 ? 1 : -1) * (3.2 + (i % 3) * 1.4), 0, 1 - i * 1.6), f, E, { face: i % 2 ? "happy" : "wow" }));
      break; }
    case 6: cam = { pos: lerp(P(0, 7, 16), P(0, 5.5, 11)), look: P(0, 2, -1), fov: 26 }; light = ["minyatur", "golden", Math.min(1, u * 1.5)];
      actors = [{ id: "nebi", pos: P(0, 0, -1), st: nebiSt(f, E) }];
      [[-3, 1.5], [-1.6, 2.6], [1.6, 2.6], [3, 1.5]].forEach(([x, z], i) => actors.push(man("m" + i, P(x, 0, z), f, E, { legs: "sit", face: "neutral" })));
      break;
    default: { const a = (f - s.f0) / 300; cam = { pos: [X + Math.sin(a) * 40, 34 - u * 6, Math.cos(a) * 40], look: P(0, 1, 0), fov: 28 }; light = ["minyatur", "golden", 0.4]; }
  }
  const card = s.card, cardA = Math.min(1, s.t / 12) * Math.min(1, (s.f1 - f) / 9);
  const endA = Math.max(0, Math.min(1, (f - 822) / 18));
  return { cam: E.camAt(f, [{ f: 0, ...cam }]), light, actors, fx, dof: { focus: 14, amount: 3 }, fade: Math.min(1, f / 10, (876 - f) / 15), caption: f < 822,
    overlay(g, w, h) {
      const k = h / 1080;
      // tezhip çerçeve
      const b = 46 * k; g.save(); g.fillStyle = "#2f4f7a"; g.fillRect(0, 0, w, b); g.fillRect(0, h - b, w, b); g.fillRect(0, 0, b, h); g.fillRect(w - b, 0, b, h);
      g.strokeStyle = "#d9a830"; g.lineWidth = 4 * k; g.strokeRect(b, b, w - 2 * b, h - 2 * b); g.lineWidth = 2 * k; g.strokeRect(b * 0.35, b * 0.35, w - b * 0.7, h - b * 0.7);
      g.fillStyle = "#e3c06a"; for (let x = b; x < w - b; x += 44 * k) for (const y of [b / 2, h - b / 2]) { g.beginPath(); g.arc(x, y, 6 * k, 0, 7); g.fill(); }
      for (let y = b; y < h - b; y += 44 * k) for (const x of [b / 2, w - b / 2]) { g.beginPath(); g.arc(x, y, 6 * k, 0, 7); g.fill(); }
      g.font = `900 ${84 * k}px CizgiFont, serif`; g.textBaseline = "alphabetic"; g.lineJoin = "round";
      if (card && cardA > 0 && f < 822) { g.globalAlpha = cardA; g.textAlign = "left"; g.lineWidth = 10 * k; g.strokeStyle = "#3a2410"; g.strokeText(card[0], 110 * k, 175 * k); g.fillStyle = "#f0c86e"; g.fillText(card[0], 110 * k, 175 * k);
        if (card[1]) { g.font = `800 ${38 * k}px CizgiFont, serif`; g.lineWidth = 7 * k; g.strokeText(card[1], 114 * k, 225 * k); g.fillStyle = "#fff5e0"; g.fillText(card[1], 114 * k, 225 * k); } }
      if (endA > 0) { g.globalAlpha = endA * 0.45; g.fillStyle = "#1a120a"; g.fillRect(b, b, w - 2 * b, h - 2 * b); g.globalAlpha = endA; g.textAlign = "center";
        g.font = `900 ${84 * k}px CizgiFont, serif`; g.lineWidth = 10 * k; g.strokeStyle = "#3a2410"; g.strokeText("Hz. Muhammed (s.a.v.)", w / 2, h / 2); g.fillStyle = "#f0c86e"; g.fillText("Hz. Muhammed (s.a.v.)", w / 2, h / 2);
        g.font = `800 ${38 * k}px CizgiFont, serif`; g.lineWidth = 7 * k; g.strokeText("63 yıl · bir ömür · bir mesaj", w / 2, h / 2 + 70 * k); g.fillStyle = "#fff5e0"; g.fillText("63 yıl · bir ömür · bir mesaj", w / 2, h / 2 + 70 * k); }
      g.restore();
    } };
}
