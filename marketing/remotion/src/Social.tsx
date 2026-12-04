import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile} from 'remotion';
import '@fontsource/fraunces/600.css';
import '@fontsource/fraunces/400-italic.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/700.css';
import '@fontsource/montserrat/800.css';

// "Ms. Faye started somewhere too": a 4-slide carousel (1080x1350) and a year-end giving post.
const BLACK = '#080708', CREAM = '#FFF8EC', GOLD = '#FFCF16', RED = '#D00023';
const SERIF = 'Fraunces, Georgia, serif';
const SANS = 'Montserrat, Arial, sans-serif';
const PAST = 'grayscale(1) sepia(0.28) contrast(1.06)';

const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([
      document.fonts.load('600 100px Fraunces'), document.fonts.load('italic 400 100px Fraunces'),
      document.fonts.load('700 40px Montserrat'), document.fonts.load('800 40px Montserrat'), document.fonts.load('600 40px Montserrat'),
    ]).then(() => continueRender(h));
  }, [h]);
};

const Brand: React.FC = () => (
  <div style={{display: 'flex', alignItems: 'center', gap: 14}}>
    <div style={{width: 8, height: 34, background: GOLD}} />
    <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 26, letterSpacing: '0.16em', color: CREAM}}>THE HARLEM DANCER’S WAREHOUSE</div>
  </div>
);

const Pager: React.FC<{n: number}> = ({n}) => (
  <div style={{position: 'absolute', right: 64, top: 64, fontFamily: SANS, fontWeight: 700, fontSize: 22, letterSpacing: '0.14em', color: CREAM, opacity: 0.8}}>{n} / 4</div>
);

const Grain: React.FC = () => (
  <AbsoluteFill style={{backgroundImage: `url(${staticFile('grain.png')})`, mixBlendMode: 'overlay', opacity: 0.06}} />
);

const Shade: React.FC = () => (
  <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(8,7,8,.6) 0%, rgba(8,7,8,0) 20%, rgba(8,7,8,0) 48%, rgba(8,7,8,.85) 72%, rgba(8,7,8,.95) 100%)'}} />
);

const Big: React.FC<{children: React.ReactNode; size?: number}> = ({children, size = 84}) => (
  <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: size, lineHeight: 1.04, color: CREAM, letterSpacing: '-0.015em'}}>{children}</div>
);
const Small: React.FC<{children: React.ReactNode}> = ({children}) => (
  <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 30, lineHeight: 1.45, color: CREAM, marginTop: 22, opacity: 0.92}}>{children}</div>
);
const Tag: React.FC<{children: React.ReactNode}> = ({children}) => (
  <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 24, letterSpacing: '0.2em', color: GOLD, marginBottom: 18}}>{children}</div>
);
const Swipe: React.FC = () => (
  <div style={{position: 'absolute', right: 64, bottom: 64, fontFamily: SANS, fontWeight: 700, fontSize: 22, letterSpacing: '0.16em', color: CREAM, opacity: 0.85}}>SWIPE →</div>
);

const Photo: React.FC<{src: string; pos: string; past?: boolean}> = ({src, pos, past}) => (
  <AbsoluteFill><Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, filter: past ? PAST : 'none'}} /></AbsoluteFill>
);

const Contact: React.FC<{qr: string; label: string}> = ({qr, label}) => (
  <div style={{display: 'flex', alignItems: 'stretch', gap: 28}}>
    <div style={{flex: 1, minWidth: 0, display: 'flex', flexDirection: 'column', whiteSpace: 'nowrap'}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 58, color: CREAM, lineHeight: 1}}>929-358-5330</div>
      <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 25, color: CREAM, marginTop: 12}}>6 Edgecombe Ave, New York, NY 10030</div>
      <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 25, color: GOLD, marginTop: 6}}>www.theharlemdancerswarehouse.org</div>
    </div>
    <div style={{flex: 'none', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'flex-end', gap: 8}}>
      <div style={{background: CREAM, padding: 12, borderRadius: 12}}>
        <Img src={staticFile(qr)} style={{width: 160, height: 160, display: 'block'}} />
      </div>
      <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 14, letterSpacing: '0.16em', color: CREAM}}>{label}</div>
    </div>
  </div>
);

export const Carousel: React.FC<{slide: number}> = ({slide}) => {
  useFonts();
  const pad = {position: 'absolute' as const, left: 72, right: 72};
  if (slide === 1) return (
    <AbsoluteFill style={{background: BLACK}}>
      <Photo src="f_barre.jpg" pos="45% 25%" past />
      <Shade />
      <div style={{...pad, top: 64}}><Brand /></div><Pager n={1} />
      <div style={{...pad, bottom: 150}}>
        <Tag>MEET MS. FAYE</Tag>
        <Big size={96}>She was a <span style={{fontStyle: 'italic', color: GOLD}}>shy</span> kid.</Big>
        <Small>So her parents signed her up for dance at the Y. When she danced, people smiled.</Small>
      </div>
      <Swipe /><Grain />
    </AbsoluteFill>
  );
  if (slide === 2) return (
    <AbsoluteFill style={{background: BLACK}}>
      <Photo src="f_water.jpg" pos="50% 22%" past />
      <Shade />
      <div style={{...pad, top: 64}}><Brand /></div><Pager n={2} />
      <div style={{...pad, bottom: 150}}>
        <Big>At 12, she was teaching the kids on her block.</Big>
        <Small>She trained at the Ailey School and the Martha Graham School. In 1988 she turned an empty Atlanta warehouse into a school that grew to about 800 students, and hung the drywall herself.</Small>
      </div>
      <Swipe /><Grain />
    </AbsoluteFill>
  );
  if (slide === 3) return (
    <AbsoluteFill style={{background: BLACK}}>
      <Photo src="f_portrait.jpg" pos="47% 30%" />
      <Shade />
      <div style={{...pad, top: 64}}><Brand /></div><Pager n={3} />
      <div style={{...pad, bottom: 150}}>
        <Tag>NOW, MS. FAYE IS HERE</Tag>
        <Big size={92}>Every Saturday,<br />right here in Harlem.</Big>
        <Small>Giving your child what dance gave her.</Small>
      </div>
      <Swipe /><Grain />
    </AbsoluteFill>
  );
  // slide 4: the ask
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <div style={{...pad, top: 64}}><Brand /></div><Pager n={4} />
      <div style={{...pad, top: 250}}>
        <Big size={112}>Every dancer starts somewhere.</Big>
        <div style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 400, fontSize: 46, color: GOLD, marginTop: 24}}>Start with Ms. Faye.</div>
        <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 30, color: CREAM, marginTop: 40, whiteSpace: 'nowrap'}}>
          Ballet<span style={{color: GOLD}}> · </span>Tap<span style={{color: GOLD}}> · </span>Hip-Hop<span style={{color: GOLD}}> · </span>African<span style={{color: GOLD}}> · </span>Creative Dance
        </div>
        <div style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 400, fontSize: 38, color: CREAM, marginTop: 8}}>Ages 2½ to teens, every Saturday in Harlem</div>
      </div>
      <div style={{...pad, bottom: 72}}>
        <div style={{background: RED, color: CREAM, fontFamily: SANS, fontWeight: 800, fontSize: 60, textAlign: 'center', padding: '20px 0 17px', lineHeight: 1, marginBottom: 34}}>REGISTER TODAY</div>
        <Contact qr="qr.png" label="SCAN TO REGISTER" />
      </div>
      <Grain />
    </AbsoluteFill>
  );
};

// Year-end giving post (1080x1350)
export const Giving: React.FC = () => {
  useFonts();
  const pad = {position: 'absolute' as const, left: 72, right: 72};
  return (
    <AbsoluteFill style={{background: BLACK}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 760, overflow: 'hidden'}}>
        <Img src={staticFile('f_barre.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '45% 22%', filter: PAST}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(8,7,8,.6) 0%, rgba(8,7,8,0) 22%, rgba(8,7,8,0) 60%, rgba(8,7,8,1) 100%)'}} />
      </div>
      <div style={{...pad, top: 64}}><Brand /></div>
      <div style={{...pad, top: 600}}>
        <Big size={74}>Someone believed in a shy kid. Now she believes in Harlem’s.</Big>
        <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 27, lineHeight: 1.45, color: CREAM, marginTop: 20, opacity: 0.92}}>
          Ms. Faye has built three dance schools for kids. Your year-end gift keeps Saturday classes affordable for Harlem families.
        </div>
      </div>
      <div style={{...pad, bottom: 64}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 22, marginBottom: 28}}>
          <div style={{background: GOLD, color: BLACK, fontFamily: SANS, fontWeight: 800, fontSize: 46, padding: '16px 30px 13px', lineHeight: 1}}>GIVE BY DEC 31</div>
          <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 20, color: CREAM, opacity: 0.8, lineHeight: 1.4}}>501(c)(3) nonprofit.<br />Gifts are tax-deductible as allowed by law.</div>
        </div>
        <Contact qr="qr_home.png" label="SCAN TO GIVE" />
      </div>
      <Grain />
    </AbsoluteFill>
  );
};
