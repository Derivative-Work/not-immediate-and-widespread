// The edit (M4, first pass): the pre-roll (the pre-show announcement's placeholder, decisions 6), then the song on
// the map, the surtitles in the bedsheet (the lyric) and the programme held up in the hall (the notes: decisions 24),
// the camcorder over everything, and the agent's trim (decisions 7); then the end cards, the programme and its slips
// on a table (decisions 27).
import React from 'react';
import {AbsoluteFill, Audio, interpolate, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {clamp, ENDCARDS_FROM_F, LOOK, PRE_F, sec, songS} from './config';
import {Fonts} from './Fonts';
import {Stage} from './components/Stage';
import {Surtitles} from './components/Surtitles';
import {Playbill} from './components/Playbill';
import {EndCards} from './components/EndCards';
import {Camcorder} from './look/Camcorder';

export const Edit: React.FC = () => {
  const frame = useCurrentFrame();
  const T = LOOK.trim;
  const fade = interpolate(songS(frame), [T.fade_from_s, T.silent_by_s], [1, 0], clamp);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Fonts />
      <AbsoluteFill style={{opacity: fade}}>
        <Camcorder><Stage><Surtitles /></Stage><Playbill /></Camcorder>
      </AbsoluteFill>
      <Sequence from={ENDCARDS_FROM_F} layout="none">
        <Camcorder><EndCards /></Camcorder>
      </Sequence>
      <Sequence from={PRE_F} durationInFrames={sec(T.silent_by_s) + 1}>
        <Audio src={staticFile('gen/song.wav')}
          volume={(f) => interpolate(f / LOOK.frame.fps, [T.fade_from_s, T.silent_by_s], [1, 0], clamp)} />
      </Sequence>
    </AbsoluteFill>
  );
};
