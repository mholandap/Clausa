// Linha do tempo do Reel "segurança" (segundos no vídeo final, já desacelerado).
export type Palavra = [string, number];
export type Frase = {t0: number; t1: number; pos: 'topo' | 'baixo'; palavras: Palavra[]; chave?: Palavra};

export const PARTES = [
  {t0: 0, n: 1, titulo: 'meu pai, 20 anos de TI'},
  {t0: 15.95, n: 2, titulo: 'as perguntas dele'},
  {t0: 31.7, n: 3, titulo: 'testar e corrigir'},
  {t0: 49.2, n: 4, titulo: 'o resultado'},
];

export const FRASES: Frase[] = [
  {t0: 0.1, t1: 3.9, pos: 'topo', palavras: [['Meu', 0.1], ['pai,', 0.49], ['ele', 1.05], ['trabalha', 1.92], ['com', 2.32], ['TI', 2.53], ['há', 2.79]], chave: ['20 anos', 2.97]},
  {t0: 3.95, t1: 6.2, pos: 'topo', palavras: [['20,', 3.99], ['21', 4.32], ['anos,', 4.75]]},
  {t0: 6.35, t1: 8.25, pos: 'baixo', palavras: [['e', 6.4], ['quando', 6.53], ['eu', 6.71], ['mostrei', 6.84], ['o', 7.05], ['Clausa', 7.25], ['pra', 7.47], ['ele,', 7.75]]},
  {t0: 8.25, t1: 10.7, pos: 'baixo', palavras: [['ele', 8.29], ['fez', 8.6], ['perguntas,', 8.82], ['perguntas', 9.58]], chave: ['essenciais', 10.1]},
  {t0: 10.75, t1: 13.1, pos: 'baixo', palavras: [['né,', 10.79], ['que', 11.36], ['eu', 11.5], ['não', 12.27]], chave: ['esperava', 12.49]},
  {t0: 13.2, t1: 14.45, pos: 'topo', palavras: [['esperava', 13.23], ['que', 13.64], ['ele', 13.77], ['elogiasse,', 13.9]]},
  {t0: 14.45, t1: 15.9, pos: 'baixo', palavras: [['mas', 14.49], ['ele', 14.55], ['fez', 14.77]]},
  {t0: 15.95, t1: 19.6, pos: 'topo', palavras: [['mas', 15.97], ['ele', 16.32], ['fez', 16.64], ['perguntas', 16.77], ['que', 17.23], ['pra', 17.34], ['mim', 17.49], ['foram', 17.66]], chave: ['desafiadoras', 18.79]},
  {t0: 19.65, t1: 23.1, pos: 'topo', palavras: [['perguntas', 19.71], ['que,', 20.1], ['por', 20.23], ['mais', 20.38], ['simples', 20.6], ['que', 20.86], ['pareçam,', 21.14], ['eu', 21.47], ['não', 21.6], ['tinha', 21.68], ['pensado', 21.86]], chave: ['ainda', 22.25]},
  {t0: 23.25, t1: 25.4, pos: 'topo', palavras: [['quem', 23.29], ['consegue', 23.45], ['ver', 23.79], ['os', 23.9], ['contratos?', 24.27]]},
  {t0: 25.45, t1: 28.5, pos: 'topo', palavras: [['quem', 25.5], ['tem', 25.72], ['registro', 26.04], ['de', 26.63], ['quem', 26.85], ['faz', 27.04], ['o', 27.24], ['quê?', 27.48]]},
  {t0: 28.55, t1: 30.35, pos: 'topo', palavras: [['e', 28.6], ['se', 28.65], ['alguém', 28.87]], chave: ['invadir', 29.04]},
  {t0: 30.4, t1: 31.6, pos: 'topo', palavras: [['segura', 30.43], ['o', 30.67]], chave: ['aplicativo?', 30.85]},
  {t0: 31.7, t1: 34.6, pos: 'baixo', palavras: [['e', 31.73], ['a', 32.36], ['gente', 32.42], ['ficou', 32.62], ['conversando', 32.97], ['disso', 33.86], ['o', 34.08], ['dia', 34.1]], chave: ['inteiro', 34.27]},
  {t0: 34.7, t1: 37.4, pos: 'baixo', palavras: [['eu', 34.73], ['passei', 34.82], ['o', 35.08], ['dia', 35.1], ['inteiro', 35.36], ['respondendo', 35.53], ['cada', 36.01], ['pergunta', 36.27], ['dele,', 36.71]]},
  {t0: 44.0, t1: 45.6, pos: 'baixo', palavras: [['a', 44.08], ['gente', 44.14], ['foi', 44.27], ['encontrando', 44.51], ['erros,', 44.9]]},
  {t0: 45.6, t1: 46.5, pos: 'baixo', palavras: [['a', 45.64], ['gente', 45.66], ['foi', 45.79]], chave: ['corrigindo', 46.01]},
  {t0: 46.6, t1: 49.15, pos: 'topo', palavras: [['fomos', 46.62], ['trabalhando', 46.82], ['o', 47.21], ['dia', 47.27], ['inteiro,', 47.45]], chave: ['testando, né', 48.12]},
  {t0: 49.25, t1: 51.9, pos: 'baixo', palavras: [['tudo', 49.26], ['o', 49.87], ['que', 50.04], ['ele', 50.07], ['fez', 50.24], ['realmente', 50.52], ['faz', 50.93]], chave: ['sentido', 51.09]},
  {t0: 51.95, t1: 54.4, pos: 'baixo', palavras: [['porque', 51.96], ['contrato', 52.13], ['é', 52.4], ['um', 52.54], ['documento', 52.67], ['muito', 53.07]]},
  {t0: 54.5, t1: 57.0, pos: 'topo', palavras: [['o', 54.5], ['Clausa', 54.76], ['preza', 55.24], ['pela', 55.46]], chave: ['segurança', 55.7]},
  {t0: 57.1, t1: 58.25, pos: 'baixo', palavras: [['então', 57.13], ['ter', 57.28], ['alguém', 57.5]], chave: ['exigente', 57.8]},
  {t0: 58.25, t1: 59.95, pos: 'baixo', palavras: [['do', 58.28], ['meu', 58.43], ['lado,', 58.63], ['como', 59.04], ['o', 59.1], ['meu', 59.15], ['pai', 59.37], ['é,', 59.61]]},
  {t0: 60.0, t1: 62.3, pos: 'topo', palavras: [['porque', 60.22], ['ele', 60.35], ['não', 60.52], ['é', 60.7]], chave: ['fácil', 60.87]},
  {t0: 62.3, t1: 63.65, pos: 'baixo', palavras: [['faz', 62.35], ['o', 62.5], ['produto', 62.74], ['ficar', 62.91], ['muito', 63.17]], chave: ['melhor', 63.52]},
  {t0: 63.7, t1: 64.65, pos: 'baixo', palavras: [['e', 63.7], ['eu', 63.91], ['consegui', 64.02], ['entregar', 64.22], ['uma', 64.54]]},
  {t0: 65.1, t1: 67.6, pos: 'baixo', palavras: [['muito', 65.2], ['acima', 65.85], ['daquilo', 66.26], ['que', 66.57], ['eu', 66.67], ['queria.', 66.78]]},
];

// palavra gigante atrás da pessoa (precisa do recorte em public/pessoa)
export const ATRAS = [
  {t0: 14.95, t1: 16.1, texto: 'perguntas', pessoa: [14.2, 16.2]},
  {t0: 53.2, t1: 55.3, texto: 'sigiloso', pessoa: [52.8, 55.4]},
  {t0: 64.7, t1: 99, texto: 'qualidade', pessoa: [63.3, 70.4]},
];

export const PAINEL = {t0: 37.45, t1: 43.95};
export const FINAL = 67.6;
export const ARROBA = '@PEDROM.HOLANDA';

// mapa: tempo do vídeo novo (sem cortes internos) -> tempo da linha do tempo acima
export const MAPA: [number, number, number][] = [[0.054, 0.0, 15.815], [15.978, 15.815, 9.239], [25.707, 25.054, 6.576], [32.337, 31.63, 12.228], [44.978, 43.859, 5.348], [50.435, 49.207, 7.717], [58.478, 56.924, 999]];
export const paraAntigo = (t: number) => { let s = MAPA[0]; for (const m of MAPA) if (t >= m[0]) s = m; return s[1] + Math.max(0, Math.min(t - s[0], s[2])); };
export const paraNovo = (v: number) => { let s = MAPA[0]; for (const m of MAPA) if (v >= m[1]) s = m; return s[0] + (v - s[1]); };
