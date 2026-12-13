/**
 * Note: When using the Node.JS APIs, the config file
 * doesn't apply. Instead, pass options directly to the APIs.
 *
 * All configuration options: https://remotion.dev/docs/config
 */

import { Config } from "@remotion/cli/config";

Config.setRspack(true);
// Color y calidad (2026-11-01): fotogramas PNG (JPEG 80 metía artefactos), matriz y etiquetas bt709 como los proxies
// (por defecto Remotion codifica bt601 sin etiquetar + curva sRGB → QuickTime/iPhone lo muestran con otro color).
Config.setVideoImageFormat("png");
Config.setColorSpace("bt709");
// SOLO_AUDIO=1: pasada de solo audio de herramientas/render_por_tramos.sh (el códec wav no admite CRF).
// SIN_CRF=1 (lo pone render_por_tramos.sh cuando la salida es .mov): render en ProRes, que tampoco admite CRF (2026-12-13:
// el render definitivo sale en ProRes para que x264 no aplaste los degradados; preferencias → COLOR, subject6).
if (!process.env.SOLO_AUDIO && !process.env.SIN_CRF) Config.setCrf(15);
Config.setOverwriteOutput(true);
Config.setDefaultPremountInSeconds(2);
