// ZONAS SEGURAS de un reel vertical (px de la composición 1080×1920). La interfaz de Instagram/TikTok tapa los bordes:
// arriba la cabecera, abajo el usuario y la descripción, a la derecha la columna de botones, y los lados se recortan.
// Medidas al píxel en dos vídeos que enseñan la plantilla y coinciden entre sí (cassie.schoonover DHlmz7kgmta y
// robertmckeaveney Dg6x99WzwX5; Lucas, 2026-12-17). Regla en base/preferencias.md → «Zonas seguras».
// Las mismas medidas están en herramientas/zonas_seguras.py (la comprobación): si cambias una, cambia la otra.
import React, { useLayoutEffect, useRef } from "react";
import { AbsoluteFill } from "remotion";

// Ningún texto ni gráfico fuera de esta caja (la imagen del vídeo sí ocupa toda la pantalla).
export const ZONA = { x0: 160, y0: 240, x1: 920, y1: 1590, ancho: 760, alto: 1350 } as const;
// Gancho de texto y rótulos de arriba: su sitio. El borde de arriba del texto nunca pasa de ZONA.y0.
export const GANCHO = { y0: 340, y1: 507, centro: 0.22 } as const; // centro = `y` de un Bloque de <TextoBloques>
// Línea de ojos de quien habla (encuadre con <CamaraVirtual>): nunca hacia y 415, queda demasiado arriba.
export const OJOS = { y0: 620, y1: 900 } as const;
// Subtítulos: franja válida y valor de serie de `top`. El texto nunca acaba por debajo de `tope`.
export const SUBS = { y0: 980, y1: 1365, top: 1180, tope: 1480 } as const;
// Imágenes, fotos, fichas y capturas: arriba (encima de la cabeza) o abajo (debajo de los subtítulos, que entonces
// suben a top ≈ 1010). Nunca en los lados.
export const IMAGEN_ARRIBA = { x0: 287, y0: 240, x1: 793, y1: 415 } as const;
export const IMAGEN_ABAJO = { x0: 287, y0: 1157, x1: 793, y1: 1483 } as const;

// Lo de dentro va en UNA línea y, si es más ancho que `ancho`, se encoge entero hasta caber: no salta de línea ni se
// sale (Lucas, 2026-12-17: «se debería de encoger… para que no salte a la línea, para que cumpla la safe zone»). Se
// mide el ancho real ya pintado, con la fuente cargada: si la fuente llega después, se vuelve a medir antes de pintar.
// Centrado en su caja; ocupa de alto lo que mide ya encogido.
export const Encoge: React.FC<{ ancho?: number; style?: React.CSSProperties; children: React.ReactNode }> = ({ ancho = ZONA.ancho, style, children }) => {
  const ref = useRef<HTMLDivElement>(null);
  useLayoutEffect(() => {
    const el = ref.current, caja = el?.parentElement;
    if (!el || !caja) return;
    const ajustar = () => {
      const w = el.offsetWidth, h = el.offsetHeight; // lo que mide sin encoger (el transform no cuenta)
      const k = w > ancho ? ancho / w : 1;
      el.style.transform = `scale(${k})`;
      caja.style.height = `${h * k}px`;
    };
    ajustar();
    const ro = new ResizeObserver(ajustar); // p. ej. cuando acaba de cargar la fuente: se ajusta antes de pintar
    ro.observe(el);
    return () => ro.disconnect();
  }, [ancho]);
  return (
    <div style={{ display: "flex", justifyContent: "center", ...style }}>
      <div ref={ref} style={{ flexShrink: 0, whiteSpace: "nowrap", transformOrigin: "50% 0" }}>{children}</div>
    </div>
  );
};

// Guía para el Studio y los stills: pinta la plantilla encima. Ponla la última en la composición mientras montas
// (`{GUIAS ? <ZonasSeguras /> : null}`) y quítala o apágala antes del render. No sale nunca en la capa HDR.
export const GUIAS = process.env.REMOTION_GUIAS === "1";
const caja = (c: { x0: number; y0: number; x1: number; y1: number }, color: string, letra: string) => (
  <div style={{ position: "absolute", left: c.x0, top: c.y0, width: c.x1 - c.x0, height: c.y1 - c.y0, border: `3px solid ${color}`, background: letra ? `${color}22` : undefined, color, fontFamily: "sans-serif", fontWeight: 700, fontSize: 30, paddingLeft: 8 }}>
    {letra}
  </div>
);
export const ZonasSeguras: React.FC = () => {
  if (process.env.REMOTION_SOLO_CAPA === "1") return null;
  const rojo = "rgba(230,0,0,0.38)";
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: ZONA.y0, background: rojo }} />
      <div style={{ position: "absolute", left: 0, top: ZONA.y1, width: 1080, height: 1920 - ZONA.y1, background: rojo }} />
      <div style={{ position: "absolute", left: 0, top: ZONA.y0, width: ZONA.x0, height: ZONA.alto, background: rojo }} />
      <div style={{ position: "absolute", left: ZONA.x1, top: ZONA.y0, width: 1080 - ZONA.x1, height: ZONA.alto, background: rojo }} />
      {caja(ZONA, "#3CDC3C", "")}
      {caja({ x0: 185, y0: GANCHO.y0, x1: 895, y1: GANCHO.y1 }, "#FFE600", "gancho")}
      {caja({ x0: ZONA.x0, y0: OJOS.y0, x1: ZONA.x1, y1: OJOS.y1 }, "#00C8FF", "ojos")}
      {caja({ x0: ZONA.x0, y0: SUBS.y0, x1: ZONA.x1, y1: SUBS.y1 }, "#FFE600", "subtítulos")}
      {caja(IMAGEN_ABAJO, "#FF78FF", "imagen")}
    </AbsoluteFill>
  );
};
