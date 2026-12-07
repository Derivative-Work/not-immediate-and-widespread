// The front curtain, a traveller cut from the closed plate: two halves that bunch toward the sides as it opens
// (ST02: in jerks, on the beat) and close halfway and stick (ST18). 'open' is 0 (closed) to 1 (fully open); the
// halves fade in under the valance, so the valance and the side drapes behind come from whatever plays underneath.
// They reach down over the floor (the composites stand the cast a little downstage of the traveller line), so they
// play under the hall overlay, which keeps the audience's heads in front (Clips' children).
import React from 'react';
import {Img, staticFile} from 'remotion';
import {H, LOOK, PS, W} from '../config';

const C = LOOK.curtain as {left: number; split: number; right: number; top: number; bottom: number; fade: number; fade_bottom: number; bunched: number};

const Half: React.FC<{side: 'left' | 'right'; s: number}> = ({side, s}) => {
  const x0 = side === 'left' ? C.left : C.split;
  const x1 = side === 'left' ? C.split : C.right;
  const h = (C.bottom - C.top) * PS;
  const fade = `linear-gradient(to bottom, transparent 0px, black ${C.fade * PS}px, black ${h - C.fade_bottom * PS}px, transparent ${h}px)`;
  return (
    <div style={{position: 'absolute', left: x0 * PS, top: C.top * PS, width: (x1 - x0) * PS, height: (C.bottom - C.top) * PS,
      overflow: 'hidden', transformOrigin: side, transform: `scaleX(${s})`, maskImage: fade, WebkitMaskImage: fade}}>
      <Img src={staticFile('gen/plate_closed.png')}
        style={{position: 'absolute', left: -x0 * PS, top: -C.top * PS, width: W, height: H}} />
    </div>
  );
};

export const Curtain: React.FC<{open: number}> = ({open}) => {
  if (open >= 1) return null;
  const s = 1 - (1 - C.bunched) * open;
  return <><Half side="left" s={s} /><Half side="right" s={s} /></>;
};
