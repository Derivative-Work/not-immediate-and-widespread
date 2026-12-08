// The surtitles: a slide projected onto the bedsheet above the stage. As a house's surtitles do, they carry the words
// being sung, one slide per line (look.json surtitle.mode 'lyric'; src/lyric.ts; human interventions 13, decisions
// 24). The brief's evidence cards (config/surtitles.json: the quote on top, the source, date and tier underneath)
// moved to the programme's notes (Playbill.tsx), which lays out each card with Slide, below; mode 'evidence' projects
// them here again, as M4 first had it. Cards come timed on their lyric lines; cards that
// share a span split it evenly, and a later card takes over from an earlier one. The slide is corner-pinned into the
// sheet: a projector can't darken a lit sheet, so the slide brightens it (screen) and the type is where the light
// isn't (multiply), a little soft, softer at the edges.
import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {pinMatrix, insetQuad, Quad} from '../look/pin';
import {CARDS, clamp, FPS, LINES, LOOK, PS, songS} from '../config';
import {lyricWindows, split2, tie} from '../lyric';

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

const WINDOWS = LOOK.surtitle.mode === 'evidence' ? windows() : [];
const LYRIC = LOOK.surtitle.mode === 'evidence' ? [] : lyricWindows();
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

/** A sung line's slide: the line in two, as large as fits. */
const LyricSlide: React.FC<{text: string}> = ({text}) => {
  const [a, b] = split2(text);
  const pad = 70;
  const size = Math.min(S.lyric_px, (SW - 2 * pad) / (S.lyric_em_per_char * Math.max(a.length, b.length)));
  return (
    <div style={{width: SW, height: SH, padding: `0 ${pad}px`, boxSizing: 'border-box', display: 'flex',
      alignItems: 'center', justifyContent: 'center', fontFamily: S.font, color: LOOK.projection.ink,
      fontSize: size, lineHeight: 1.16, textAlign: 'center'}}>
      <div>{tie(a)}{b ? <><br />{tie(b)}</> : null}</div>
    </div>
  );
};

/** One evidence card, laid out in slide pixels (projection.slide): on the bedsheet, or printed in the programme. A
 * 'gloss' (decisions 29), the production's explanation of a term the lyric sings, sits under a short rule above the credit. */
export const Slide: React.FC<{card: any; fit?: boolean; auto?: boolean}> = ({card, fit = false, auto = false}) => {
  const quotes: any[] = card.quotes ?? [];
  const chars = quotes.reduce((n, q) => n + q.q.length, 0) + (card.say?.length ?? 0);
  const k = Math.min(1.25, Math.sqrt(210 / Math.max(chars, 1)));  // long cards set smaller, short ones larger
  // Fitted (the programme, decisions 35): every size follows the CSS variable --m, which the page sets to the largest
  // that fits; the quotes and the card's own words in proportion, the credit, tier and explanation more gently.
  const big = (px: number) => (fit ? `calc(${px}px * var(--m))` : px * k);
  const small = (px: number) => (fit ? `calc(${px}px * (0.5 + 0.5 * var(--m)))` : px);
  const side = card.layout === 'side_by_side' && quotes.length === 2;
  const say = card.say ? <div style={{fontSize: big(S.say_px)}}>{card.say}</div> : null;
  const qs = side
    ? <div style={{display: 'flex', gap: 60}}>{quotes.map((q, i) => (
      <div key={i} style={{flex: 1, fontSize: big(S.quote_px * 0.92)}}><Quote q={q.q} redact={card.redact} /></div>))}</div>
    : quotes.map((q, i) => (
      <div key={i} style={{fontSize: big(S.quote_px), marginTop: i ? 14 : 0}}>
        {card.inline && i === 0 && card.say ? <span style={{fontSize: big(S.say_px)}}>{card.say} </span> : null}
        <Quote q={q.q} redact={card.redact} />
      </div>));
  return (
    <div style={{width: SW, height: auto ? 'auto' : SH, padding: '34px 56px', boxSizing: 'border-box', display: 'flex',
      flexDirection: 'column', justifyContent: 'space-between', fontFamily: S.font, color: LOOK.projection.ink,
      lineHeight: S.line_height, textAlign: 'center'}}>
      <div style={{display: 'flex', flexDirection: 'column', gap: 16, justifyContent: 'center', flex: 1}}>
        {!card.say_after && !card.inline && say}{qs}{card.say_after && say}
      </div>
      {card.gloss ? (
        <div style={{fontSize: small(S.gloss_px), lineHeight: 1.22, marginTop: 20, display: 'flex', flexDirection: 'column',
          alignItems: 'center', gap: 4}}>
          <div style={{width: 160, borderTop: `2px solid ${LOOK.projection.ink}`, opacity: 0.6, marginBottom: 8}} />
          {card.gloss.map((g: any) => <div key={g.term}><b>{g.term}:</b> {g.means}</div>)}
        </div>
      ) : null}
      <div style={{fontSize: small(S.credit_px), marginTop: 18}}>
        {card.credit}
        <span style={{fontSize: small(S.tier_px), fontWeight: 700, letterSpacing: 2, border: `3px solid ${LOOK.projection.ink}`,
          padding: '2px 12px', marginLeft: 18, whiteSpace: 'nowrap'}}>{card.tier}</span>
      </div>
    </div>
  );
};

export const Surtitles: React.FC = () => {
  const frame = useCurrentFrame();
  const t = songS(frame);
  const lw = LYRIC.find((x) => t >= x.start && t < x.end);
  const w = lw ?? WINDOWS.find((x) => t >= x.start && t < x.end);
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
        {lw ? <LyricSlide text={lw.text} /> : <Slide card={(w as Win).card} />}
      </div>
    </AbsoluteFill>
  );
};
