// The upload thumbnails (config/thumbnails.json; decisions 43), on their own entry point so the release renders'
// bundle (src/index.ts, set in remotion.config.ts) never includes them. Render one with:
// npx remotion still remotion/src/thumbs/index.ts Thumb-<id> renders/thumbnails/thumb_<id>.png
import {registerRoot} from 'remotion';
import {ThumbRoot} from './ThumbRoot';

registerRoot(ThumbRoot);
