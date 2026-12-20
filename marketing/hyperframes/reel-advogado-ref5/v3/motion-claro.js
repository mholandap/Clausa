// ============================================================================
// "O advogado não gostou" — a metade de cima do Reel (tela do formato da ref 5).
// Fio condutor: a linha dourada com que o Clausa marca uma cláusula. Ela nunca sai de cena:
// vira o chão do placar, o balão da fala, a página do contrato, os vistos da lista, a lupa, o sublinhado da regra.
// Só o pedaço de cima (0 a 1050 px) entra no vídeo; o resto do quadro fica escuro.
// ============================================================================
const TOM = { fundo: "#EEE9DF", fundo2: "#FFFFFF", tinta: "#0A1322", acento: "#B0955F", papel: "#FFFFFF", traco: "#0A1322" };
const CX = 540, CY = 500, PH = 1050;

// 1. Quando: tudo sai da voz do Pedro (tempos do corte automático)
const T = {
  abre: fala(1, 0) - .45, boa: fala(1, "boa"),
  disse: fala(2, 0), coisa: fala(2, "coisa"),
  nem: fala(3, 0), contrato: fala(3, "contrato"), importante: fala(3, "importante"), lei: fala(3, "lei"),
  casa: fala(4, "casamento"), bufe: fala(4, "bufe"), musica: fala(4, "musica"), salao: fala(4, "salao"), outras: fala(5, "outras"),
  algumas: fala(6, "algumas"), faltando: fala(6, "faltando"), contrato2: fala(6, "contrato"),
  ai: fala(7, 0), acontece: fala(7, "acontece"),
  app: fala(8, 0), procurava: fala(8, "procurava"), lei2: fala(8, "lei"),
  fundo: fala(9, 0),
  alem: fala(10, 0), cria: fala(10, "cria"), regras: fala(10, "regras"), proprias: fala(10, "proprias"),
  se: fala(11, 0), quer: fala(11, "quer"),
};
T.fim = T.quer + 1.6;

// 2. Formas (o mesmo número de pontos, para uma virar a outra)
const LINHA = caixa(720, 6, 3), BALAO = casa(LINHA, contorno("M5 3 H19 Q22 3 22 6 V13 Q22 16 19 16 H11 L6.5 20.5 V16 H5 Q2 16 2 13 V6 Q2 3 5 3 Z", { tam: 560 }));
const FOTO = {};
const ITENS = [["Bufê", "bufe"], ["Música", "musica"], ["Horário do salão", "salao"], ["Outras coisas", "outras"]];
const FALTA = [false, true, true, false];
const LW = [430, 400, 440, 380, 420, 300, 410, 360, 250], LINHA_LISTA = "#E2DCD0";

// 3. Movimento
const camera = trilho([[0, 1], [T.abre, 1.035, 3.2, "viaja"], [T.casa, 1.0, 1.0, "viaja"], [T.casa + .4, 1.03, 6.5, "viaja"], [T.ai - .2, .84, 1.1, "viaja"], [T.app, 1, 1.2, "viaja"], [T.app + .5, 1.04, 2.4, "viaja"]]);
const larg = trilho([[0, 0], [T.abre, 1, .8, .08]]);                                  // a linha nasce de um ponto e estica

function fundo(c, t) {
  c.fillStyle = TOM.fundo; c.fillRect(0, 0, W, H);
}
function traca(c, P) { c.beginPath(); P.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); }

// --- cenas -------------------------------------------------------------------
// S1: a linha estica e o placar real do app sobe de trás dela  ·  S2: a linha escorre e vira o balão da fala
function linhaBalao(c, t) {
  const u = viaja(t, T.disse - .25, T.disse + .55), vira1 = viaja(t, T.nem - .35, T.nem + .5);
  if (vira1 >= .5) return;                                                              // daqui em diante quem desenha é a página (meia-volta)
  c.save(); c.translate(CX, lerp(640, 460, u)); c.rotate(1.2 * deriva(t, 2) * RAD);
  const sobe = mola(t - T.abre - .25, .75, .06) * (1 - viaja(t, T.disse - .35, T.disse + .15));
  if (sobe > .01) { c.save(); c.beginPath(); c.rect(-560, -600, 1120, 597); c.clip(); const img = FOTO.placar, w = 860, h = w * img.height / img.width; foto(c, img, 0, -h / 2 - 34 + (1 - sobe) * (h + 60), w, h, { r: 22 }); c.restore(); }
  const g = 180 * vira1, k = Math.cos(g * RAD); c.scale(Math.max(.015, k), 1);
  if (u < .02) { c.fillStyle = TOM.acento; pilula(c, 0, 0, Math.max(6, 720 * larg(t)), 6); c.fill(); }
  else {
    const P = vira(LINHA, BALAO, u, { escorre: .35, de: 0 }); c.lineJoin = "round";
    if (u < .98) { c.fillStyle = alfa(TOM.acento, 1 - u); traca(c, P); c.fill(); }
    c.strokeStyle = TOM.acento; c.lineWidth = lerp(6, 4, u); traca(c, P); c.stroke();
    for (let i = 0; i < 3; i++) { const v = t - T.disse - .45 - i * .06, a = faz(v, 0, .2); if (a <= 0) continue; const y = -40 - 10 * Math.max(0, Math.sin((t - T.disse) * 7 - i * .9)); c.fillStyle = alfa(TOM.tinta, a); bola(c, (i - 1) * 54, y, 11); c.fill(); }
  }
  c.restore();
}

// S3: o balão dá meia-volta e o verso é a página do contrato; só uma linha leva a etiqueta "lei", o importante está no resto
function pagina(c, t) {
  const g = 180 * viaja(t, T.nem - .35, T.nem + .5), ate = viaja(t, T.casa - .3, T.casa + .6);
  if (g < 90 || ate >= 1) return;
  c.save(); c.translate(CX, 460 + 14 * deriva(t, 3)); c.rotate(-1.2 * deriva(t, 4) * RAD);
  c.scale(Math.max(.015, -Math.cos(g * RAD)), 1);
  const w = lerp(560, 800, ate), h = lerp(720, 800, ate);
  c.fillStyle = mistura(TOM.papel, TOM.fundo2, ate); pilula(c, 0, 0, w, h, 22); c.fill();
  if (ate > 0) { c.strokeStyle = alfa(TOM.acento, .28 * ate); c.lineWidth = 2; c.stroke(); }
  escreve(c, "contrato de serviço", -w / 2 + 50, -h / 2 + 76, { tam: 34, peso: 420, cor: alfa(TOM.traco, .55 * (1 - ate)), alinha: "esq" });
  const imp = viaja(t, T.importante - .15, T.importante + .45) * (1 - ate);
  for (let i = 0; i < 9; i++) {
    const y = -h / 2 + 150 + i * 62, lw = LW[i], dentro = i >= 2 && i <= 7;
    c.fillStyle = mistura(dentro ? mistura("#CACBC9", TOM.acento, imp) : "#CACBC9", LINHA_LISTA, ate);
    pilula(c, -w / 2 + 50 + lw / 2, y, lw, 14); c.fill();
  }
  const el = mola(t - T.lei + .25, .65, .08) * (1 - ate); if (el > .01) { c.save(); c.translate(w / 2 - 92, -h / 2 + 150); c.scale(el, el); c.fillStyle = TOM.traco; pilula(c, 0, 0, 104, 46); c.fill(); escreve(c, "lei", 0, 11, { tam: 30, peso: 500, cor: TOM.acento }); c.restore(); }
  c.restore();
}

// S4-S5: as linhas da página se partem e viram a lista do casamento; depois uma varredura dourada mostra o que falta
function lista(c, t) {
  const u = viaja(t, T.casa - .02, T.casa + .45), rec = viaja(t, T.ai - .25, T.ai + .75), some = viaja(t, T.app - .25, T.app + .35);
  if (u <= 0 || some >= 1) return;
  c.save(); c.translate(CX, 470 + 12 * deriva(t, 3)); c.rotate(-1.0 * deriva(t, 4) * RAD); const s = lerp(1, .55, rec); c.scale(s, s); c.globalAlpha = (1 - some) * (1 - .8 * rec);
  // cartão branco, enquadrado: cabeçalho de janela, título na fonte da marca e uma linha por item
  const CW = 820, CH = 720;
  { const e = mola(t - T.casa + .02, .8, .09), k2 = lerp(.82, 1, e); c.save(); c.scale(k2, k2); c.shadowColor = "rgba(10,19,34,.16)"; c.shadowBlur = 60; c.shadowOffsetY = 24; c.fillStyle = "#FFFFFF"; pilula(c, 0, 0, CW, CH, 30); c.fill(); c.shadowColor = "transparent";
    c.strokeStyle = "rgba(10,19,34,.08)"; c.lineWidth = 2; c.stroke();
    c.fillStyle = "#F4F0E8"; c.beginPath(); c.roundRect(-CW / 2, -CH / 2, CW, 76, [30, 30, 0, 0]); c.fill(); c.fillStyle = "rgba(10,19,34,.07)"; c.fillRect(-CW / 2, -CH / 2 + 76, CW, 2);
    ["#E3B5A8", "#E8D7A6", "#B9D1B0"].forEach((k, i) => { c.fillStyle = k; bola(c, -CW / 2 + 40 + i * 30, -CH / 2 + 38, 9); c.fill(); });
    escreve(c, "contrato do bufê", 0, -CH / 2 + 47, { tam: 26, peso: 520, cor: alfa(TOM.tinta, .5) }); c.restore(); }
  escreve(c, "Casamento", -CW / 2 + 60, -CH / 2 + 172, { fonte: "Cormorant", tam: 88, peso: 600, entre: 0, cor: TOM.tinta, alinha: "esq", letra: (i, n) => ENTRA.abre(i, n, t - T.casa + .05) });
  if (u > 0) { const a0 = u * (1 - viaja(t, T.casa + .1, T.casa + .9)); if (a0 > 0) for (let i = 0; i < 9; i += 2) { const lw = LW[i]; c.fillStyle = alfa(LINHA_LISTA, a0); pilula(c, -350 + lw / 2, -150 + i * 50, lw, 14); c.fill(); } }
  const Y0 = -95, DY = 112, RW = CW - 100, RH = 92;
  const t0 = T.algumas - .1, t1 = T.faltando + .3, varre = faz(t, t0, t1), yv = lerp(Y0 - 60, Y0 + 3 * DY + 60, varre);
  ITENS.forEach(([txt, chave], i) => {
    const yy = Y0 + i * DY, quando = T[chave], v = t - quando + .12;
    const f = viaja(t, quando - .55, quando + .1), lw = LW[i * 2 + 1], de = { x: -350 + lw / 2, y: -150 + (i * 2 + 1) * 50 };   // a fatia da página viaja até virar o marcador do item
    if (f < 1 && u > 0) { c.fillStyle = mistura(LINHA_LISTA, TOM.acento, f); pilula(c, lerp(de.x, -RW / 2 + 46, f), lerp(de.y, yy, f), lerp(lw, 30, f), lerp(14, 30, f)); c.fill(); }
    if (f < 1) return;
    const passa = t0 + (yy - Y0 + 60) / (3 * DY + 120) * (t1 - t0), fa = FALTA[i] ? viaja(t, passa, passa + .35) : 0, ent = mola(t - quando + .12, .85, .1);
    // a linha do item: quadro claro; vira dourado-claro quando está faltando
    c.save(); c.globalAlpha *= clamp(ent * 1.4); c.fillStyle = mistura("#F7F4EE", "#FBF3E2", fa); pilula(c, 0, yy, lerp(RW * .9, RW, ent), RH, 22); c.fill();
    c.strokeStyle = fa > 0 ? alfa(TOM.acento, .25 + .55 * fa) : "rgba(10,19,34,.07)"; c.lineWidth = 2; c.stroke(); c.restore();
    c.strokeStyle = TOM.acento; c.fillStyle = TOM.acento; c.lineWidth = 3.5;
    bola(c, -RW / 2 + 46, yy, 15); if (fa < 1) { const a = c.globalAlpha; c.globalAlpha = a * (1 - fa); c.fill(); c.globalAlpha = a; } c.stroke();
    if (fa < .5) { c.strokeStyle = "#FFFFFF"; c.lineWidth = 3.5; c.lineCap = "round"; c.beginPath(); c.moveTo(-RW / 2 + 39, yy); c.lineTo(-RW / 2 + 44, yy + 6); c.lineTo(-RW / 2 + 54, yy - 6); c.globalAlpha *= 1 - fa * 2; c.stroke(); c.globalAlpha /= Math.max(.01, 1 - fa * 2); }
    if (v > 0) escreve(c, txt, -RW / 2 + 84, yy + 17, { tam: 48, peso: 540, cor: mistura(TOM.tinta, "#9AA0AA", fa), alinha: "esq", letra: (n, m) => ENTRA.desliza(n, m, v) });
    if (fa > 0) { const tw = mede(txt, { peso: 540 }).w * 48; c.fillStyle = alfa(TOM.tinta, .45); c.fillRect(-RW / 2 + 84, yy + 1, tw * fa, 3);
      const k3 = mola(t - passa, .8, .1); c.save(); c.translate(RW / 2 - 92, yy); c.scale(k3, k3); c.fillStyle = "#C9B183"; pilula(c, 0, 0, 148, 50); c.fill(); escreve(c, "faltando", 0, 10, { tam: 27, peso: 620, cor: "#0A1322" }); c.restore(); }
  });
  if (t > t0 && varre < 1) { c.fillStyle = TOM.acento; pilula(c, 0, yv, RW + 40, 5); c.fill(); }
  c.restore();
}

// S6: tudo recua; sobra um ponto dourado (quase silêncio)  ·  S7: o ponto abre a lupa sobre o app real e acha só a linha da lei
function lupa(c, t) {
  const p = viaja(t, T.ai, T.ai + .6), abre = viaja(t, T.app - .25, T.app + .65), sai = viaja(t, T.fundo - .1, T.fundo + .3);
  if (p <= 0 || sai >= 1) return;
  const r = lerp(16 * p, 330, abre), para = viaja(t, T.lei2 - .6, T.lei2 - .1), x = CX + 120 * Math.sin((t - T.app) * 1.1) * abre * (1 - para), y = lerp(CY + 80, CY - 30, abre);
  c.save(); c.globalAlpha = 1 - sai;
  if (abre > 0) {
    c.save(); bola(c, x, y, r); c.clip();
    const img = FOTO.multa, w = 1000, h = w * img.height / img.width, ty = lerp(60, -110, viaja(t, T.procurava - .2, T.lei2 - .1));
    foto(c, img, CX, CY + ty, w, h, { r: 0 });
    const lu = viaja(t, T.lei2 - .1, T.lei2 + .4); if (lu > 0) { c.fillStyle = TOM.acento; c.fillRect(CX - w / 2 + 52, CY + ty - h / 2 + 447 * w / img.width, 900 * lu, 4); }
    c.restore();
    c.strokeStyle = TOM.acento; c.lineWidth = 5; bola(c, x, y, r); c.stroke();
  }
  if (abre < 1) { c.fillStyle = TOM.acento; c.globalAlpha = (1 - sai) * (1 - abre); bola(c, x, y, r + 1); c.fill(); }
  const q = faz(t, T.acontece - .05, T.acontece + .25) * (1 - abre); if (q > 0) escreve(c, "?", x, y - 46, { tam: 60, peso: 260, cor: alfa(TOM.tinta, q) });
  c.restore();
}

// S8: cortina para a tela "Nova regra" do app; os pedaços do formulário se encaixam  ·  S9: o sublinhado herda e vira o resultado do teste
function regra(c, t) {
  const cort = clamp((t - (T.alem - .35)) / .8); if (cort <= 0) return;
  c.save(); RECORTE.faixas(c, suave(cort), 10);
  c.fillStyle = TOM.fundo; c.fillRect(0, 0, W, PH);
  const img = FOTO.regra, w = 760, h = w * img.height / img.width, sobe = viaja(t, T.se - .3, T.se + .5), x0 = CX, y0 = lerp(470, 390, sobe) + 10 * deriva(t, 6);
  const cortes = [[0, .26], [.26, .52], [.52, 1]], vindo = [[-420, -160, -6], [440, 40, 5], [-80, 420, -4]];
  cortes.forEach(([a, b], i) => {
    const q = T.alem + .2 + i * .09, e = mola(t - q, .85, .1), [dx, dy, dg] = vindo[i];
    if (t < q) return;
    c.save(); c.translate(x0 + dx * (1 - e), y0 - h / 2 + (a + b) / 2 * h + dy * (1 - e)); c.rotate(dg * (1 - e) * RAD); c.scale(lerp(.7, 1, e), lerp(.7, 1, e));
    c.beginPath(); c.roundRect(-w / 2, -(b - a) * h / 2, w, (b - a) * h, i === 0 ? [20, 20, 0, 0] : i === 2 ? [0, 0, 20, 20] : 0); c.clip();
    c.drawImage(img, 0, a * img.height, img.width, (b - a) * img.height, -w / 2, -(b - a) * h / 2, w, (b - a) * h); c.restore();
  });
  dedo(c, t, T.cria + .25, x0 - 120, y0 - h / 2 + .19 * h, { claro: 0 });
  const sub = viaja(t, T.proprias - .1, T.proprias + .4); if (sub > 0) {
    const r = FOTO.resultado, rw = 760, rh = rw * r.height / r.width, yA = y0 - h / 2 + .215 * h, yB = y0 + h / 2 + 34 + rh;
    if (sobe > 0) { c.save(); c.beginPath(); c.rect(0, y0 + h / 2 + 14, W, (rh + 24) * sobe); c.clip(); foto(c, r, x0, y0 + h / 2 + 24 + rh / 2, rw, rh, { r: 16 }); c.restore(); }
    c.fillStyle = TOM.acento; c.fillRect(x0 - w / 2 + 22, lerp(yA, yB, sobe), lerp(330, rw - 44, sobe) * sub, 4);
  }
  c.restore();
}

function desenha(t, c) {
  fundo(c, t);
  c.save(); c.beginPath(); c.rect(0, 0, W, PH); c.clip();
  c.translate(CX, CY); const k = camera(t); c.scale(k, k); c.translate(-CX, -CY);
  lista(c, t); lupa(c, t);
  c.restore();
  c.save(); c.beginPath(); c.rect(0, 0, W, PH); c.clip(); regra(c, t); c.restore();
}

const som = { efeitos: [] };   // o som é feito depois, no vídeo montado, com a skill som-de-cinema
const FILME = { duracao: T.fim, fps: 30, fontes: ["330 60px Fina", "300 72px Fina", "500 30px Fina", "540 48px Fina", "600 88px Cormorant"], desenha, som,
  prepara: async () => { for (const n of ["placar", "multa", "regra", "resultado"]) FOTO[n] = await carrega("assets/" + n + ".png"); } };
