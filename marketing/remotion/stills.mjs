import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
const B=process.env.CHROME_PATH || undefined; // set CHROME_PATH to a local Chrome/Chromium, or leave unset to let Remotion download one
const [id, ...frames] = process.argv.slice(2);
const serveUrl = await bundle({entryPoint: './src/index.ts'});
const comp = await selectComposition({serveUrl, id, browserExecutable: B});
for (const fr of frames) {
  await renderStill({composition: comp, serveUrl, frame: Number(fr), output: `../qa/${id[0].toLowerCase()}_${fr.padStart(3,'0')}.jpg`, imageFormat: 'jpeg', jpegQuality: 85, browserExecutable: B});
  console.log('ok', fr);
}
