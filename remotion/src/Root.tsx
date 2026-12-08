// The edit (M4) and the vertical Shorts (decisions 36). Check any moment with:
// npx remotion still Edit out.png --frame=<PRE_F + 30 * song seconds> (PRE_F: config.ts, 773).
import React from 'react';
import {Composition} from 'remotion';
import {FPS, H, TOTAL_F, W} from './config';
import {Edit} from './Edit';
import {Short, SHORT_H, SHORT_IDS, SHORT_W, shortSpec} from './Shorts';

export const Root: React.FC = () => (
  <>
    <Composition id="Edit" component={Edit} width={W} height={H} fps={FPS} durationInFrames={TOTAL_F} />
    {SHORT_IDS.map((id) => (
      <Composition key={id} id={`Short-${id}`} component={Short} width={SHORT_W} height={SHORT_H} fps={FPS}
        durationInFrames={shortSpec(id).frames} defaultProps={{id}} />
    ))}
  </>
);
