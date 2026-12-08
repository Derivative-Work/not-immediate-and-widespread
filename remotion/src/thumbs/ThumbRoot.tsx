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

/** A frame of the edit, frozen and framed, with one printed card over it. */
const Thumbnail: React.FC<{id: string}> = ({id}) => {
  const S = T.thumbs[id];
  const [cx, cy, z] = S.crop as [number, number, number];
  const s = (z * TW) / W;
  const C = S.card;
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, transformOrigin: '0 0',
        transform: `translate(${TW / 2 - cx * s}px, ${TH / 2 - cy * s}px) scale(${s})`}}>
        <Freeze frame={S.frame}><Edit programme={S.programme} view={S.view} /></Freeze>
      </div>
      <Sheet w={C.w} h={C.h} x={C.x} y={C.y} rot={C.rot} paper={P.paper}>
        <div style={{position: 'absolute', inset: 22, display: 'flex', flexDirection: 'column', justifyContent: 'center',
          alignItems: 'center', textAlign: 'center', fontWeight: 700, fontSize: C.size, lineHeight: 1.08,
          letterSpacing: C.size * 0.04, textTransform: 'uppercase'}}>
          {(C.lines as string[]).map((l) => <div key={l} style={{whiteSpace: 'nowrap'}}>{l}</div>)}
        </div>
      </Sheet>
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
