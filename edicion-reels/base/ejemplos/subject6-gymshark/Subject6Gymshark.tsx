// GYMSHARK · SUBJECT 6 (David Laid) — hablando a cámara, unboxing + prueba del outfit, con dos transiciones de outfit.
// Pedido de Lucas (2026-12-13): del 1.er bruto hasta "a ver qué tal quedan puestos" + se tira la ropa encima → corte justo
// en el salto → cae con el outfit nuevo; el final, del último bruto (la despedida). Aclaración suya: en "vamos a probárnoslo
// a ver qué tal queda" lanza la bolsa al aire → corte cuando le cae en la mano → ya tiene la ropa en la mano.
//
// Brutos (desde 2026-12-13 en `bruto terminado/2026-12-13_subject6-gymshark_01…04-*.MOV`; antes bruto/subject6/IMG_2268/2270/2271/2272;
// iPhone 4K 60 fps HDR, trípode, mismo cuarto):
//   IMG_2268 intro + "tenemos una compresiva…" + se tira la ropa a la cara y salta (proxies a2268 = 5–16 s, b2268 = 95–105 s)
//   IMG_2270 aterriza con el outfit nuevo + "Buah, sinceramente…" (c2270) · IMG_2271 cuello y pantalones (d2271)
//   IMG_2272 despedida (e2272)
// TRANSICIÓN 1 (bolsa → ropa): IMG_2268 hasta 13,000 (bolsa cayendo a la altura del pecho) → 97,333 (la ropa le cae en la mano).
// TRANSICIÓN 2 (salto): IMG_2268 hasta 101,767 (subiendo en el salto con la ropa en la cara) → IMG_2270 8,733 (misma altura,
// medida con la entrepierna fotograma a fotograma; aterriza en ~9,0).
// COLOR (v6, 2026-12-13, 5.ª corrección de Lucas: «la textura de la camiseta y el logo no se ven iguales», «¿no podemos
// trabajar con el bruto y ya está?»): el vídeo se entrega en HDR con la imagen sacada DIRECTAMENTE de los brutos, sin
// convertir el color. Los proxies (a2268… en public/, hechos con proxy.sh; a2268/b2268 son ventanas del mismo bruto:
// `INI=4.984 DUR=11 REDONDEO=near` e `INI=94.984 DUR=10 REDONDEO=near`) son solo la copia de trabajo para montar aquí.
// Entrega: herramientas/capa_hdr.sh Subject6Gymshark DIR estudio/src/videos/subject6-gymshark/entrada.ts →
// AF="volume=8.4dB,alimiter=limit=0.84:attack=1:release=60:level=false" herramientas/montar_hdr.py DIR → Edits (Color →
// HDR) → herramientas/sellar_hdr.py. De qué bruto sale cada proxy: public/subject6-gymshark/hdr/brutos.json (los proxies
// son anteriores al .json que ahora deja proxy.sh). Medido contra el bruto en pantalla (comprobar_hdr.py): diferencia
// media 0,011–0,015; camiseta 1,13 (bruto 1,12; el SDR anterior, 0,94). Historia de las versiones SDR (v1–v5): out/REGISTRO.md.
// Voz: el sonido NATURAL del bruto (voz-<proxy>.wav = highpass 80), ganancia fija y limitador de picos sobre el render.
// Montaje: tomas.json → montar_tomas.py por bruto → unir_montaje.py → montaje.json. Sin música (no la ha pedido).
import { Audio } from "@remotion/media";
import React from "react";
import { AbsoluteFill, Composition, interpolate, Series, spring, staticFile, useCurrentFrame } from "remotion";
import { Bruto, fondoCapa } from "../../comun/Bruto";
import { Detras } from "../../comun/Detras";
import { Bloque, CamaraVirtual, Encuadre, Sfx, SinCamara, TextoBloques } from "../../comun/hablando";
import { F_FUERTE, F_RELLENO } from "../../comun/marca";
import { Subtitulos } from "../../comun/Subtitulos";
import * as ZONAS from "../../comun/zonas";
import montaje from "./montaje.json";

const S = "subject6-gymshark";
const FPS = 30;
const MEZCLA = 0.7; // nada satura dentro del render; el volumen final va con ganancia fija + limitador sobre el mp4

type Tramo = { clip: string; proxy: string; ini: number; desde: number; hasta: number; inicio_edit: number; nota: string };
const TRAMOS = (montaje.tramos as Tramo[]).map((t) => ({ ...t, f0: Math.round(t.inicio_edit * FPS), fb: Math.round((t.desde - t.ini) * FPS) }));
const DUR = Math.round(montaje.duracion * FPS);
const durTramo = (i: number) => (i < TRAMOS.length - 1 ? TRAMOS[i + 1].f0 : DUR) - TRAMOS[i].f0;
const s = (x: number) => Math.round(x * FPS);

// palabras del montaje (tiempo del edit) y su frame
const PAL = montaje.palabras as { w: string; start: number; end: number }[];
const en = (w: string, n = 0) => {
  const l = PAL.filter((p) => p.w.toLowerCase().replace(/[.,]/g, "") === w);
  if (!l[n]) throw new Error(`palabra ${w} #${n} no está`);
  return s(l[n].start);
};
const CORTE_BOLSA = TRAMOS[1].f0; // transición 1
const CORTE_SALTO = TRAMOS[2].f0; // transición 2

// ------------------------------------------------------------------ cámara (cara en ~(540,640) en los cuatro brutos; pantalón ~1350)
const CARA = { cx: 540, cy: 640 };
const PANT = { cx: 540, cy: 1350 };
export const ENCUADRES: Encuadre[] = [
  { desde: 0, escala: 1.0, cx: 540, cy: 280 },
  // zoom de entrada. Centro muy por encima de la cara: la cabeza baja ~50 px y el gancho cabe encima DENTRO de la zona
  // segura (2026-12-17; antes cy 560 con el gancho subido a y 0,17). Sin comprobar con el bruto: se borró el 14-dic.
  { desde: 2, escala: 1.18, suave: 27, empuje: 0.01, cx: 540, cy: 280 },
  { desde: en("así"), escala: 1.1, empuje: 0.02, ...CARA },
  { desde: en("queda") + 4, escala: 1.0, suave: 8 }, // se abre para ver la bolsa en el aire (y casar la escala con la toma siguiente)
  { desde: en("tenemos"), escala: 1.08, suave: 12, empuje: 0.02, cx: 540, cy: 800 },
  { desde: en("vamos", 1), escala: 1.15, empuje: 0.02, ...CARA },
  { desde: en("puestos") + 6, escala: 1.0, suave: 6 }, // plano entero para tirarse la ropa y saltar
  { desde: CORTE_SALTO, escala: 1.0 }, // aterriza a la misma escala
  { desde: en("buah"), escala: 1.08, suave: 10, empuje: 0.02, ...CARA },
  { desde: en("pasada") - 24, escala: 1.24, suave: 24, ...CARA }, // zoom largo que aterriza en "pasada"
  { desde: en("o"), escala: 1.12, empuje: 0.025, cx: 540, cy: 860 }, // textura / formas: el pecho
  { desde: en("toda"), escala: 1.03, suave: 10, empuje: 0.015, cx: 540, cy: 860 },
  { desde: TRAMOS[3].f0, escala: 1.1, empuje: 0.02, cx: 540, cy: 820 }, // de espaldas
  { desde: TRAMOS[4].f0, escala: 1.3, suave: 10, cx: 540, cy: 700 }, // el cuello alto
  { desde: en("actualmente"), escala: 1.14, empuje: 0.02, cx: 540, cy: 700 },
  { desde: TRAMOS[5].f0, escala: 1.2, empuje: 0.02, ...CARA }, // puede que me equivoque
  { desde: TRAMOS[6].f0, escala: 1.0, empuje: 0.015, cx: 540, cy: 1100 }, // y en cuanto a los pantalones: cuerpo entero
  { desde: en("color"), escala: 1.15, suave: 14, empuje: 0.02, ...PANT },
  { desde: TRAMOS[7].f0, escala: 1.16, empuje: 0.015, ...PANT }, // con un montón de bolsillos
  { desde: TRAMOS[8].f0, escala: 1.08, empuje: 0.02, cx: 540, cy: 1200 }, // todos los logos
  { desde: TRAMOS[9].f0, escala: 1.15, suave: 10, ...PANT }, // completamente bordados (más zoom saca la cabeza por arriba)
  { desde: TRAMOS[10].f0, escala: 1.1, empuje: 0.015, cx: 540, cy: 1800 }, // acaban en puño en el tobillo: abajo
  { desde: TRAMOS[11].f0, escala: 1.0, empuje: 0.015, cx: 540, cy: 1100 }, // este bolsillo: se inclina a un lado, sin zoom (la cabeza se salía por arriba)
  { desde: en("o", 1), escala: 1.06, empuje: 0.02, cx: 540, cy: 900 },
  { desde: TRAMOS[12].f0, escala: 1.16, empuje: 0.02, ...CARA }, // mil cosas
  { desde: TRAMOS[13].f0, escala: 1.08, empuje: 0.025, ...CARA }, // despedida
  { desde: en("subject") - 10, escala: 1.2, suave: 10, empuje: 0.01, cx: 540, cy: 620 }, // golpe en "Subject 6"
  { desde: TRAMOS[14].f0, escala: 1.1, empuje: 0.02, ...CARA },
  { desde: TRAMOS[15].f0, escala: 1.16, empuje: 0.02, ...CARA },
].sort((a, b) => a.desde - b.desde);

// ------------------------------------------------------------------ gancho: lo que dice, palabra a palabra en su frame
const P = (texto: string, desde: number, estilo: Bloque["palabras"][number]["estilo"] = "relleno", salto = false) => ({ texto, desde, estilo, salto });
// Corrección de Lucas (2026-12-17): «el "me acaba de llegar" no debería salir arriba con el gancho de texto, debería salir
// normal como subtítulos»; y «el nuevo outfit de Gymshark por David Laid», que se salía de la zona segura, «se debería de
// encoger… para que no salte a la línea» (lo hace <TextoBloques> con <Encoge>). Centro en y 0,22 (zonas seguras).
export const FIN_GANCHO = en("así");
export const EN_GANCHO = en("el"); // hasta aquí, subtítulos normales («me acaba de llegar»)
export const GANCHO: Bloque[] = [
  {
    desde: 0, hasta: FIN_GANCHO, y: ZONAS.GANCHO.centro - 0.015, // la letra queda centrada en la franja del gancho (y 325–522)
    palabras: [P("EL NUEVO", en("el"), "fuerte"), P("OUTFIT", en("outfit"), "fuerte"),
      P("de Gymshark", en("de", 1), "remate", true), P("× David Laid", en("por"), "remate")],
  },
];

// degradado oscuro arriba (pared clara) mientras hay texto arriba
export const Sombra: React.FC<{ tramos: [number, number][] }> = ({ tramos }) => {
  const frame = useCurrentFrame();
  const o = Math.max(0, ...tramos.map(([a, b]) => interpolate(frame, [a, a + 6, b - 6, b], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })));
  return o ? <AbsoluteFill style={{ opacity: o, background: "linear-gradient(180deg, rgba(0,0,0,0.6) 0%, rgba(0,0,0,0.42) 20%, rgba(0,0,0,0) 34%)" }} /> : null;
};

// ------------------------------------------------------------------ nombre de la colección cuando lo dice: DETRÁS de él
// (2026-12-14, Lucas: «cuando digo la nueva colección Subject 6, aparezca detrás mío el Subject 6», como el ejemplo 1 de
// TextoDetras.tsx). Sustituye al rótulo amarillo de arriba. Se queda hasta el final, quieto en la pantalla (<SinCamara>)
// aunque la imagen corte y cambie de zoom. Máscaras: public/subject6-gymshark/detras/e2272 (404–547, 652–750, 1153–1240).
const EN_SUBJECT = en("subject");
const NEGRO = "#0e0e0e";
const ColeccionDetras: React.FC<{ f0: number; fb: number }> = ({ f0, fb }) => {
  const local = useCurrentFrame();
  const frame = f0 + local;
  if (local < 0 || frame < EN_SUBJECT) return null;
  const e = spring({ frame: frame - EN_SUBJECT, fps: FPS, config: { damping: 16, stiffness: 120 } });
  const r = interpolate(frame, [EN_SUBJECT + 10, EN_SUBJECT + 20], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <Detras mascaras={`${S}/detras/e2272`} trimBefore={fb}>
      <SinCamara encuadres={ENCUADRES} frame={frame}>
        <div style={{ position: "absolute", left: 0, right: 0, top: 398, textAlign: "center", fontFamily: F_RELLENO, fontWeight: 800, fontSize: 44, letterSpacing: 7, lineHeight: 1, color: NEGRO, whiteSpace: "nowrap", opacity: r, transform: `translateY(${(1 - r) * 16}px)` }}>GYMSHARK × DAVID LAID</div>
        <div style={{ position: "absolute", left: 0, right: 0, top: 462, textAlign: "center", fontFamily: F_FUERTE, color: NEGRO, lineHeight: 1, whiteSpace: "nowrap", fontSize: 246, opacity: Math.min(1, e * 1.5), transform: `translateY(${(1 - e) * 90}px)` }}>SUBJECT 6</div>
      </SinCamara>
    </Detras>
  );
};

// ------------------------------------------------------------------ destello corto en el cambio de outfit (el único del vídeo)
const Destello: React.FC<{ en: number }> = ({ en: f0 }) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [f0 - 1, f0, f0 + 4], [0, 0.75, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return o ? <AbsoluteFill style={{ backgroundColor: "white", opacity: o }} /> : null;
};

// ------------------------------------------------------------------ subtítulos (después del gancho)
const ARREGLOS: Record<string, string> = { "seis.": "6.", "bueno,": "Bueno," };
export const PALABRAS = PAL.map((p) => ({ ...p, w: ARREGLOS[p.w] ?? p.w }));
export const CLAVES = /^(outfit|guapísimos|pasada|textura|espalda|cuello|bolsillos|bordados|cremallera|subject|6|comentarios|tienda)$/i;

export const Subject6Gymshark: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: fondoCapa() }}>
      <CamaraVirtual encuadres={ENCUADRES}>
        <Series>
          {TRAMOS.map((t, i) => (
            <Series.Sequence key={i} name={`${t.clip} ${t.nota.slice(0, 40)}`} durationInFrames={durTramo(i)} premountFor={FPS}>
              <Bruto src={`${S}/${t.proxy}.mp4`} trimBefore={t.fb} />
              {i >= 13 ? <ColeccionDetras f0={t.f0} fb={t.fb} /> : null}
              <Audio src={staticFile(`${S}/voz-${t.proxy}.wav`)} trimBefore={t.fb} volume={MEZCLA * 0.71} />
            </Series.Sequence>
          ))}
        </Series>
      </CamaraVirtual>
      <Destello en={CORTE_SALTO} />
      <Sombra tramos={[[EN_GANCHO - 6, FIN_GANCHO]]} />
      <TextoBloques bloques={GANCHO} pop escala={0.75} interlinea={14} />
      <AbsoluteFill style={{ opacity: frame < EN_GANCHO || frame >= FIN_GANCHO ? 1 : 0 }}>
        <Subtitulos palabras={PALABRAS.filter((p) => p.start * FPS < EN_GANCHO - 1 || p.start * FPS >= FIN_GANCHO - 1)} offset={0} claves={CLAVES} maxHueco={0.35} top={1180} cortes={[CORTE_BOLSA / FPS, CORTE_SALTO / FPS]} />
      </AbsoluteFill>
      {/* sonido con moderación: entrada, título, las dos transiciones, nombre de la colección */}
      <Sfx en={0} src="impact-bass-2.mp3" volumen={0.1 * MEZCLA} />
      <Sfx en={1} src="whoosh-short.mp3" volumen={0.22 * MEZCLA} />
      <Sfx en={en("el")} src="sparkle.mp3" volumen={0.22 * MEZCLA} />
      <Sfx en={CORTE_BOLSA - 4} src="whoosh-short.mp3" volumen={0.3 * MEZCLA} />
      <Sfx en={CORTE_SALTO - 6} src="whoosh.mp3" volumen={0.35 * MEZCLA} />
      <Sfx en={EN_SUBJECT} src="sparkle.mp3" volumen={0.2 * MEZCLA} />
    </AbsoluteFill>
  );
};

export const Subject6GymsharkComp = () => <Composition id="Subject6Gymshark" component={Subject6Gymshark} durationInFrames={DUR} fps={FPS} width={1080} height={1920} />;
