// "O advogado não gostou" — trecho escuro (3,97 a 9,97 s do Reel), no estilo da ref B (pontos de luz).
// Motivo: o placar real do app (contrato fictício de bufê) vira pó, o pó vira anel, balão da fala, "CONTRATO" e, por fim, "LEI" em drones sobre a água.
const IMG = new Image(); IMG.src = "quadros/placar.png";
const OURO = hex("#C9B183"), AZUL = hex("#8FA3C7");
// imagem de app escuro: o que é claro (texto, número, borda) vira ponto
function telaPontos(N, img, larg) {
  // os 4 cartões do placar, em 2 x 2 (cada cartão tem ~255 x 165 no print)
  const cw = img.width / 4, ch = img.height, k = larg / (2 * cw), V = Formas.raster(larg, 2 * ch * k, (x, c) => {
    for (let i = 0; i < 4; i++) x.drawImage(img, i * cw, 0, cw, ch, (i % 2) * cw * k, Math.floor(i / 2) * ch * k, cw * k, ch * k); const d = x.getImageData(0, 0, c.width, c.height);
    for (let i = 0; i < d.data.length; i += 4) { const l = Math.max(d.data[i], d.data[i + 1], d.data[i + 2]); d.data[i + 3] = l > 70 ? 255 : 0; }
    x.putImageData(d, 0, 0);
  }, 3.0 * UN, { colmeia: true, limite: .5 });
  return Formas.deVagas(N, V, { borrao: .35 * UN, luz: 1.1 });
}
function contornoPontos(N, d, larg, gross) { const k = larg / 24, V = Formas.raster(larg, 24 * k, (x) => { x.scale(k, k); x.lineWidth = gross / k; x.lineJoin = "round"; x.stroke(new Path2D(d)); }, 3.2 * UN); return Formas.deVagas(N, V, { borrao: .5 * UN, luz: 1 }); }
const BALAO = "M5 3 H19 Q22 3 22 6 V13 Q22 16 19 16 H11 L6.5 20.5 V16 H5 Q2 16 2 13 V6 Q2 3 5 3 Z";

// antes do trecho: só carrega a imagem e a fonte (o Reel usa a gravação aqui)
cena(0, 3.97, { prepara: async () => { await IMG.decode(); await document.fonts.load("500 100px Cormorant"); }, faz() { return FUNDO; } });

const LIN = H * .66;
const ag = (t) => t < 8.62 ? null : ({ linha: LIN, cidade: pr(t, 8.62, 9.5), luz: .8, brilho: .7 * pr(t, 8.8, 9.6), cy: H * .32, c0: OURO, c1: AZUL });
cenaFormas(3.97, 10.0, {
  passos: [
    { forma: (N) => telaPontos(N, IMG, W * .8), pose: (t) => ({ y: -170 * UN, esc: kf([[3.97, 1.12], [4.6, 1.0, "o3"], [5.15, .97]], t), ry: kf([[3.97, -.35], [4.8, -.08, "o3"], [5.15, .02]], t), rx: .08 }) },
    { t: 5.1, dur: .9, atraso: .5, caos: 220, giro: .5, forma: (N) => Formas.anel(N, { raio: 360 * UN, grossura: 24 * UN }), pose: (t) => ({ y: -60 * UN, rx: .25, rz: .2 * (t - 5), esc: kf([[5.15, .85], [6.2, 1, "o3"], [6.9, 1.04]], t) }) },
    { t: 5.85, dur: .8, atraso: .45, caos: 140, giro: .35, forma: (N) => contornoPontos(N, BALAO, 620 * UN, 26 * UN), pose: (t) => ({ y: -150 * UN, esc: 1 + .03 * (t - 6.05), ry: .08 * Math.sin(t) }) },
    { t: 7.0, dur: .75, atraso: .5, caos: 200, giro: .4, ganho: 3.2, tam: 3.0, forma: (N) => Formas.texto(N, "CONTRATO", { tam: 260 * UN, peso: 500, larg: W * .86, fonte: "Cormorant" }), pose: (t) => ({ y: -170 * UN, esc: .96 + .04 * (t - 7.0), z: 30 * UN * (t - 7.0) }) },
    { t: 8.62, dur: .5, atraso: .6, ordem: .4, caos: 90, giro: .12, forma: (N) => Formas.linha(N, { w: W * 1.3, luz: .25 }), pose: { y: LIN - MY - 30 * UN } },
    { t: 9.12, dur: .75, atraso: .6, ordem: .35, caos: 100, giro: .15, forma: (N) => Formas.texto(N, "LEI", { tam: 460 * UN, peso: 600, larg: W * .7, fonte: "Cormorant" }), pose: { y: H * .36 - MY } },
  ],
  agua: ag,
  ganho: (t) => kf([[3.97, 1.3], [5.1, .8], [8.6, .85], [9.15, 1.2], [9.75, 4.0, "i2"], [10, 4.0]], t),
  tam: (t) => kf([[3.97, 2.6], [5.1, 2.4], [8.6, 2.6], [9.2, 2.8], [9.75, 4.2]], t),
  deriva: (t) => t < 8.6 ? .9 : 1.4,
  destaque: OURO,
});
