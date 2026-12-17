// primera-salida-bici — vlog de la primera salida en bici de carretera de Lucas (12-12-2026, con Stefan), camino del IRONMAN 70.3.
// Pedido de Lucas (17-12): «un vídeo nuevo de mi primera salida en bicicleta, tienes algo de b-roll también y puedes quitar lo que no
//   te parezca importante, quiero que de fondo suene Highway to Hell… mira bien los planos para poner los mejores posibles del b-roll».
// Tipo: vlog hablado (voz real de Lucas y de Stefan, sonido natural del iPhone) + b-roll rodando. Mismo esquema que bici-nueva-trek.
// Brutos (iPhone 4K 60 fps HDR): bruto/bici/IMG_1182 (gancho) · 1183 (primera recta, selfie de Stefan) · 1184 (sensaciones, km 6,5) ·
//   1185 (gel + gracias a Trek) · 1186 (b-roll: lateral y de espaldas) · 1246 (km 34) · 1247 (ciclocomputador) · 1249 (b-roll: pinar) ·
//   1250 (veredicto de Stefan) · 1251 (cierre, 42 km). Proxies enteros en public/primera-salida-bici/<n>.mp4 (proxy.sh … 2160).
// COLOR: brutos HDR → se entrega en HDR con la imagen sacada de los brutos (capa_hdr.sh + montar_hdr.py); aquí <Bruto>, sin filtros.
// Voz y subtítulos: montar.py (tramos del bruto → voz.wav + montaje.json). Sin aislar: highpass 80 + ganancia fija por clip.
// Música: «Highway to Hell» (AC/DC) se pone en EDITS (canción comercial → biblioteca de Edits); el render sale solo con la voz y los SFX.
import { Audio } from "@remotion/media";
import React from "react";
import { AbsoluteFill, Composition, Easing, interpolate, Sequence, staticFile, useCurrentFrame } from "remotion";
import { Bruto, fondoCapa } from "../../comun/Bruto";
import { Detras } from "../../comun/Detras";
import { ACENTO, CREMA, F_FUERTE, F_RELLENO, Sfx } from "../../comun/hablando";
import { SUB_FONT } from "../../comun/marca";
import { Rotulo } from "../../comun/Rotulos";
import { Palabra, Subtitulos } from "../../comun/Subtitulos";
import { SUBS, ZONA } from "../../comun/zonas";
import cabeza from "./cabeza_1183.json";
import cabezaMatando from "./cabeza_1183_matando.json";
import montaje from "./montaje.json";

const S = "primera-salida-bici";
const FPS = 30;
const f = (s: number) => Math.round(s * FPS);
const MEZCLA = 0.7; // nada satura dentro del render; el volumen final va con ganancia fija + limitador al unir (montar_hdr.py AF=…)
const GAIN_VOZ = 0.71 * MEZCLA; // voz mono → +3 dB en el render estéreo

type Seg = { id: string; clip: string | null; a: number; b: number; t: number };
const M = montaje as { dur: number; segs: Seg[]; palabras: (Palabra & { seg: string })[] };
const SEGS = M.segs;
const seg = (id: string) => SEGS.find((s) => s.id === id)!;
const T = (id: string, off = 0) => seg(id).t + off;
const DUR = f(M.dur);

// ---------------------------------------------------------------- planos
// Cada plano dura hasta el siguiente. Sin `clip` = el propio tramo, sincronizado con su voz. Con `clip` = b-roll (su voz sigue en off).
type Plano = { seg: string; off?: number; subTop?: number; clip?: string; desde?: number; zoom?: number; origen?: string; entrada?: boolean; nota: string };
const SUB = SUBS.y1; // selfies: debajo de las caras, en lo más bajo de la franja de subtítulos (1365)
const SUB_DE_PIE = 1060; // Lucas de pie con la bici (1184): sobre el maillot; a 1420 el subtítulo le caía en la entrepierna
const CARA_1184 = "50% 20%", CARA_1185 = "46% 24%", CARA_1246 = "50% 44%";
const PLANOS: Plano[] = [
  { seg: "hook", entrada: true, origen: "60% 45%", nota: "Acompáñame en mi primera ruta en bici — ¡Vamos a matarlo! (selfie con Stefan)" },
  // ráfaga 1 (música): tres planos rodando
  { seg: "rafaga1", clip: "1186", desde: 8.4, nota: "b-roll: perfil rodando, bici entera (8,4–9,1 s: el tramo del lateral con menos reflejo del sol)" },
  { seg: "rafaga1", off: 0.733, clip: "1186", desde: 19.5, nota: "b-roll: de espaldas, sombra larga y paso de cebra" },
  { seg: "rafaga1", off: 1.467, clip: "1249", desde: 9.3, nota: "b-roll: tres cuartos junto al seto" },
  { seg: "recta", nota: "Bueno, primera recta (Stefan, selfie en marcha)" },
  { seg: "alma", nota: "Y ya no puedo con mi alma — Y ya está llorando" },
  { seg: "matando", zoom: 1.08, origen: "50% 40%", nota: "Me está matando. No aguanto ya (Lucas detrás)" },
  { seg: "sensaciones", subTop: SUB_DE_PIE, nota: "¿Qué tal? ¿Sensaciones? (Lucas parado con la bici)" },
  { seg: "seis", subTop: SUB_DE_PIE, zoom: 1.1, origen: CARA_1184, nota: "Llevamos seis y medio" },
  { seg: "ritmo", subTop: SUB_DE_PIE, nota: "Este hombre me ha llevado a ritmo bueno y madre mía" },
  { seg: "grupeta", subTop: SUB_DE_PIE, zoom: 1.06, origen: "50% 35%", nota: "ritmo oficial de grupeta (Stefan asoma)" },
  { seg: "grupeta", off: 1.6, clip: "1249", desde: 17.6, nota: "30, 32 por hora · b-roll: tres cuartos de cerca (limpio; los laterales de 1186 llevan una raya de reflejo)" },
  { seg: "amigos", subTop: SUB_DE_PIE, nota: "Tener amigos que crean tanto en ti…" },
  { seg: "malo", subTop: SUB_DE_PIE, zoom: 1.1, origen: CARA_1184, nota: "no sé si es bueno o es malo, ¿eh?" },
  { seg: "buenisimo", nota: "Buenísimo (Stefan se graba)" },
  { seg: "aprieta", nota: "Aprieta esa piernecita. Vamos, vamos… (Lucas de espaldas, sonido del plano)" },
  { seg: "lento", nota: "Va un poco lento, chicos, ¿eh? (de espaldas, más lejos)" },
  { seg: "gel", nota: "Me estoy metiendo un gel. Se me está medio subiendo el cuádriceps" },
  { seg: "mirad", zoom: 1.08, origen: CARA_1185, nota: "mirad," },
  { seg: "nave", nota: "esto es una nave espacial. Muchas gracias a Trek Barcelona Centre…" },
  { seg: "patitas", nota: "La bici es top. Lo que falla aquí son las patitas (Stefan gira la cámara a las piernas)" },
  { seg: "maquina", nota: "Será una máquina, dadle tiempo" },
  // ráfaga 2 (música): el pinar
  { seg: "rafaga2", clip: "1249", desde: 13.9, nota: "b-roll: tres cuartos pasando el badén pintado" },
  { seg: "rafaga2", off: 0.7, clip: "1249", desde: 6.0, nota: "b-roll: de espaldas junto al seto" },
  { seg: "rafaga2", off: 1.4, clip: "1249", desde: 21.0, nota: "b-roll: pinar" },
  { seg: "km34", nota: "Llevamos ya" },
  { seg: "km34", off: 0.47, clip: "1247", desde: 1.2, nota: "34 kilómetros · ciclocomputador (33,85 km)" },
  { seg: "encantando", zoom: 1.08, origen: CARA_1246, nota: "La verdad es que me está encantando este deporte…" },
  { seg: "tipo", nota: "de este tipo" },
  { seg: "escucha", nota: "ahora que no me escucha Lucas (Stefan, selfie en marcha)" },
  { seg: "escucha", off: 1.2, clip: "1249", desde: 2.0, nota: "que por primera vez va delante y en solitario · b-roll: de espaldas por la avenida de pinos" },
  { seg: "verdad", clip: "1249", desde: 10.6, nota: "la verdad que ha cumplido · b-roll: tres cuartos" },
  { seg: "aprobado", nota: "Así que le vamos a dar un aprobado, ¿vale? (Stefan)" },
  { seg: "acabado", nota: "Bueno, ya hemos acabado. Hemos hecho unos 42 kilómetros. ¿Cómo me has visto, Stefan?" },
  { seg: "primeravez", zoom: 1.1, origen: "62% 42%", nota: "para ser la primera vez," },
  { seg: "ironman", nota: "muy bien. Le he dado caña — a prepararse el medio Ironman. Chao" },
];
const EN = (p: Plano) => T(p.seg, p.off ?? 0);

const Toma: React.FC<{ p: Plano; s: Seg }> = ({ p, s }) => {
  const frame = useCurrentFrame();
  const clip = p.clip ?? s.clip!;
  const desde = p.desde ?? s.a + (p.off ?? 0);
  // entrada: zoom 1→1,12 con whoosh (primer plano del vídeo). Los b-roll van sin zoom: ya llevan el movimiento de la bici.
  const entrada = p.entrada ? interpolate(frame, [0, 20], [1, 1.12], { extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) }) : 1;
  return (
    <AbsoluteFill style={{ transform: `scale(${(p.zoom ?? 1) * entrada})`, transformOrigin: p.origen ?? "50% 50%" }}>
      <Bruto src={`${S}/${clip}.mp4`} trimBefore={f(desde)} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- rótulos
const Pop: React.FC<{ top: number; children: React.ReactNode; dur?: number }> = ({ top, children, dur }) => {
  const frame = useCurrentFrame();
  const sale = dur ? interpolate(frame, [dur - 5, dur], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 1;
  const o = interpolate(frame, [0, 5], [0, 1], { extrapolateRight: "clamp" }) * sale;
  const sc = interpolate(frame, [0, 8], [0.8, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.back(2)) });
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: top }}>
      <div style={{ opacity: o, transform: `scale(${sc})` }}>{children}</div>
    </AbsoluteFill>
  );
};

// Como Pop, pero sin centrar: lo de dentro trae su propia posición horizontal (el pin ocupa la zona segura de lado a lado).
const PopIzq: React.FC<{ top: number; children: React.ReactNode; dur: number }> = ({ top, children, dur }) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [0, 5], [0, 1], { extrapolateRight: "clamp" }) * interpolate(frame, [dur - 5, dur], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const sc = interpolate(frame, [0, 8], [0.8, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.back(2)) });
  return <div style={{ position: "absolute", left: 0, top, width: 1080, opacity: o, transform: `scale(${sc})`, transformOrigin: "50% 40px" }}>{children}</div>;
};

// Pin de ubicación al decir "gracias a Trek Barcelona Centre" (regla de bici-nueva-trek). Dirección de la ficha oficial de Trek
// (trekbikes.com/es/es_ES/retail/barcelona_centre): Carrer de Bailèn 86, Barcelona.
// Va ARRIBA y DETRÁS de la cabeza de Lucas (<Detras> + máscaras de mascara_persona.py), no sobre la bici. Lucas, 17-12, al ver la
// primera versión (pin en y 1190): «ponlo detrás mío, detrás de la cabeza, por arriba, porque está tapando la bicicleta. Y justo
// estoy hablando de la bicicleta».
const SOMBRA_PIN = "0 4px 22px rgba(0,0,0,0.7), 0 2px 5px rgba(0,0,0,0.75)"; // algo más densa que la de los rótulos: azul sobre cielo azul
const Ubicacion: React.FC = () => (
  <div style={{ width: ZONA.ancho, marginLeft: ZONA.x0 }}>
    <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 14 }}>
      <svg width={56} height={68} viewBox="0 0 24 29" style={{ filter: "drop-shadow(0 4px 12px rgba(0,0,0,0.7))", flexShrink: 0 }}>
        <path d="M12 0.8C5.8 0.8 0.8 5.8 0.8 12c0 8.2 11.2 16.2 11.2 16.2S23.2 20.2 23.2 12C23.2 5.8 18.2 0.8 12 0.8z" fill={ACENTO} />
        <circle cx={12} cy={12} r={4.4} fill="#1a1a1a" />
      </svg>
      {/* Anton ≈ 0,465 × tamaño por letra: 21 letras a 66 px ≈ 645 px; con el pin, ≈ 715: deja sitio al rebote de entrada (×1,03) dentro de los 760 de la zona segura */}
      <div style={{ fontFamily: F_FUERTE, fontSize: 66, color: ACENTO, textTransform: "uppercase", lineHeight: 0.95, whiteSpace: "nowrap", textShadow: SOMBRA_PIN }}>Trek Barcelona Centre</div>
    </div>
    {/* La dirección, en dos líneas a la izquierda de la cara: centrada quedaría tapada por ella */}
    <div style={{ fontFamily: F_RELLENO, fontWeight: 600, fontSize: 34, color: CREMA, letterSpacing: -0.5, lineHeight: 1.12, marginTop: 14, marginLeft: 26, textShadow: SOMBRA_PIN }}>
      Carrer de<br />Bailèn 86
    </div>
  </div>
);

// Subtítulo que sigue una cabeza: la palabra va justo encima del casco, fotograma a fotograma (cabeza_1183.json: CSRT de OpenCV
// sobre el proxy). Lucas, 17-12: «cuando digo "y ya no puedo con mi alma" ponlo encima de mi cabeza los subtítulos con tracking de
// mi cabeza» (él va al fondo, pequeño, en el selfie de Stefan). Mismo estilo que <Subtitulos>; el centro se corrige lo justo para
// que la palabra no se salga de la zona segura por los lados. El mismo día pidió lo mismo para «me está matando, no aguanto ya»
// (cabeza_1183_matando.json): ese plano lleva zoom, así que el punto seguido se pasa por el mismo zoom (`zoom` + `origen` en px).
type Sigue = { desde: number; puntos: number[][] };
const ANCHO: Record<string, number> = { a: 0.61, á: 0.61, b: 0.67, c: 0.57, d: 0.67, e: 0.62, é: 0.62, f: 0.39, g: 0.68, h: 0.66, i: 0.3, í: 0.3, j: 0.31, k: 0.64, l: 0.3, m: 1, n: 0.66, ñ: 0.66, o: 0.65, ó: 0.65, p: 0.67, q: 0.67, r: 0.42, s: 0.53, t: 0.42, u: 0.66, ú: 0.66, v: 0.6, w: 0.95, x: 0.61, y: 0.6, z: 0.55 };
const SubSeguido: React.FC<{ palabras: Palabra[]; hasta: number; proxy0: number; sigue: Sigue; zoom?: number; origen?: [number, number] }> = ({ palabras, hasta, proxy0, sigue: SIGUE, zoom = 1, origen = [540, 960] }) => {
  const frame = useCurrentFrame(); // fotograma del vídeo
  const t = frame / FPS;
  const i = palabras.findIndex((p, k) => t >= p.start && t < (palabras[k + 1]?.start ?? hasta));
  if (i < 0) return null;
  const w = palabras[i].w.replace(/[¿?¡!.,:]/g, "");
  const n = Math.max(0, Math.min(SIGUE.puntos.length - 1, proxy0 + frame - SIGUE.desde));
  const cx = origen[0] + (SIGUE.puntos[n][0] - origen[0]) * zoom;
  const arriba = origen[1] + (SIGUE.puntos[n][1] - origen[1]) * zoom;
  // medio ancho de la palabra (anchos de Montserrat 800 en minúscula, en em) + el rebote de la entrada: con 0,62 em por letra
  // «me» y «matando» medían de menos y se salían 12 px de la zona segura por la derecha
  const medio = ([...w.toLowerCase()].reduce((a, c) => a + (ANCHO[c] ?? 0.66), 0) * 52 - w.length) * 0.52 + 4;
  const x = Math.max(ZONA.x0 + medio, Math.min(ZONA.x1 - medio, cx));
  const entrada = interpolate(t - palabras[i].start, [0, 0.12], [0.85, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.back(2)) });
  return (
    <div style={{ position: "absolute", left: x, top: arriba - 86, transform: `translateX(-50%) scale(${entrada})`, fontFamily: SUB_FONT, fontWeight: 800, fontSize: 52, lineHeight: 1.1, letterSpacing: -1, textTransform: "lowercase", whiteSpace: "nowrap", color: "white", textShadow: "0 4px 18px rgba(0,0,0,0.75), 0 2px 4px rgba(0,0,0,0.9)" }}>
      {w}
    </div>
  );
};

const CLAVES = /^(bici|matarlo|recta|llorando|matando|sensaciones|grupeta|30|32|amigos|buenísimo|piernecita|lento|gel|cuádriceps|nave|espacial|trek|barcelona|centre|top|patitas|máquina|34|kilómetros|encantando|solitario|cumplido|aprobado|42|caña|ironman)$/i;

export const PrimeraSalidaBici: React.FC = () => {
  const TODAS = M.palabras;
  const palabra = (re: RegExp, n = 0) => TODAS.filter((p) => re.test(p.w))[n].start;
  const MI = palabra(/^mi$/);
  const GRACIAS = palabra(/^gracias$/);
  const KM42 = palabra(/^42$/);
  const CORTES = PLANOS.map(EN);
  // cada palabra va a la altura del plano en el que empieza
  const topDe = (t: number) => [...PLANOS].reverse().find((p) => EN(p) <= t + 0.001)?.subTop ?? SUB;
  // «Y ya no puedo con mi alma» (Lucas, al fondo): esas palabras siguen su cabeza y no salen abajo
  const ALMA = TODAS.filter((p) => p.seg === "alma").slice(0, 7);
  const ALMA_FIN = TODAS[TODAS.indexOf(ALMA[ALMA.length - 1]) + 1].start;
  // Lo que sale arriba como rótulo no se repite abajo como subtítulo (zonas seguras, 17-12): «mi primera ruta en bici», «Trek
  // Barcelona Centre» y «42 kilómetros» se quitan de los subtítulos; el subtítulo anterior se corta al entrar el rótulo.
  const tramo = (re: RegExp, n: number) => { const i = TODAS.findIndex((p) => re.test(p.w)); return TODAS.slice(i, i + n); };
  const ARRIBA = [...tramo(/^mi$/, 5), ...tramo(/^Trek$/, 3), ...tramo(/^42$/, 2)];
  // «Me está matando. No aguanto ya» (también Lucas al fondo): igual, encima de su cabeza
  const MATANDO = TODAS.filter((p) => p.seg === "matando");
  const FUERA = new Set<unknown>([...ALMA, ...MATANDO, ...ARRIBA]);
  const GRUPOS = [SUB, SUB_DE_PIE].map((top) => ({ top, palabras: TODAS.filter((p) => topDe(p.start) === top && !FUERA.has(p)) }));
  const CORTES_SUB = [...CORTES, MI, palabra(/^Trek$/), KM42, ALMA[0].start, MATANDO[0].start].sort((a, b) => a - b);
  const finDe = (id: string) => { const i = SEGS.findIndex((s) => s.id === id); return i < SEGS.length - 1 ? SEGS[i + 1].t : M.dur; };
  return (
    <AbsoluteFill style={{ backgroundColor: fondoCapa() }}>
      {PLANOS.map((p, i) => {
        const ini = f(EN(p));
        const fin = i < PLANOS.length - 1 ? f(EN(PLANOS[i + 1])) : DUR;
        return (
          <Sequence key={i} name={p.nota} from={ini} durationInFrames={fin - ini} premountFor={FPS}>
            <Toma p={p} s={seg(p.seg)} />
          </Sequence>
        );
      })}
      {GRUPOS.map((g) => (
        <Subtitulos key={g.top} palabras={g.palabras} offset={0} claves={CLAVES} cortes={CORTES_SUB} maxHueco={0.5} top={g.top} />
      ))}
      <SubSeguido palabras={ALMA} hasta={ALMA_FIN} proxy0={f(seg("alma").a) - f(T("alma"))} sigue={cabeza} />
      {/* zoom y origen = los del plano «matando» (1,08 en 50% 40%) */}
      <SubSeguido palabras={MATANDO} hasta={finDe("matando")} proxy0={f(seg("matando").a) - f(T("matando"))} sigue={cabezaMatando} zoom={1.08} origen={[540, 768]} />
      {/* Gancho: entra cuando lo dice ("mi primera ruta en bici"), encima de las cabezas */}
      <Sequence name="Rótulo gancho" from={f(MI)} durationInFrames={f(finDe("hook")) - f(MI)}>
        <Pop top={300}>
          {/* dos líneas en Anton: lo que se dice no va en la línea pequeña de relleno */}
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
            <div style={{ fontFamily: F_FUERTE, fontSize: 88, color: CREMA, textTransform: "uppercase", lineHeight: 0.95, whiteSpace: "nowrap", textShadow: SOMBRA_PIN }}>mi primera</div>
            <Rotulo texto="ruta en bici" size={132} />
          </div>
        </Pop>
      </Sequence>
      <Sequence name="Pin · Trek Barcelona Centre" from={f(GRACIAS)} durationInFrames={f(finDe("nave")) - f(GRACIAS)}>
        <Detras mascaras={`${S}/detras/1185`} trimBefore={f(seg("nave").a) + f(GRACIAS) - f(T("nave"))}>
          <PopIzq top={252} dur={f(finDe("nave")) - f(GRACIAS)}>
            <Ubicacion />
          </PopIzq>
        </Detras>
      </Sequence>
      <Sequence name="Rótulo 42 km" from={f(KM42)} durationInFrames={f(finDe("acabado")) - f(KM42)}>
        <Pop top={250}>
          <Rotulo arriba="primera salida" texto="42 km" size={124} />
        </Pop>
      </Sequence>
      {/* Sonido: SFX solo en cambios completos de lo que enseña la cámara y al entrar los rótulos */}
      <Sfx en={0} src="whoosh.mp3" volumen={0.4 * MEZCLA} />
      <Sfx en={f(MI)} src="sparkle.mp3" volumen={0.22 * MEZCLA} />
      <Sfx en={f(T("rafaga1")) - 3} src="whoosh-short.mp3" volumen={0.4 * MEZCLA} />
      <Sfx en={f(GRACIAS)} src="pop.mp3" volumen={0.3 * MEZCLA} />
      <Sfx en={f(T("rafaga2")) - 3} src="whoosh-short.mp3" volumen={0.35 * MEZCLA} />
      <Sfx en={f(KM42)} src="pop.mp3" volumen={0.3 * MEZCLA} />
      <Audio src={staticFile(`${S}/voz.wav`)} volume={GAIN_VOZ} />
    </AbsoluteFill>
  );
};

export const PrimeraSalidaBiciComp: React.FC = () => (
  <Composition id="PrimeraSalidaBici" component={PrimeraSalidaBici} durationInFrames={DUR} fps={FPS} width={1080} height={1920} />
);
