import React, {useEffect, useState} from 'react';
import {
  AbsoluteFill, Img, Sequence, continueRender, delayRender, interpolate, spring,
  staticFile, useCurrentFrame, useVideoConfig, Easing,
} from 'remotion';
import '@fontsource/fraunces/600.css';
import '@fontsource/fraunces/600-italic.css';
import '@fontsource/fraunces/400-italic.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/700.css';
import '@fontsource/montserrat/800.css';
import rawWords from './words.json';

const BLACK = '#080708', CREAM = '#FFF8EC', GOLD = '#FFCF16', RED = '#D00023';
const SERIF = 'Fraunces, Georgia, serif';
const SANS = 'Montserrat, Arial, sans-serif';
const FPS = 30;
const VO = 1.0; // voiceover offset in the timeline, seconds
const f = (s: number) => Math.round(s * FPS);
const ease = Easing.bezier(0.22, 1, 0.36, 1);

type W = {text: string; start: number; end: number};
const WORDS: W[] = (rawWords as W[]).filter((w) => !w.text.startsWith('[') && !w.text.endsWith(']'));

// Scene boundaries (seconds), cut on the music's beat grid near each phrase start
const T = {hook: 0, ribbon: 3.35, plie: 6.7, tap: 8.59, hiphop: 11.47, styles: 14.91, sat: 18.95, end: 22.41, out: 30};
const XF = 6; // crossfade frames
export const REG_T = 23.0; // timeline time of the spoken "Register today"

// ---------- helpers ----------
const fadeIn = (frame: number, start: number, dur = 8) =>
  interpolate(frame, [start, start + dur], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const rise = (frame: number, start: number, dist = 40, dur = 12) =>
  interpolate(frame, [start, start + dur], [dist, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});

export const Grain: React.FC = () => {
  const frame = useCurrentFrame();
  const x = (frame * 137) % 512, y = (frame * 251) % 512;
  return (
    <AbsoluteFill style={{
      backgroundImage: `url(${staticFile('grain.png')})`, backgroundPosition: `${x}px ${y}px`,
      mixBlendMode: 'overlay', opacity: 0.07, pointerEvents: 'none',
    }} />
  );
};

export const FontGate: React.FC<{children: React.ReactNode}> = ({children}) => {
  const [handle] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([
      document.fonts.load(`600 100px Fraunces`), document.fonts.load(`italic 600 100px Fraunces`),
      document.fonts.load(`italic 400 100px Fraunces`),
      document.fonts.load(`700 40px Montserrat`), document.fonts.load(`800 40px Montserrat`),
      document.fonts.load(`600 40px Montserrat`),
    ]).then(() => continueRender(handle));
  }, [handle]);
  return <>{children}</>;
};

// ---------- pieces ----------
export const BrandLine: React.FC<{v: boolean; start?: number}> = ({v, start = 0}) => {
  const frame = useCurrentFrame();
  const o = fadeIn(frame, start, 10);
  return (
    <div style={{
      position: 'absolute', left: v ? 70 : 110, top: v ? 196 : 86, display: 'flex', alignItems: 'center', gap: 18,
      opacity: o, transform: `translateY(${rise(frame, start, 14)}px)`,
    }}>
      <div style={{width: 9, height: v ? 40 : 36, background: GOLD}} />
      <div style={{fontFamily: SANS, fontWeight: 700, fontSize: v ? 31 : 28, letterSpacing: '0.16em', color: CREAM}}>
        THE HARLEM DANCER’S WAREHOUSE
      </div>
    </div>
  );
};

const TAGS = ['Dance', 'Learn', 'Grow', 'Shine'];
const TagProgress: React.FC<{v: boolean}> = ({v}) => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const starts = [T.ribbon, T.plie, T.tap, T.hiphop];
  const idx = starts.filter((s) => t >= s).length - 1;
  if (t < T.ribbon - 0.1 || t >= T.styles + 0.2) return null;
  const o = Math.min(fadeIn(frame, f(T.ribbon), 8), interpolate(frame, [f(T.styles) - 2, f(T.styles) + 6], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  return (
    <div style={{
      position: 'absolute', left: v ? 0 : 1250, right: v ? 0 : 60, top: v ? 268 : 210,
      display: 'flex', justifyContent: v ? 'center' : 'flex-start', gap: v ? 22 : 18, alignItems: 'center', opacity: o,
      fontFamily: SANS, fontWeight: 700, fontSize: v ? 50 : 40,
    }}>
      {TAGS.map((w, i) => {
        const on = i <= idx;
        const cur = i === idx;
        const pop = cur ? spring({frame: frame - f(starts[i]), fps: FPS, config: {damping: 12, stiffness: 180}}) : 1;
        return (
          <React.Fragment key={w}>
            {i > 0 && <span style={{color: GOLD, opacity: on ? 1 : 0.3, fontSize: v ? 30 : 26}}>●</span>}
            <span style={{
              color: cur ? GOLD : CREAM, opacity: on ? 1 : 0.28,
              transform: `scale(${cur ? 0.85 + 0.15 * pop : 1})`, display: 'inline-block',
            }}>{w}</span>
          </React.Fragment>
        );
      })}
    </div>
  );
};

type Tok = {text: string; start: number; key?: boolean};
const tokens = (a: number, b: number, keys: string[] = [], replace?: [string[], string]): Tok[] => {
  const ws = WORDS.filter((w) => w.start >= a && w.start < b);
  const out: Tok[] = [];
  for (let i = 0; i < ws.length; i++) {
    if (replace && ws[i].text === replace[0][0] && ws.slice(i, i + replace[0].length).map((w) => w.text).join(' ') === replace[0].join(' ')) {
      out.push({text: replace[1], start: ws[i].start});
      i += replace[0].length - 1;
      continue;
    }
    const bare = ws[i].text.replace(/[.,]/g, '').toLowerCase();
    out.push({text: ws[i].text, start: ws[i].start, key: keys.includes(bare)});
  }
  return out;
};

const Caption: React.FC<{toks: Tok[]; v: boolean; sceneStart: number}> = ({toks, v, sceneStart}) => {
  const frame = useCurrentFrame(); // relative to the scene's Sequence
  const t = frame / FPS + sceneStart; // timeline seconds
  return (
    <div style={{
      position: 'absolute', left: v ? 90 : 1250, right: v ? 90 : 70, top: v ? 1385 : 360,
      textAlign: v ? 'center' : 'left', fontFamily: SANS, fontWeight: 700, fontSize: v ? 58 : 54, lineHeight: 1.22,
      color: CREAM, textShadow: '0 2px 18px rgba(0,0,0,.6)', opacity: fadeIn(frame, 2, 8),
    }}>
      {toks.map((w, i) => {
        const said = t >= w.start + VO - 0.05;
        return (
          <span key={i} style={{color: w.key ? GOLD : CREAM, opacity: said ? 1 : 0.38}}>
            {w.text}{i < toks.length - 1 ? ' ' : ''}
          </span>
        );
      })}
    </div>
  );
};

type Photo = {src: string; w: number; h: number; tilt: number; focus?: string};
const PhotoCard: React.FC<{p: Photo; v: boolean; cy?: number; cardW?: number; len: number}> = ({p, v, cy, cardW, len}) => {
  const frame = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const maxH = v ? 940 : 780;
  let W = cardW ?? (v ? 960 : 1060);
  if ((W * p.h) / p.w > maxH) W = (maxH * p.w) / p.h;
  const H = (W * p.h) / p.w;
  const centerY = cy ?? (v ? 860 : 585);
  const left = v ? (width - W) / 2 : 90 + (1060 - W) / 2;
  const s = spring({frame, fps: FPS, config: {damping: 16, stiffness: 120}});
  const kb = interpolate(frame, [0, len], [1.0, 1.07]);
  const bgKb = interpolate(frame, [0, len], [1.2, 1.28]);
  return (
    <>
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <Img src={staticFile(p.src)} style={{
          width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(44px) brightness(0.24) saturate(1.15)',
          transform: `scale(${bgKb})`,
        }} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 42%, rgba(8,7,8,0) 0%, rgba(8,7,8,.55) 70%, rgba(8,7,8,.85) 100%)'}} />
      </AbsoluteFill>
      <div style={{
        position: 'absolute', left, top: centerY - H / 2, width: W, height: H,
        transform: `translateY(${(1 - s) * 70}px) rotate(${p.tilt * s}deg)`, opacity: Math.min(1, s * 1.4),
        boxShadow: '0 30px 80px rgba(0,0,0,.55)', border: `${v ? 12 : 12}px solid ${CREAM}`, background: CREAM,
        overflow: 'hidden', boxSizing: 'content-box', marginLeft: -12, marginTop: -12,
      }}>
        <Img src={staticFile(p.src)} style={{
          width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${kb})`, transformOrigin: p.focus ?? '50% 50%',
        }} />
      </div>
    </>
  );
};

// ---------- scenes ----------
const Hook: React.FC<{v: boolean; len: number}> = ({v, len}) => {
  const frame = useCurrentFrame();
  const kb = interpolate(frame, [0, len], [1.0, 1.09]);
  const head = [
    {w: 'Every', t: 0.16}, {w: 'dancer', t: 0.56}, {w: 'starts', t: 0.96}, {w: 'somewhere.', t: 1.36},
  ];
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <Img src={staticFile(v ? 'tap_v.png' : 'tap_h.png')} style={{
          width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${kb})`,
          transformOrigin: v ? '50% 72%' : '50% 100%',
        }} />
      </AbsoluteFill>
      <AbsoluteFill style={{
        background: v
          ? 'linear-gradient(180deg, rgba(8,7,8,.92) 0%, rgba(8,7,8,.75) 30%, rgba(8,7,8,0) 55%)'
          : 'linear-gradient(180deg, rgba(8,7,8,.9) 0%, rgba(8,7,8,.6) 35%, rgba(8,7,8,0) 55%)',
      }} />
      <BrandLine v={v} start={4} />
      <div style={{
        opacity: interpolate(frame, [len - XF - 8, len - XF], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}),
        position: 'absolute', left: v ? 70 : 110, top: v ? 290 : 170, width: v ? 960 : 1700,
        fontFamily: SERIF, fontWeight: 600, fontSize: v ? 114 : 106, lineHeight: 1.02, color: CREAM, letterSpacing: '-0.015em', whiteSpace: 'nowrap',
      }}>
        {head.map((h, i) => {
          const st = f(h.t + VO) - 2;
          if (v && i === 2) return <React.Fragment key={i}><br /><span style={{
              display: 'inline-block', marginRight: '0.22em', opacity: fadeIn(frame, st, 8),
              transform: `translateY(${rise(frame, st, 36, 12)}px)`,
            }}>{h.w}</span></React.Fragment>;
          return (
            <span key={i} style={{
              display: 'inline-block', marginRight: '0.22em', opacity: fadeIn(frame, st, 8),
              transform: `translateY(${rise(frame, st, 36, 12)}px)`,
            }}>{h.w}</span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const AiLabel: React.FC<{v: boolean}> = ({v}) => (
  <div style={{position: 'absolute', right: v ? 44 : 40, top: v ? 344 : undefined, bottom: v ? undefined : 30, fontFamily: SANS, fontWeight: 600,
    fontSize: v ? 19 : 17, letterSpacing: '0.06em', color: CREAM, opacity: 0.6, textShadow: '0 1px 8px rgba(0,0,0,.6)'}}>AI ILLUSTRATION</div>
);

const Bleed: React.FC<{p: Photo; len: number; chipsBelow?: boolean}> = ({p, len, chipsBelow}) => {
  const frame = useCurrentFrame();
  const kb = interpolate(frame, [0, len], [1.0, 1.07]);
  return (
    <>
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <Img src={staticFile(p.src)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${kb})`, transformOrigin: p.focus ?? '50% 50%'}} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: `linear-gradient(180deg, rgba(8,7,8,.9) 0%, rgba(8,7,8,.6) 17%, rgba(8,7,8,0) 32%, rgba(8,7,8,0) ${chipsBelow ? 45 : 55}%, rgba(8,7,8,.78) ${chipsBelow ? 62 : 70}%, rgba(8,7,8,.92) 100%)`}} />
    </>
  );
};

const PhotoScene: React.FC<{v: boolean; p: Photo; toks: Tok[]; start: number; len: number; ai?: boolean}> = ({v, p, toks, start, len, ai}) => (
  <AbsoluteFill style={{background: BLACK}}>
    {ai && v ? <Bleed p={p} len={len} /> : <PhotoCard p={p} v={v} len={len} />}
    <Caption toks={toks} v={v} sceneStart={start} />
    {ai ? <AiLabel v={v} /> : null}
  </AbsoluteFill>
);

const STYLES = [
  {w: 'Ballet', t: 14.20}, {w: 'Tap', t: 14.96}, {w: 'Hip-Hop', t: 15.60}, {w: 'African Dance', t: 16.24}, {w: 'Creative Dance', t: 17.04},
];
const StylesScene: React.FC<{v: boolean; start: number; len: number; ai?: boolean}> = ({v, start, len, ai}) => {
  const frame = useCurrentFrame();
  const p: Photo = ai
    ? (v ? {src: 'ai_afr_v.jpg', w: 1152, h: 2048, tilt: 0, focus: '50% 50%'} : {src: 'ai_afr_c.jpg', w: 1152, h: 1440, tilt: -1.2})
    : {src: 'c_studio4.jpg', w: 860, h: 608, tilt: -1.2};
  return (
    <AbsoluteFill style={{background: BLACK}}>
      {ai && v ? <Bleed p={p} len={len} chipsBelow /> : <PhotoCard p={p} v={v} len={len} cy={v ? 720 : 585} />}
      {ai ? <AiLabel v={v} /> : null}
      <div style={{
        position: 'absolute', left: v ? 70 : 1250, right: v ? 70 : 60, top: v ? 1110 : 250,
        display: 'flex', flexWrap: 'wrap', flexDirection: v ? 'row' : 'column', justifyContent: 'center',
        alignItems: v ? 'center' : 'flex-start', gap: v ? '22px 20px' : 22,
      }}>
        {STYLES.map((s) => {
          const st = f(s.t + VO - start) - 3;
          const sp = spring({frame: frame - st, fps: FPS, config: {damping: 14, stiffness: 170}});
          return (
            <div key={s.w} style={{
              fontFamily: SANS, fontWeight: 800, fontSize: v ? 52 : 50, color: BLACK, background: CREAM,
              padding: v ? '14px 30px' : '12px 30px', borderRadius: 999, display: 'flex', alignItems: 'center', gap: 16,
              opacity: frame >= st ? Math.min(1, sp * 1.5) : 0, transform: `scale(${0.7 + 0.3 * sp})`,
              boxShadow: '0 10px 30px rgba(0,0,0,.35)',
            }}>
              <span style={{width: 16, height: 16, borderRadius: 99, background: RED, display: 'inline-block'}} />{s.w}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const SaturdayScene: React.FC<{v: boolean; start: number; len: number}> = ({v, start, len}) => {
  const frame = useCurrentFrame();
  const kb = interpolate(frame, [0, len], v ? [1.0, 1.2] : [1.0, 1.22], {easing: Easing.bezier(0.33, 0, 0.2, 1)});
  const rel = (s: number) => f(s + VO - start);
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <Img src={staticFile(v ? 'studio_v.png' : 'studio_h.png')} style={{
          width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${kb})`, transformOrigin: v ? '49.5% 26.5%' : '49.4% 34.7%',
        }} />
      </AbsoluteFill>
      <AbsoluteFill style={{
        background: v
          ? 'linear-gradient(0deg, rgba(8,7,8,.95) 0%, rgba(8,7,8,.85) 30%, rgba(8,7,8,.2) 55%, rgba(8,7,8,0) 70%)'
          : 'linear-gradient(0deg, rgba(8,7,8,.95) 0%, rgba(8,7,8,.8) 28%, rgba(8,7,8,0) 50%)',
      }} />
      <div style={{position: 'absolute', left: v ? 70 : 110, right: v ? 70 : undefined, top: v ? 930 : 715}}>
        <div style={{
          fontFamily: SERIF, fontWeight: 600, fontSize: v ? 132 : 118, lineHeight: 1, color: CREAM, whiteSpace: 'nowrap',
          opacity: fadeIn(frame, rel(18.16) - 3), transform: `translateY(${rise(frame, rel(18.16) - 3, 40)}px)`,
        }}>Every Saturday</div>
        <div style={{
          fontFamily: SERIF, fontStyle: 'italic', fontWeight: 600, fontSize: v ? 84 : 76, color: GOLD, marginTop: 14, whiteSpace: 'nowrap',
          opacity: fadeIn(frame, rel(19.44) - 3), transform: `translateY(${rise(frame, rel(19.44) - 3, 30)}px)`,
        }}>right here in Harlem.</div>
        <div style={{
          marginTop: v ? 42 : 26, display: 'flex', gap: 18, alignItems: 'center',
          opacity: fadeIn(frame, rel(20.1)), transform: `translateY(${rise(frame, rel(20.1), 20)}px)`,
          fontFamily: SANS, fontWeight: 700, fontSize: v ? 50 : 46, color: CREAM,
        }}>
          <div style={{width: 60, height: 5, background: GOLD}} />Ages 2½ to teens
        </div>
      </div>
      <div style={{
        position: 'absolute', left: v ? 70 : undefined, right: v ? undefined : 40, top: v ? 1440 : 1012, fontFamily: SANS, fontWeight: 600,
        fontSize: v ? 20 : 18, color: CREAM, opacity: 0.6, letterSpacing: '0.06em',
      }}>STUDIO SCENE: AI ILLUSTRATION · REAL WALL DECAL</div>
    </AbsoluteFill>
  );
};

export const EndCard: React.FC<{v: boolean; start: number; ai?: boolean; title?: [string, string]; regT?: number}> = ({v, start, ai, title, regT = REG_T}) => {
  const frame = useCurrentFrame();
  const wipe = interpolate(frame, [0, 10], [100, 0], {extrapolateRight: 'clamp', easing: ease});
  const at = (s: number) => f(s - start);
  const item = (s: number, d = 24): React.CSSProperties => ({opacity: fadeIn(frame, at(s), 9), transform: `translateY(${rise(frame, at(s), d)}px)`});
  const reg = f(regT - start); // "Register today" VO lands here (see audio mix)
  const pulse = 1 + 0.045 * Math.max(0, Math.sin(Math.min(1, Math.max(0, (frame - reg) / 10)) * Math.PI));
  const Dot = () => <span style={{color: GOLD, margin: '0 0.4em'}}>·</span>;
  // Reading order, biggest to smallest: headline, REGISTER TODAY + QR, phone, classes and ages, address and website
  const s = 1.0;
  const align = v ? 'left' : 'center';
  const head = v ? (
    <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: 112, lineHeight: 1.02, color: CREAM, letterSpacing: '-0.015em', whiteSpace: 'nowrap'}}>
      {title ? title[0] : 'Every dancer'}<br />{title ? title[1] : 'starts somewhere.'}
    </div>
  ) : (
    <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: 104, lineHeight: 1, color: CREAM, letterSpacing: '-0.015em', whiteSpace: 'nowrap'}}>{title ? title.join(' ') : 'Every dancer starts somewhere.'}</div>
  );
  const enroll = <div style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 400, fontSize: v ? 54 : 48, color: GOLD, marginTop: v ? 26 : 22}}>Enrollment open through December</div>;
  const info = (
    <div style={{color: CREAM, whiteSpace: 'nowrap', marginTop: v ? 46 : 30, textAlign: align}}>
      <div style={{fontFamily: SANS, fontWeight: 700, fontSize: v ? 35 : 34}}>Ballet<Dot />Tap<Dot />Hip-Hop<Dot />African<Dot />Creative Dance</div>
      <div style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 400, fontSize: v ? 46 : 42, marginTop: 8}}>Ages 2½ to teens, every Saturday in Harlem</div>
    </div>
  );
  const rule = <div style={{height: 5, background: GOLD, margin: v ? '44px 0 44px' : '30px auto 32px', width: v ? '100%' : 1100}} />;
  const button = (
    <div style={{background: RED, color: CREAM, fontFamily: SANS, fontWeight: 800, fontSize: 62 * s, textAlign: 'center', padding: `${20 * s}px 0 ${17 * s}px`, lineHeight: 1, letterSpacing: '0.01em', transform: `scale(${pulse})`}}>REGISTER TODAY</div>
  );
  const action = (
    <div style={{display: 'flex', alignItems: 'stretch', gap: 30 * s, width: v ? '100%' : 1100, margin: v ? 0 : '0 auto', textAlign: 'left'}}>
      <div style={{flex: 1, minWidth: 0, display: 'flex', flexDirection: 'column', whiteSpace: 'nowrap'}}>
        <div style={item(start + 0.85)}>{button}</div>
        <div style={item(start + 1.15)}>
          <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 62 * s, color: CREAM, lineHeight: 1, marginTop: 24 * s}}>929-358-5330</div>
          <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 28 * s, color: CREAM, marginTop: 12 * s}}>6 Edgecombe Ave, New York, NY 10030</div>
          <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 28 * s, color: GOLD, marginTop: 6 * s}}>www.theharlemdancerswarehouse.org</div>
        </div>
      </div>
      <div style={{...item(start + 1.35), flex: 'none', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'flex-end', gap: 10 * s}}>
        <div style={{background: CREAM, padding: 14 * s, borderRadius: 14 * s}}>
          <Img src={staticFile('qr.png')} style={{width: 196 * s, height: 196 * s, display: 'block'}} />
        </div>
        <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 16 * s, letterSpacing: '0.16em', color: CREAM}}>SCAN TO REGISTER</div>
      </div>
    </div>
  );
  const aiNote = ai ? <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 20, letterSpacing: '0.06em', color: CREAM, opacity: 0.55 * fadeIn(frame, at(start + 1.6), 9), textAlign: align, marginTop: v ? 44 : 34}}>DANCERS AND STUDIO SHOWN ARE AI ILLUSTRATIONS</div> : null;
  return (
    <AbsoluteFill style={{background: BLACK, clipPath: `inset(${wipe}% 0 0 0)`}}>
      <BrandLine v={v} start={4} />
      <div style={v ? {position: 'absolute', left: 72, right: 72, top: 420} : {position: 'absolute', left: 0, right: 0, top: 168, textAlign: 'center'}}>
        <div style={item(start + 0.1)}>{head}</div>
        <div style={item(start + 0.35)}>{enroll}</div>
        <div style={item(start + 0.55)}>{info}</div>
        <div style={item(start + 0.7, 0)}>{rule}</div>
        {action}
        {aiNote}
      </div>
    </AbsoluteFill>
  );
};

// ---------- timeline ----------
export const Promo: React.FC<{v: boolean; ai?: boolean}> = ({v, ai}) => {
  const seq = (a: number, b: number, el: (len: number) => React.ReactNode, key: string) => {
    const from = Math.max(0, f(a) - (a > 0 ? XF : 0));
    const dur = f(b) - from;
    return (
      <Sequence key={key} from={from} durationInFrames={dur}>
        <XFade>{el(dur)}</XFade>
      </Sequence>
    );
  };
  const KEYS = ['ribbon', 'plié', 'barre', 'tap', 'shoes', 'harlem', "dancer's", 'warehouse'];
  return (
    <FontGate>
      <AbsoluteFill style={{background: BLACK}}>
        {seq(T.hook, T.ribbon, (len) => <Hook v={v} len={len} />, 'hook')}
        {seq(T.ribbon, T.plie, (len) => <PhotoScene v={v} len={len} start={T.ribbon - XF / FPS}
          ai={ai} p={ai ? (v ? {src: 'ai_rib_v.jpg', w: 1152, h: 2048, tilt: 0, focus: '50% 45%'} : {src: 'ai_rib_c.jpg', w: 1152, h: 1440, tilt: 1.2}) : {src: 'c_studio5.jpg', w: 1500, h: 1236, tilt: 1.2, focus: '50% 55%'}} toks={tokens(2.3, 5.6, KEYS)} />, 'ribbon')}
        {seq(T.plie, T.tap, (len) => <PhotoScene v={v} len={len} start={T.plie - XF / FPS}
          ai={ai} p={ai ? (v ? {src: 'ai_barre_v.jpg', w: 1152, h: 2048, tilt: 0, focus: '60% 20%'} : {src: 'ai_barre_c.jpg', w: 1152, h: 1440, tilt: -1.2}) : {src: 'c_studio1.jpg', w: 1220, h: 1220, tilt: -1.2, focus: '50% 45%'}} toks={tokens(5.7, 7.6, KEYS)} />, 'plie')}
        {seq(T.tap, T.hiphop, (len) => <PhotoScene v={v} len={len} start={T.tap - XF / FPS}
          ai={ai} p={ai ? (v ? {src: 'ai_tap_v.jpg', w: 1152, h: 2048, tilt: 0, focus: '40% 70%'} : {src: 'ai_tap_c.jpg', w: 1152, h: 1440, tilt: 1.0}) : {src: 'c_studio3.jpg', w: 758, h: 387, tilt: 1.0, focus: '40% 70%'}} toks={tokens(7.7, 10.6, KEYS)} />, 'tap')}
        {seq(T.hiphop, T.styles, (len) => <PhotoScene v={v} len={len} start={T.hiphop - XF / FPS}
          ai={ai} p={ai ? (v ? {src: 'ai_hip_v.jpg', w: 1152, h: 2048, tilt: 0, focus: '45% 40%'} : {src: 'ai_hip_c.jpg', w: 1152, h: 1440, tilt: -1.0}) : {src: 'c_studio2.jpg', w: 740, h: 548, tilt: -1.0, focus: '50% 50%'}}
          toks={tokens(10.6, 13.9, KEYS, [['two', 'and', 'a', 'half'], '2½'])} />, 'hiphop')}
        {seq(T.styles, T.sat, (len) => <StylesScene v={v} ai={ai} len={len} start={T.styles - XF / FPS} />, 'styles')}
        {seq(T.sat, T.end, (len) => <SaturdayScene v={v} len={len} start={T.sat - XF / FPS} />, 'sat')}
        {seq(T.end, T.out, () => <EndCard v={v} ai={ai} start={T.end - XF / FPS} />, 'end')}
        <TagProgress v={v} />
        <SceneBrand v={v} />
        <Grain />
      </AbsoluteFill>
    </FontGate>
  );
};

// Brand line shown over the photo scenes (the hook and end card draw their own)
const SceneBrand: React.FC<{v: boolean}> = ({v}) => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  if (t < T.ribbon - 0.2 || t >= T.sat) return null;
  return <BrandLine v={v} start={0} />;
};

const XFade: React.FC<{children: React.ReactNode}> = ({children}) => {
  const frame = useCurrentFrame();
  return <AbsoluteFill style={{opacity: interpolate(frame, [0, XF], [0, 1], {extrapolateRight: 'clamp'})}}>{children}</AbsoluteFill>;
};
