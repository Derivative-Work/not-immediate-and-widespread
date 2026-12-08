// The end cards (brief, Program insert; decisions 27, 28): after the scene's fade, under the instrumental, the
// Society's printed programme on a table, shot from above by the same camcorder: its credits page, with the
// understudy slip and the errata slip tucked in under its edge; then the errata slip on its own, as someone takes it
// out to read; then the series' card, as Ration Your RAM's last card (human interventions 31). (The understudy slip is the pre-show's card now, over the hall: components/Announcement.tsx.) The
// words are the brief's (config/endcards.json); a placeholder the human hasn't filled yet prints in red. The table is
// made in code (feTurbulence grain), lit by one lamp; the type is the company's own; hedera ornaments as on the
// programme. Sheet, Head and Ink are shared with the announcement's cards.
import React from 'react';
import {interpolate, random, useCurrentFrame} from 'remotion';
import endcards from '../../../config/endcards.json';
import {clamp, FPS, H, LOOK, SEED, W} from '../config';

const E = endcards as any;
const P = LOOK.playbill as any;
export const ORN = "'Noto Sans Symbols 2'";
export const SLIP = {understudy: '#efe3a6', errata: '#ecd2cc'} as const;

export const ENDCARDS_S: number = E.lead_in_s + E.cards.reduce((s: number, c: any) => s + c.dur_s, 0);

/** The text with the unfilled placeholders in red. */
export const Ink: React.FC<{text: string}> = ({text}) => {
  const ph = (E.placeholders as string[]).map((p) => p.replace(/[[\]]/g, '\\$&')).join('|');
  const parts = text.split(new RegExp(`(${ph})`));
  return <>{parts.map((s, i) => (E.placeholders.includes(s)
    ? <span key={i} style={{color: '#b3261e', textShadow: '0 0 0.7px #b3261e'}}>{s}</span> : <span key={i}>{s}</span>))}</>;
};

/** The table: oak planks, the grain from stretched noise bent by a slower one, under one lamp. */
const Table: React.FC = () => (
  <div style={{position: 'absolute', inset: 0, background: '#5a3920'}}>
    <svg width={W} height={H} style={{position: 'absolute', inset: 0}}>
      <filter id="oak" x="0" y="0" width="100%" height="100%">
        <feTurbulence type="fractalNoise" baseFrequency="0.0016 0.03" numOctaves="5" seed={SEED} result="grain" />
        <feTurbulence type="fractalNoise" baseFrequency="0.006 0.012" numOctaves="2" seed={SEED + 2} result="bend" />
        <feDisplacementMap in="grain" in2="bend" scale="46" xChannelSelector="R" yChannelSelector="G" result="bent" />
        <feColorMatrix in="bent" type="matrix" values="0 0 0 0 0.25  0 0 0 0 0.15  0 0 0 0 0.08  1.5 0 0 0 -0.52" />
      </filter>
      <filter id="pores">
        <feTurbulence type="fractalNoise" baseFrequency="0.015 0.7" numOctaves="2" seed={SEED + 1} />
        <feColorMatrix type="matrix" values="0 0 0 0 0.16  0 0 0 0 0.09  0 0 0 0 0.05  1.2 0 0 0 -0.45" />
      </filter>
      <rect width="100%" height="100%" filter="url(#oak)" />
      <rect width="100%" height="100%" filter="url(#pores)" opacity="0.5" />
    </svg>
    <div style={{position: 'absolute', inset: 0, background:
      'repeating-linear-gradient(180deg, rgba(0,0,0,0) 0px, rgba(0,0,0,0) 268px, rgba(20,10,4,0.55) 269px, rgba(20,10,4,0.55) 270px, rgba(255,220,170,0.06) 271px, rgba(0,0,0,0) 273px)',
      backgroundPosition: '0 37px'}} />
  </div>
);

const Lamp: React.FC = () => (
  <div style={{position: 'absolute', inset: 0, background:
    'radial-gradient(ellipse 62% 70% at 48% 46%, rgba(255,214,150,0.10) 0%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.55) 100%)'}} />
);

/** A printed sheet: stock, fibre, a rule, ink that bites; lying on the table with a soft shadow. */
export const Sheet: React.FC<{w: number; h: number; x: number; y: number; rot: number; paper: string; rule?: boolean;
  children?: React.ReactNode}> = ({w, h, x, y, rot, paper, rule = true, children}) => (
  <div style={{position: 'absolute', left: x - w / 2, top: y - h / 2, width: w, height: h, background: paper,
    transform: `rotate(${rot}deg)`, boxShadow: '0 14px 30px rgba(0,0,0,0.5), 0 2px 5px rgba(0,0,0,0.35)', overflow: 'hidden',
    fontFamily: LOOK.surtitle.font, color: P.ink, textShadow: `0 0 0.7px ${P.ink}`}}>
    <svg width={w} height={h} style={{position: 'absolute', inset: 0, mixBlendMode: 'multiply', opacity: 0.3}}>
      <filter id={`fibre-${w}-${h}`}>
        <feTurbulence type="fractalNoise" baseFrequency="0.55 0.08" numOctaves="3" seed={SEED} />
        <feColorMatrix type="matrix" values="0 0 0 0 0.62  0 0 0 0 0.55  0 0 0 0 0.44  0 0 0 -1.1 1.05" />
      </filter>
      <rect width="100%" height="100%" filter={`url(#fibre-${w}-${h})`} />
    </svg>
    <div style={{position: 'absolute', inset: 0, boxShadow: 'inset 0 0 50px rgba(120, 92, 50, 0.22)'}} />
    {rule ? <div style={{position: 'absolute', inset: 14, border: `3px solid ${P.ink}`, outline: `1px solid ${P.ink}`,
      outlineOffset: -8, opacity: 0.85}} /> : null}
    <div style={{position: 'absolute', inset: 0}}>{children}</div>
  </div>
);

export const Head: React.FC<{text: string; size: number}> = ({text, size}) => (
  <div style={{fontSize: size, letterSpacing: size * 0.16, textTransform: 'uppercase', textAlign: 'center', whiteSpace: 'nowrap'}}>
    <span style={{fontFamily: ORN, letterSpacing: 0, marginRight: size * 0.5}}>❧</span>
    {text}
    <span style={{fontFamily: ORN, letterSpacing: 0, marginLeft: size * 0.5, display: 'inline-block', transform: 'scaleX(-1)'}}>❧</span>
  </div>
);

const Programme: React.FC = () => {
  const C = E.programme;
  return (
    <>
      <Sheet w={560} h={300} x={1268} y={706} rot={7} paper={SLIP.errata} rule={false} />
      <Sheet w={560} h={260} x={1250} y={392} rot={-5} paper={SLIP.understudy} rule={false} />
      <Sheet w={740} h={1000} x={930} y={540} rot={-1.6} paper={P.paper}>
        <div style={{position: 'absolute', inset: '70px 76px', display: 'flex', flexDirection: 'column', alignItems: 'center',
          textAlign: 'center', gap: 18}}>
          <div style={{fontSize: 24, letterSpacing: 3, textTransform: 'uppercase'}}>{C.society}</div>
          <div style={{fontSize: 46, fontWeight: 700, lineHeight: 1.05}}>{C.title}</div>
          <div style={{marginTop: 18}}><Head text={C.head} size={22} /></div>
          <div style={{display: 'flex', flexDirection: 'column', gap: 13, fontSize: 26, lineHeight: 1.28, marginTop: 4}}>
            {C.lines.map((l: string) => <div key={l}><Ink text={l} /></div>)}
          </div>
          <div style={{flex: 1}} />
          <div style={{display: 'flex', flexDirection: 'column', gap: 8, fontSize: 21, lineHeight: 1.3, fontStyle: 'normal'}}>
            {C.foot.map((l: string) => <div key={l}>{l}</div>)}
          </div>
        </div>
      </Sheet>
    </>
  );
};

const Errata: React.FC = () => {
  const C = E.errata;
  return (
    <>
      <Sheet w={740} h={1000} x={1480} y={620} rot={8} paper={P.paper} />
      <Sheet w={1000} h={1040} x={900} y={540} rot={-0.8} paper={SLIP.errata}>
        <div style={{position: 'absolute', inset: '48px 70px', display: 'flex', flexDirection: 'column', gap: 16}}>
          <div style={{fontSize: 38, fontWeight: 700, letterSpacing: 8, textTransform: 'uppercase', textAlign: 'center'}}>{C.head}</div>
          {C.sections.map((s: any) => (
            <div key={s.head} style={{display: 'flex', flexDirection: 'column', gap: 9}}>
              <div style={{marginTop: 6}}><Head text={s.head} size={21} /></div>
              {s.items.map((it: string) => (
                <div key={it} style={{display: 'flex', gap: 12, fontSize: 23, lineHeight: 1.3}}>
                  <span style={{fontFamily: ORN, fontSize: 14, lineHeight: '30px'}}>❧</span>
                  <span><Ink text={it} /></span>
                </div>
              ))}
            </div>
          ))}
        </div>
      </Sheet>
    </>
  );
};

/** The series' card (human interventions 31): its name and its links, as Ration Your RAM's last card, on the table
 * above the middle, so YouTube's end-screen elements can sit on the table below it. */
const Series: React.FC = () => {
  const C = E.series;
  return (
    <Sheet w={1080} h={430} x={960} y={390} rot={-1.2} paper={P.paper}>
      <div style={{position: 'absolute', inset: '50px 60px', display: 'flex', flexDirection: 'column', alignItems: 'center',
        justifyContent: 'center', textAlign: 'center'}}>
        <div style={{fontSize: 66, fontWeight: 700, letterSpacing: 8, textTransform: 'uppercase', lineHeight: 1,
          whiteSpace: 'nowrap'}}>{C.title}</div>
        <div style={{display: 'flex', flexDirection: 'column', gap: 10, fontSize: 34, marginTop: 34}}>
          {C.socials.map((s: string) => <div key={s}>{s}</div>)}
        </div>
      </div>
    </Sheet>
  );
};

/** Frame 0 is the end of the scene's fade and its tail. */
export const EndCards: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS - E.lead_in_s;
  if (t < 0) return null;
  let i = 0;
  let t0 = 0;
  while (i < E.cards.length - 1 && t >= t0 + E.cards[i].dur_s) { t0 += E.cards[i].dur_s; i++; }
  const card = E.cards[i];
  const u = t - t0;
  // a camcorder on a tripod over the table: a slow zoom in, a breath of drift; each card a new take
  const z = interpolate(u, [0, card.dur_s], [1.0, 1.05], clamp);
  const s = (k: number) => random(`${SEED}-endcards-${i}-${k}`);
  const dx = 4 * Math.sin(u * (0.21 + s(1) * 0.2) * 2 * Math.PI + s(2) * 6.28);
  const dy = 3 * Math.sin(u * (0.17 + s(3) * 0.2) * 2 * Math.PI + s(4) * 6.28);
  const total = E.cards.reduce((a: number, c: any) => a + c.dur_s, 0);
  const out = interpolate(t, [total - E.fade_out_s, total], [1, 0], clamp);
  const inn = i === 0 ? interpolate(u, [0, 0.5], [0, 1], clamp) : 1;
  const Show = {programme: Programme, errata: Errata, series: Series}[card.show as 'programme'];
  return (
    <div style={{position: 'absolute', inset: 0, opacity: Math.min(out, inn), overflow: 'hidden', background: '#000'}}>
      <div style={{position: 'absolute', inset: 0, transform: `translate(${dx}px, ${dy}px) scale(${z})`, transformOrigin: '50% 50%'}}>
        <Table />
        <Show />
        <Lamp />
      </div>
    </div>
  );
};
