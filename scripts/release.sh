#!/usr/bin/env bash
# The v1.0 release (human interventions 37: "prepare the release in the same vein as the other songs"; decisions 50),
# the way the series' earlier videos made theirs (Effective Immediately's and Ration Your RAM's scripts/release.sh):
# the upload files with their captions and thumbnails, and the production archive git doesn't hold, in tars under
# GitHub's 2 GiB per-asset limit. Staged in release/ (git-ignored; the videos hard-linked), then a GitHub release of
# this repository with docs/release_notes.md.
#
#   not-immediate-and-widespread_1440p.mp4          the main video, the YouTube upload file (renders/final/, rc2)
#   not-immediate-and-widespread_short_<name>.mp4   the three Shorts, 1080x1920 (renders/final/; "migrate" is rc2,
#                                                   the others rc1), and their .en.srt captions (subtitles/)
#   not-immediate-and-widespread.en.srt             the main video's captions (subtitles/sitting-on-it.en.srt)
#   not-immediate-and-widespread_thumbnail_<id>.png the nine thumbnail options (renders/thumbnails/), A-H and E2
#   inputs-suno.tar  Suno's audio, none of which can be regenerated: the take and its instrumental cover as
#                    downloaded and as the human post-filtered them (audio/song), and the take's eleven Suno Studio
#                    stems (audio/stems/suno)
#   inputs-mix.tar   the human's mix (audio/mix) and two of its three stems (audio/stems/human): the music and the
#                    Stage Manager's voice
#   takes.tar        every generated still, clip, cutout and composite, used or not (assets/gen)
#   SHA256SUMS       for every file above; the files inside the tars are in MANIFEST.sha256
# Left out: the mix's third stem, SFX.aif, which carries the two Pixabay sound effects (LICENSE-media.md: they're
# part of the mix and not offered on their own); the cited pages' raw dumps and the four lattice papers
# (docs/sources/*.html, docs/sources/anthropic_lattice_papers/), the publishers' and Anthropic's, whose visible text
# is in git and whose addresses are in docs/sources/index.json; the listening clips (audio/check), cut from the song
# with the logged ffmpeg commands; the release candidates the uploads replaced (rc1 of the main video and the
# "migrate" Short), the drafts, tests and patch stretches (renders/), the rejected renders (archive/) and the staged
# copies (remotion/public/gen/), which regenerate from the logged commands; and the Claude Code session transcript.
#
# Usage: scripts/release.sh [--create]   (stages release/; --create also creates the release v1.0 with gh, as a
#                                          draft: the human publishes it once the repository is public)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
TAG=v1.0
R=release
P=not-immediate-and-widespread
SHORTS=(widespread telephone migrate)  # METADATA.md's order
declare -A RC=([widespread]=rc1 [telephone]=rc1 [migrate]=rc2)
THUMBS=(A B C D E E2 F G H)  # METADATA.md's table
mkdir -p "$R"
rm -f "$R"/*.mp4 "$R"/*.srt "$R"/*.png "$R"/*.tar "$R"/SHA256SUMS
FILES=("${P}_1440p.mp4")
ln "renders/final/${P}_1440p_rc2.mp4" "$R/${P}_1440p.mp4"
for s in "${SHORTS[@]}"; do
  ln "renders/final/${P}_short_${s}_${RC[$s]}.mp4" "$R/${P}_short_$s.mp4"
  FILES+=("${P}_short_$s.mp4")
done
cp subtitles/sitting-on-it.en.srt "$R/$P.en.srt"
FILES+=("$P.en.srt")
for s in "${SHORTS[@]}"; do
  cp "subtitles/sitting-on-it_short_$s.en.srt" "$R/${P}_short_$s.en.srt"
  FILES+=("${P}_short_$s.en.srt")
done
for t in "${THUMBS[@]}"; do
  cp "renders/thumbnails/thumb_$t.png" "$R/${P}_thumbnail_$t.png"
  FILES+=("${P}_thumbnail_$t.png")
done
# Sorted, without the local user and group, so the same files give the same tar.
TAR=(tar --sort=name --owner=0 --group=0 --numeric-owner)
"${TAR[@]}" -cf "$R/inputs-suno.tar" audio/song audio/stems/suno
"${TAR[@]}" -cf "$R/inputs-mix.tar" audio/mix "audio/stems/human/AI SLOP.aif" audio/stems/human/Voiceover.aif
"${TAR[@]}" -cf "$R/takes.tar" assets/gen
FILES+=(inputs-suno.tar inputs-mix.tar takes.tar)
(cd "$R" && sha256sum "${FILES[@]}" > SHA256SUMS)
for f in "${FILES[@]}" SHA256SUMS; do
  (( $(stat -c %s "$R/$f") < 2147483648 )) || { echo "$f is over 2 GiB" >&2; exit 1; }
done
# every file in the tars as the manifest lists it, and nothing left out by mistake
tar -tf "$R/inputs-mix.tar" | grep -q 'SFX' && { echo "inputs-mix.tar holds the SFX stem" >&2; exit 1; }
for t in inputs-suno inputs-mix takes; do
  tar -tf "$R/$t.tar" | grep -v '/$' | while IFS= read -r f; do
    grep -qF "  $f" MANIFEST.sha256 || { echo "$f: not in MANIFEST.sha256" >&2; exit 1; }
  done
done
# and the manifest still matching them, the videos and the thumbnails
(grep -F -e "  audio/song/" -e "  audio/stems/" -e "  audio/mix/" -e "  assets/gen/" -e "  renders/final/${P}_" \
  -e "  renders/thumbnails/" MANIFEST.sha256 | sha256sum -c --quiet) || { echo "MANIFEST.sha256 is stale" >&2; exit 1; }
ls -l "$R"
cat "$R/SHA256SUMS"
if [[ ${1:-} == --create ]]; then
  gh release create "$TAG" --draft --target main --title "(Not) Immediate and Widespread v1.0" \
    --notes-file docs/release_notes.md "${FILES[@]/#/$R/}" "$R/SHA256SUMS"
fi
