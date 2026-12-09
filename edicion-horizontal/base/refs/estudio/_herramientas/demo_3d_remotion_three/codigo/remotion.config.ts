import { Config } from "@remotion/cli/config";

// En un Mac con Darwin 27 (Apple M5) el chrome-headless-shell 157 que descarga Remotion 4.0.539 NO dispara
// requestAnimationFrame: cualquier composición da timeout en "Waiting for root component to load".
// El headless shell 156 de Playwright sí funciona y usa la GPU (ANGLE Metal): pásalo con NAVEGADOR=<ruta al ejecutable>
// (~/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell).
if (process.env.NAVEGADOR) Config.setBrowserExecutable(process.env.NAVEGADOR);
Config.setChromiumOpenGlRenderer("angle");
Config.setRspack(true);
Config.setVideoImageFormat("jpeg");
Config.setJpegQuality(95);
Config.setConcurrency(3);
Config.setCodec("h264");
Config.setCrf(20);
Config.setPixelFormat("yuv420p");
Config.setColorSpace("bt709");
Config.setMuted(true);
Config.setDelayRenderTimeoutInMilliseconds(120000);
