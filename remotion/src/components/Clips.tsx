// M3's clips under the plate's hall (decisions 13, 15). A shot's clips (config/edit.json "clips": locked takes,
// staged by scripts/stage_public.py) play back to back, each crossfading into the next over XF of its frames; their
// speed is set so they fill the shot exactly (each clip starts on the composite, and a loop comes back to it, so
// any order joins). Each clip sits in its own crop of the plate (config/clips.json), and the plate's hall goes over
// them, lit as the clip's own hall is (per frame): an entrance after a blackout brings the house up with it. A take's
// props on cue (scripts/props.py: transparent, frame for frame the take, at plate resolution) play over it at its
// own speed, inside its crossfade, so they push in and fade with it.
import React from 'react';
import {Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import clipsCfg from '../../../config/clips.json';
import meta from '../../public/gen/clips_meta.json';
import {clamp, H, PRE_F, PS, W} from '../config';

const XF = 6;
type Overlay = {src: string; box: number[]};
const META = meta as Record<string, {frames: number; crop?: number[]; gain: number[]; overlays?: Overlay[]}>;
const CROP = (clipsCfg as any).crop as number[];

type Placed = {take: string; from: number; dur: number; rate: number; n: number};
/** A take, or a take anchored at a song time ('at', seconds) and played at 'rate' (default 1). */
export type Item = string | {take: string; at?: number; rate?: number};

/** Where each of a shot's clips plays, in composition frames. Unanchored clips fill the time between anchors (and
 * the shot's ends), sped up or slowed down to fit; an anchored clip can start before its shot (a clip that runs on
 * from the shot before). */
export const place = (items: Item[], start: number, end: number): Placed[] => {
  const its = items.map((i) => (typeof i === 'string' ? {take: i} : i)).filter((i) => META[i.take]);
  const out: Placed[] = [];
  const fit = (run: {take: string}[], t0: number, t1: number) => {
    if (!run.length || t1 <= t0) return;
    const sf = PRE_F + Math.round(t0 * 30);
    const sn = Math.round(t1 * 30) - Math.round(t0 * 30);
    const total = run.reduce((s, r) => s + META[r.take].frames, 0) - XF * (run.length - 1);
    const rate = total / sn;
    let c = 0;
    run.forEach(({take}) => {
      const n = META[take].frames;
      out.push({take, from: sf + Math.round(c / rate), dur: Math.floor((n - 1) / rate) + 1, rate, n});
      c += n - XF;
    });
  };
  let cursor = start;
  let run: {take: string}[] = [];
  its.forEach((it) => {
    if (it.at === undefined) {
      run.push(it);
      return;
    }
    fit(run, cursor, it.at + XF / 30);
    run = [];
    const rate = it.rate ?? 1;
    const n = META[it.take].frames;
    out.push({take: it.take, from: PRE_F + Math.round(it.at * 30), dur: Math.floor((n - 1) / rate) + 1, rate, n});
    cursor = it.at + (n - XF) / rate / 30;
  });
  fit(run, cursor, end);
  return out;
};

/** The hall's light at this frame: the visible clip's, blended through a crossfade. */
const hallLight = (ps: Placed[], frame: number) => {
  let g = 1;
  ps.forEach((p) => {
    const local = frame - p.from;
    if (local < 0 || local >= p.dur) return;
    const gi = META[p.take].gain[Math.min(p.n - 1, Math.floor(local * p.rate))] ?? 1;
    const a = p === ps[0] ? 1 : interpolate(local, [0, XF / p.rate], [0, 1], clamp);
    g = g * (1 - a) + gi * a;
  });
  return g;
};

/** The shot's clips, then whatever stands between them and the hall (the front curtain, as children), then the hall. */
export const Clips: React.FC<{takes: Item[]; start: number; end: number; children?: React.ReactNode}> = ({takes, start, end, children}) => {
  const frame = useCurrentFrame();
  const ps = place(takes, start, end);
  if (!ps.length) return <>{children}</>;
  const box = (take: string) => {
    const [x0, y0, x1, y1] = META[take].crop ?? CROP;
    return {position: 'absolute' as const, left: x0 * PS, top: y0 * PS, width: (x1 - x0) * PS, height: (y1 - y0) * PS};
  };
  return (
    <>
      {ps.map((p, i) => (
        <Sequence key={p.take + i} from={p.from} durationInFrames={p.dur} layout="none">
          <Fade first={i === 0} rate={p.rate}>
            <OffthreadVideo src={staticFile(`gen/clips/${p.take}.mp4`)} playbackRate={p.rate} muted style={box(p.take)} />
            {(META[p.take].overlays ?? []).map((o) => (
              <OffthreadVideo key={o.src} src={staticFile(`gen/${o.src}`)} transparent playbackRate={p.rate} muted
                style={{position: 'absolute', left: o.box[0] * PS, top: o.box[1] * PS,
                  width: (o.box[2] - o.box[0]) * PS, height: (o.box[3] - o.box[1]) * PS}} />
            ))}
          </Fade>
        </Sequence>
      ))}
      {children}
      <Img src={staticFile('gen/plate_hall.png')} style={{position: 'absolute', width: W, height: H,
        filter: `brightness(${hallLight(ps, frame).toFixed(3)})`}} />
    </>
  );
};

const Fade: React.FC<{first: boolean; rate: number; children: React.ReactNode}> = ({first, rate, children}) => {
  const f = useCurrentFrame();
  const a = first ? 1 : interpolate(f, [0, XF / rate], [0, 1], clamp);
  return <div style={{position: 'absolute', width: W, height: H, opacity: a}}>{children}</div>;
};
