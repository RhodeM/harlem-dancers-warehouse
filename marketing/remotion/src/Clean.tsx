import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile} from 'remotion';
import '@fontsource/fraunces/600.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/700.css';
import '@fontsource/montserrat/800.css';

const BLACK = '#080708', CREAM = '#FFF8EC', GOLD = '#FFCF16';
const SERIF = 'Fraunces, Georgia, serif';
const SANS = 'Montserrat, Arial, sans-serif';

type Kind = 'portrait' | 'story' | 'land';

const Brand: React.FC<{s: number}> = ({s}) => (
  <div style={{display: 'flex', alignItems: 'center', gap: 16 * s}}>
    <div style={{width: 9 * s, height: 40 * s, background: GOLD}} />
    <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 31 * s, letterSpacing: '0.16em', color: CREAM}}>THE HARLEM DANCER’S WAREHOUSE</div>
  </div>
);

const Head: React.FC<{size: number}> = ({size}) => (
  <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: size, lineHeight: 1.0, letterSpacing: '-0.015em', color: CREAM, whiteSpace: 'nowrap', textShadow: '0 2px 24px rgba(0,0,0,.35)'}}>
    Every dancer<br />starts somewhere.
  </div>
);

const Contact: React.FC<{s: number}> = ({s}) => (
  <div>
    <div style={{height: 4 * s, background: GOLD, marginBottom: 30 * s}} />
    <div style={{display: 'flex', alignItems: 'center', gap: 36 * s}}>
      <div style={{flex: 1, minWidth: 0, fontFamily: SANS, color: CREAM, whiteSpace: 'nowrap'}}>
        <div style={{fontWeight: 800, fontSize: 74 * s, lineHeight: 1}}>929-358-5330</div>
        <div style={{fontWeight: 600, fontSize: 31 * s, marginTop: 16 * s}}>6 Edgecombe Ave, New York, NY 10030</div>
        <div style={{fontWeight: 700, fontSize: 31 * s, marginTop: 10 * s, color: GOLD}}>www.theharlemdancerswarehouse.org</div>
      </div>
      <div style={{flex: 'none', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 * s}}>
        <div style={{background: CREAM, padding: 14 * s, borderRadius: 14 * s}}>
          <Img src={staticFile('qr.png')} style={{width: 168 * s, height: 168 * s, display: 'block'}} />
        </div>
        <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 16 * s, letterSpacing: '0.18em', color: CREAM}}>SCAN TO REGISTER</div>
      </div>
    </div>
  </div>
);

const Grain: React.FC = () => (
  <AbsoluteFill style={{backgroundImage: `url(${staticFile('grain.png')})`, mixBlendMode: 'overlay', opacity: 0.06}} />
);

// Clean version: the video cover look (headline + tap shoes), contact details and a QR code at the bottom.
export const CleanPoster: React.FC<{kind: Kind}> = ({kind}) => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([
      document.fonts.load('600 100px Fraunces'),
      document.fonts.load('700 40px Montserrat'), document.fonts.load('800 40px Montserrat'), document.fonts.load('600 40px Montserrat'),
    ]).then(() => continueRender(h));
  }, [h]);

  if (kind === 'land') {
    return (
      <AbsoluteFill style={{background: BLACK}}>
        <div style={{position: 'absolute', left: 900, top: 0, right: 0, bottom: 0, overflow: 'hidden'}}>
          <Img src={staticFile('tap_v.png')} style={{position: 'absolute', left: 0, width: 1020, top: -760}} />
          <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(8,7,8,1) 0%, rgba(8,7,8,.6) 14%, rgba(8,7,8,0) 34%)'}} />
        </div>
        <div style={{position: 'absolute', left: 90, top: 96, width: 900}}>
          <Brand s={0.9} />
          <div style={{marginTop: 40}}><Head size={108} /></div>
        </div>
        <div style={{position: 'absolute', left: 90, width: 860, bottom: 84}}>
          <Contact s={0.95} />
        </div>
        <Grain />
      </AbsoluteFill>
    );
  }

  const story = kind === 'story';
  // tap_v is 1152x2048; place it so the shoes sit in the middle band
  const imgW = story ? 1160 : 1080;
  const imgLeft = story ? -40 : 0;
  const imgTop = story ? -330 : -500;
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <Img src={staticFile('tap_v.png')} style={{position: 'absolute', left: imgLeft, width: imgW, top: imgTop}} />
      <AbsoluteFill style={{background: `linear-gradient(180deg, rgba(8,7,8,${story ? .8 : .6}) 0%, rgba(8,7,8,${story ? .45 : .2}) ${story ? 16 : 18}%, rgba(8,7,8,0) ${story ? 30 : 32}%, rgba(8,7,8,0) ${story ? 64 : 66}%, rgba(8,7,8,.92) ${story ? 78 : 80}%, rgba(8,7,8,1) ${story ? 88 : 100}%)`}} />
      <div style={{position: 'absolute', left: 72, right: 72, top: story ? 190 : 72}}>
        <Brand s={story ? 1 : 0.9} />
        <div style={{marginTop: story ? 44 : 32}}><Head size={story ? 116 : 108} /></div>
      </div>
      <div style={{position: 'absolute', left: 72, right: 72, bottom: story ? 240 : 56}}>
        <Contact s={story ? 1.04 : 0.9} />
      </div>
      <Grain />
    </AbsoluteFill>
  );
};
