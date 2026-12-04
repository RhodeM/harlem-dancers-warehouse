import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile} from 'remotion';
import '@fontsource/fraunces/600.css';
import '@fontsource/fraunces/400-italic.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/700.css';
import '@fontsource/montserrat/800.css';

const BLACK = '#080708', CREAM = '#FFF8EC', GOLD = '#FFCF16', RED = '#D00023';
const SERIF = 'Fraunces, Georgia, serif';
const SANS = 'Montserrat, Arial, sans-serif';

type Kind = 'portrait' | 'story' | 'land';

// "All the details" style. Reading order, biggest to smallest:
// 1 headline  2 REGISTER TODAY + QR  3 phone  4 what and who (classes, ages)  5 address, website

const Dot = () => <span style={{color: GOLD, margin: '0 0.4em'}}>·</span>;

const Brand: React.FC<{s: number}> = ({s}) => (
  <div style={{display: 'flex', alignItems: 'center', gap: 16 * s}}>
    <div style={{width: 9 * s, height: 40 * s, background: GOLD}} />
    <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 31 * s, letterSpacing: '0.16em', color: CREAM}}>THE HARLEM DANCER’S WAREHOUSE</div>
  </div>
);

const Head: React.FC<{size: number}> = ({size}) => (
  <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: size, lineHeight: 1.0, letterSpacing: '-0.015em', color: CREAM, whiteSpace: 'nowrap'}}>
    Every dancer<br />starts somewhere.
  </div>
);

const Enroll: React.FC<{size: number}> = ({size}) => (
  <div style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 400, fontSize: size, color: GOLD, marginTop: size * 0.5}}>
    Enrollment open through December
  </div>
);

// What and who: one line of styles, one line of ages
const Info: React.FC<{s: number}> = ({s}) => (
  <div style={{color: CREAM, whiteSpace: 'nowrap'}}>
    <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 33 * s}}>
      Ballet<Dot />Tap<Dot />Hip-Hop<Dot />African<Dot />Creative Dance
    </div>
    <div style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 400, fontSize: 40 * s, marginTop: 8 * s}}>
      Ages 2½ to teens, every Saturday in Harlem
    </div>
  </div>
);

// The action: Register button and contact on the left, QR on the right, sharing one baseline
const Action: React.FC<{s: number}> = ({s}) => (
  <div style={{display: 'flex', alignItems: 'stretch', gap: 30 * s}}>
    <div style={{flex: 1, minWidth: 0, display: 'flex', flexDirection: 'column', whiteSpace: 'nowrap'}}>
      <div style={{background: RED, color: CREAM, fontFamily: SANS, fontWeight: 800, fontSize: 62 * s, textAlign: 'center', padding: `${20 * s}px 0 ${17 * s}px`, lineHeight: 1, letterSpacing: '0.01em'}}>
        REGISTER TODAY
      </div>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 62 * s, color: CREAM, lineHeight: 1, marginTop: 24 * s}}>929-358-5330</div>
      <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 27 * s, color: CREAM, marginTop: 12 * s}}>6 Edgecombe Ave, New York, NY 10030</div>
      <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 27 * s, color: GOLD, marginTop: 6 * s}}>www.theharlemdancerswarehouse.org</div>
    </div>
    <div style={{flex: 'none', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'flex-end', gap: 10 * s}}>
      <div style={{background: CREAM, padding: 14 * s, borderRadius: 14 * s}}>
        <Img src={staticFile('qr.png')} style={{width: 196 * s, height: 196 * s, display: 'block'}} />
      </div>
      <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 16 * s, letterSpacing: '0.16em', color: CREAM}}>SCAN TO REGISTER</div>
    </div>
  </div>
);

const Bottom: React.FC<{s: number}> = ({s}) => (
  <div>
    <Info s={s} />
    <div style={{height: 4 * s, background: GOLD, margin: `${28 * s}px 0 ${30 * s}px`}} />
    <Action s={s} />
  </div>
);

const Grain: React.FC = () => (
  <AbsoluteFill style={{backgroundImage: `url(${staticFile('grain.png')})`, mixBlendMode: 'overlay', opacity: 0.06}} />
);

export const Poster: React.FC<{kind: Kind}> = ({kind}) => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([
      document.fonts.load('600 100px Fraunces'), document.fonts.load('italic 400 100px Fraunces'),
      document.fonts.load('700 40px Montserrat'), document.fonts.load('800 40px Montserrat'), document.fonts.load('600 40px Montserrat'),
    ]).then(() => continueRender(h));
  }, [h]);

  if (kind === 'land') {
    return (
      <AbsoluteFill style={{background: BLACK}}>
        <div style={{position: 'absolute', left: 860, top: 0, right: 0, bottom: 0, overflow: 'hidden'}}>
          <Img src={staticFile('tap_h.png')} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '42% 60%'}} />
          <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(8,7,8,1) 0%, rgba(8,7,8,.55) 16%, rgba(8,7,8,0) 38%)'}} />
        </div>
        <div style={{position: 'absolute', left: 84, top: 70, width: 900}}>
          <Brand s={0.85} />
          <div style={{marginTop: 30}}><Head size={98} /></div>
          <Enroll size={40} />
        </div>
        <div style={{position: 'absolute', left: 84, width: 860, bottom: 64}}>
          <Bottom s={0.86} />
        </div>
        <Grain />
      </AbsoluteFill>
    );
  }

  const story = kind === 'story';
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: story ? 600 : 390, height: story ? 680 : 520, overflow: 'hidden'}}>
        <Img src={staticFile('tap_h.png')} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 55%'}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(8,7,8,1) 0%, rgba(8,7,8,0) 24%, rgba(8,7,8,0) 74%, rgba(8,7,8,1) 100%)'}} />
      </div>
      <div style={{position: 'absolute', left: 72, right: 72, top: story ? 230 : 60}}>
        <Brand s={story ? 1 : 0.9} />
        <div style={{marginTop: story ? 40 : 28}}><Head size={story ? 112 : 104} /></div>
        <Enroll size={story ? 46 : 40} />
      </div>
      <div style={{position: 'absolute', left: 72, right: 72, bottom: story ? 260 : 56}}>
        <Bottom s={story ? 1.02 : 0.9} />
      </div>
      <Grain />
    </AbsoluteFill>
  );
};
