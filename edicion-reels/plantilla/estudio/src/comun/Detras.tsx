// Texto (o lo que sea) DETRÁS de la persona de un bruto. Va dentro de la misma caja que el <Bruto>, encima de él:
//   <Bruto src="slug/a.mp4" trimBefore={n0} />
//   <Detras mascaras="slug/detras/a" trimBefore={n0}> …texto… </Detras>
// Las máscaras las hace herramientas/mascara_persona.py (un PNG por fotograma del proxy: opaco donde NO hay persona).
// No se recorta ni se pega a la persona: al texto se le hace el hueco de su silueta, y por el hueco se ve el bruto tal
// cual. Por eso vale igual en el montaje HDR (capa_hdr.sh): la persona es siempre la imagen del bruto, sin tocar.
import React, { useLayoutEffect } from "react";
import { cancelRender, continueRender, delayRender, staticFile, useCurrentFrame } from "remotion";

export const Detras: React.FC<{ mascaras: string; trimBefore?: number; style?: React.CSSProperties; children: React.ReactNode }> = ({ mascaras, trimBefore = 0, style, children }) => {
  const n = trimBefore + useCurrentFrame();
  const url = staticFile(`${mascaras}/m${String(n).padStart(5, "0")}.png`);
  // El fotograma no se da por pintado hasta que la máscara está cargada y decodificada (si no, sale sin hueco).
  useLayoutEffect(() => {
    const espera = delayRender("máscara de la persona " + url);
    let hecho = false;
    const fin = () => {
      if (!hecho) { hecho = true; continueRender(espera); }
    };
    const im = new Image();
    im.onload = () => im.decode().catch(() => undefined).then(() => requestAnimationFrame(() => requestAnimationFrame(fin)));
    im.onerror = () => cancelRender(new Error("falta la máscara " + url + " (herramientas/mascara_persona.py)"));
    im.src = url;
    return fin;
  }, [url]);
  const m = `url("${url}")`;
  return (
    <div style={{ position: "absolute", inset: 0, overflow: "hidden", WebkitMaskImage: m, maskImage: m, WebkitMaskSize: "100% 100%", maskSize: "100% 100%", WebkitMaskRepeat: "no-repeat", maskRepeat: "no-repeat", ...style }}>
      {children}
    </div>
  );
};
