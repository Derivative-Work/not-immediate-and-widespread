// The one locked camcorder at the back of the hall (brief): a little soft, slightly flat colour, grain that changes
// every frame (seeded from config/seeds.json), a vignette. No timestamp or on-screen display (CLAUDE.md: the series'
// camera clocks are another video's device).
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {H, LOOK, SEED, W} from '../config';

export const Camcorder: React.FC<{children: React.ReactNode}> = ({children}) => {
  const frame = useCurrentFrame();
  const C = LOOK.camcorder;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{filter: `blur(${C.soften_px}px) saturate(${C.saturate}) contrast(${C.contrast}) brightness(${C.brightness})`}}>
        {children}
      </AbsoluteFill>
      <svg width={W} height={H} style={{position: 'absolute', mixBlendMode: 'overlay', opacity: C.grain * 6}}>
        <filter id="grain">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={SEED + frame} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width="100%" height="100%" filter="url(#grain)" />
      </svg>
      <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,${C.vignette}) 100%)`}} />
    </AbsoluteFill>
  );
};
