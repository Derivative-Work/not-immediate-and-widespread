// The locked camera's picture: per shot (config/edit.json) a locked composite or the plate, the digital push-ins
// (brief: the only camera moves), and the snap blackouts (decisions 9). The surtitles are passed in as children so
// they push in with the bedsheet they're projected on. Until M3's clips exist, ST02's curtain opens in jerks as a
// stepped reveal of the Mill composite.
import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {clamp, EDIT, H, LOOK, MAP, PS, songS, W} from '../config';
import {EaselSign} from './EaselSign';

const SHOTS = Object.entries(MAP.shots as Record<string, any>).map(([id, s]) => ({id, ...s, start: s.start ?? -1e9}));
export const shotAt = (t: number) => SHOTS.find((s) => t >= s.start && t < s.end) ?? SHOTS[SHOTS.length - 1];

const still = (item: string) => <Img src={staticFile(`gen/${item}.png`)} style={{position: 'absolute', width: W, height: H}} />;

export const Stage: React.FC<{children?: React.ReactNode}> = ({children}) => {
  const frame = useCurrentFrame();
  const t = songS(frame);
  const shot = shotAt(t);
  const e = EDIT.shots[shot.id] ?? {};
  if (e.blackout) return <AbsoluteFill style={{background: '#000'}} />;
  let z = 1, cx = LOOK.plate.width / 2, cy = LOOK.plate.height / 2;
  if (e.push) {
    const k = interpolate(t, [shot.start, shot.start + (e.push_s ?? 1)], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
    z = 1 + (e.push[2] - 1) * k;
    cx += (e.push[0] - cx) * k;
    cy += (e.push[1] - cy) * k;
  }
  const tx = W / 2 - cx * PS * z, ty = H / 2 - cy * PS * z;
  let pic: React.ReactNode = still(e.still);
  if (shot.id === 'ST02') {
    // Placeholder for the M3 clip: the curtain opens in four jerks on the beat.
    const beats = (MAP.beats as number[]).filter((b) => b > shot.start + 0.8 && b < shot.end - 0.4);
    const steps = [0, 1, 2, 3].map((i) => beats[Math.floor((i * beats.length) / 4)] ?? shot.start);
    const open = steps.filter((b) => t >= b).length / 4;
    pic = <>{still('plate_closed')}<div style={{opacity: open}}>{still('comp_mill')}</div></>;
  }
  const dim = shot.id === 'ST01' ? interpolate(t, [shot.end - LOOK.preroll_s, shot.end - LOOK.preroll_s + 4], [1.22, 1], clamp) : 1;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <div style={{position: 'absolute', width: W, height: H, transformOrigin: '0 0',
        transform: `translate(${tx}px, ${ty}px) scale(${z})`, filter: dim !== 1 ? `brightness(${dim})` : undefined}}>
        {pic}
        <EaselSign />
        {children}
      </div>
    </AbsoluteFill>
  );
};
