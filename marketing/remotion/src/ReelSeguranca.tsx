import {AbsoluteFill, OffthreadVideo, Img, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring, Sequence} from 'remotion';
const LARANJA = '#FF8A33';

const FotoPai = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const ent = spring({frame: f, fps, config: {damping: 14}});
  const sai = interpolate(f, [5.4 * fps, 5.75 * fps], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const rot = spring({frame: f - 10, fps, config: {damping: 12}});
  return (
    <AbsoluteFill style={{opacity: sai}}>
      <div style={{position: 'absolute', left: 50, top: 250, width: 360, height: 360, borderRadius: '50%',
        border: `9px solid ${LARANJA}`, overflow: 'hidden', boxShadow: '0 18px 40px rgba(0,0,0,.45)',
        transform: `translateX(${(1 - ent) * -460}px) scale(${0.85 + 0.15 * ent})`}}>
        <Img src={staticFile('pai.png')} style={{width: '127%', height: '127%', margin: '-13.5%'}} />
      </div>
      <div style={{position: 'absolute', left: 230, top: 640, transform: `translateX(-50%) scale(${rot})`,
        background: LARANJA, color: '#140A05', fontFamily: 'Inter Tight, Liberation Sans, sans-serif', fontWeight: 900,
        fontSize: 40, padding: '12px 30px', borderRadius: 22, letterSpacing: 1}}>MEU PAI</div>
    </AbsoluteFill>
  );
};

export const ReelSeguranca = () => (
  <AbsoluteFill style={{background: '#0B0B0C'}}>
    <OffthreadVideo src={staticFile('base.mp4')} />
    <Sequence from={4} durationInFrames={180}><FotoPai /></Sequence>
  </AbsoluteFill>
);
