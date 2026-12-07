// After Press Create's Fonts.tsx (same author, MIT): load the faces, hold the render. Sources: public/fonts/SOURCES.md.
import React, {useEffect, useState} from 'react';
import {continueRender, delayRender, staticFile} from 'remotion';

const FACES: [string, string, string][] = [
  ['Old Standard TT', 'fonts/OldStandard-Regular.ttf', '400'],
  ['Old Standard TT', 'fonts/OldStandard-Bold.ttf', '700'],
  ['Noto Sans Symbols 2', 'fonts/NotoSansSymbols2-Regular.ttf', '400'],
];

export const Fonts: React.FC = () => {
  const [handle] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all(FACES.map(([family, file, weight]) => new FontFace(family, `url(${staticFile(file)})`, {weight}).load()
      .then((f) => document.fonts.add(f))))
      .then(() => continueRender(handle)).catch((e) => { console.error(e); continueRender(handle); });
  }, [handle]);
  return null;
};
