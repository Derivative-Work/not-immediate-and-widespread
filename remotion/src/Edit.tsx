// The edit (M4): the pre-show (the Stage Manager's announcement, in the human's mix, with its two cards over the hall:
// decisions 28), then the song on the map, the surtitles in the bedsheet (the lyric) and the programme held up in the
// hall (the notes: decisions 24), the camcorder over everything; the hall fades to black as the applause dies; then the
// end cards, the programme and its errata slip on a table (decisions 27), then the series' card (decisions 44), under
// the instrumental, and everything fades out together at the end of the last card. The sound is the human's mix from frame 0 (config/look.json 'audio').
import React from 'react';
import {AbsoluteFill, Audio, interpolate, Sequence, staticFile, useCurrentFrame} from 'remotion';
import endcards from '../../config/endcards.json';
import {clamp, ENDCARDS_FROM_F, LOOK, sec, songS, TOTAL_F} from './config';
import {Fonts} from './Fonts';
import {Stage} from './components/Stage';
import {Surtitles} from './components/Surtitles';
import {Playbill} from './components/Playbill';
import {EndCards} from './components/EndCards';
import {Announcement} from './components/Announcement';
import {Camcorder} from './look/Camcorder';

/** 'programme': the programme in the hall's corner; the Shorts leave it out and show it under the picture. 'view':
 * the Stage's base framing (the Shorts': decisions 36). */
export const Edit: React.FC<{programme?: boolean; view?: [number, number, number]}> = ({programme = true, view}) => {
  const frame = useCurrentFrame();
  const F = LOOK.scene_fade;
  const fade = interpolate(songS(frame), [F.from_s, F.to_s], [1, 0], clamp);
  const outF = sec((endcards as any).fade_out_s);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Fonts />
      <AbsoluteFill style={{opacity: fade}}>
        <Camcorder><Stage view={view}><Surtitles /></Stage>{programme ? <Playbill /> : null}<Announcement /></Camcorder>
      </AbsoluteFill>
      <Sequence from={ENDCARDS_FROM_F} layout="none">
        <Camcorder><EndCards /></Camcorder>
      </Sequence>
      <Audio src={staticFile('gen/mix.wav')}
        volume={(f) => interpolate(f, [TOTAL_F - outF, TOTAL_F - 1], [1, 0], clamp)} />
    </AbsoluteFill>
  );
};
