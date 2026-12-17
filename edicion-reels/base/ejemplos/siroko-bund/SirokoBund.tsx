// SIROKO · BUND BRICK — reel de Paid Media (colaboración pagada con SIROKO, contrato firmado; brief en
// colaboraciones/ciclismo-ropa/siroko/brief-reel.md). Hablando a cámara + planos de la chaqueta encima de lo que dice
// (b-roll pedido por Lucas en este vídeo: "planos de la chaqueta para que vayas poniendo en el vídeo a medida que voy hablando").
//
// Brutos (2026-12-10, exterior con sol): IMG_2031 hablando (con APUNTADOR fuera de plano) · IMG_2033/2034/2035 planos de
// la chaqueta · IMG_2036 corriendo (un plano, en "ni la noto cuando entreno", pedido por Lucas el 10-12 aunque el brief
// pide Gym & Training sin running: avisado). Planos de la chaqueta con su propia LUT medida: chaqueta-pantalla.cube.
// Brutos: bruto terminado/2026-12-10_siroko-bund-brick_01…05-*.MOV (antes IMG_2031/2033/2035/2036/2034).
// Proxies 4K con proxy.sh → *-base.mp4 → LUT de escena exterior-pantalla.cube (medida en QuickTime bruto vs proxy en
// 6/65/125 s de IMG_2031, validada en 20 s: piel ±2, sat +0,002) → hablando.mp4 / bNNNN.mp4. Colores del bruto, sin etalonar.
// Voz: Scribe diarizado (speaker_1 = Lucas) → tomas.json (bordes fijos medidos en la voz aislada a 10 ms) → montar_tomas.py
// → montaje.json. Audio: el ORIGINAL del bruto (voz-natural.wav = highpass 80 + ganancia fija +12,4 dB + limitador −1,9 dBFS solo
// en los picos del gancho; mezcla final −14 LUFS). La voz aislada (voz.wav) se descartó: Lucas, "has aislado el sonido, no me
// gusta, deja el volumen natural". El apuntador no se oye porque cada corte cae en silencio (medido en el original).
// verificar_hablante.py: 10/10 frases de Lucas (boca), 0 sospechosas.
// Sin música (Lucas no la ha pedido; el brief solo exige que, si la hay, sea libre de derechos).
import { Audio, Video } from "@remotion/media";
import React from "react";
import { AbsoluteFill, Composition, Easing, interpolate, Sequence, Series, staticFile, useCurrentFrame } from "remotion";
import { Bloque, CamaraVirtual, Encuadre, Sfx, TextoBloques } from "../../comun/hablando";
import { Subtitulos } from "../../comun/Subtitulos";
import { Rotulo } from "../../comun/Rotulos";
import * as ZONAS from "../../comun/zonas";
import montaje from "./montaje.json";

const S = "siroko-bund";
const FPS = 30;
const VOZ = staticFile(`${S}/voz-natural.wav`); // sonido NATURAL del bruto (Lucas: "has aislado el sonido, no me gusta")
const HABLANDO = staticFile(`${S}/hablando.mp4`);

type Tramo = { desde: number; hasta: number; inicio_edit: number; nota: string };
const TRAMOS = (montaje.tramos as Tramo[]).map((t) => ({ ...t, f0: Math.round(t.inicio_edit * FPS), fb: Math.round(t.desde * FPS) }));
const DUR = Math.round(montaje.duracion * FPS);
const durTramo = (i: number) => (i < TRAMOS.length - 1 ? TRAMOS[i + 1].f0 : DUR) - TRAMOS[i].f0;

// ------------------------------------------------------------------ planos de la chaqueta (frames del edit; `en` = segundo del bruto)
type Plano = { desde: number; hasta: number; clip: "b2033" | "b2034" | "b2035" | "b2036"; en: number; que: string; brillo?: number };
const s = (x: number) => Math.round(x * FPS);
const PLANOS: Plano[] = [
  { desde: s(5.4), hasta: s(6.83), clip: "b2033", en: 20.95, que: "logo SIROKO + cremallera (la Bund Brick de Siroko)" },
  { desde: s(8.8), hasta: s(10.0), clip: "b2033", en: 56.2, que: "pecho con capucha (menos frío entrenando)" },
  { desde: s(12.56), hasta: s(14.67), clip: "b2035", en: 1.9, que: "sube la cremallera con la capucha (no te lo deja pasar)" },
  { desde: s(16.45), hasta: s(17.9), clip: "b2036", en: 7.0, que: "corriendo de perfil, cabeza entera (LUT exterior-pantalla: tiene cielo) (ni la noto cuando entreno) — pedido por Lucas aunque el brief diga sin running" },
  { desde: s(19.43), hasta: s(19.98), clip: "b2033", en: 100.2, que: "la mete en el bolsillo" },
  { desde: s(19.98), hasta: s(20.55), clip: "b2033", en: 108.0, que: "la pliega" },
  { desde: s(20.55), hasta: s(21.13), clip: "b2033", en: 137.0, que: "cierra el paquete" },
  { desde: s(21.13), hasta: s(21.67), clip: "b2033", en: 139.2, que: "paquete con el logo (y listo)" },
  { desde: s(22.36), hasta: s(23.16), clip: "b2033", en: 60.2, que: "plano abierto con capucha, cara entera, sube la cremallera hasta la barbilla (se agradecen) — Lucas: cerrando la cremallera" },
  { desde: s(23.16), hasta: s(24.26), clip: "b2035", en: 9.45, que: "logo SIROKO de cerca (reflectantes)" },
  { desde: s(24.26), hasta: s(25.43), clip: "b2034", en: 96.0, que: "ajusta la capucha (detalles)" },
  { desde: s(25.43), hasta: s(26.95), clip: "b2034", en: 67.45, que: "con capucha, cara entera, sube la cremallera (y encima es preciosa) — Lucas: cerrando la cremallera" },
  { desde: s(26.95), hasta: s(28.05), clip: "b2034", en: 84.0, que: "con capucha, cremallera subida (preciosa)" },
  { desde: s(28.05), hasta: s(29.23), clip: "b2033", en: 52.0, que: "solo la chaqueta al sol: torso, logo y cremallera (este rojo queda de lujo; Lucas: el de media cara no)" },
];

const PlanoChaqueta: React.FC<{ p: Plano }> = ({ p }) => {
  const frame = useCurrentFrame(); // dentro de la Sequence: 0 = inicio del plano
  const d = p.hasta - p.desde;
  const z = interpolate(frame, [0, d], [1.0, 1.05]); // empuje lento para que no quede quieto
  return (
    <AbsoluteFill style={{ transform: `scale(${z})`, filter: p.brillo ? `brightness(${p.brillo})` : undefined }}>
      <Video src={staticFile(`${S}/${p.clip}.mp4`)} trimBefore={Math.round(p.en * FPS)} muted style={{ width: "100%", height: "100%" }} />
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ cámara del presentador (cara en ~(580,660) del proxy)
const C = { cx: 580, cy: 660 };
const INI_FRASE = [s(6.83), s(10.0), s(14.67), s(17.9), s(21.67), s(25.43), s(29.23)];
const ENCUADRES: Encuadre[] = [
  { desde: 0, escala: 1.0, cx: 580, cy: -140 },
  // zoom de entrada. Centro muy por encima de la cara: la cabeza BAJA (ojos a y ≈ 730, en su franja 620–900) y deja sitio
  // al gancho dentro de la zona segura (2026-12-17; antes cy 520 y el gancho subido a y 0,15, en la cabecera de Instagram)
  { desde: 2, escala: 1.2, suave: 27, empuje: 0.01, cx: 580, cy: -140 },
  ...INI_FRASE.map((f, k) => ({ desde: f, escala: k % 2 ? 1.14 : 1.06, empuje: 0.03, ...C })),
  { desde: s(31.75) - 10, escala: 1.24, suave: 10, empuje: 0.008, cx: 580, cy: 300 }, // golpe en "LUCAS10" (centro alto: la cabeza baja y el código cabe encima, dentro de la zona segura)
].sort((a, b) => a.desde - b.desde);

// ------------------------------------------------------------------ gancho (palabra a palabra en su frame) + nombre del producto
const P = (texto: string, desde: number, estilo: Bloque["palabras"][number]["estilo"] = "relleno", salto = false) => ({ texto, desde, estilo, salto });
const FIN_GANCHO = s(6.83);
const GANCHO_Y = ZONAS.GANCHO.centro; // zonas seguras (2026-12-17): centro en y ≈ 0,22, nunca por encima de y 240 (antes 0,15: se metía en la cabecera)
// Corrección de Lucas (2026-12-17): arriba SOLO lo importante. Lo demás que dice («si eres de los que entrena», «como yo y
// tienes mucho», «acabo de encontrarte», «la») va como subtítulo normal, palabra a palabra, en el sitio de los subtítulos.
// Cada destacado se queda hasta que entra el siguiente (si se fuera al acabar su frase, «fuera» duraría 0,26 s).
const GANCHO: Bloque[] = [
  { desde: s(0.83), hasta: s(3.11), y: GANCHO_Y, palabras: [P("EN INVIERNO", s(0.83), "fuerte"), P("fuera", s(1.45), "remate", true)] },
  { desde: s(3.11), hasta: s(4.61), y: GANCHO_Y, palabras: [P("FRÍO", s(3.11), "fuerte")] },
  { desde: s(4.61), hasta: s(5.58), y: GANCHO_Y, palabras: [P("LA SOLUCIÓN", s(4.61), "fuerte")] },
  { desde: s(5.58), hasta: FIN_GANCHO, y: GANCHO_Y, palabras: [P("BUND BRICK", s(5.58), "fuerte"), P("de Siroko", s(6.24), "remate", true)] },
];
// palabras dichas que ya salen arriba (su posición en montaje.palabras): no se repiten como subtítulo
const ARRIBA = new Set([6, 7, 8, 14, 18, 19, 21, 22, 23]); // en invierno fuera · frío · la solución · Bund Brick de Siroko
const ENTRA_ARRIBA = [6, 14, 18, 21]; // al entrar un destacado, el subtítulo anterior se va

// degradado oscuro arriba (cielo muy claro) mientras hay texto arriba
const Sombra: React.FC<{ tramos: [number, number][] }> = ({ tramos }) => {
  const frame = useCurrentFrame();
  const o = Math.max(0, ...tramos.map(([a, b]) => interpolate(frame, [a, a + 6, b - 6, b], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })));
  return o ? <AbsoluteFill style={{ opacity: o, background: "linear-gradient(180deg, rgba(0,0,0,0.6) 0%, rgba(0,0,0,0.42) 20%, rgba(0,0,0,0) 34%)" }} /> : null;
};

// ------------------------------------------------------------------ código de descuento (arriba, encima de la cabeza, hasta el final)
const EN_CODIGO = s(31.39); // "código"
const Codigo: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < EN_CODIGO) return null;
  const e = interpolate(frame, [EN_CODIGO, EN_CODIGO + 8], [0.4, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.back(2.6)) });
  const o = interpolate(frame, [EN_CODIGO, EN_CODIGO + 3], [0, 1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: ZONAS.ZONA.y0 + 10, opacity: o }}>
      <div style={{ transform: `scale(${e})` }}>
        <Rotulo arriba="código de descuento" texto="LUCAS10" size={132} />
      </div>
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ subtítulos (después del gancho)
const ARREGLOS: Record<string, string> = { Windbreak: "Bund Brick" };
const MAYUS = /^(siroko|lucas10)\.?$/i;
const PALABRAS = (montaje.palabras as { w: string; start: number; end: number }[]).map((p) => ({ ...p, w: ARREGLOS[p.w] ?? p.w, mayus: MAYUS.test(p.w) }));
const CLAVES = /^(siroko|frío|viento|ligera|transpira|bolsillo|listo|reflectantes|noche|preciosa|rojo|navidad|lucas10)$/i;

export const SirokoBund: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      {/* presentador: colores del bruto (LUT de pantalla medida), sin etalonar */}
      <CamaraVirtual encuadres={ENCUADRES}>
        <Series>
          {TRAMOS.map((t, i) => (
            <Series.Sequence key={i} name={t.nota.slice(0, 40)} durationInFrames={durTramo(i)} premountFor={FPS}>
              <Video src={HABLANDO} trimBefore={t.fb} muted style={{ width: "100%", height: "100%" }} />
              <Audio src={VOZ} trimBefore={t.fb} />
            </Series.Sequence>
          ))}
        </Series>
      </CamaraVirtual>
      {/* planos de la chaqueta encima, con la voz de Lucas debajo */}
      {PLANOS.map((p) => (
        <Sequence key={`${p.clip}-${p.en}`} from={p.desde} durationInFrames={p.hasta - p.desde} premountFor={FPS} name={p.que}>
          <PlanoChaqueta p={p} />
        </Sequence>
      ))}
      <Sombra tramos={[[s(0.83) - 6, FIN_GANCHO], [EN_CODIGO, DUR + 6]]} />
      <TextoBloques bloques={GANCHO} pop escala={0.8} interlinea={14} />
      <Subtitulos palabras={PALABRAS.filter((_, i) => !ARRIBA.has(i))} offset={0} claves={CLAVES} maxHueco={0.6} top={1180} cortes={ENTRA_ARRIBA.map((i) => PALABRAS[i].start)} />
      <Codigo />
      {/* sonido con moderación: entrada, nombre del producto, código */}
      <Sfx en={0} src="impact-bass-2.mp3" volumen={0.1} />
      <Sfx en={1} src="whoosh-short.mp3" volumen={0.22} />
      <Sfx en={s(5.4)} src="whoosh-short.mp3" volumen={0.35} />
      <Sfx en={s(5.58)} src="sparkle.mp3" volumen={0.2} />
      <Sfx en={EN_CODIGO} src="pop.mp3" volumen={0.45} />
    </AbsoluteFill>
  );
};

export const SirokoBundComp = () => <Composition id="SirokoBund" component={SirokoBund} durationInFrames={DUR} fps={FPS} width={1080} height={1920} />;
