// The pre-show announcement's cards (decisions 28; config/announcement.json): while the Stage Manager speaks (the
// human's recording, in the human's mix), two printed cards held up over the hall, in the company's type. First the
// understudy slip the brief prints for the programme ('At this performance'); then, when the announcement reaches
// the automated safety check, the exchange it refers to, word for word from the archived planning chat, set as a
// play's script is: the speaker's name, then the line, the refusal itself marked as with a highlighter (human
// interventions 30). Every word is set in code; nothing imitates the chat's own page.
// The hall dims a little behind a card; the card rises into view and drifts as a hand holds it.
import React from 'react';
import {Easing, interpolate, random, useCurrentFrame} from 'remotion';
import announcement from '../../../config/announcement.json';
import {clamp, FPS, LOOK, mixToVideoS, SEED} from '../config';
import {Head, Ink, Sheet, SLIP} from './EndCards';

const A = announcement as any;
const P = LOOK.playbill as any;

/** Apostrophes as a printer sets them (the archive has typewriter ones; the words are unchanged). */
const set = (s: string) => s.replace(/'/g, '’');

const Understudy: React.FC = () => {
  const C = A.understudy;
  return (
    <Sheet w={1120} h={560} x={960} y={500} rot={-1.1} paper={SLIP.understudy}>
      <div style={{position: 'absolute', inset: '62px 88px', display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 26}}>
        <div style={{fontSize: 40, fontWeight: 700, letterSpacing: 6, textTransform: 'uppercase', textAlign: 'center'}}>{C.head}</div>
        <div style={{fontSize: 34, lineHeight: 1.38, textAlign: 'center'}}><Ink text={C.text} /></div>
      </div>
    </Sheet>
  );
};

/** The refusal itself, marked as with a highlighter pen on the printed card (human interventions 30): a translucent
 * yellow band behind the words, a little short of the line's height, carried across line breaks. */
const MARK: React.CSSProperties = {
  background: 'linear-gradient(transparent 14%, rgba(250, 206, 36, 0.62) 14%, rgba(250, 206, 36, 0.62) 90%, transparent 90%)',
  boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone', padding: '0 5px', margin: '0 -5px', borderRadius: 3,
};

/** A paragraph, with the card's 'highlight' (verbatim, so it must occur in the text) marked where it falls. */
const marked = (p: string, mark?: string) => {
  const j = mark ? p.indexOf(mark) : -1;
  if (j < 0) return set(p);
  return <>{set(p.slice(0, j))}<span style={MARK}>{set(mark as string)}</span>{set(p.slice(j + (mark as string).length))}</>;
};

/** One speech: the name in small capitals in the margin, the line beside it, paragraph by paragraph. */
const Speech: React.FC<{who: string; text: string; size: number; mark?: string}> = ({who, text, size, mark}) => (
  <div style={{display: 'flex', gap: 26, alignItems: 'baseline'}}>
    <div style={{width: 128, flex: 'none', textAlign: 'right', fontSize: 21, letterSpacing: 3, textTransform: 'uppercase',
      fontWeight: 700}}>{who}.</div>
    <div style={{display: 'flex', flexDirection: 'column', gap: size * 0.45, fontSize: size, lineHeight: 1.34}}>
      {text.split('\n\n').map((p, i) => <div key={i}>{marked(p, mark)}</div>)}
    </div>
  </div>
);

const Transcript: React.FC = () => {
  const C = A.transcript;
  if (C.highlight && !C.turns.some((u: any) => u.text.includes(C.highlight))) {
    throw new Error(`announcement.json transcript.highlight is not in the transcript: ${C.highlight}`);
  }
  return (
    <Sheet w={1260} h={800} x={960} y={520} rot={0.7} paper={P.paper}>
      <div style={{position: 'absolute', inset: '52px 84px 44px', display: 'flex', flexDirection: 'column', gap: 24}}>
        <Head text={C.head} size={24} />
        <Speech who={C.turns[0].who} text={C.turns[0].text} size={25} mark={C.highlight} />
        <Speech who={C.turns[1].who} text={C.turns[1].text} size={30} mark={C.highlight} />
        <div style={{flex: 1}} />
        <div style={{fontSize: 19, lineHeight: 1.3, textAlign: 'center'}}>{set(C.foot)}</div>
      </div>
    </Sheet>
  );
};

/** On the composition's clock (the announcement's times are the mix's: config.ts mixToVideoS). */
export const Announcement: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const i = A.cards.findIndex((c: any) => t >= mixToVideoS(c.from) && t < mixToVideoS(c.to));
  if (i < 0) return null;
  const card = A.cards[i];
  const [a, b] = [mixToVideoS(card.from), mixToVideoS(card.to)];
  const op = Math.min(interpolate(t, [a, a + A.fade_s], [0, 1], clamp), interpolate(t, [b - A.fade_s, b], [1, 0], clamp));
  const rise = interpolate(t, [a, a + 0.7], [34, 0], {...clamp, easing: Easing.out(Easing.cubic)});
  const s = (k: number) => random(`${SEED}-announcement-${i}-${k}`);
  const u = t - a;
  const dx = 3 * Math.sin(u * (0.19 + s(1) * 0.2) * 2 * Math.PI + s(2) * 6.28);
  const dy = 2.5 * Math.sin(u * (0.15 + s(3) * 0.2) * 2 * Math.PI + s(4) * 6.28);
  const rot = 0.25 * Math.sin(u * (0.11 + s(5) * 0.1) * 2 * Math.PI + s(6) * 6.28);
  const Show = card.show === 'understudy' ? Understudy : Transcript;
  return (
    <div style={{position: 'absolute', inset: 0, opacity: op}}>
      <div style={{position: 'absolute', inset: 0,
        background: 'radial-gradient(ellipse 70% 70% at 50% 48%, rgba(0,0,0,0.28) 0%, rgba(0,0,0,0.5) 100%)'}} />
      <div style={{position: 'absolute', inset: 0, transform: `translate(${dx}px, ${dy + rise}px) rotate(${rot}deg)`,
        transformOrigin: '50% 50%'}}>
        <Show />
      </div>
    </div>
  );
};
