import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
const B=process.env.CHROME_PATH || undefined; // set CHROME_PATH to a local Chrome/Chromium, or leave unset to let Remotion download one
const serveUrl = await bundle({entryPoint: './src/index.ts'});
for (const [id,name] of [['CleanPortrait','HDW_Social_Clean_Portrait_1080x1350'],['CleanStory','HDW_Social_Clean_Story_1080x1920'],['CleanLand','HDW_Social_Clean_Landscape_1920x1080']]) {
  const comp = await selectComposition({serveUrl, id, browserExecutable: B});
  await renderStill({composition: comp, serveUrl, frame: 0, output: `../out/${name}.png`, imageFormat: 'png', browserExecutable: B});
  console.log('ok', name);
}
