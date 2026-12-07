// The edit (M4). Check any moment with: npx remotion still Edit out.png --frame=<30 * (30 + song seconds)>.
import React from 'react';
import {Composition} from 'remotion';
import {FPS, H, TOTAL_F, W} from './config';
import {Edit} from './Edit';

export const Root: React.FC = () => (
  <Composition id="Edit" component={Edit} width={W} height={H} fps={FPS} durationInFrames={TOTAL_F} />
);
