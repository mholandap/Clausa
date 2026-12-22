// "A cidade acende": cada cláusula se forma no céu com pontos de luz e acende um pedaço da cidade. 100 bpm, compasso de 2,4 s.
const OURO = hex("#D9B974"), AZUL = hex("#8FB0E8"), C0 = 7.2, DC = 2.4, CL = C0 + 24, FI = CL + 2.4, LIN = H * .70, CY = -105;
const APP = new Image(); APP.src = "quadros/app.jpg";
// desenho em camadas: cada uma tem profundidade (z) e cor (1 = dourado), para girar em 3D
function des(N, camadas, passo = 6.2) { const V = []; camadas.forEach(([z, cor, fn]) => { for (const v of Formas.raster(860, 860, (x) => { x.translate(430, 430); x.lineCap = x.lineJoin = "round"; fn(x); }, passo)) { v[2] = z; v[7] = cor; v[3] = cor ? 1.25 : 1; v[4] = v[5] = v[6] = 0; V.push(v); } }); return Formas.deVagas(N, V, { borrao: .6, luz: 1 }); }
const tr = (x, w, d) => { x.lineWidth = w; x.stroke(new Path2D(d)); }, ch = (x, d) => x.fill(new Path2D(d), "evenodd"), esc = (x, s, tam, y = 0, f = "CG", w = 700) => { x.font = `${w} ${tam}px ${f}`; x.textAlign = "center"; x.fillText(s, 0, y); };
const arco = (x, r, a, b, w) => { x.lineWidth = w; x.beginPath(); x.arc(0, 0, r, a, b); x.stroke(); };
const casca = (fn, w = 0) => [-26, 0, 26].map((z) => [z, 0, fn]);
const FO = {
  papel: [[0, 0, (x) => { tr(x, 13, "M-235 -330H130L235 -225V330H-235Z M130 -330V-225H235"); }], [18, 0, (x) => [-210, -150, -30, 90].forEach((y, i) => tr(x, 9, `M-165 ${y}H${[60, 165, 165, 165][i]}`))], [34, 1, (x) => { tr(x, 13, "M-165 -90H90M-165 30H40"); tr(x, 12, "M-150 245C-120 130 -70 130 -85 215S-20 160 0 200S40 260 70 205S120 180 165 225"); }]],
  multa: [[-20, 0, (x) => arco(x, 300, 0, TAU, 20)], [20, 1, (x) => arco(x, 300, -1.57, .32, 46)], [40, 0, (x) => esc(x, "%", 330, 108)]],
  renova: [[0, 1, (x) => { arco(x, 275, -2.75, .05, 34); ch(x, "M205 -30H345L275 85Z"); }], [0, 0, (x) => { arco(x, 275, .4, 3.2, 34); ch(x, "M-205 30H-345L-275 -85Z"); }]],
  reajuste: [[-20, 0, (x) => [0, 1, 2, 3].forEach((i) => tr(x, 12, `M${-320 + i * 165} 300V${170 - i * 105}H${-215 + i * 165}V300Z`))], [20, 0, (x) => [0, 1, 2, 3].forEach((i) => x.fillRect(-312 + i * 165, 178 - i * 105, 90, 122 + i * 105))], [50, 1, (x) => { tr(x, 26, "M-330 60L-90 -90L20 -60L290 -305"); ch(x, "M335 -350L310 -215L200 -320Z"); }]],
  juros: [[-30, 0, (x) => tr(x, 18, "M-190 -310H190M-190 310H190M-150 -300C-150 -120 -30 -60 -30 0S-150 120 -150 300M150 -300C150 -120 30 -60 30 0S150 120 150 300")], [30, 0, (x) => tr(x, 18, "M-190 -310H190M-190 310H190M-150 -300C-150 -120 -30 -60 -30 0S-150 120 -150 300M150 -300C150 -120 30 -60 30 0S150 120 150 300")], [0, 1, (x) => { ch(x, "M-112 -170H112C80 -90 14 -60 0 0C-14 -60 -80 -90 -112 -170Z"); tr(x, 9, "M0 0V230"); ch(x, "M-138 296C-120 200 -40 170 0 160C40 170 120 200 138 296Z"); }]],
  fianca: [[-20, 0, (x) => { tr(x, 22, "M-355 190C-355 20 -85 20 -85 190Z"); arco2(x, -220, -110, 88, 22); }], [20, 1, (x) => { ch(x, "M85 190C85 20 355 20 355 190Z"); disco(x, 220, -110, 95); }], [40, 1, (x) => { tr(x, 18, "M-200 -270C-90 -370 90 -370 200 -285"); ch(x, "M245 -250L140 -262L205 -350Z"); }]],
  exclusivo: [[-36, 0, (x) => tr(x, 40, "M-135 -30V-160C-135 -350 135 -350 135 -160V-30")], [36, 0, (x) => tr(x, 18, "M-215 -30H215V310H-215Z")], [-36, 0, (x) => tr(x, 12, "M-215 -30H215V310H-215Z")], [44, 1, (x) => { disco(x, 0, 110, 48); ch(x, "M-22 130H22L36 230H-36Z"); }]],
  aviso: [[-20, 0, (x) => tr(x, 20, "M-290 -240H290V310H-290Z")], [0, 0, (x) => { x.fillRect(-290, -240, 580, 110); }], [20, 0, (x) => { tr(x, 26, "M-160 -310V-200M160 -310V-200"); for (let i = 0; i < 14; i++) disco(x, -210 + (i % 5) * 105, -50 + Math.floor(i / 5) * 130, 27); }], [50, 1, (x) => { arco2(x, 210, 210, 58, 16); disco(x, 210, 210, 32); }]],
  dados: [[0, 0, (x) => { [70, 125, 180, 235, 290].forEach((r, i) => { const a = .55 + i * .06; x.lineWidth = 21; x.beginPath(); x.ellipse(0, -20, r * .86, r * 1.12, 0, Math.PI - a, TAU + a * (i % 2 ? .4 : 1)); x.stroke(); }); }], [34, 1, (x) => { tr(x, 21, "M0 -30C6 70 0 170 -50 285M62 40C66 140 50 230 10 320M-62 60C-64 130 -90 200 -130 250"); }]],
  foro: [[-30, 0, (x) => tr(x, 20, "M-330 -130L0 -320L330 -130Z")], [0, 0, (x) => [-240, -80, 80, 240].forEach((k) => tr(x, 34, `M${k} -80V190`))], [30, 0, (x) => { x.fillRect(-320, 215, 640, 30); x.fillRect(-370, 265, 740, 34); x.fillRect(-300, -118, 600, 20); }], [40, 1, (x) => disco(x, 0, -200, 40)]],
  renuncia: [[-30, 0, (x) => tr(x, 20, "M0 -330C100 -260 200 -240 280 -240C290 30 200 230 0 330C-200 230 -290 30 -280 -240C-200 -240 -100 -260 0 -330Z")], [0, 0, (x) => tr(x, 12, "M0 -255C80 -200 150 -185 215 -182C215 30 150 180 0 258C-150 180 -215 30 -215 -182C-150 -185 -80 -200 0 -255Z")], [44, 1, (x) => tr(x, 40, "M-300 270L300 -270")]],
  balanca: [[0, 0, (x) => { tr(x, 26, "M0 -250V270M-150 270H150"); }], [0, 1, (x) => { tr(x, 26, "M-280 -170H280"); disco(x, 0, -290, 32); }], [30, 0, (x) => tr(x, 18, "M-280 -170L-380 60H-180ZM280 -170L180 60H380Z")], [30, 1, (x) => ch(x, "M-390 66H-170C-190 150 -370 150 -390 66ZM170 66H390C370 150 190 150 170 66Z")]],
};
function disco(x, a, b, r) { x.beginPath(); x.arc(a, b, r, 0, TAU); x.fill(); } function arco2(x, a, b, r, w) { x.lineWidth = w; x.beginPath(); x.arc(a, b, r, 0, TAU); x.stroke(); }
// as luzes da cidade: de onde os pontos sobem e para onde voltam
const luzes = (N, alto = 460, luz = .3, sem = 31) => { const R = semente(sem), f = { p: new Float32Array(N * 4), n: new Float32Array(N * 4) }, nc = 34, lc = 1160 / nc, H_ = Array.from({ length: nc }, (_, c) => { const x = Math.abs((c + .5) / nc * 2 - 1); return alto * (.16 + .84 * Math.pow(rnd(c, sem), 1.5)) * (1 - .5 * x); }), S = H_.reduce((a, b) => a + b, 0);
  for (let i = 0; i < N; i++) { let k = R() * S, c = 0; while (c < nc - 1 && k > H_[c]) k -= H_[c++]; const j = i * 4, topo = R() < .06; f.p[j] = -580 + c * lc + 3 + Math.floor(R() * 5) * (lc - 7) / 5 + R() * 2.5; f.p[j + 1] = topo ? -H_[c] : -Math.floor(R() * H_[c] / 9) * 9 - R() * 3; f.p[j + 2] = (rnd(c, 4) - .5) * 120; f.p[j + 3] = luz * (.12 + 1.5 * Math.pow(R(), 3)); f.n[j + 3] = R() < .7 ? 1 : 0; } return f; };
const IT = [["multa", "Multa", "quanto custa sair antes do fim"], ["renova", "Renovação automática", "se ninguém avisa, ele continua"], ["reajuste", "Reajuste", "qual índice corrige o seu preço"], ["juros", "Juros por atraso", "multa, juros e correção se somam"], ["fianca", "Fiança", "quem paga quando o outro não paga"], ["exclusivo", "Exclusividade", "quando você fica preso a um só"], ["aviso", "Aviso prévio", "com quantos dias você precisa avisar"], ["dados", "Seus dados", "o que fazem com as suas informações"], ["foro", "Foro", "em que cidade a briga vai parar"], ["renuncia", "Renúncia de direitos", "do que você abre mão ao assinar"]];
const EC = .82, flut = (t0, ry = .42) => (t) => ({ y: CY, esc: EC * (1 + .02 * (t - t0)), ry: lerp(-ry, ry * .7, Z.io2(pr(t, t0, t0 + 2.6))), rx: .06 * Math.sin(t) }), casa = { y: LIN - MY };
const passos = [
  { forma: (N) => des(N, FO.papel), pose: (t) => ({ y: CY, esc: 1 + .03 * t, ry: lerp(-.5, .25, Z.io2(pr(t, 0, 2.6))), rx: .05 }) },
  { t: 2.15, dur: .9, atraso: .6, ordem: .5, caos: 200, giro: .3, forma: (N) => des(N, [[0, 0, (x) => { x.lineWidth = 9; x.font = "700 262px CG"; x.textAlign = "center"; for (const [w, y] of [["Mas leu", -40], ["tudo?", 190]]) { x.fillText(w, 0, y); x.strokeText(w, 0, y); } }]], 5.6), pose: (t) => ({ y: CY, esc: .97 + .03 * (t - 2.4) }) },
  { t: 4.45, dur: .95, atraso: .6, caos: 260, giro: .6, forma: (N) => Formas.texto(N, "10", { tam: 620, peso: 700, passo: 8, esp: -.04, luz: 1.3 }), pose: (t) => ({ y: CY - 150, esc: .96 + .03 * (t - 4.8), ry: .22 * Math.sin((t - 5.6) * 1.1) }) },
  { t: 6.55, dur: .6, atraso: .6, caos: 60, giro: .1, forma: (N) => luzes(N), pose: casa },
];
const volta = [1, 3, 5, 7];                                            // nestas, a luz desce para a cidade antes de subir de novo
IT.forEach(([k], i) => { const s = C0 + i * DC, dir = i && !volta.includes(i - 1);
  passos.push({ t: s - .08 - (dir ? .22 : 0), dur: dir ? .95 : .85, atraso: .75, ordem: .15, caos: dir ? 230 : 130, giro: dir ? .55 : .2, forma: (N) => des(N, FO[k]), pose: k === "renova" ? (t) => ({ y: CY, esc: EC, rz: 1.1 * (t - s), ry: .25 * Math.sin(t) }) : flut(s, k === "reajuste" || k === "aviso" ? .3 : .45) });
  if (volta.includes(i)) passos.push({ t: s + DC - .52, dur: .46, atraso: .5, caos: 40, giro: .08, forma: (N) => luzes(N, 460, .3, 31 + i), pose: casa }); });
passos.push({ t: CL - .55, dur: .6, atraso: .6, caos: 60, giro: .1, forma: (N) => luzes(N, 620, .34, 77), pose: casa });
passos.push({ t: CL + .15, dur: 1.15, atraso: .7, caos: 300, giro: .35, forma: (N) => des(N, FO.balanca), pose: (t) => ({ y: lerp(CY - 10, -735, Z.io3(pr(t, FI - .15, FI + .6))), esc: lerp(1.0, .25, Z.io3(pr(t, FI - .15, FI + .6))), ry: .35 * Math.sin((t - CL) * 1.1) }) });
const conta = (t) => { let c = 0; for (let i = 0; i < 10; i++) c += Z.o3(pr(t, C0 + i * DC + .55, C0 + i * DC + 1.15)); return c / 10; };
const viva = (t) => .8 + 1.7 * conta(t) + 2.6 * Z.o2(pr(t, CL, CL + .5)) + 2 * pulso(t, CL + .05, .5);
const acesa = (t) => .03 + .70 * conta(t) + .35 * Z.o2(pr(t, CL, CL + .7));
let FAG; const nvFag = 9000;
cenaFormas(0, 38.4, {
  passos, destaque: OURO, N: (t) => { let p = passos[0], i = 0; passos.forEach((q, k) => { if (k && t >= q.t) { p = q; i = k; } }); return i && t < p.t + p.dur ? 5 : 1; },
  agua: (t) => ({ linha: LIN, cidade: acesa(t), luz: .35 + .9 * conta(t) + .5 * pr(t, CL, CL + .6), brilho: .75 + .5 * conta(t) + 1.2 * pulso(t, CL + .02, .5), cy: H * .40, c0: OURO.map((v) => v * viva(t)), c1: AZUL.map((v) => v * (1 + .5 * (viva(t) - .8))) }),
  ganho: (t) => 2.5 + 1.2 * pulso(t, CL + 1.1, .4), tam: 3.3, deriva: 1.5, quente: .9,
  pos: (t) => { let q = pulso(t, CL + .02, .3) * .5; for (let i = 0; i < 10; i++) q += .16 * pulso(t, C0 + i * DC + .6, .22); return { k: .55 + q, lim: .2, fim: 1 - Z.i2(pr(t, 38.0, 38.4)) * .0 }; },
  frente(t, D) { // fagulhas que sobem da cidade a cada cláusula (e em massa no clímax)
    if (!FAG) { const A = luzes(nvFag, 260, .8, 5), B = luzes(nvFag, 900, .8, 6); for (let i = 0; i < nvFag; i++) { const j = i * 4, g = Math.sqrt(-2 * Math.log(rnd(i, 3) + 1e-4)) * Math.cos(TAU * rnd(i, 4)), alt = 60 + 330 * -Math.log(1 - .97 * rnd(i, 7)); // altura sorteada: a maioria morre cedo, poucas vão longe
      B.p[j] = A.p[j] * (.95 - .25 * rnd(i, 8)) + g * (50 + alt * .20); B.p[j + 1] = A.p[j + 1] - alt; B.p[j + 2] = A.p[j + 2] + (rnd(i, 9) - .5) * 300; A.p[j + 3] *= .4 + 1.3 * rnd(i, 10); B.p[j + 3] = 0; } FAG = { nv: Nuvem(nvFag), A, B }; }
    for (let i = -1; i < 11; i++) { const s = i < 10 ? C0 + i * DC - .25 : CL - .05, f = i === 10 ? 2.6 : 2.0, u = pr(t, s, s + f); if (i < 0 || u <= 0 || u >= 1) continue; FAG.nv.desenha(D, { de: FAG.A, para: FAG.B, u, poseDe: casa, posePara: casa, T: t, atraso: 1.6, caos: 130, giro: .06, tam: 2.8, ganho: (i === 10 ? 5.5 : 2.6) * 1.25 * Z.o2(pr(u, 0, .22)) * (1 - Z.i2(pr(u, .8, 1))), destaque: OURO, deriva: 2 }); }
    const e = Z.o4(pr(t, FI + .1, FI + 1.1)); if (e > 0) { const w = 470, h = w * 1.6, y = lerp(LIN + 40, LIN - h * .93, e) - 6 * Math.sin((t - FI) * 1.4); D.f(MX, y + h / 2, w * .62, h * .56, { c: PRETO, a: .45 * e, r: 80, soft: 90 }); D.img("fone", MX - w / 2, y, w, h, 1); }
  },
  ui(t) {
    const en = (a, b) => { const d = Z.o3(pr(t, a, a + .34)), f = Z.i2(pr(t, b - .2, b)); return { a: d * (1 - f), b: 14 * (1 - d) + 12 * f, d, f }; }, T = (id, s, y, tam, a, b, o = {}) => { const e = en(a, b); txt(id, s, { y: y + 26 * (1 - e.d) - 20 * e.f, tam, a: e.a * (o.op || 1), b: e.b, fonte: o.f || "CG", peso: o.p || 700, cor: o.c, esp: o.e === undefined ? -.012 : o.e, larg: o.l || 900, sombra: 1 }); };
    T("a1", "Você assinou.", 300, 150, -.3, 2.3);
    T("a2", "coisas que você assina", 1030, 94, 5.0, 6.75); T("a3", "sem perceber.", 1130, 104, 5.2, 6.75, { f: "CGI", p: 600, c: "#D9C08C" });
    
    const i = Math.floor((t - C0) / DC); if (i >= 0 && i < 10) { const s = C0 + i * DC, [, nome, sub] = IT[i]; T("num", String(i + 1).padStart(2, "0") + " / 10", 262, 44, i ? s - 1 : s, i < 9 ? s + 9 : s + DC, { f: "Inter", p: 500, c: "#D9C08C", e: .06 }); T("tit", nome, 356, 132, s + .02, s + DC, { l: 920 }); T("sub", sub, 462, 47, s + .22, s + DC, { f: "Inter", p: 500, l: 900 }); }
    T("c1", "O Clausa aponta", 300, 118, CL + .35, FI + .05); T("c2", "uma por uma.", 412, 118, CL + .6, FI + .05, { f: "CGI", p: 600, c: "#D9C08C" });
    T("f1", "Teste com um", 436, 116, FI + .55, 99); T("f2", "contrato seu.", 540, 122, FI + .7, 99, { f: "CGI", p: 600, c: "#D9C08C" });
    T("f3", "Grátis até 31/01  ·  link na bio", 1424, 56, FI + 1.2, 99, { f: "Inter", p: 600 }); T("f4", "O Clausa aponta. Quem decide é você.", 1504, 43, FI + 1.5, 99, { f: "Inter", p: 500, op: .85 });
  },
});
// a imagem real do app vira textura (moldura desenhada aqui)
cena(-2, -1, { prepara: async () => { await APP.decode(); await Promise.all(["700 100px CG", "600 100px CG", "100px CGI"].map((f) => document.fonts.load(f, "Aãç0"))); const c = document.createElement("canvas"), w = c.width = 1000, h = c.height = 1600, x = c.getContext("2d"); x.fillStyle = "#1c2740"; x.beginPath(); x.roundRect(0, 0, w, h, 110); x.fill(); x.fillStyle = "#03060c"; x.beginPath(); x.roundRect(7, 7, w - 14, h - 14, 104); x.fill(); x.save(); x.beginPath(); x.roundRect(34, 34, w - 68, h - 68, 80); x.clip(); x.fillStyle = "#0A1322"; x.fillRect(0, 0, w, h); const k = (w - 68) / APP.width; x.drawImage(APP, 34, 60, w - 68, APP.height * k); x.restore(); G.setTela("fone", c); }, faz() { return FUNDO; } });
