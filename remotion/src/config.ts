// Shared settings: the frame and the look (config/look.json), the seed, the timing map, the edit and the surtitles.
import look from '../../config/look.json';
import seeds from '../../config/seeds.json';
import tmap from '../../timing/map.json';
import endcards from '../../config/endcards.json';
import edit from '../../config/edit.json';
import surtitles from '../../config/surtitles.json';

export const LOOK = look as any;
export const MAP = tmap as any;
export const EDIT = edit as any;
export const CARDS = (surtitles as any).cards as any[];
export const W = LOOK.frame.width as number;
export const H = LOOK.frame.height as number;
export const FPS = LOOK.frame.fps as number;
export const SEED = (seeds as any).main as number;
/** Plate pixels to frame pixels. */
export const PS = W / LOOK.plate.width;
export const sec = (s: number) => Math.round(s * FPS);
/** Song time 0 sits where the song starts in the human's mix (config/look.json 'audio'), on the nearest frame: the
 * pre-roll is the Stage Manager's announcement. */
export const PRE_F = sec(LOOK.audio.song_at_s);
/** The staged mix is delayed by this much (under a frame), so the song's start lands on PRE_F exactly
 * (scripts/stage_public.py works it out the same way). */
export const MIX_PAD_S = PRE_F / FPS - LOOK.audio.song_at_s;
/** A time on the mix's own clock (the human's session: the announcement's words) to composition seconds. */
export const mixToVideoS = (s: number) => s + MIX_PAD_S;
export const END_S = LOOK.scene_fade.to_s as number;
/** The end cards (components/EndCards.tsx) start after the scene's fade and its tail. */
export const ENDCARDS_FROM_F = PRE_F + sec(END_S) + sec(EDIT.tail_s);
export const ENDCARDS_F = sec((endcards as any).lead_in_s + (endcards as any).cards.reduce((s: number, c: any) => s + c.dur_s, 0));
export const TOTAL_F = ENDCARDS_FROM_F + ENDCARDS_F;
export const songS = (frame: number) => (frame - PRE_F) / FPS;
export const LINES: Record<string, any> = Object.fromEntries(MAP.lines.map((l: any) => [l.key, l]));
export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
