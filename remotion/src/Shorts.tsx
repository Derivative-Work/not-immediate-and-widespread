// The vertical Shorts (human interventions 25, decisions 36), 1080x1920, one per entry in config/shorts.json, after
// Effective Immediately's src/Shorts.tsx (itself after Distillation (Allegedly)'s). Everything sits in the platforms'
// safe zone (config 'safe', y) and clear of the ~130 px button rail on the right:
// - above: the programme cover's lines as the title, the stretch's section, and "satire";
// - the edit's picture, 'pic_w' px wide, with its own sound, framed as its push-ins are ('view': the bedsheet and the
//   stage, the hall's windows left out, so the surtitles are larger; human interventions 26), without the programme in
//   its corner;
// - below: that programme, the same pages turned on the same cues, as large as the picture is wide, so every quote on
//   screen keeps its source, date and tier (the brief's rule for the notes).
import React from 'react';
import {AbsoluteFill, interpolate, Sequence, useCurrentFrame} from 'remotion';
import shorts from '../../config/shorts.json';
import {clamp, H, LOOK, MAP, PRE_F, sec, songS, W} from './config';
import {Edit} from './Edit';
import {Playbill} from './components/Playbill';

const C = shorts as any;
const P = LOOK.playbill as any;
export const SHORT_W = 1080;
export const SHORT_H = 1920;
const PIC_W = C.pic_w as number;
const K = PIC_W / W;
const PIC_H = Math.round(H * K);
const [SAFE_TOP, SAFE_BOTTOM] = C.safe as [number, number];
const [PW, PH] = P.size as [number, number];
const GAP = 26;
const HEAD_H = 240;
const PIC_TOP = SAFE_TOP + HEAD_H + GAP;
const PANEL_TOP = PIC_TOP + PIC_H + GAP;
/** The panel's scale: the picture's width, or less if the page would run past the safe zone. */
const KP = Math.min((PIC_W - 30) / PW, (SAFE_BOTTOM - PANEL_TOP - 8) / PH);
const INK = P.paper as string;

/** "ST10.start" or "ST11.end" (timing/map.json), or song seconds. */
const at = (v: string | number): number => {
  if (typeof v === 'number') return v;
  const [id, end] = v.split('.');
  return MAP.shots[id][end] as number;
};
export const SHORT_IDS = Object.keys(C.shorts);
/** A Short's first frame on the edit's timeline and its length, in frames. */
export const shortSpec = (id: string) => {
  const s = C.shorts[id];
  const from = PRE_F + sec(at(s.from));
  return {from, frames: PRE_F + sec(at(s.to) + (s.tail_s ?? 0)) - from, sub: s.sub as string};
};

const Header: React.FC<{sub: string}> = ({sub}) => {
  const [society, , title] = P.cover as string[];
  return (
    <div style={{position: 'absolute', left: 0, top: SAFE_TOP, width: PIC_W, height: HEAD_H, display: 'flex',
      flexDirection: 'column', alignItems: 'center', justifyContent: 'center', textAlign: 'center', gap: 10,
      fontFamily: LOOK.surtitle.font, color: INK}}>
      <div style={{fontSize: 23, letterSpacing: 3.5, textTransform: 'uppercase', opacity: 0.85}}>{society}</div>
      <div style={{fontSize: 60, fontWeight: 700, lineHeight: 1.05}}>{title}</div>
      <div style={{fontSize: 27, opacity: 0.9}}>{sub}</div>
      <div style={{fontSize: 19, letterSpacing: 2.5, textTransform: 'uppercase', opacity: 0.6, marginTop: 4}}>
        Satire · its sources are in the programme below</div>
    </div>
  );
};

/** The programme on its own: the edit's Playbill moved to the panel's origin, scaled to the panel, fading with the
 * hall at the end of the song. */
const Panel: React.FC<{from: number}> = ({from}) => {
  const f = useCurrentFrame() + from;
  const F = LOOK.scene_fade;
  const fade = interpolate(songS(f), [F.from_s, F.to_s], [1, 0], clamp);
  return (
    <div style={{position: 'absolute', left: (PIC_W - PW * KP) / 2, top: PANEL_TOP, width: PW * KP, height: PH * KP,
      opacity: fade}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, transformOrigin: '0 0',
        transform: `scale(${KP}) translate(${-P.at[0]}px, ${-P.at[1]}px)`}}>
        <Sequence from={-from} layout="none"><Playbill /></Sequence>
      </div>
    </div>
  );
};

export const Short: React.FC<{id: string}> = ({id}) => {
  const {from, sub} = shortSpec(id);
  return (
    <AbsoluteFill style={{background: '#0d0b09'}}>
      <Header sub={sub} />
      <div style={{position: 'absolute', left: 0, top: PIC_TOP, width: PIC_W, height: PIC_H, overflow: 'hidden'}}>
        <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, transform: `scale(${K})`,
          transformOrigin: '0 0'}}>
          <Sequence from={-from}><Edit programme={false} view={C.view} /></Sequence>
        </div>
      </div>
      <Panel from={from} />
    </AbsoluteFill>
  );
};
