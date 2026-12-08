// The programme (human interventions 13, decisions 24): the Society's printed playbill, held up by someone in the front
// row, bottom left, and turned as the song goes. As in a house, the surtitles carry the words being sung and the
// programme carries the notes: each page is one of the brief's evidence cards (config/surtitles.json: the quote, then
// the source, date and tier), laid out as the projected card was (Surtitles' Slide) and printed, on its lyric lines
// (Surtitles' windows). A page turns over its left edge as its card comes up; before the first card, the cover.
// It is in the hall, in front of the camera: it doesn't push in with the stage, it sits under the camcorder's
// softness and grain, and a blackout darkens it. Ornaments: Noto Sans Symbols 2's hedera.
import React, {useLayoutEffect, useRef, useState} from 'react';
import {continueRender, delayRender, Easing, interpolate, random, useCurrentFrame} from 'remotion';
import {clamp, EDIT, FPS, LOOK, SEED, songS} from '../config';
import {fontsReady} from '../Fonts';
import {CAPTIONS, sectionOf} from '../lyric';
import {shotAt} from './Stage';
import {Slide, windows} from './Surtitles';

const P = LOOK.playbill as any;
const ORN = "'Noto Sans Symbols 2'";
const [SW, SH] = LOOK.projection.slide as [number, number];

type Page = {start: number; card: any | null; n: number};
const PAGES: Page[] = [{start: -1e9, card: null, n: 0},
  ...windows().map((w, i) => ({start: w.start - P.lead_s, card: w.card, n: i + 1}))];

/** A hand's slow drift: a few seeded sines (px and degrees). */
const drift = (t: number, amp: number) => {
  const s = (i: number) => random(`${SEED}-playbill-${i}`);
  const w = (i: number) => Math.sin(t * (0.35 + s(i) * 0.6) * 2 * Math.PI + s(i + 9) * 6.28);
  return {x: amp * (w(1) * 0.7 + w(2) * 0.3), y: amp * (w(3) * 0.7 + w(4) * 0.3), r: amp * 0.18 * w(5)};
};

/** Printed paper: cream stock, a little fibre and foxing, a double rule, ink that bites. */
const Paper: React.FC<{children: React.ReactNode}> = ({children}) => {
  const [w, h] = P.size as [number, number];
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: w, height: h, background: P.paper, overflow: 'hidden',
      boxShadow: 'inset 0 0 38px rgba(120, 92, 50, 0.28)', fontFamily: LOOK.surtitle.font, color: P.ink,
      textShadow: `0 0 0.7px ${P.ink}`}}>
      <svg width={w} height={h} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'multiply', opacity: 0.32}}>
        <filter id="fibre">
          <feTurbulence type="fractalNoise" baseFrequency="0.55 0.08" numOctaves="3" seed={SEED} />
          <feColorMatrix type="matrix" values="0 0 0 0 0.62  0 0 0 0 0.55  0 0 0 0 0.44  0 0 0 -1.1 1.05" />
        </filter>
        <rect width="100%" height="100%" filter="url(#fibre)" />
      </svg>
      <div style={{position: 'absolute', inset: 10, border: `3px solid ${P.ink}`, outline: `1px solid ${P.ink}`,
        outlineOffset: -7, opacity: 0.85}} />
      <div style={{position: 'absolute', inset: 0}}>{children}</div>
    </div>
  );
};

const Head: React.FC<{text: string; size: number}> = ({text, size}) => (
  <div style={{fontSize: size, letterSpacing: size * 0.16, textTransform: 'uppercase', textAlign: 'center', whiteSpace: 'nowrap'}}>
    <span style={{fontFamily: ORN, letterSpacing: 0, marginRight: size * 0.5}}>❧</span>
    {text}
    <span style={{fontFamily: ORN, letterSpacing: 0, marginLeft: size * 0.5, display: 'inline-block', transform: 'scaleX(-1)'}}>❧</span>
  </div>
);

/** A note set as large as its page allows (decisions 35): the largest --m between 'fit_min' and 'fit_max' at which
 * the card's natural height and width fit the slide, found by bisection on a hidden copy once the faces have loaded,
 * once per note (the same in every frame and every render). The frame waits for it. */
const FITS = new Map<string, number>();
const FitSlide: React.FC<{card: any}> = ({card}) => {
  const probe = useRef<HTMLDivElement>(null);
  const [m, setM] = useState<number | undefined>(() => FITS.get(card.id));
  const [handle] = useState(() => (FITS.has(card.id) ? null : delayRender(`programme note ${card.id}`)));
  const released = useRef(handle === null);
  const release = () => { if (!released.current && handle !== null) { released.current = true; continueRender(handle); } };
  useLayoutEffect(() => {
    if (handle === null) return undefined;
    let live = true;
    fontsReady().then(() => {
      const el = probe.current;
      if (!live || !el) return;
      const over = (x: number) => {
        el.style.setProperty('--m', String(x));
        const c = el.firstElementChild as HTMLElement;
        return c.offsetHeight > SH || c.scrollWidth > SW;
      };
      let lo = P.fit_min as number;
      let hi = P.fit_max as number;
      if (!over(hi)) lo = hi;
      else for (let i = 0; i < 14; i++) { const mid = (lo + hi) / 2; if (over(mid)) hi = mid; else lo = mid; }
      if (lo === P.fit_min && over(lo)) console.warn(`programme note ${card.id} overflows its page even at fit_min`);
      FITS.set(card.id, lo);
      setM(lo);
    }).catch((e) => { console.error(e); if (live) setM(P.fit_min); });
    return () => { live = false; release(); };
  }, [card.id, handle]);
  // the frame is released once the fitted note is on the page, not before
  useLayoutEffect(() => { if (m !== undefined) release(); }, [m]);
  return m === undefined
    ? <div ref={probe} style={{position: 'absolute', left: 0, top: 0, visibility: 'hidden'}}><Slide card={card} fit auto /></div>
    : <div style={{['--m' as any]: m}}><Slide card={card} fit /></div>;
};

const Leaf: React.FC<{page: Page}> = ({page}) => {
  const [w, h] = P.size as [number, number];
  if (!page.card) {
    const [a, b, c] = P.cover as string[];
    const foot = (P.cover_foot ?? []) as string[];   // the repository (human interventions 31)
    return (
      <Paper>
        <div style={{display: 'flex', flexDirection: 'column', height: '100%', alignItems: 'center', justifyContent: 'center',
          textAlign: 'center', gap: 10, paddingBottom: foot.length ? 62 : 0, boxSizing: 'border-box'}}>
          <div style={{fontSize: 22, letterSpacing: 3, textTransform: 'uppercase'}}>{a}</div>
          <Head text={b} size={18} />
          <div style={{fontSize: 52, fontWeight: 700, lineHeight: 1.04}}>{c}</div>
        </div>
        {foot.length ? (
          <div style={{position: 'absolute', left: 0, right: 0, bottom: 30, textAlign: 'center', fontSize: 19,
            lineHeight: 1.3}}>
            {foot.map((l) => <div key={l}>{l}</div>)}
          </div>
        ) : null}
      </Paper>
    );
  }
  // The card as it was projected, scaled into the page under a heading: the section and the note's number.
  const pad = P.pad_px;
  const s = (w - 2 * pad) / SW;
  const head = `Notes · ${CAPTIONS.sections[sectionOf(page.card.from)]} · ${page.n}`;
  return (
    <Paper>
      <div style={{position: 'absolute', top: pad + 6, left: 0, right: 0}}><Head text={head} size={P.head_px} /></div>
      <div style={{position: 'absolute', left: pad, top: h - pad - SH * s, width: SW, height: SH, transformOrigin: '0 0',
        transform: `scale(${s})`}}>
        <FitSlide key={page.card.id} card={page.card} />
      </div>
    </Paper>
  );
};

export const Playbill: React.FC = () => {
  const frame = useCurrentFrame();
  const t = songS(frame);
  if (!P.on || t < P.from_s) return null;
  let i = 0;
  PAGES.forEach((p, j) => { if (p.start <= t) i = j; });
  const k = i > 0 ? interpolate(t, [PAGES[i].start, PAGES[i].start + P.turn_frames / FPS], [0, 1],
    {...clamp, easing: Easing.inOut(Easing.quad)}) : 1;
  const [w, h] = P.size as [number, number];
  const lit = EDIT.shots[shotAt(t).id]?.blackout ? P.blackout_brightness : 1;
  const d = drift(t, P.drift_px);
  const shade = 1 - 0.45 * Math.sin(k * Math.PI / 2);
  return (
    <div style={{position: 'absolute', left: P.at[0] + d.x, top: P.at[1] + d.y, width: w, height: h,
      transform: `perspective(1800px) rotateX(${P.tilt[0]}deg) rotateY(${P.tilt[1]}deg) rotate(${P.tilt[2] + d.r}deg)`,
      transformOrigin: '50% 100%', opacity: interpolate(t, [P.from_s, P.from_s + 1], [0, 1], clamp),
      filter: `brightness(${(P.light * lit).toFixed(3)}) sepia(${P.sepia})`, boxShadow: '0 10px 28px rgba(0,0,0,0.55)'}}>
      <Leaf page={PAGES[i]} />
      {k < 1 ? (
        <div style={{position: 'absolute', inset: 0, perspective: 2800, perspectiveOrigin: '0 50%'}}>
          <div style={{position: 'absolute', inset: 0, transformOrigin: '0 50%', transform: `rotateY(${-95 * k}deg)`,
            filter: `brightness(${shade.toFixed(3)})`, backfaceVisibility: 'hidden'}}>
            <Leaf page={PAGES[i - 1]} />
          </div>
        </div>
      ) : null}
    </div>
  );
};
