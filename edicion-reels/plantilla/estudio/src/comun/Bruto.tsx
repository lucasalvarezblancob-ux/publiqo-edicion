// Un bruto dentro de un vídeo. Úsalo SIEMPRE en vez de <Video> para los brutos de cámara.
//   · Render normal y Studio: enseña el proxy (copia de trabajo para montar; su color no es el que se entrega).
//   · REMOTION_SOLO_CAPA=1 (pasada de herramientas/capa_hdr.sh): no pinta nada y escribe por la consola, en cada fotograma,
//     qué fotograma del proxy tocaba y dónde caían sus tres esquinas. Con eso herramientas/montar_hdr.py coge la imagen del
//     BRUTO (HDR, sin convertir) y la coloca igual; Remotion solo aporta lo que va encima (textos, subtítulos, sombras).
// En modo capa no puede haber nada opaco DEBAJO de un bruto (fondo negro, etc.): taparía la imagen. Usa fondoCapa().
// No admite filtros CSS ni máscaras sobre el bruto (el color del bruto no se toca; un recorte se hace con la caja).
// Fotograma congelado: <Bruto … trimBefore={n} fijo />, NUNCA <Freeze> alrededor de <Bruto>. <Freeze> congela también el
// reloj con el que se escribe el plan, y todos los fotogramas del congelado quedarían apuntados al primero (2026-12-13, sushihe).
import { Video } from "@remotion/media";
import React, { useLayoutEffect, useRef } from "react";
import { continueRender, delayRender, Freeze, Internals, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

export const SOLO_CAPA = process.env.REMOTION_SOLO_CAPA === "1";
export const fondoCapa = (color = "black") => (SOLO_CAPA ? "transparent" : color);

type Props = {
  src: string; // ruta dentro de public/, p. ej. "mi-video/a.mp4" (proxy hecho con herramientas/proxy.sh)
  trimBefore?: number; // fotogramas del proxy que se saltan al empezar
  playbackRate?: number;
  fijo?: boolean; // imagen congelada en el fotograma trimBefore del proxy
  style?: React.CSSProperties;
};

const Marca: React.FC<Props> = ({ src, trimBefore = 0, playbackRate: ritmo = 1, fijo, style }) => {
  const playbackRate = fijo ? 0 : ritmo;
  const frame = useCurrentFrame(); // dentro de su secuencia
  const abs = Internals.useTimelinePosition(); // del vídeo entero
  const { width: w, height: h } = useVideoConfig();
  const ref = useRef<HTMLDivElement>(null);
  useLayoutEffect(() => {
    const el = ref.current;
    if (!el || frame < 0) return;
    // Al abrir cada pestaña del render la página aún no tiene tamaño: se espera a que lo tenga antes de medir.
    const espera = delayRender("plan HDR: medir el bruto");
    let intentos = 0;
    const medir = () => {
      let o = 1;
      for (let p: HTMLElement | null = el; p; p = p.parentElement) {
        const cs = getComputedStyle(p);
        if (cs.display === "none" || cs.visibility === "hidden") o = 0;
        o *= parseFloat(cs.opacity);
      }
      const q: number[] = [];
      el.querySelectorAll("i").forEach((m) => {
        const r = m.getBoundingClientRect();
        q.push(+r.left.toFixed(3), +r.top.toFixed(3));
      });
      const listo = Math.abs(q[2] - q[0]) + Math.abs(q[3] - q[1]) > 1 && Math.abs(q[1]) < 100000;
      if (!listo && o >= 0.002 && intentos++ < 120) return void requestAnimationFrame(medir);
      if (listo && o >= 0.002) console.log("PLANHDR " + JSON.stringify({ f: abs, src, n: +(trimBefore + frame * playbackRate).toFixed(3), q, o: +o.toFixed(4), w, h }));
      continueRender(espera);
    };
    medir();
  }, [abs, frame, src, trimBefore, playbackRate, w, h]);
  const p: React.CSSProperties = { position: "absolute", width: 0, height: 0 };
  return (
    <div ref={ref} style={{ position: "relative", width: "100%", height: "100%", ...style }}>
      <i style={{ ...p, left: 0, top: 0 }} />
      <i style={{ ...p, left: "100%", top: 0 }} />
      <i style={{ ...p, left: 0, top: "100%" }} />
    </div>
  );
};

export const Bruto: React.FC<Props> = (props) => {
  if (SOLO_CAPA) return <Marca {...props} />;
  const { src, trimBefore = 0, playbackRate = 1, fijo, style } = props;
  const video = <Video src={staticFile(src)} trimBefore={trimBefore} playbackRate={playbackRate} muted style={{ width: "100%", height: "100%", objectFit: "cover", ...style }} />;
  return fijo ? <Freeze frame={0}>{video}</Freeze> : video; // frame 0 de su secuencia = fotograma trimBefore del proxy
};
