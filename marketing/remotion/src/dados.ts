// Linha do tempo do Reel "segurança" (regravado em 30/11). Segundos no vídeo final.
// Palavra com * na frente = sublinhada em laranja (ênfase).
export type Palavra = [string, number];
export type Frase = {t0: number; t1: number; pos: 'topo' | 'baixo'; palavras: Palavra[]; chave?: Palavra};

export const PARTES = [
  {t0: 0, n: 1, titulo: 'meu pai e a TI'},
  {t0: 23.2, n: 2, titulo: 'as perguntas dele'},
  {t0: 41.2, n: 3, titulo: 'testar e corrigir'},
  {t0: 61.4, n: 4, titulo: 'o resultado'},
];

const p = (s: string, ts: number[]): Palavra[] => s.split(' ').map((w, i) => [w, ts[i]]);

export const FRASES: Frase[] = [
  {t0: 0.15, t1: 5.35, pos: 'topo', palavras: p('Meu pai trabalha com TI, tem uns *15, *17 *anos na área de', [0.19, 0.77, 0.99, 1.53, 1.85, 2.13, 2.22, 2.52, 2.73, 3.16, 3.51, 3.89, 4.06]), chave: ['programação', 4.32]},
  {t0: 5.5, t1: 7.35, pos: 'baixo', palavras: p('quando eu mostrei o *Clausa pra ele,', [5.56, 5.73, 5.95, 6.12, 6.4, 6.61, 6.87])},
  {t0: 7.36, t1: 10.3, pos: 'baixo', palavras: p('ele fez *perguntas que eu não', [7.39, 7.71, 7.84, 8.31, 8.42, 8.51]), chave: ['esperava', 8.63]},
  {t0: 10.4, t1: 12.6, pos: 'topo', palavras: p('Eu esperava, no contrário, que ele', [10.42, 10.63, 10.89, 11.06, 11.45, 11.67]), chave: ['elogiasse', 11.82]},
  {t0: 12.65, t1: 15.0, pos: 'topo', palavras: p('esperava que ele me *engajasse.', [12.68, 12.87, 13.04, 14.01, 14.14])},
  {t0: 15.05, t1: 17.3, pos: 'baixo', palavras: p('Não que ele não tenha feito isso,', [15.11, 15.28, 15.47, 15.62, 15.86, 15.99, 16.29])},
  {t0: 17.35, t1: 21.7, pos: 'baixo', palavras: p('só que ele apontou *erros *essenciais que eu mesmo não tinha', [17.37, 17.65, 18.01, 18.2, 18.55, 19.04, 19.73, 19.88, 20.03, 20.23, 20.4]), chave: ['percebido', 20.63]},
  {t0: 21.75, t1: 23.15, pos: 'baixo', palavras: p('fez perguntas, no caso.', [21.77, 21.88, 22.38, 22.51])},
  {t0: 23.2, t1: 26.25, pos: 'topo', palavras: p('Fez umas perguntas muito bem', [23.24, 24.08, 24.29, 25.06, 25.52]), chave: ['colocadas', 25.77]},
  {t0: 26.3, t1: 30.35, pos: 'topo', palavras: p('perguntas *extremamente', [26.31, 26.83]), chave: ['essenciais', 29.37]},
  {t0: 30.38, t1: 31.45, pos: 'topo', palavras: p('perguntas *importantes,', [30.38, 30.72])},
  {t0: 31.5, t1: 34.3, pos: 'topo', palavras: p('quem consegue ver o *contrato?', [31.54, 31.69, 32.12, 32.2, 32.29])},
  {t0: 34.33, t1: 37.3, pos: 'topo', palavras: p('quem tem *registro de quem faz o quê?', [34.35, 34.48, 34.72, 35.43, 35.54, 35.67, 35.86, 36.1])},
  {t0: 37.35, t1: 38.9, pos: 'topo', palavras: p('se alguém', [37.39, 37.56]), chave: ['invadir', 38.35]},
  {t0: 38.92, t1: 41.15, pos: 'topo', palavras: p('tem *segurança o aplicativo?', [38.94, 39.06, 39.52, 39.73])},
  {t0: 41.25, t1: 44.8, pos: 'baixo', palavras: p('e a gente passou o *dia *inteiro respondendo cada pergunta,', [41.28, 41.45, 41.49, 41.67, 41.9, 41.97, 42.14, 42.4, 43.86, 44.27])},
  {t0: 44.85, t1: 48.8, pos: 'baixo', palavras: p('testando, a gente foi testando e', [44.87, 45.62, 45.64, 45.82, 46.03, 46.66]), chave: ['validando', 47.09]},
  {t0: 57.0, t1: 59.85, pos: 'topo', palavras: p('então a gente foi *validando e foi indo atrás de', [57.06, 57.19, 57.24, 57.39, 57.62, 58.23, 58.46, 59.04, 59.3, 59.58])},
  {t0: 59.86, t1: 61.3, pos: 'topo', palavras: p('*cláusula, esse tipo de coisa.', [59.88, 60.48, 60.61, 60.83, 61.06])},
  {t0: 61.4, t1: 64.2, pos: 'baixo', palavras: p('O *resultado de tudo o que meu pai falou é que', [61.41, 62.03, 62.35, 62.59, 62.7, 62.83, 62.9, 63.0, 63.13, 63.43, 63.6])},
  {t0: 64.25, t1: 65.45, pos: 'baixo', palavras: p('tudo faz', [64.31, 64.46]), chave: ['sentido', 64.63]},
  {t0: 65.5, t1: 67.0, pos: 'topo', palavras: p('tudo o que ele falou foi', [65.52, 65.65, 65.71, 65.8, 65.97, 66.1]), chave: ['essencial', 66.29]},
  {t0: 67.0, t1: 68.95, pos: 'topo', palavras: p('nada foi jogado *fora.', [67.02, 67.09, 67.28, 67.58])},
  {t0: 69.05, t1: 71.3, pos: 'baixo', palavras: p('Ontem a gente, testando e conversando sobre isso,', [69.09, 69.34, 69.49, 69.65, 70.12, 70.29, 70.72, 70.96])},
  {t0: 71.35, t1: 74.7, pos: 'baixo', palavras: p('que o *Clausa é um aplicativo que mexe com', [71.47, 71.62, 71.77, 71.92, 72.1, 72.29, 72.66, 72.87, 73.06]), chave: ['contratos', 73.41]},
  {t0: 74.75, t1: 77.1, pos: 'topo', palavras: p('que o *jurídico é uma parte', [74.81, 74.91, 75.13, 75.47, 75.65, 75.77]), chave: ['essencial', 76.1]},
  {t0: 77.12, t1: 79.6, pos: 'topo', palavras: p('de tudo, que é o que *define.', [77.15, 77.52, 77.99, 78.18, 78.44, 78.51, 78.74])},
  {t0: 79.65, t1: 83.9, pos: 'baixo', palavras: p('Realmente, ter o *meu *pai do meu lado, uma pessoa que entende o que está fazendo,', [79.69, 80.08, 80.33, 80.46, 80.55, 80.72, 80.87, 81.0, 81.28, 81.39, 81.6, 81.86, 82.08, 82.18, 82.35, 82.42])},
  {t0: 83.95, t1: 86.2, pos: 'topo', palavras: p('é', [84.1]), chave: ['exigente', 84.18]},
  {t0: 84.75, t1: 88.1, pos: 'baixo', palavras: p('tudo o que ele faz, realmente, e é muito *bom isso,', [84.78, 84.98, 85.06, 85.13, 85.34, 85.49, 86.4, 86.42, 86.51, 86.78, 86.94])},
  {t0: 88.15, t1: 90.4, pos: 'baixo', palavras: p('faz o Clausa ter uma *segurança e uma', [88.2, 88.76, 88.98, 89.15, 89.34, 89.62, 90.08, 90.33])},
  {t0: 90.95, t1: 93.45, pos: 'baixo', palavras: p('*muito *maior daquilo que eu', [90.98, 91.39, 91.8, 92.25, 92.38]), chave: ['previ', 92.53]},
  {t0: 93.5, t1: 96.3, pos: 'baixo', palavras: p('muito maior daquilo que eu escalei.', [93.52, 93.82, 94.08, 94.46, 94.63, 94.81])},
  {t0: 96.4, t1: 100.1, pos: 'baixo', palavras: p('Então ter o meu pai, realmente, nessa etapa do processo é muito', [96.42, 96.46, 96.63, 96.74, 96.85, 96.94, 97.6, 97.88, 98.23, 98.51, 98.81, 98.96]), chave: ['bom', 99.24]},
];

// palavra gigante atrás da pessoa
export const ATRAS = [
  {t0: 21.85, t1: 23.2, texto: 'perguntas'},
  {t0: 90.42, t1: 93.45, texto: 'qualidade'},
  {t0: 96.85, t1: 999, texto: 'meu pai'},
];

// celular pequeno atrás da pessoa: o que ele mostra em cada momento
export type Tela = {t0: number; t1: number; tipo: 'img' | 'codigo' | 'auditoria' | 'pai'; src?: string; rolar?: boolean};
export const CELULAR: Tela[] = [
  {t0: 0.6, t1: 5.4, tipo: 'codigo'},
  {t0: 34.33, t1: 37.3, tipo: 'auditoria'},
  {t0: 61.4, t1: 68.9, tipo: 'img', src: 'cel-analise.jpg', rolar: true},
];

// aproximações da câmera: [tempo, zoom, corte seco (true) ou suave]
export const ZOOM: [number, number, boolean][] = [
  [0, 1.0, false], [2.5, 1.08, false], [5.32, 1.16, false], [7.36, 1.06, false], [10.4, 1.14, false], [15.05, 1.0, false],
  [17.35, 1.1, false], [21.75, 1.0, false], [23.12, 1.12, false], [26.3, 1.2, false], [31.5, 1.0, false], [37.35, 1.15, false],
  [41.2, 1.0, false], [44.85, 1.12, false], [57.0, 1.06, false], [61.34, 1.15, false], [64.25, 1.22, false], [65.5, 1.05, false],
  [69.05, 1.12, false], [74.75, 1.0, false], [79.3, 1.14, false], [83.95, 1.24, false], [84.75, 1.08, false], [88.15, 1.0, false],
  [90.95, 1.12, false], [96.4, 1.0, false], [99.2, 1.08, false],
];
// "soco" rápido de zoom nas palavras-chave
// sem "socos" de zoom: só aproximações lentas
export const SOCOS: number[] = [];

export const CARTOES = {pai: [0.3, 5.35], perguntas: [31.4, 41.15], testes: [57.0, 61.3]};
// telas cheias (fundo claro com janelas)
export type Janela = {src: string; url: string; t0: number; x: number; y: number; w: number; h: number; rot: number; rotulo: string; pos?: string};
export type Painel = {t0: number; t1: number; titulos: {t0: number; antes: string; chave: string; tk: number}[]; chips: {n: string; t: number}[]; janelas: Janela[]; cel?: {src: string; t0: number}};
export const PAINEIS: Painel[] = [
  {t0: 5.45, t1: 8.4,
    titulos: [{t0: 5.5, antes: 'quando eu mostrei o', chave: 'Clausa', tk: 6.4}, {t0: 7.36, antes: 'ele fez', chave: 'perguntas', tk: 7.84}],
    chips: [],
    janelas: [{src: 'tela-inicio.jpg', url: 'mholandap.github.io/Clausa', t0: 5.6, x: 50, y: 720, w: 980, h: 612, rot: -1.5, rotulo: 'o Clausa'}],
    cel: {src: 'cel-analise.jpg', t0: 6.6}},
  {t0: 48.85, t1: 56.95,
    titulos: [
      {t0: 48.9, antes: 'e construindo cada', chave: 'etapa', tk: 49.67},
      {t0: 50.35, antes: 'achando', chave: 'erros', tk: 50.74},
      {t0: 51.45, antes: 'o aplicativo está em fase de', chave: 'desenvolvimento', tk: 52.83},
      {t0: 53.85, antes: 'então erro agora é muito', chave: 'recorrente', tk: 55.71}],
    chips: [{n: 'testes', t: 49.4}, {n: 'senha forte', t: 51.0}, {n: 'contas isoladas', t: 52.7}],
    janelas: [
      {src: '3-testes-github.jpg', url: 'github.com/mholandap/Clausa/actions', t0: 49.1, x: 70, y: 690, w: 940, h: 900, rot: -2, rotulo: 'testes automáticos'},
      {src: '2-senha-fraca-recusada.jpg', url: 'clausa · criar conta', t0: 50.8, x: 160, y: 740, w: 760, h: 880, rot: 2.5, rotulo: 'senha fraca recusada', pos: 'center 70%'},
      {src: '1-segunda-conta-vazia.jpg', url: 'clausa · outra conta', t0: 52.5, x: 120, y: 790, w: 760, h: 830, rot: -1.5, rotulo: 'outra conta não vê nada'}]},
  {t0: 71.3, t1: 77.1,
    titulos: [{t0: 71.35, antes: 'o Clausa é um aplicativo que mexe com', chave: 'contratos', tk: 73.41}, {t0: 74.75, antes: 'o jurídico é uma parte', chave: 'essencial', tk: 76.1}],
    chips: [{n: '25 apontamentos', t: 72.0}, {n: 'resumo simples', t: 72.9}, {n: 'checklist LGPD', t: 74.9}],
    janelas: [{src: 'tela-revisao.jpg', url: 'mholandap.github.io/Clausa/app', t0: 71.5, x: 50, y: 760, w: 980, h: 612, rot: 1.5, rotulo: 'revisão do contrato'}],
    cel: {src: 'cel-analise.jpg', t0: 72.6}},
];
export const emPainel = (t: number, folga = 0) => PAINEIS.some(p => t > p.t0 - folga && t < p.t1 + folga);
// palavra dita depois do último corte antigo (tempo do vídeo novo)
export const EXTRA = {texto: 'sabe?', t: 63.88};
export const FINAL = 100.1;
export const ARROBA = '@PEDROM.HOLANDA';

// lado do celular: troca passando por trás da cabeça. [tempo em que começa a atravessar, lado]
export const LADO: [number, 'esq' | 'dir'][] = [[0, 'esq'], [64.9, 'esq']];

// mapa: tempo do vídeo novo (sem cortes internos) -> tempo da linha do tempo acima
export const MAPA: [number, number, number][] = [[0.269, 0.0, 5.323], [6.398, 5.323, 17.796], [24.409, 23.118, 25.538], [51.129, 48.656, 12.688], [64.247, 61.344, 17.957], [83.387, 79.301, 999]];
export const paraAntigo = (t: number) => { let s = MAPA[0]; for (const m of MAPA) if (t >= m[0]) s = m; return s[1] + Math.max(0, Math.min(t - s[0], s[2])); };
