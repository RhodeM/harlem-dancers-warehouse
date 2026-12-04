import React from 'react';
import {AbsoluteFill, Img, Sequence, interpolate, staticFile, useCurrentFrame, Easing} from 'remotion';
import {BrandLine, EndCard, FontGate, Grain} from './Promo';

// "Meet Ms. Faye" founder film. 45 s at 30 fps.
// Her past plays in black and white; Harlem today arrives in color.

const BLACK = '#080708', CREAM = '#FFF8EC', GOLD = '#FFCF16';
const SERIF = 'Fraunces, Georgia, serif';
const SANS = 'Montserrat, Arial, sans-serif';
const FPS = 30;
const f = (s: number) => Math.round(s * FPS);
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const XF = 8;
export const FOUNDER_LEN = 45;
export const FOUNDER_REG_T = 36.04; // spoken "Register today"

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const fadeIn = (fr: number, s: number, d = 9) => interpolate(fr, [s, s + d], [0, 1], {...clamp, easing: ease});
const rise = (fr: number, s: number, dist = 30, d = 14) => interpolate(fr, [s, s + d], [dist, 0], {...clamp, easing: ease});

// Scene boundaries (seconds)
const S = {title: 0, y: 3.6, barre: 6.4, twelve: 9.7, train: 12.9, atl: 16.4, now: 25.0, give: 28.8, both: 31.8, end: 34.2};

// Voiceover phrases as placed on the timeline (speech onset, offset)
const CAPS: {t0: number; t1: number; text: string}[] = [
  {t0: 3.76, t1: 6.0, text: 'So her parents signed her up for dance at the Y.'},
  {t0: 6.55, t1: 9.03, text: 'And when she danced… people smiled.'},
  {t0: 9.93, t1: 12.4, text: 'By twelve, she was teaching the kids on her block.'},
  {t0: 13.1, t1: 15.92, text: 'She trained at the Ailey School and the Martha Graham School.'},
  {t0: 16.57, t1: 21.82, text: 'In Atlanta, she turned an empty warehouse into a school that grew to about 800 students.'},
  {t0: 25.36, t1: 27.03, text: 'Now Ms. Faye is here in Harlem.'},
  {t0: 27.29, t1: 28.2, text: 'Every Saturday.'},
  {t0: 28.95, t1: 31.11, text: 'Giving your child what dance gave her.'},
  {t0: 32.0, t1: 33.47, text: 'Every dancer starts somewhere.'},
];

const PAST = 'grayscale(1) sepia(0.28) contrast(1.06) brightness(0.96)';

// Wraps a scene: fades in over XF frames so scenes crossfade
const Scene: React.FC<{from: number; to: number; children: React.ReactNode; cut?: boolean}> = ({from, to, children, cut}) => {
  const len = f(to - from) + XF;
  return (
    <Sequence from={f(from)} durationInFrames={len}>
      <FadeWrap cut={cut}>{children}</FadeWrap>
    </Sequence>
  );
};
const FadeWrap: React.FC<{children: React.ReactNode; cut?: boolean}> = ({children, cut}) => {
  const fr = useCurrentFrame();
  return <AbsoluteFill style={{opacity: cut ? 1 : interpolate(fr, [0, XF], [0, 1], clamp)}}>{children}</AbsoluteFill>;
};

// Slow push-in on a photo. In wide, the photo sits in a panel on the right over a blurred copy of itself.
const Photo: React.FC<{src: string; v: boolean; pos: string; past?: boolean; dur: number; zoom?: [number, number]; origin?: string; bright?: number; blur?: number; whole?: boolean}> =
  ({src, v, pos, past, dur, zoom = [1.0, 1.08], origin = '50% 40%', bright = 1, blur = 0, whole}) => {
  const fr = useCurrentFrame();
  const sc = interpolate(fr, [0, f(dur) + XF], zoom, clamp);
  const filt = `${past ? PAST : 'saturate(1.04) contrast(1.02)'} brightness(${bright})${blur ? ` blur(${blur}px)` : ''}`;
  const img = (
    <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, transform: `scale(${sc})`, transformOrigin: origin, filter: filt}} />
  );
  if (!v && whole) return (
    <AbsoluteFill style={{overflow: 'hidden', background: BLACK}}>{img}</AbsoluteFill>
  );
  if (v && whole) return (
    <AbsoluteFill style={{background: BLACK}}>
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', filter: `blur(40px) brightness(0.35)`, transform: 'scale(1.2)'}} />
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 0, top: 420, width: 1080, height: 720, overflow: 'hidden', boxShadow: '0 20px 60px rgba(0,0,0,.5)'}}>{img}</div>
    </AbsoluteFill>
  );
  if (v) return <AbsoluteFill style={{overflow: 'hidden'}}>{img}</AbsoluteFill>;
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, filter: `${past ? PAST : ''} blur(36px) brightness(${0.38 * bright})`, transform: 'scale(1.15)'}} />
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 980, top: 0, width: 940, height: 1080, overflow: 'hidden'}}>{img}</div>
      <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(8,7,8,.55) 0%, rgba(8,7,8,.15) 45%, rgba(8,7,8,0) 52%)'}} />
    </AbsoluteFill>
  );
};

// Dark gradient behind captions
const Shade: React.FC<{v: boolean}> = ({v}) => (
  <AbsoluteFill style={{background: v
    ? 'linear-gradient(180deg, rgba(8,7,8,.55) 0%, rgba(8,7,8,0) 18%, rgba(8,7,8,0) 50%, rgba(8,7,8,.82) 72%, rgba(8,7,8,.9) 100%)'
    : 'linear-gradient(180deg, rgba(8,7,8,.45) 0%, rgba(8,7,8,0) 22%, rgba(8,7,8,0) 60%, rgba(8,7,8,.6) 100%)'}} />
);

const Vignette: React.FC = () => (
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,.6) 100%)'}} />
);

// Captions: words appear in step with the voice, one phrase at a time
const Captions: React.FC<{v: boolean}> = ({v}) => {
  const fr = useCurrentFrame();
  const t = fr / FPS;
  const i = CAPS.findIndex((c, k) => t >= c.t0 - 0.15 && t < (CAPS[k + 1] ? Math.min(CAPS[k + 1].t0 - 0.2, c.t1 + 0.55) : c.t1 + 0.55));
  if (i < 0) return null;
  const c = CAPS[i];
  const words = c.text.split(' ');
  const total = c.text.length;
  let acc = 0;
  const out = interpolate(t, [c.t1 + 0.3, c.t1 + 0.55], [1, 0], clamp);
  return (
    <div style={{
      position: 'absolute', left: v ? 72 : 120, right: v ? 72 : undefined, width: v ? undefined : 820,
      top: v ? undefined : undefined, bottom: v ? 470 : 130, opacity: out,
      fontFamily: SERIF, fontWeight: 600, fontSize: v ? 62 : 54, lineHeight: 1.16, color: CREAM, letterSpacing: '-0.01em',
      textShadow: '0 2px 18px rgba(0,0,0,.65)',
    }}>
      {words.map((w, k) => {
        const at = c.t0 + (c.t1 - c.t0) * (acc / total);
        acc += w.length + 1;
        const o = interpolate(t, [at - 0.05, at + 0.12], [0.18, 1], clamp);
        return <span key={k} style={{opacity: o}}>{w}{k < words.length - 1 ? ' ' : ''}</span>;
      })}
    </div>
  );
};

// ---------- scenes ----------
const Title: React.FC<{v: boolean}> = ({v}) => {
  const fr = useCurrentFrame();
  const l1 = fadeIn(fr, f(0.5), 12), l2 = fadeIn(fr, f(1.55), 12);
  const shy = fadeIn(fr, f(2.0), 14);
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <div style={{position: 'absolute', left: v ? 72 : 160, right: v ? 72 : 160, top: v ? 640 : 330, fontFamily: SERIF, fontWeight: 600, color: CREAM, letterSpacing: '-0.015em'}}>
        <div style={{fontSize: v ? 104 : 112, lineHeight: 1.02, opacity: l1, transform: `translateY(${rise(fr, f(0.5))}px)`}}>Faye Yvette McQueen</div>
        <div style={{fontSize: v ? 104 : 112, lineHeight: 1.02, opacity: l2, transform: `translateY(${rise(fr, f(1.55))}px)`, marginTop: 10}}>
          was a <span style={{fontStyle: 'italic', color: GOLD, opacity: 0.35 + 0.65 * shy}}>shy</span> kid.
        </div>
      </div>
    </AbsoluteFill>
  );
};

const AtY: React.FC<{v: boolean}> = ({v}) => (
  <AbsoluteFill style={{background: BLACK}}>
    <div style={{position: 'absolute', inset: 0, opacity: 0.75}}>
      <Photo src="f_visor.jpg" v={v} pos="50% 45%" past dur={2.8} zoom={[1.06, 1.14]} bright={0.62} blur={1.2} />
    </div>
    <Vignette />
    <Shade v={v} />
  </AbsoluteFill>
);

const Barre: React.FC<{v: boolean}> = ({v}) => {
  const fr = useCurrentFrame();
  // light comes up on "danced"
  const bright = interpolate(fr, [0, f(0.9), f(1.5)], [0.42, 0.5, 1.0], {...clamp, easing: ease});
  const bloom = interpolate(fr, [f(0.85), f(1.15), f(2.2)], [0, 0.42, 0], clamp);
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <Photo src="f_barre.jpg" v={v} pos="45% 30%" past dur={3.3} zoom={[1.02, 1.12]} origin="40% 25%" bright={bright} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 22% 18%, rgba(255,244,220,1) 0%, rgba(255,244,220,0) 55%)', opacity: bloom, mixBlendMode: 'screen'}} />
      <Shade v={v} />
    </AbsoluteFill>
  );
};

const Twelve: React.FC<{v: boolean}> = ({v}) => {
  const fr = useCurrentFrame();
  const n = fadeIn(fr, 2, 12), sub = fadeIn(fr, f(0.9), 12), name = fadeIn(fr, f(1.25), 12);
  const sc = interpolate(fr, [0, f(3.3)], [1, 1.04], clamp);
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <div style={{position: 'absolute', left: v ? 64 : 160, top: v ? 300 : 120, transform: `scale(${sc})`, transformOrigin: '0 50%'}}>
        <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: v ? 560 : 470, lineHeight: 0.9, color: GOLD, opacity: n, letterSpacing: '-0.04em'}}>12</div>
        <div style={{fontFamily: SANS, fontWeight: 700, fontSize: v ? 30 : 28, letterSpacing: '0.2em', color: CREAM, opacity: sub, marginTop: v ? 30 : 18}}>HER FIRST STUDIO</div>
        <div style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 400, fontSize: v ? 92 : 84, color: CREAM, opacity: name, marginTop: 6}}>“Dancer’s Delight”</div>
      </div>
    </AbsoluteFill>
  );
};

const Train: React.FC<{v: boolean}> = ({v}) => {
  const fr = useCurrentFrame();
  const tag = fadeIn(fr, f(0.35), 12);
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <Photo src="f_water.jpg" v={v} pos="50% 28%" past dur={3.5} zoom={[1.1, 1.0]} origin="50% 20%" />
      <Shade v={v} />
      <div style={{position: 'absolute', left: v ? 72 : 120, top: v ? 300 : 210, opacity: tag, transform: `translateY(${rise(fr, f(0.35), 16)}px)`,
        fontFamily: SANS, fontWeight: 700, fontSize: v ? 28 : 26, letterSpacing: '0.18em', color: CREAM, lineHeight: 1.7, textShadow: '0 2px 12px rgba(0,0,0,.6)'}}>
        <div><span style={{color: GOLD}}>—</span> THE AILEY SCHOOL</div>
        <div><span style={{color: GOLD}}>—</span> MARTHA GRAHAM SCHOOL</div>
      </div>
    </AbsoluteFill>
  );
};

const Atlanta: React.FC<{v: boolean}> = ({v}) => {
  const fr = useCurrentFrame();
  const t = fr / FPS + S.atl;
  const y = fadeIn(fr, 2, 12), city = fadeIn(fr, f(0.45), 12);
  const c0 = 20.35, c1 = 21.75; // "about eight hundred students"
  const cnt = Math.round(interpolate(t, [c0, c1], [0, 800], {...clamp, easing: Easing.out(Easing.cubic)}));
  const cntO = interpolate(t, [c0 - 0.25, c0 + 0.1], [0, 1], clamp);
  const dry = interpolate(t, [22.3, 22.7], [0, 1], {...clamp, easing: ease});
  const under = interpolate(t, [23.45, 24.1], [0, 1], {...clamp, easing: ease});
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <div style={{position: 'absolute', left: v ? 72 : 160, top: v ? 300 : 120}}>
        <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: v ? 300 : 260, lineHeight: 0.9, color: GOLD, opacity: y, letterSpacing: '-0.03em'}}>1988</div>
        <div style={{fontFamily: SANS, fontWeight: 700, fontSize: v ? 34 : 32, letterSpacing: '0.24em', color: CREAM, opacity: city, marginTop: 18}}>ATLANTA · AN EMPTY WAREHOUSE</div>
        <div style={{marginTop: v ? 56 : 34, opacity: cntO}}>
          <div style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 400, fontSize: v ? 48 : 42, color: CREAM, marginBottom: 4}}>grew to about</div>
          <div style={{display: 'flex', alignItems: 'baseline', gap: 24}}>
            <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: v ? 220 : 180, lineHeight: 0.9, color: CREAM, fontVariantNumeric: 'tabular-nums', minWidth: v ? 400 : 330}}>{cnt}</div>
            <div style={{fontFamily: SANS, fontWeight: 700, fontSize: v ? 34 : 30, letterSpacing: '0.2em', color: CREAM}}>STUDENTS</div>
          </div>
        </div>
      </div>
      <div style={{position: 'absolute', left: v ? 72 : 1120, right: v ? 72 : 120, top: v ? 1040 : 330, opacity: dry, transform: `translateY(${(1 - dry) * 24}px)`,
        fontFamily: SERIF, fontWeight: 600, fontSize: v ? 84 : 92, lineHeight: 1.04, color: CREAM, letterSpacing: '-0.015em'}}>
        She hung the drywall <span style={{position: 'relative', fontStyle: 'italic'}}>herself.
          <span style={{position: 'absolute', left: 0, bottom: -6, height: 7, width: `${under * 100}%`, background: GOLD}} />
        </span>
      </div>
    </AbsoluteFill>
  );
};

const Now: React.FC<{v: boolean}> = ({v}) => {
  const fr = useCurrentFrame();
  // the film turns to color here
  const sat = interpolate(fr, [0, f(0.9)], [0, 1], {...clamp, easing: ease});
  const tag = fadeIn(fr, f(0.6), 12);
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <AbsoluteFill style={{filter: `saturate(${sat})`}}>
        <Photo src="f_portrait.jpg" v={v} pos="47% 35%" dur={3.8} zoom={[1.0, 1.07]} origin="47% 35%" />
      </AbsoluteFill>
      <Shade v={v} />
      <div style={{position: 'absolute', left: v ? 72 : 120, top: v ? 300 : 210, opacity: tag, transform: `translateY(${rise(fr, f(0.6), 16)}px)`, textShadow: '0 2px 12px rgba(0,0,0,.55)'}}>
        <div style={{fontFamily: SANS, fontWeight: 700, fontSize: v ? 28 : 26, letterSpacing: '0.18em', color: GOLD}}>MS. FAYE</div>
        <div style={{fontFamily: SANS, fontWeight: 600, fontSize: v ? 26 : 24, letterSpacing: '0.12em', color: CREAM, marginTop: 6}}>FOUNDER & ARTISTIC DIRECTOR</div>
      </div>
    </AbsoluteFill>
  );
};

const Give: React.FC<{v: boolean; kids: boolean}> = ({v, kids}) => {
  if (!kids) {
    return (
      <AbsoluteFill style={{background: BLACK}}>
        <Photo src="f_split.jpg" v={v} pos="50% 50%" dur={3.0} zoom={[1.0, 1.06]} origin="50% 45%" whole />
        <Shade v={v} />
        {v ? null : <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(8,7,8,.88) 0%, rgba(8,7,8,.55) 22%, rgba(8,7,8,0) 42%)'}} />}
      </AbsoluteFill>
    );
  }
  const half = 1.5;
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <Sequence durationInFrames={f(half) + XF}>
        <Photo src="f_toddlers.jpg" v={v} pos="45% 30%" dur={half} zoom={[1.0, 1.06]} origin="45% 25%" />
      </Sequence>
      <Sequence from={f(half)}>
        <FadeWrap><Photo src="f_decal.jpg" v={v} pos="43% 30%" dur={half} zoom={[1.06, 1.0]} origin="43% 20%" /></FadeWrap>
      </Sequence>
      <Shade v={v} />
    </AbsoluteFill>
  );
};

// Then and now, side by side
const Both: React.FC<{v: boolean; kids: boolean}> = ({v, kids}) => {
  const fr = useCurrentFrame();
  const a = fadeIn(fr, 0, 10), b = fadeIn(fr, f(0.35), 10);
  const lab = (txt: string, o: number) => (
    <div style={{position: 'absolute', left: 18, top: 18, background: BLACK, color: CREAM, fontFamily: SANS, fontWeight: 700, fontSize: v ? 22 : 20, letterSpacing: '0.18em', padding: '7px 12px', opacity: o}}>{txt}</div>
  );
  const now = kids ? {src: 'f_demo.jpg', pos: '70% 35%'} : {src: 'f_portrait.jpg', pos: '47% 35%'};
  const box = (child: React.ReactNode, o: number, st: React.CSSProperties) => (
    <div style={{position: 'absolute', overflow: 'hidden', opacity: o, boxShadow: '0 20px 50px rgba(0,0,0,.5)', ...st}}>{child}</div>
  );
  const sc = interpolate(fr, [0, f(2.4)], [1.0, 1.05], clamp);
  const img = (src: string, pos: string, past?: boolean) => (
    <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, filter: past ? PAST : 'none', transform: `scale(${sc})`}} />
  );
  return (
    <AbsoluteFill style={{background: BLACK}}>
      {v ? (
        <>
          {box(<>{img('f_barre.jpg', '45% 22%', true)}{lab('THEN', a)}</>, a, {left: 0, top: 0, width: 1080, height: 930})}
          {box(<>{img(now.src, now.pos)}{lab('NOW', b)}</>, b, {left: 0, top: 942, width: 1080, height: 978})}
        </>
      ) : (
        <>
          {box(<>{img('f_barre.jpg', '45% 30%', true)}{lab('THEN', a)}</>, a, {left: 0, top: 0, width: 954, height: 1080})}
          {box(<>{img(now.src, now.pos)}{lab('NOW', b)}</>, b, {left: 966, top: 0, width: 954, height: 1080})}
        </>
      )}
      <AbsoluteFill style={{background: v
        ? 'linear-gradient(180deg, rgba(8,7,8,.5) 0%, rgba(8,7,8,0) 14%, rgba(8,7,8,0) 62%, rgba(8,7,8,.7) 78%, rgba(8,7,8,.2) 100%)'
        : 'linear-gradient(180deg, rgba(8,7,8,.45) 0%, rgba(8,7,8,0) 20%, rgba(8,7,8,0) 66%, rgba(8,7,8,.65) 100%)'}} />
    </AbsoluteFill>
  );
};

// Brand line over the photo scenes (title and end card draw their own)
const SceneBrand: React.FC<{v: boolean}> = ({v}) => {
  const fr = useCurrentFrame();
  const t = fr / FPS;
  if (t < S.y - 0.1 || t >= S.end) return null;
  return <BrandLine v={v} start={f(S.y)} />;
};

export const Founder: React.FC<{v: boolean; kids?: boolean}> = ({v, kids = true}) => (
  <FontGate>
    <AbsoluteFill style={{background: BLACK}}>
      <Scene from={S.title} to={S.y} cut><Title v={v} /></Scene>
      <Scene from={S.y} to={S.barre}><AtY v={v} /></Scene>
      <Scene from={S.barre} to={S.twelve}><Barre v={v} /></Scene>
      <Scene from={S.twelve} to={S.train}><Twelve v={v} /></Scene>
      <Scene from={S.train} to={S.atl}><Train v={v} /></Scene>
      <Scene from={S.atl} to={S.now}><Atlanta v={v} /></Scene>
      <Scene from={S.now} to={S.give}><Now v={v} /></Scene>
      <Scene from={S.give} to={S.both}><Give v={v} kids={kids} /></Scene>
      <Scene from={S.both} to={S.end}><Both v={v} kids={kids} /></Scene>
      <Sequence from={f(S.end)}>
        <EndCard v={v} start={S.end} title={['Start with', 'Ms. Faye.']} regT={FOUNDER_REG_T} />
      </Sequence>
      <Captions v={v} />
      <SceneBrand v={v} />
      <Grain />
    </AbsoluteFill>
  </FontGate>
);
