// The surtitles (brief, Surtitles): a slide projected onto the bedsheet above the stage, the quote on top and the
// source, date and tier underneath. Cards come from config/surtitles.json, timed on their lyric lines; cards that
// share a span split it evenly, and a later card takes over from an earlier one. The slide is corner-pinned into the
// sheet: a projector can't darken a lit sheet, so the slide brightens it (screen) and the type is where the light
// isn't (multiply), a little soft, softer at the edges.
import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {pinMatrix, insetQuad, Quad} from '../look/pin';
import {CARDS, clamp, FPS, LINES, LOOK, PS, songS} from '../config';

type Win = {card: any; start: number; end: number};

/** Each card's window on the song's clock. */
export const windows = (cards: any[] = CARDS.filter((c) => !c.optional)): Win[] => {
  const raw = cards.map((c) => ({card: c, start: LINES[c.from].start as number, end: LINES[c.to].end as number}));
  const groups = new Map<string, Win[]>();
  raw.forEach((w) => {
    const k = `${w.start}-${w.end}`;
    groups.set(k, [...(groups.get(k) ?? []), w]);
  });
  const split: Win[] = [];
  groups.forEach((g) => g.forEach((w, i) => {
    const d = (w.end - w.start) / g.length;
    split.push({card: w.card, start: w.start + i * d, end: w.start + (i + 1) * d});
  }));
  split.sort((a, b) => a.start - b.start);
  return split.map((w, i) => ({...w, end: Math.min(w.end, split[i + 1]?.start ?? Infinity)}));
};

const WINDOWS = windows();
const S = LOOK.surtitle;
const [SW, SH] = LOOK.projection.slide as [number, number];

const Quote: React.FC<{q: string; redact?: string[]}> = ({q, redact}) => {
  if (!redact) return <>“{q}”</>;
  const keep = new Set(redact);
  return (<>“{q.split(' ').map((w, i) => (
    <React.Fragment key={i}>{i ? ' ' : ''}{keep.has(w) ? w
      : <span style={{background: LOOK.projection.ink, color: 'transparent', borderRadius: 2}}>{w}</span>}</React.Fragment>
  ))}”</>);
};

/** One slide, laid out in slide pixels (projection.slide). */
const Slide: React.FC<{card: any}> = ({card}) => {
  const quotes: any[] = card.quotes ?? [];
  const chars = quotes.reduce((n, q) => n + q.q.length, 0) + (card.say?.length ?? 0);
  const k = Math.min(1.25, Math.sqrt(210 / Math.max(chars, 1)));  // long cards set smaller, short ones larger
  const side = card.layout === 'side_by_side' && quotes.length === 2;
  const say = card.say ? <div style={{fontSize: S.say_px * k}}>{card.say}</div> : null;
  const qs = side
    ? <div style={{display: 'flex', gap: 60}}>{quotes.map((q, i) => (
      <div key={i} style={{flex: 1, fontSize: S.quote_px * k * 0.92}}><Quote q={q.q} redact={card.redact} /></div>))}</div>
    : quotes.map((q, i) => (
      <div key={i} style={{fontSize: S.quote_px * k, marginTop: i ? 14 : 0}}>
        {card.inline && i === 0 && card.say ? <span style={{fontSize: S.say_px * k}}>{card.say} </span> : null}
        <Quote q={q.q} redact={card.redact} />
      </div>));
  return (
    <div style={{width: SW, height: SH, padding: '34px 56px', boxSizing: 'border-box', display: 'flex',
      flexDirection: 'column', justifyContent: 'space-between', fontFamily: S.font, color: LOOK.projection.ink,
      lineHeight: S.line_height, textAlign: 'center'}}>
      <div style={{display: 'flex', flexDirection: 'column', gap: 16, justifyContent: 'center', flex: 1}}>
        {!card.say_after && !card.inline && say}{qs}{card.say_after && say}
      </div>
      <div style={{fontSize: S.credit_px, marginTop: 18}}>
        {card.credit}
        <span style={{fontSize: S.tier_px, fontWeight: 700, letterSpacing: 2, border: `3px solid ${LOOK.projection.ink}`,
          padding: '2px 12px', marginLeft: 18, whiteSpace: 'nowrap'}}>{card.tier}</span>
      </div>
    </div>
  );
};

export const Surtitles: React.FC = () => {
  const frame = useCurrentFrame();
  const t = songS(frame);
  const w = WINDOWS.find((x) => t >= x.start && t < x.end);
  if (!w) return null;
  // A slide change: the lamp dips for a few frames as the carousel turns.
  const dip = 4 / FPS;
  const on = interpolate(t, [w.start, w.start + dip, w.end - dip, w.end], [0, 1, 1, 0], clamp);
  const sheet: Quad = (LOOK.bedsheet as number[][]).map(([x, y]) => [x * PS, y * PS]);
  const quad = insetQuad(sheet, LOOK.projection.inset_x, LOOK.projection.inset_y);
  const m = pinMatrix(SW, SH, quad);
  const P = LOOK.projection;
  return (
    <AbsoluteFill style={{opacity: on}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: SW, height: SH, transformOrigin: '0 0', transform: m,
        mixBlendMode: 'screen', background: `radial-gradient(ellipse at 50% 50%, rgba(255,246,226,${P.throw}) 0%, rgba(255,246,226,${P.throw * 0.75}) 70%, rgba(255,246,226,0) 100%)`,
        filter: `blur(${P.edge_blur_px}px)`}} />
      <div style={{position: 'absolute', left: 0, top: 0, width: SW, height: SH, transformOrigin: '0 0', transform: m,
        mixBlendMode: 'multiply', filter: `blur(${P.blur_px}px)`}}>
        <Slide card={w.card} />
      </div>
    </AbsoluteFill>
  );
};
