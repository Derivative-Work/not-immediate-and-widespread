// The lyric as it reads on the bedsheet (decisions 24): config/captions.json's lines, timed on the map, one slide per
// sung line, as a house's surtitle operator cues them.
import captions from '../../config/captions.json';
import {LINES, LOOK} from './config';

export const CAPTIONS = captions as unknown as {sections: Record<string, string>; lines: Record<string, string>;
  times?: Record<string, [number, number]>};

/** A line's sung span: the map's, or captions.json 'times' where someone else delivers it (the human's Stage Manager). */
export const lineSpan = (key: string): {start: number; end: number} => {
  const t = CAPTIONS.times?.[key];
  return t ? {start: t[0], end: t[1]} : LINES[key];
};
export const LYRIC_KEYS = Object.keys(CAPTIONS.lines);
export const sectionOf = (key: string) => key.split('|')[0];

/** Keep a one- or two-letter word after an opening quote with the next word (no “a | significant threat”). */
export const tie = (s: string) => s.replace(/“(\S{1,2}) /g, '“$1 ');

/** Split a line in two at the break nearest its middle: punctuation first, then a space. */
export const split2 = (s: string): [string, string] => {
  if (s.length < 34) return [s, ''];
  const mid = s.length / 2;
  let best = -1;
  [/[,;:!—]\s?/g, /\s/g].some((re) => {
    let m: RegExpExecArray | null;
    while ((m = re.exec(s))) {
      const at = m.index + m[0].length;
      if (at > s.length * 0.3 && at < s.length * 0.72 && (best < 0 || Math.abs(at - mid) < Math.abs(best - mid))) best = at;
    }
    return best > 0;
  });
  return best > 0 ? [s.slice(0, best).trim(), s.slice(best).trim()] : [s, ''];
};

export type LyricWin = {key: string; text: string; start: number; end: number};

/** Each line's slide: up a little before it is sung ('lead_s'), held after it ('hold_s'), and changed for the next
 * line when that one is due sooner. */
export const lyricWindows = (): LyricWin[] => {
  const S = LOOK.surtitle;
  return LYRIC_KEYS.map((key, i) => {
    const l = lineSpan(key);
    const next = LYRIC_KEYS[i + 1] ? lineSpan(LYRIC_KEYS[i + 1]).start - S.lyric_lead_s : Infinity;
    return {key, text: CAPTIONS.lines[key], start: l.start - S.lyric_lead_s, end: Math.min(next, l.end + S.lyric_hold_s)};
  });
};
