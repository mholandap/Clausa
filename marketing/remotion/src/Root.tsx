import {Composition, staticFile} from 'remotion';
import {getVideoMetadata} from '@remotion/media-utils';
import {ReelSeguranca} from './ReelSeguranca';
export const Root = () => (
  <Composition id="ReelSeguranca" component={ReelSeguranca} width={1080} height={1920} fps={30}
    durationInFrames={30 * 68}
    calculateMetadata={async () => {
      const m = await getVideoMetadata(staticFile('base.mp4'));
      return {durationInFrames: Math.ceil(m.durationInSeconds * 30)};
    }} />
);
