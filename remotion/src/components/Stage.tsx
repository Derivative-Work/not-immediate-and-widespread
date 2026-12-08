// The locked camera's picture: per shot (config/edit.json) a locked composite or the plate, M3's clips under the
// plate's hall, the front curtain, the digital push-ins (brief: the only camera moves), and the snap blackouts
// (decisions 9). The surtitles are passed in as children so they push in with the bedsheet they're projected on.
// ST02's curtain opens in jerks on the beat; ST16's is hauled shut on the bridge's last bars and ST17's opens on
// the full company, so the change behind it isn't seen (decisions 18); ST18's closes halfway and sticks. ST17's halt snaps on a work light.
import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {clamp, EDIT, FPS, H, LINES, LOOK, MAP, PRE_F, PS, songS, W} from '../config';
import {Clips} from './Clips';
import {Curtain} from './Curtain';
import {EaselSign} from './EaselSign';

const SHOTS = Object.entries(MAP.shots as Record<string, any>).map(([id, s]) => ({id, ...s, start: s.start ?? -1e9}));
export const shotAt = (t: number) => SHOTS.find((s) => t >= s.start && t < s.end) ?? SHOTS[SHOTS.length - 1];

const still = (item: string) => <Img src={staticFile(`gen/${item}.png`)} style={{position: 'absolute', width: W, height: H}} />;

/** A blackout: black, and a stagehand's torch sweeping the next scene (look.json torch). */
const Torch: React.FC<{shot: any; t: number}> = ({shot, t}) => {
  const T = LOOK.torch;
  const next = SHOTS.slice(SHOTS.indexOf(shot) + 1).find((s) => EDIT.shots[s.id]?.still);
  const on = t > shot.start + T.lead_s && t < shot.end - T.lead_s;
  if (!next || !on) return <AbsoluteFill style={{background: '#000'}} />;
  const k = interpolate(t, [shot.start + T.lead_s, shot.end - T.lead_s], [0, 1], clamp);
  const x = (T.x0 + (T.x1 - T.x0) * k) * PS, y = (T.y + 40 * Math.sin(k * Math.PI * 3)) * PS, r = T.r * PS;
  const mask = `radial-gradient(circle ${r}px at ${x}px ${y}px, black 0%, black 45%, transparent 100%)`;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <div style={{position: 'absolute', width: W, height: H, maskImage: mask, WebkitMaskImage: mask,
        filter: `brightness(${T.brightness}) sepia(0.35)`}}>{still(EDIT.shots[next.id].still)}</div>
    </AbsoluteFill>
  );
};

/** 'view': a base framing, [x, y, zoom] in plate pixels, held for the whole stretch (the Shorts frame the hall as the
 * edit's push-ins do: decisions 36); a push starts from it. Default: the whole plate. */
export const Stage: React.FC<{children?: React.ReactNode; view?: [number, number, number]}> = ({children, view}) => {
  const frame = useCurrentFrame();
  const t = songS(frame);
  const shot = shotAt(t);
  const e = EDIT.shots[shot.id] ?? {};
  if (e.blackout) return <Torch shot={shot} t={t} />;
  let [cx, cy, z] = view ?? [LOOK.plate.width / 2, LOOK.plate.height / 2, 1];
  if (e.push) {
    const k = interpolate(t, [shot.start, shot.start + (e.push_s ?? 1)], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
    z += (e.push[2] - z) * k;
    cx += (e.push[0] - cx) * k;
    cy += (e.push[1] - cy) * k;
  }
  const tx = W / 2 - cx * PS * z, ty = H / 2 - cy * PS * z;
  const C = LOOK.curtain;
  let open = 1;
  // Jerks on the beat: n beats spread over (from, to), each tug a 1/n share of the travel.
  const tugs = (from: number, to: number) => {
    const beats = (MAP.beats.times_s as number[]).filter((b) => b > from && b < to);
    const steps = [...Array(C.steps).keys()].map((i) => beats[Math.floor((i * beats.length) / C.steps)] ?? from);
    return steps.reduce((o, b) => o + interpolate(t, [b, b + C.jerk_s], [0, 1 / C.steps],
      {...clamp, easing: Easing.out(Easing.quad)}), 0);
  };
  if (e.curtain === 'open') {
    // Opens in jerks on the beat, over the shot (ST02) or its first curtain_s (ST17's reveal).
    open = tugs(shot.start + (e.curtain_from ?? 0.8), e.curtain_s ? shot.start + e.curtain_s : shot.end - 0.4);
  } else if (e.curtain === 'close') {
    // Hauled shut in jerks on the beat over the shot's last curtain_s, shut before the shot ends (ST16).
    open = 1 - tugs(shot.end - (e.curtain_s ?? 2), shot.end - C.jerk_s);
  } else if (e.curtain === 'jam') {
    // Closes in two tugs and sticks halfway.
    const beats = (MAP.beats.times_s as number[]).filter((b) => b > shot.start + 0.3);
    const [b1, b2] = [beats[0] ?? shot.start, beats[2] ?? shot.start + 1];
    const half = (1 - C.jam_open) / 2;
    open = 1 - interpolate(t, [b1, b1 + C.jerk_s * 2], [0, half], {...clamp, easing: Easing.out(Easing.quad)})
      - interpolate(t, [b2, b2 + C.jerk_s * 2], [0, half], {...clamp, easing: Easing.out(Easing.back(3))});
  } else if (e.curtain === 'closed') {
    open = 0;
  }
  const pic = <>
    {still(e.still)}
    {e.clips ? <Clips takes={e.clips} start={shot.start} end={shot.end}><Curtain open={open} /></Clips>
      : <Curtain open={open} />}
  </>;
  const WL = LOOK.work_light;
  const work = e.work_light && t >= LINES[WL.from_line].end;
  const dim = shot.id === 'ST01' ? interpolate(t, [-PRE_F / FPS, -PRE_F / FPS + 4], [1.22, 1], clamp) : 1;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <div style={{position: 'absolute', width: W, height: H, transformOrigin: '0 0',
        transform: `translate(${tx}px, ${ty}px) scale(${z})`,
        filter: work ? `brightness(${WL.brightness}) saturate(${WL.saturate}) contrast(${WL.contrast})`
          : dim !== 1 ? `brightness(${dim})` : undefined}}>
        {pic}
        <EaselSign />
        {children}
      </div>
      {work ? <AbsoluteFill style={{background: WL.tint, mixBlendMode: 'multiply'}} /> : null}
    </AbsoluteFill>
  );
};
