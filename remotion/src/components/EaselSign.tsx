// The easel sign stage left (brief, ST01): the society's name and the show's title, hand-painted on the plate's blank
// board, corner-pinned into it. The easel is the plate's, so the sign stays up all night.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {pinMatrix, Quad} from '../look/pin';
import {LOOK, PS} from '../config';

export const EaselSign: React.FC = () => {
  const E = LOOK.easel;
  const [bw, bh] = E.board as [number, number];
  const quad: Quad = (E.quad as number[][]).map(([x, y]) => [x * PS, y * PS]);
  const sizes = [92, 92, 64, 124, 124, 70];
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: 0, top: 0, width: bw, height: bh, transformOrigin: '0 0',
        transform: pinMatrix(bw, bh, quad), mixBlendMode: 'multiply', filter: 'blur(1.6px)', display: 'flex',
        flexDirection: 'column', alignItems: 'center', justifyContent: 'center', fontFamily: LOOK.surtitle.font,
        color: E.ink, textAlign: 'center', lineHeight: 1.02}}>
        {(E.lines as string[]).map((l, i) => (
          <div key={i} style={{fontSize: sizes[i], fontWeight: i >= 3 && i <= 4 ? 700 : 400, fontStyle: i === 2 ? 'italic' : 'normal',
            marginTop: i === 3 || i === 5 ? 26 : 0}}>{l}</div>))}
      </div>
    </AbsoluteFill>
  );
};
