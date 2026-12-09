// Uso: node render-still.mjs <composicion> <frame> <salida.png> [gl]
import { bundle } from "@remotion/bundler";
import { selectComposition, renderStill } from "@remotion/renderer";
import path from "node:path";
const [id, frame, out, gl = "angle"] = process.argv.slice(2);
const browserExecutable = process.env.NAVEGADOR || null;      // ver remotion.config.ts
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const chromiumOptions = { gl };
const onBrowserLog = (l) => { if (!/delayRender|Loading root/.test(l.text)) console.log(`[browser ${l.type}] ${l.text}`); };
const composition = await selectComposition({ serveUrl, id, chromiumOptions, browserExecutable, onBrowserLog });
for (const f of frame.split(",")) {
  const o = frame.includes(",") ? out.replace(/\.(png|jpe?g)$/, `_${f}.$1`) : out;
  const t0 = Date.now();
  await renderStill({ serveUrl, composition, frame: Number(f), output: o, chromiumOptions, browserExecutable, onBrowserLog, timeoutInMilliseconds: 120000, ...(o.endsWith(".png") ? { imageFormat: "png" } : { imageFormat: "jpeg", jpegQuality: 92 }) });
  console.log(`still ${f} -> ${o} (${Date.now() - t0} ms)`);
}
