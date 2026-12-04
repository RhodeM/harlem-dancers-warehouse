import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
const B=process.env.CHROME_PATH || undefined; // set CHROME_PATH to a local Chrome/Chromium, or leave unset to let Remotion download one
const serveUrl = await bundle({entryPoint: './src/index.ts'});
for (const [id,name] of [['Carousel1','Faye_Carousel_1'],['Carousel2','Faye_Carousel_2'],['Carousel3','Faye_Carousel_3'],['Carousel4','Faye_Carousel_4'],['GivingPost','Faye_Giving_Post']]) {
  const comp = await selectComposition({serveUrl, id, browserExecutable: B});
  await renderStill({composition: comp, serveUrl, frame: 0, output: `../masters/${name}.png`, imageFormat: 'png', browserExecutable: B});
  console.log('ok', name);
}
