import React, {useEffect, useState} from 'react';
import {AbsoluteFill, OffthreadVideo, Img, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring, Easing,
  delayRender, continueRender} from 'remotion';
import '@fontsource/inter-tight/500.css';
import '@fontsource/inter-tight/600.css';
import '@fontsource/inter-tight/700.css';
import '@fontsource/instrument-serif/400-italic.css';
import '@fontsource/jetbrains-mono/400.css';
import '@fontsource/jetbrains-mono/500.css';
import '@fontsource/oswald/500.css';
import '@fontsource/limelight/400.css';
import {FRASES, PARTES, ATRAS, PAINEIS, Painel as TPainel, emPainel, FINAL, ARROBA, Frase, CELULAR, ZOOM, SOCOS, CARTOES, LADO, paraAntigo, EXTRA} from './dados';

// Cores do Clausa
const L = '#FF8A33', L2 = '#E2590B', ESC = '#140A05', TXT = '#1A1A1A', CINZA = '#8E8E93';
const SANS = '"Inter Tight", sans-serif', SERIF = '"Instrument Serif", serif', DECO = 'Limelight, serif', MONO = '"JetBrains Mono", monospace', COND = 'Oswald, sans-serif';
const FPS = 30;
// tamanho que cabe na largura (Limelight é larga)
const cabe = (txt: string, max: number, larg = 960) => Math.min(max, larg / (txt.length * 0.64));
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// o vídeo novo não tem cortes internos: os efeitos seguem a linha do tempo antiga (dados.ts)
const useT = () => paraAntigo(useCurrentFrame() / FPS);
const useF = () => useT() * FPS;
const entra = (t: number, t0: number, d = 0.35) => interpolate(t, [t0, t0 + d], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
const mola = (f: number, t0: number, damping = 15) => spring({frame: f - Math.round(t0 * FPS), fps: FPS, config: {damping, mass: 0.8}});

// ---------- legenda palavra por palavra ----------
const Legenda: React.FC<{fr: Frase}> = ({fr}) => {
  const t = useT();
  if (t < fr.t0 - 0.05 || t > fr.t1 + 0.3) return null;
  const sai = interpolate(t, [fr.t1, fr.t1 + 0.25], [1, 0], cl);
  const blurSai = (1 - sai) * 10;
  const top = fr.pos === 'topo' ? 215 : 1290;
  const k = fr.chave;
  const ka = k ? entra(t, k[1] - 0.04, 0.4) : 0;
  return (
    <div style={{position: 'absolute', left: 60, right: 60, top, textAlign: 'center', opacity: sai, filter: `blur(${blurSai}px)`}}>
      <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 56, lineHeight: 1.18, color: '#fff', textShadow: '0 2px 18px rgba(0,0,0,.35)'}}>
        {fr.palavras.map(([w, wt], i) => {
          const a = entra(t, wt - 0.06, 0.22);
          const enf = w.startsWith('*'); const txt = enf ? w.slice(1) : w;
          const u = enf ? entra(t, wt + 0.05, 0.35) : 0;
          return <span key={i} style={{opacity: 0.18 + 0.82 * a, filter: `blur(${(1 - a) * 6}px)`, color: a > 0.6 ? '#fff' : '#d9d9d9'}}>
            <span style={{position: 'relative', display: 'inline-block', margin: enf ? '0 10px' : undefined, fontWeight: enf ? 700 : 600, transform: enf ? `scale(${1 + 0.06 * u})` : undefined}}>{txt}
              {enf && <span style={{position: 'absolute', left: -2, bottom: 2, height: 9, borderRadius: 5, width: `calc(${u * 100}% + 4px)`, background: L,
                boxShadow: '0 0 14px rgba(255,138,51,.6)', zIndex: -1}} />}
            </span>{' '}</span>;
        })}
      </div>
      {k && (
        <div style={{fontFamily: DECO, fontSize: cabe(k[0], 120), lineHeight: 1.05, color: L, marginTop: 6, letterSpacing: 1,
          opacity: ka, filter: `blur(${(1 - ka) * 14}px)`, transform: `scale(${1.08 - 0.08 * ka})`,
          textShadow: `0 0 34px rgba(255,138,51,.45), 0 4px 22px rgba(0,0,0,.3)`}}>{k[0]}</div>
      )}
    </div>
  );
};

// ---------- pílula da etapa ----------
const Pilula: React.FC = () => {
  const t = useT();
  const i = PARTES.reduce((a, p, k) => (t >= p.t0 ? k : a), 0);
  const p = PARTES[i];
  const fim = i + 1 < PARTES.length ? PARTES[i + 1].t0 : FINAL;
  const prog = interpolate(t, [p.t0, fim], [0, 1], cl);
  const troca = entra(t, p.t0, 0.3);
  const some = interpolate(t, [FINAL, FINAL + 0.4], [1, 0], cl);
  return (
    <div style={{position: 'absolute', top: 70, left: '50%', transform: `translateX(-50%) scale(${0.96 + 0.04 * troca})`, opacity: some,
      display: 'flex', alignItems: 'center', gap: 18, padding: '14px 26px 14px 14px', borderRadius: 40,
      background: 'rgba(244,243,241,.9)', boxShadow: '0 10px 30px rgba(0,0,0,.18)', backdropFilter: 'blur(18px)'}}>
      <div style={{width: 62, height: 62, borderRadius: 31, background: L, display: 'flex', alignItems: 'center', justifyContent: 'center',
        fontFamily: SANS, fontWeight: 700, fontSize: 28, color: ESC}}>{p.n}<span style={{fontSize: 17, opacity: 0.6, marginLeft: 2}}>/4</span></div>
      <div style={{opacity: troca, filter: `blur(${(1 - troca) * 5}px)`}}>
        <div style={{fontFamily: MONO, fontSize: 17, letterSpacing: 3, color: CINZA}}>PARTE 0{p.n}</div>
        <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 32, color: TXT, whiteSpace: 'nowrap'}}>{p.titulo}</div>
      </div>
      <div style={{display: 'flex', gap: 7, marginLeft: 14}}>
        {PARTES.map((_, k) => (
          <div key={k} style={{width: 36, height: 7, borderRadius: 4, background: '#D7D5D2', overflow: 'hidden'}}>
            <div style={{height: '100%', width: `${k < i ? 100 : k === i ? prog * 100 : 0}%`, background: k < i ? L : TXT}} />
          </div>
        ))}
      </div>
    </div>
  );
};

// ---------- @ do Instagram ----------
const IconeIG: React.FC<{s: number; cor?: string}> = ({s, cor = '#fff'}) => (
  <svg width={s} height={s} viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth={2}>
    <rect x="2.5" y="2.5" width="19" height="19" rx="5.5" /><circle cx="12" cy="12" r="4.3" /><circle cx="17.6" cy="6.4" r="1" fill={cor} stroke="none" />
  </svg>
);
const Arroba: React.FC = () => {
  const t = useT();
  let op = 0;
  for (const p of PARTES) {
    const d = t - p.t0;
    if (d >= 0 && d < 3) op = Math.max(op, d < 0.5 ? (Math.floor(d * 20) % 2 ? 1 : 0.25) : interpolate(d, [2.3, 3], [1, 0.0], cl));
  }
  if (emPainel(t)) op = 0;
  if (!op) return null;
  return (
    <div style={{position: 'absolute', right: 70, top: 410, opacity: op, display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 10,
      filter: 'drop-shadow(0 2px 10px rgba(0,0,0,.35))'}}>
      <IconeIG s={56} />
      <div style={{fontFamily: COND, fontWeight: 500, fontSize: 34, color: '#fff', letterSpacing: 1}}>{ARROBA}</div>
    </div>
  );
};

// ---------- cartão de vidro ----------
const Vidro: React.FC<{t0: number; t1: number; top?: number; children: React.ReactNode}> = ({t0, t1, top = 1250, children}) => {
  const f = useF(); const t = f / FPS;
  if (t < t0 - 0.1 || t > t1 + 0.4) return null;
  const e = mola(f, t0, 16);
  const s = interpolate(t, [t1, t1 + 0.3], [1, 0], cl);
  return (
    <div style={{position: 'absolute', left: 48, right: 48, top, padding: 30, borderRadius: 40,
      background: 'rgba(236,235,233,.86)', backdropFilter: 'blur(24px)', boxShadow: '0 24px 60px rgba(0,0,0,.28)',
      opacity: Math.min(e, s), transform: `translateY(${(1 - e) * 60 + (1 - s) * 30}px) scale(${0.97 + 0.03 * e})`, filter: `blur(${(1 - Math.min(e, s)) * 10}px)`}}>
      {children}
    </div>
  );
};

const Check: React.FC<{on: number}> = ({on}) => (
  <div style={{width: 34, height: 34, borderRadius: 17, background: on ? L : '#D7D5D2', display: 'flex', alignItems: 'center', justifyContent: 'center',
    transform: `scale(${0.6 + 0.4 * on})`}}>
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke={ESC} strokeWidth={3.2} strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>
  </div>
);

const CartaoPai: React.FC = () => {
  const t = useT();
  const item = (txt: string, t0: number) => {
    const a = entra(t, t0, 0.3);
    return <div style={{display: 'flex', alignItems: 'center', gap: 14, opacity: a, transform: `translateX(${(1 - a) * -20}px)`, fontFamily: SANS, fontWeight: 500, fontSize: 36, color: TXT}}>
      <Check on={a} />{txt}</div>;
  };
  return (
    <Vidro t0={CARTOES.pai[0]} t1={CARTOES.pai[1]}>
      <div style={{display: 'flex', gap: 30, alignItems: 'center'}}>
        <div style={{width: 230, height: 230, borderRadius: 28, overflow: 'hidden', boxShadow: '0 10px 26px rgba(0,0,0,.25)', transform: 'rotate(-3deg)', border: '6px solid #fff'}}>
          <Img src={staticFile('pai-quadrado.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
        </div>
        <div style={{display: 'flex', flexDirection: 'column', gap: 12}}>
          <div style={{display: 'flex', gap: 12, alignItems: 'center'}}>
            <span style={{fontFamily: MONO, fontSize: 20, letterSpacing: 3, color: CINZA}}>TI · 15+ ANOS</span>
            <span style={{fontFamily: SANS, fontWeight: 700, fontSize: 20, background: L, color: ESC, padding: '4px 12px', borderRadius: 10}}>pai</span>
          </div>
          <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 56, color: TXT, lineHeight: 1}}>Meu pai</div>
          {item('trabalha com TI', 1.85)}
          {item('15, 17 anos de programação', 2.6)}
        </div>
      </div>
    </Vidro>
  );
};

const Icone: React.FC<{d: string}> = ({d}) => (
  <div style={{width: 64, height: 64, borderRadius: 18, background: 'rgba(255,138,51,.18)', display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>
    <svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke={L2} strokeWidth={2} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
  </div>
);
const OLHO = 'M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12zM12 15a3 3 0 100-6 3 3 0 000 6z';
const LISTA = 'M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01';
const ESCUDO = 'M12 2.5l8 3v6c0 5-3.5 8.6-8 10-4.5-1.4-8-5-8-10v-6l8-3z';

const CartaoPerguntas: React.FC = () => {
  const t = useT();
  const tile = (txt: string, sub: string, d: string, t0: number, largo = false) => {
    const a = entra(t, t0 - 0.05, 0.3);
    return <div style={{gridColumn: largo ? 'span 2' : undefined, display: 'flex', alignItems: 'center', gap: 18, padding: '18px 20px', borderRadius: 24,
      background: 'rgba(255,255,255,.92)', boxShadow: '0 4px 14px rgba(0,0,0,.06)', opacity: a, transform: `scale(${0.92 + 0.08 * a})`, filter: `blur(${(1 - a) * 6}px)`}}>
      <Icone d={d} />
      <div><div style={{fontFamily: SANS, fontWeight: 600, fontSize: 34, color: TXT, lineHeight: 1.1}}>{txt}</div>
        <div style={{fontFamily: MONO, fontSize: 17, letterSpacing: 3, color: CINZA, marginTop: 4}}>{sub}</div></div>
    </div>;
  };
  return (
    <Vidro t0={CARTOES.perguntas[0]} t1={CARTOES.perguntas[1]} top={1220}>
      <div style={{fontFamily: SANS, fontWeight: 500, fontSize: 40, color: TXT, marginBottom: 20, marginLeft: 6}}>
        as perguntas do meu <span style={{fontFamily: DECO, fontSize: 44, color: L2}}>pai</span>
      </div>
      <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16}}>
        {tile('quem vê os contratos?', 'ACESSO', OLHO, 31.54, true)}
        {tile('quem fez o quê?', 'REGISTRO', LISTA, 34.35)}
        {tile('e se invadirem?', 'SEGURANÇA', ESCUDO, 37.39)}
      </div>
    </Vidro>
  );
};

const CartaoTestes: React.FC = () => {
  const t = useT();
  const cmd = 'rodar os testes do Clausa';
  const n = Math.floor(interpolate(t, [57.2, 57.9], [0, cmd.length], cl));
  const linha = (nome: string, t0: number) => {
    const p = interpolate(t, [t0, t0 + 0.7], [0, 1], {...cl, easing: Easing.inOut(Easing.quad)});
    return <div style={{display: 'flex', alignItems: 'center', gap: 16, opacity: t > t0 - 0.1 ? 1 : 0.3}}>
      <Check on={p >= 1 ? 1 : 0} />
      <div style={{fontFamily: MONO, fontSize: 26, color: TXT, width: 250}}>{nome}</div>
      <div style={{flex: 1, height: 10, borderRadius: 5, background: '#D7D5D2', overflow: 'hidden'}}><div style={{width: `${p * 100}%`, height: '100%', background: L}} /></div>
    </div>;
  };
  const ok = entra(t, 59.6, 0.3);
  return (
    <Vidro t0={CARTOES.testes[0]} t1={CARTOES.testes[1]} top={1230}>
      <div style={{display: 'flex', alignItems: 'center', gap: 14, marginBottom: 14}}>
        <div style={{width: 40, height: 40, borderRadius: 11, background: L, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
          <Img src={staticFile('simbolo-escuro.svg')} style={{width: 28}} />
        </div>
        <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 32, color: TXT}}>Clausa</div>
        <div style={{flex: 1}} />
        <div style={{opacity: ok, transform: `scale(${0.8 + 0.2 * ok})`, fontFamily: SANS, fontWeight: 700, fontSize: 24, background: L, color: ESC, padding: '8px 18px', borderRadius: 14}}>tudo passou ✓</div>
      </div>
      <div style={{fontFamily: MONO, fontSize: 26, color: '#55524E', marginBottom: 18}}>› {cmd.slice(0, n)}<span style={{opacity: Math.floor(t * 3) % 2 ? 1 : 0}}>▍</span></div>
      <div style={{display: 'flex', flexDirection: 'column', gap: 14}}>
        {linha('app', 57.9)}
        {linha('banco · RLS', 58.4)}
        {linha('auditoria', 58.9)}
      </div>
    </Vidro>
  );
};

// ---------- tela clara (painel) ----------
const Fundo: React.FC = () => (
  <AbsoluteFill style={{background: '#F6F4F1', overflow: 'hidden'}}>
    <div style={{position: 'absolute', left: -260, top: -160, width: 760, height: 620, borderRadius: '50%', background: 'rgba(255,138,51,.55)', filter: 'blur(120px)'}} />
    <div style={{position: 'absolute', right: -240, top: -120, width: 620, height: 520, borderRadius: '50%', background: 'rgba(255,214,170,.7)', filter: 'blur(120px)'}} />
    <div style={{position: 'absolute', left: -220, bottom: -200, width: 640, height: 560, borderRadius: '50%', background: 'rgba(224,182,92,.5)', filter: 'blur(130px)'}} />
    <div style={{position: 'absolute', right: -200, bottom: -220, width: 620, height: 560, borderRadius: '50%', background: 'rgba(240,98,90,.45)', filter: 'blur(130px)'}} />
  </AbsoluteFill>
);

const Janela: React.FC<{src: string; url: string; t0: number; x: number; y: number; w: number; h: number; rot: number; rotulo: string; pos?: string}> = ({src, url, t0, x, y, w, h, rot, rotulo, pos = 'top'}) => {
  const f = useF(); const t = f / FPS;
  const e = mola(f, t0, 17);
  if (t < t0 - 0.05) return null;
  const r = entra(t, t0 + 0.45, 0.3);
  return (
    <div style={{position: 'absolute', left: x, top: y, width: w, transform: `translateY(${(1 - e) * 220}px) rotate(${rot}deg) scale(${0.9 + 0.1 * e})`, opacity: Math.min(1, e * 1.5)}}>
      <div style={{borderRadius: 22, overflow: 'hidden', background: '#fff', boxShadow: '0 30px 70px rgba(0,0,0,.22)'}}>
        <div style={{height: 50, display: 'flex', alignItems: 'center', gap: 9, padding: '0 18px', background: '#F1F0EE', borderBottom: '1px solid #E2E0DC'}}>
          {['#FF5F57', '#FEBC2E', '#28C840'].map(c => <div key={c} style={{width: 15, height: 15, borderRadius: 8, background: c}} />)}
          <div style={{flex: 1, textAlign: 'center', fontFamily: MONO, fontSize: 18, color: CINZA, marginRight: 60}}>{url}</div>
        </div>
        <div style={{height: h, overflow: 'hidden'}}><Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos}} /></div>
      </div>
      <div style={{position: 'absolute', left: 22, bottom: -26, display: 'flex', alignItems: 'center', gap: 10, padding: '10px 18px 10px 10px', borderRadius: 18,
        background: '#fff', boxShadow: '0 8px 22px rgba(0,0,0,.15)', opacity: r, transform: `scale(${0.8 + 0.2 * r})`}}>
        <Check on={r} /><span style={{fontFamily: SANS, fontWeight: 600, fontSize: 26, color: TXT}}>{rotulo}</span>
      </div>
    </div>
  );
};

const CelularPainel: React.FC<{src: string; t0: number}> = ({src, t0}) => {
  const f = useF(); const t = f / FPS;
  if (t < t0 - 0.05) return null;
  const e = mola(f, t0, 15);
  return (
    <div style={{position: 'absolute', right: 60, top: 1080, width: 300, height: 620, borderRadius: 46, background: '#0B0B0C', padding: 10,
      boxShadow: '0 30px 70px rgba(0,0,0,.35), inset 0 0 0 2px #3a3a3e', transform: `translateY(${(1 - e) * 300}px) rotate(${6 - 2 * e}deg)`, opacity: Math.min(1, e * 1.5)}}>
      <div style={{width: '100%', height: '100%', borderRadius: 37, overflow: 'hidden', position: 'relative'}}>
        <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: `center ${interpolate(t, [t0, t0 + 6], [0, 60], cl)}%`}} />
        <div style={{position: 'absolute', top: 12, left: '50%', transform: 'translateX(-50%)', width: 92, height: 26, borderRadius: 13, background: '#000'}} />
      </div>
    </div>
  );
};

const UmPainel: React.FC<{p: TPainel}> = ({p}) => {
  const f = useF(); const t = f / FPS;
  if (t < p.t0 - 0.05 || t > p.t1 + 0.5) return null;
  const e = interpolate(t, [p.t0, p.t0 + 0.45], [1, 0], {...cl, easing: Easing.out(Easing.cubic)});
  const s = interpolate(t, [p.t1, p.t1 + 0.45], [0, 1], {...cl, easing: Easing.in(Easing.cubic)});
  const x = e * 1080 - s * 1080;
  const tit = p.titulos.reduce((a, b) => (t >= b.t0 ? b : a), p.titulos[0]);
  const ta = entra(t, tit.t0, 0.25);
  const ka = entra(t, tit.tk - 0.05, 0.35);
  return (
    <AbsoluteFill style={{transform: `translateX(${x}px)`, filter: `blur(${(e + s) * 6}px)`}}>
      <Fundo />
      <div style={{position: 'absolute', top: 200, left: 40, right: 40, textAlign: 'center'}}>
        <div style={{fontFamily: SANS, fontWeight: 600, fontSize: tit.antes.length > 28 ? 52 : 62, color: TXT, opacity: ta, filter: `blur(${(1 - ta) * 6}px)`}}>{tit.antes}</div>
        <div style={{display: 'inline-block', marginTop: 10, background: L, padding: '6px 30px 10px', borderRadius: 16, boxShadow: '0 10px 30px rgba(226,89,11,.3)',
          opacity: ka, transform: `scale(${0.85 + 0.15 * ka}) rotate(-1.5deg)`, filter: `blur(${(1 - ka) * 8}px)`}}>
          <span style={{fontFamily: DECO, fontSize: cabe(tit.chave, 112, 880), color: ESC, lineHeight: 1.15}}>{tit.chave}</span>
        </div>
        {p.chips.length > 0 && <div style={{display: 'flex', justifyContent: 'center', gap: 14, marginTop: 26}}>
          {p.chips.map(c => {
            const on = entra(t, c.t, 0.25);
            return <div key={c.n} style={{display: 'flex', alignItems: 'center', gap: 10, padding: '8px 18px 8px 8px', borderRadius: 30, background: 'rgba(255,255,255,.85)',
              fontFamily: MONO, fontSize: 22, color: on ? TXT : '#B5B2AE'}}><Check on={on} />{c.n}</div>;
          })}
        </div>}
      </div>
      {p.janelas.map(j => <Janela key={j.src} {...j} />)}
      {p.cel && <CelularPainel src={p.cel.src} t0={p.cel.t0} />}
    </AbsoluteFill>
  );
};
const Painel: React.FC = () => <>{PAINEIS.map((p, i) => <UmPainel key={i} p={p} />)}</>;

// ---------- palavra gigante atrás da pessoa ----------
const Gigante: React.FC<{texto: string; t0: number; t1: number}> = ({texto, t0, t1}) => {
  const t = useT();
  const a = entra(t, t0, 0.45);
  const s = interpolate(t, [t1 - 0.3, t1], [1, 0], cl);
  const op = Math.min(a, s);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 360, textAlign: 'center', fontFamily: DECO,
      fontSize: cabe(texto, 260, 1040), lineHeight: 1, color: L, letterSpacing: 0, opacity: op, filter: `blur(${(1 - op) * 16}px)`,
      transform: `translateY(${(1 - a) * 60}px) scale(${1.1 - 0.1 * a})`, textShadow: '0 0 60px rgba(255,138,51,.35)'}}>{texto}</div>
  );
};
const Pessoa: React.FC = () => {
  const f = useCurrentFrame();
  return <Img src={staticFile(`pessoa/${String(f).padStart(5, '0')}.webp`)} style={{position: 'absolute', inset: 0, width: 1080, height: 1920}} maxRetries={0} onError={() => undefined} />;
};

// ---------- celular pequeno atrás da pessoa ----------
const CODIGO = ['const contrato = ler(arquivo);', 'for (const c of clausulas) {', '  if (risco(c)) marcar(c);', '}', 'salvar({sigilo: true});', '// RLS: cada um vê o seu', 'select * from contracts', '  where user_id = auth.uid();'];
const TelaCodigo: React.FC<{t: number}> = ({t}) => (
  <div style={{width: '100%', height: '100%', background: '#0F0F11', padding: '70px 22px', fontFamily: MONO, fontSize: 17, lineHeight: 1.9}}>
    {CODIGO.map((l, i) => <div key={i} style={{opacity: entra(t, 0.8 + i * 0.4, 0.2), color: l.startsWith('//') ? '#6b6b70' : i % 3 === 0 ? L : i % 3 === 1 ? '#E0B65C' : '#e9e9ea', whiteSpace: 'pre'}}>{l}</div>)}
  </div>
);
const LOG = [['14:02', 'INSERT', 'contracts'], ['14:05', 'UPDATE', 'contracts'], ['14:07', 'INSERT', 'membros'], ['14:11', 'DELETE', 'contracts'], ['14:12', 'INSERT', 'escritorio_regras']];
const TelaAuditoria: React.FC<{t: number; t0: number}> = ({t, t0}) => (
  <div style={{width: '100%', height: '100%', background: '#0F0F11', padding: '74px 20px', fontFamily: SANS}}>
    <div style={{color: '#fff', fontWeight: 700, fontSize: 28}}>Auditoria</div>
    <div style={{color: '#9B9B9E', fontSize: 16, margin: '4px 0 18px'}}>quem fez o quê, e quando</div>
    {LOG.map((r, i) => <div key={i} style={{display: 'flex', gap: 10, alignItems: 'center', padding: '12px 10px', borderRadius: 12, background: '#18181A', marginBottom: 10,
      opacity: entra(t, t0 + 0.3 + i * 0.35, 0.25), fontFamily: MONO, fontSize: 15, color: '#e9e9ea'}}>
      <span style={{color: '#9B9B9E'}}>{r[0]}</span><span style={{color: L, fontWeight: 500}}>{r[1]}</span><span>{r[2]}</span></div>)}
    <div style={{color: '#5FB58C', fontSize: 15, marginTop: 8, fontFamily: MONO}}>sem o texto do contrato ✓</div>
  </div>
);
const Celular: React.FC = () => {
  const t = useT();
  const tela = CELULAR.find(c => t >= c.t0 - 0.05 && t <= c.t1 + 0.3);
  const vis = CELULAR.some(c => t >= c.t0 - 0.4 && t <= c.t1 + 0.5) && !emPainel(t, 0.3) && t < FINAL;
  const primeira = CELULAR.find(c => t >= c.t0 - 0.4 && t <= c.t1 + 0.5);
  if (!vis || !primeira) return null;
  // entra quando começa um bloco que não emenda no anterior; sai quando o próximo não emenda
  const idx = CELULAR.indexOf(primeira);
  let ini = primeira.t0; for (let k = idx; k > 0 && CELULAR[k].t0 - CELULAR[k - 1].t1 < 0.4; k--) ini = CELULAR[k - 1].t0;
  let fim = primeira.t1; for (let k = idx; k < CELULAR.length - 1 && CELULAR[k + 1].t0 - CELULAR[k].t1 < 0.4; k++) fim = CELULAR[k + 1].t1;
  const e = spring({frame: Math.round((t - ini) * FPS), fps: FPS, config: {damping: 14}});
  const s = interpolate(t, [fim, fim + 0.35], [1, 0], cl);
  const op = Math.min(e, s);
  const flut = Math.sin(t * 1.6) * 8;
  // a cada troca de assunto: atravessa por trás da cabeça, troca a tela escondido e volta
  let li = 0; for (let k = 0; k < LADO.length; k++) if (t >= LADO[k][0]) li = k;
  const m = li === 0 ? 0 : interpolate(t, [LADO[li][0], LADO[li][0] + 1.5], [0, 1], {...cl, easing: Easing.inOut(Easing.sin)});
  const ida = Math.sin(m * Math.PI);
  const px = 105 + ida * 470, py = 560 - ida * 90, pr = -7 + ida * 12;
  const troca = tela ? entra(t, tela.t0, 0.25) : 1;
  const sobe = tela && tela.rolar ? interpolate(t, [tela.t0, tela.t1], [0, 1], cl) : 0;
  return (
    <div style={{position: 'absolute', left: px, top: py + flut, width: 260, height: 540, borderRadius: 42, background: '#0B0B0C', padding: 10,
      boxShadow: '0 30px 60px rgba(0,0,0,.5), inset 0 0 0 2px #3a3a3e', opacity: op,
      transform: `rotate(${pr - (1 - e) * 10}deg) translateY(${(1 - e) * 120}px) scale(${0.85 + 0.15 * e})`}}>
      <div style={{width: '100%', height: '100%', borderRadius: 37, overflow: 'hidden', position: 'relative', background: '#111'}}>
        <div style={{position: 'absolute', inset: 0, opacity: troca, filter: `blur(${(1 - troca) * 8}px)`}}>
          {tela?.tipo === 'codigo' && <TelaCodigo t={t} />}
          {tela?.tipo === 'auditoria' && <TelaAuditoria t={t} t0={tela.t0} />}
          {tela?.tipo === 'pai' && <Img src={staticFile('pai-quadrado.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />}
          {tela?.tipo === 'img' && <Img src={staticFile(tela.src!)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: `center ${sobe * 100}%`}} />}
        </div>
        <div style={{position: 'absolute', top: 12, left: '50%', transform: 'translateX(-50%)', width: 92, height: 26, borderRadius: 13, background: '#000'}} />
      </div>
    </div>
  );
};

// ---------- aproximações ----------
const zoomEm = (t: number) => {
  let i = 0; for (let k = 0; k < ZOOM.length; k++) if (t >= ZOOM[k][0]) i = k;
  const [t0, z0, seco] = ZOOM[i]; const z = 1 + (z0 - 1) * 0.65;
  const antes = i > 0 ? 1 + (ZOOM[i - 1][1] - 1) * 0.65 : z;
  let base = seco ? z : interpolate(t, [t0, t0 + 0.8], [antes, z], {...cl, easing: Easing.inOut(Easing.cubic)});
  base += (t - t0) * 0.006; // empurrão lento contínuo
  let soco = 0; for (const k of SOCOS) { const d = t - k; if (d > -0.05 && d < 0.7) soco = Math.max(soco, 0.05 * Math.exp(-d * 5) * Math.min(1, (d + 0.05) * 12)); }
  return base + soco;
};

// ---------- final ----------
const Final: React.FC = () => {
  const t = useT();
  if (t < FINAL) return null;
  const d = entra(t, FINAL, 0.6);
  const i = entra(t, FINAL + 0.35, 0.4);
  const cor = t - FINAL > 0.9;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{background: `rgba(8,6,5,${0.62 * d})`}} />
      <div style={{position: 'absolute', top: 820, left: 0, right: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18,
        opacity: i, transform: `scale(${0.9 + 0.1 * i})`}}>
        <IconeIG s={150} cor={cor ? L : '#fff'} />
        <div style={{fontFamily: COND, fontWeight: 500, fontSize: 52, color: '#fff', letterSpacing: 2}}>{ARROBA}</div>
        <div style={{display: 'flex', alignItems: 'center', gap: 12, marginTop: 10, opacity: entra(t, FINAL + 1, 0.4)}}>
          <Img src={staticFile('simbolo.svg')} style={{width: 46}} />
          <span style={{fontFamily: SANS, fontWeight: 700, fontSize: 40, color: '#fff'}}>Clausa</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Extra: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  if (!EXTRA.t || t < EXTRA.t - 0.05 || t > EXTRA.t + 0.9) return null;
  const a = entra(t, EXTRA.t - 0.05, 0.2), s = interpolate(t, [EXTRA.t + 0.6, EXTRA.t + 0.85], [1, 0], cl);
  return <div style={{position: 'absolute', left: 60, right: 60, top: 330, textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 56, color: '#fff',
    opacity: Math.min(a, s), filter: `blur(${(1 - a) * 6}px)`, textShadow: '0 2px 18px rgba(0,0,0,.35)'}}>{EXTRA.texto}</div>;
};

const Fontes: React.FC = () => {
  const [h] = useState(() => delayRender('fontes'));
  useEffect(() => { document.fonts.ready.then(() => continueRender(h)); }, [h]);
  return null;
};

export const ReelSeguranca: React.FC = () => {
  const t = useT();
  return (
    <AbsoluteFill style={{background: '#0B0B0C'}}>
      <Fontes />
      <AbsoluteFill style={{transform: `scale(${zoomEm(t)})`, transformOrigin: '50% 38%'}}>
        <OffthreadVideo src={staticFile('base.mp4')} />
        {ATRAS.map(g => t >= g.t0 - 0.1 && t <= g.t1 && <Gigante key={g.texto} texto={g.texto} t0={g.t0} t1={g.t1} />)}
        <Celular />
        <Pessoa />
      </AbsoluteFill>
      <CartaoPai />
      <CartaoPerguntas />
      <CartaoTestes />
      {FRASES.map((fr, i) => <Legenda key={i} fr={fr} />)}
      <Extra />
      <Arroba />
      <Painel />
      <Final />
      <Pilula />
    </AbsoluteFill>
  );
};
