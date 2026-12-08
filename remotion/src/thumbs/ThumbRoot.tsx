// The thumbnails' compositions: one still each, Thumb-<id> (config/thumbnails.json), rendered at their frame 0.
// Each is the edit's length, since Remotion clamps a frame to its composition's duration, Freeze's too.
import React from 'react';
import {AbsoluteFill, Composition, Freeze} from 'remotion';
import thumbnails from '../../../config/thumbnails.json';
import {FPS, H, LOOK, TOTAL_F, W} from '../config';
import {Edit} from '../Edit';
import {Sheet} from '../components/EndCards';

const T = thumbnails as any;
const [TW, TH] = T.size as [number, number];
const P = LOOK.playbill as any;

type Card = {lines: string[]; x: number; y: number; w: number; h: number; rot: number; size: number; ink?: string};

/** A printed card in the company's paper and type; 'ink' prints it in that colour, ruled in it (the production's
 * red is the end cards' placeholder red). */
const Printed: React.FC<{C: Card}> = ({C}) => (
  <Sheet w={C.w} h={C.h} x={C.x} y={C.y} rot={C.rot} paper={P.paper} rule={!C.ink}>
    {C.ink ? <div style={{position: 'absolute', inset: 14, border: `4px solid ${C.ink}`, opacity: 0.9}} /> : null}
    <div style={{position: 'absolute', inset: 22, display: 'flex', flexDirection: 'column', justifyContent: 'center',
      alignItems: 'center', textAlign: 'center', fontWeight: 700, fontSize: C.size, lineHeight: 1.08,
      letterSpacing: C.size * 0.04, textTransform: 'uppercase',
      ...(C.ink ? {color: C.ink, textShadow: `0 0 0.7px ${C.ink}`} : {})}}>
      {C.lines.map((l) => <div key={l} style={{whiteSpace: 'nowrap'}}>{l}</div>)}
    </div>
  </Sheet>
);

/** A frame of the edit, frozen and framed, with a printed card over it ('card'; 'cards', more), and optionally a
 * grade ('grade': CSS brightness, contrast and saturate). */
const Thumbnail: React.FC<{id: string}> = ({id}) => {
  const S = T.thumbs[id];
  const [cx, cy, z] = S.crop as [number, number, number];
  const s = (z * TW) / W;
  const cards = [S.card, ...(S.cards ?? [])] as Card[];
  const G = S.grade;
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, transformOrigin: '0 0',
        transform: `translate(${TW / 2 - cx * s}px, ${TH / 2 - cy * s}px) scale(${s})`,
        filter: G ? `brightness(${G.brightness}) contrast(${G.contrast}) saturate(${G.saturate})` : undefined}}>
        <Freeze frame={S.frame}><Edit programme={S.programme} view={S.view} /></Freeze>
      </div>
      {cards.map((C, i) => <Printed key={i} C={C} />)}
    </AbsoluteFill>
  );
};

export const ThumbRoot: React.FC = () => (
  <>
    {Object.keys(T.thumbs).map((id) => (
      <Composition key={id} id={`Thumb-${id}`} component={Thumbnail} defaultProps={{id}} width={TW} height={TH}
        fps={FPS} durationInFrames={TOTAL_F} />
    ))}
  </>
);
