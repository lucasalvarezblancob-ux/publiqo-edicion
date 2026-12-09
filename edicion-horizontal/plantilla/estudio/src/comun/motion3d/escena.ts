// Pieza «3d» del estilo motion (tipo 20 de NOTAS_motion: escena 3D protagonista, tarjetas de vidrio «premium»).
// Todo lo que se mueve sale de aquí, en función de t = fotograma / fps: funciones PURAS que usan el 3D (ThreeCanvas) y la
// capa HTML (títulos y cifras pegadas a los paneles), así cuadran siempre. Sale de la demo que eligió Lucas el 2026-12-09
// (base/refs/estudio/_herramientas/demo_3d_remotion_three/), generalizada: los paneles, sus textos y sus tiempos son datos
// de plan.py (MOTION … "3d"), no fijos.
//
// Escena k = un panel de vidrio con su etiqueta, su título (arriba a la izquierda, en HTML), su cifra (HTML proyectada sobre
// el panel) y un gráfico 3D que se dibuja (ondas, línea, anillo o barra). La cámara llega a cada panel EN SU PALABRA
// («en», lo pone motion_plan.py) con un latigazo de 9 f; dentro de cada escena orbita despacio. Con «cierre», al final se
// aleja a un plano general con un título centrado.
import * as THREE from "three";
import { Easing, interpolate, random, spring } from "remotion";

export const FOV = 35;
const v = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
export const clamp01 = (x: number) => Math.min(1, Math.max(0, x));
export const expoInOut = Easing.inOut(Easing.exp);

export type Grafico = "ondas" | "linea" | "anillo" | "barra" | "ninguno";
export type EscenaDatos = { etiqueta?: string; titulo?: string; cifra?: number | string; unidad?: string; decimales?: number; grafico?: Grafico; valor?: number };
export type Panel = { c: THREE.Vector3; yaw: number; w: number; h: number; dist: number; off: [number, number] };
export type Ventana = { ini: number; fin: number };
export type PoseCam = { pos: THREE.Vector3; target: THREE.Vector3; up: THREE.Vector3; fov: number };
export type Objeto = { tipo: "esfera" | "anillo" | "ico"; pos: THREE.Vector3; r: number; rot: [number, number, number]; vel: [number, number, number]; fase: number };
export type Orbe = { pos: THREE.Vector3; r: number; fase: number; brillo: number };
export type Confeti = { v0: THREE.Vector3; eje: THREE.Vector3; w: number; color: string; tam: [number, number]; retraso: number };

// Latigazo entre paneles (demo: 9 f a 30 fps, Easing.inOut(exp), con un arco y un giro leves) y alejamiento final.
const LATIGO = 0.3;
const PULLBACK = 1.6;
// Colocación de los cuatro primeros paneles (la de la demo, que ya se vio); los demás siguen el mismo zigzag.
const BASE: [number, number, number, number][] = [[0, 0, 0, -0.12], [17, 4.5, -13, -0.38], [32, -2, -3, -0.4], [47, 3.5, -15, -0.18]];

const rotY = (yaw: number) => new THREE.Matrix4().makeRotationY(yaw);
export const local = (p: Panel, x: number, y: number, z: number) => v(x, y, z).applyMatrix4(rotY(p.yaw)).add(p.c);

export type Plan3D = ReturnType<typeof plan3d>;

// it: el item m_3d de capas.json. f en fotogramas de la pieza; todo lo de aquí, en segundos.
export const plan3d = (it: Record<string, any>, fps: number, W: number, H: number, acento: string) => {
  const escenas: EscenaDatos[] = (it.escenas ?? []).length ? it.escenas : [{ titulo: "", grafico: "ninguno" }];
  const n = escenas.length;
  const dur = (it.f1 - it.f0) / fps;
  const en: number[] = (it.en ?? escenas.map((_: unknown, k: number) => (k * (it.f1 - it.f0)) / n)).map((x: number) => x / fps);
  const tCierre = it.cierre ? Math.min(dur - 0.6, (it.cierre_en ?? Math.round((dur - 2.4) * fps)) / fps) : dur + 1;
  // escena k: de su llegada (en[k]) hasta que empieza el latigazo al siguiente (o el cierre, o el final)
  const ESC: Ventana[] = escenas.map((_, k) => ({ ini: k === 0 ? 0 : Math.max(en[k], LATIGO), fin: 0 }));
  ESC.forEach((e, k) => { e.fin = k < n - 1 ? Math.max(e.ini + 0.3, ESC[k + 1].ini - LATIGO) : Math.max(e.ini + 0.3, Math.min(tCierre, dur)); });
  const grande = !!(it.confeti || it.cierre) && n > 1;
  // Dentro de un bloque con el presentador en tarjeta, la escena se ve en su zona libre: la cámara se aleja un poco y el
  // centro óptico se desplaza al centro de la zona (setViewOffset), así los paneles caen al lado de él y no debajo.
  const zona: number[] = it.zona ?? [0, 0, 1, 1];
  const lleno = zona[2] - zona[0] > 0.8;
  const kz = lleno ? 1 : Math.pow(Math.max(0.25, zona[2] - zona[0]), 0.4);
  const zc = [(zona[0] + zona[2]) / 2, (zona[1] + zona[3]) / 2];
  const PANELES: Panel[] = escenas.map((_, k) => {
    const b = BASE[k] ?? [47 + 15 * (k - 3), k % 2 ? -2.5 : 3, k % 2 ? -4 : -14, k % 2 ? -0.32 : -0.2];
    const g = grande && k === n - 1;
    return { c: v(b[0], b[1], b[2]), yaw: b[3], w: g ? 6.6 : 5.0, h: g ? 3.9 : 3.0, dist: (g ? 12.0 : 9.6) / kz, off: lleno ? (g ? [-1.45, 0.5] : [-1.6, 0.55]) : [-0.7, 0.45] };      // en la zona, el panel más centrado (con el desvío de pantalla completa tocaba el borde)
  });

  // ---------- paneles: entrada con rebote (spring), flotan y giran poco ----------
  // El primero ya está entrando en el fotograma 0 (motion.md § 2: todo se ve desde su primer fotograma; en la demo salía vacío).
  const entradaPanel = (i: number) => (i === 0 ? -0.18 : ESC[i].ini - 0.32);
  const posePanel = (i: number, t: number) => {
    const p = PANELES[i];
    const s = spring({ frame: Math.max(0, (t - entradaPanel(i)) * fps), fps, config: { damping: 10, stiffness: 95, mass: 0.9 } });
    const pos = local(p, 0, 0.06 * Math.sin(t * 1.35 + i * 1.7) + (1 - s) * -0.5, (1 - s) * -2.4);
    const rot = new THREE.Euler(0.035 * Math.sin(t * 0.9 + i) + (1 - s) * 0.25, p.yaw + 0.055 * Math.sin(t * 0.7 + i * 2.1) + (1 - s) * 0.7, 0.012 * Math.sin(t * 0.8 + i));
    const esc = interpolate(s, [0, 1], [0.55, 1]);
    const matriz = new THREE.Matrix4().compose(pos, new THREE.Quaternion().setFromEuler(rot), v(esc, esc, esc));
    return { pos, rot, esc, matriz, visible: t >= entradaPanel(i) - 0.02 };
  };

  // ---------- cámara ----------
  const poseEscena = (i: number, t: number): PoseCam => {
    const p = PANELES[i];
    const tau = t - ESC[i].ini;
    const target = local(p, p.off[0], p.off[1], 0);
    const ang = -0.075 + 0.045 * tau;                       // deriva lenta: órbita suave alrededor del punto de mira
    const d = p.dist * (1 - 0.014 * tau);
    const rel = v(Math.sin(ang) * d, 0.2 + 0.1 * Math.sin(tau * 0.8), Math.cos(ang) * d).applyMatrix4(rotY(p.yaw));
    return { pos: target.clone().add(rel), target, up: v(0, 1, 0), fov: FOV };
  };
  const xs = PANELES.map((p) => p.c.x), zs = PANELES.map((p) => p.c.z);
  const centro = v((Math.min(...xs) + Math.max(...xs)) / 2, 0.6, (Math.min(...zs) + Math.max(...zs)) / 2);
  const lejos = Math.max(28, (Math.max(...xs) - Math.min(...xs)) * 1.13);
  const poseGeneral = (t: number): PoseCam => {
    const k = t - tCierre;
    return { pos: centro.clone().add(v(1.2 * k, 9.5 + 0.25 * k, lejos - 0.6 * k)), target: centro.clone().add(v(0.6 * k, 0, 0)), up: v(0, 1, 0), fov: FOV };
  };
  const mezcla = (a: PoseCam, b: PoseCam, e: number, arco: number, giro: number): PoseCam => {
    const pos = a.pos.clone().lerp(b.pos, e);
    pos.y += Math.sin(Math.PI * e) * arco;
    return { pos, target: a.target.clone().lerp(b.target, e), up: v(Math.sin(Math.PI * e) * giro, 1, 0).normalize(), fov: a.fov + (b.fov - a.fov) * e };
  };
  const camara = (t: number): PoseCam => {
    if (it.cierre && t > tCierre) return mezcla(poseEscena(n - 1, t), poseGeneral(t), Easing.bezier(0.65, 0, 0.2, 1)(clamp01((t - tCierre) / PULLBACK)), 2.5, 0);
    for (let k = 0; k < n; k++) {
      if (t <= ESC[k].fin || k === n - 1) {
        if (k > 0 && t < ESC[k].ini) {
          const p = (t - ESC[k - 1].fin) / (ESC[k].ini - ESC[k - 1].fin);
          return mezcla(poseEscena(k - 1, t), poseEscena(k, t), expoInOut(clamp01(p)), 1.4, k % 2 ? 0.06 : -0.06);
        }
        return poseEscena(k, t);
      }
    }
    return poseEscena(n - 1, t);
  };
  const camTmp = new THREE.PerspectiveCamera(FOV, W / H, 0.1, 1200);
  const camaraThree = (pose: PoseCam, cam = camTmp) => {
    cam.fov = pose.fov; cam.aspect = W / H; cam.position.copy(pose.pos); cam.up.copy(pose.up); cam.lookAt(pose.target);
    if (!lleno) cam.setViewOffset(W, H, -(zc[0] - 0.5) * W, -(zc[1] - 0.5) * H, W, H);
    cam.updateProjectionMatrix(); cam.updateMatrixWorld(true);
    return cam;
  };
  // un punto del mundo a píxeles, con la escala (px por unidad del mundo a esa profundidad)
  const proyectar = (punto: THREE.Vector3, pose: PoseCam) => {
    const cam = camaraThree(pose);
    const enCam = punto.clone().applyMatrix4(cam.matrixWorldInverse);
    const ndc = punto.clone().project(cam);
    const focal = H / 2 / Math.tan(THREE.MathUtils.degToRad(cam.fov / 2));
    return { x: (ndc.x * 0.5 + 0.5) * W, y: (-ndc.y * 0.5 + 0.5) * H, escala: focal / Math.max(0.01, -enCam.z), delante: enCam.z < 0 };
  };
  // desenfoque de movimiento del latigazo: cuánto se ha movido en pantalla el punto de mira desde el fotograma anterior
  const vectorBlur = (t: number): [number, number] => {
    const mira = camara(t).target, a = proyectar(mira, camara(t - 1 / fps)), b = proyectar(mira, camara(t));
    let dx = ((a.x - b.x) / W) * 0.55, dy = (-(a.y - b.y) / H) * 0.55;
    const len = Math.hypot(dx, dy);
    if (len > 0.06) { dx *= 0.06 / len; dy *= 0.06 / len; }
    return [dx, dy];
  };

  // ---------- tubo conductor: une los paneles y se dibuja con la historia ----------
  const pts: THREE.Vector3[] = [], marcas: { a: number; b: number }[] = [];
  const p0 = PANELES[0];
  pts.push(local(p0, -10, -4.2, -3.5), local(p0, -6, -2.6, -1.8));
  PANELES.forEach((p, i) => {
    const hw = p.w / 2, hh = p.h / 2;
    marcas.push({ a: pts.length, b: pts.length + 2 });
    pts.push(local(p, -hw + 0.2, -hh - 0.42, -0.9), local(p, 0.3, -hh - 0.55, -0.9), local(p, hw + 0.55, -hh * 0.2, -1.0));
    if (i < n - 1) {
      const q = PANELES[i + 1];
      const salida = local(p, hw + 2.6, i % 2 ? -hh * 1.4 : hh * 0.9, -2.2);
      const llegada = local(q, -q.w / 2 + 0.4, -q.h / 2 - 2.6, -4.5);
      pts.push(salida, salida.clone().lerp(llegada, 0.5).add(v(0, -3.2, -8.0)), llegada);
    }
  });
  const pf = PANELES[n - 1];
  pts.push(local(pf, pf.w / 2 + 3.5, pf.h / 2 + 1.5, -2.5), local(pf, pf.w / 2 + 9, pf.h / 2 + 2.5, -5));
  const CURVA = new THREE.CatmullRomCurve3(pts, false, "centripetal", 0.5);
  const LONGS = CURVA.getLengths(4000);
  const U = marcas.map((m) => ({ a: LONGS[Math.round((m.a / (pts.length - 1)) * 4000)] / LONGS[4000], b: LONGS[Math.round((m.b / (pts.length - 1)) * 4000)] / LONGS[4000] }));
  const progresoTubo = (t: number) => {
    const io = Easing.inOut(Easing.cubic);
    if (t <= ESC[0].fin) return interpolate(t, [0, ESC[0].fin], [0.04, U[0].b], { easing: Easing.out(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    for (let k = 1; k < n; k++) {
      if (t < ESC[k].ini) return interpolate(expoInOut(clamp01((t - ESC[k - 1].fin) / (ESC[k].ini - ESC[k - 1].fin))), [0, 1], [U[k - 1].b, U[k].a]);
      if (t <= ESC[k].fin) return interpolate(io(clamp01((t - ESC[k].ini) / (ESC[k].fin - ESC[k].ini))), [0, 1], [U[k].a, U[k].b]);
    }
    return interpolate(t, [tCierre, tCierre + 1.2], [U[n - 1].b, 1], { easing: Easing.inOut(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  };

  // ---------- cifras y gráficos: cuentan y se dibujan a la vez, desde la llegada ----------
  const tramo = (i: number): [number, number] => { const t0 = ESC[i].ini + (i === 0 ? 0.2 : 0.15); return [t0, t0 + Math.min(2.2, Math.max(0.6, ESC[i].fin - ESC[i].ini - 0.6))]; };
  const progreso = (i: number, t: number) => interpolate(t, tramo(i), [0, 1], { easing: Easing.out(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const coma = it.idioma !== "en";
  const textoCifra = (i: number, t: number) => {
    const c = escenas[i].cifra;
    if (c === undefined || c === null || c === "") return "";
    if (typeof c === "string") return c;
    const dec = escenas[i].decimales ?? (Number.isInteger(c) ? 0 : String(c).split(".")[1].length);
    const s = (c * progreso(i, t)).toFixed(dec);
    return coma ? s.replace(".", ",") : s;
  };

  // ---------- paralaje: vidrio y orbes, con semilla y lejos del camino de la cámara y de los paneles ----------
  const caminoCam: THREE.Vector3[] = [];
  for (let t = 0; t <= dur; t += 2 / fps) caminoCam.push(camara(t).pos);
  const distSeg = (p: THREE.Vector3, a: THREE.Vector3, b: THREE.Vector3) => {
    const ab = b.clone().sub(a);
    return p.distanceTo(a.clone().add(ab.multiplyScalar(clamp01(p.clone().sub(a).dot(ab) / ab.lengthSq()))));
  };
  const conos = PANELES.map((p, i) => ({ a: camara((ESC[i].ini + ESC[i].fin) / 2).pos, b: p.c }));
  const libre = (p: THREE.Vector3, margen: number) => {
    for (const c of caminoCam) if (c.distanceTo(p) < margen + 1.5) return false;
    for (const c of conos) if (distSeg(p, c.a, c.b) < margen + 2.6) return false;
    for (const q of PANELES) if (q.c.distanceTo(p) < q.w / 2 + 1.2 + margen) return false;
    return true;
  };
  const x0 = Math.min(...xs) - 14, x1 = Math.max(...xs) + 15, porUnidad = (x1 - x0) / 76;     // la demo: 76 unidades de ancho
  const genera = <T,>(cuantos: number, semilla: string, margen: number, crea: (pos: THREE.Vector3, k: number) => T) => {
    const out: T[] = []; let k = 0;
    while (out.length < cuantos && k < cuantos * 200) {
      const pos = v(interpolate(random(`${semilla}-x-${k}`), [0, 1], [x0, x1]), interpolate(random(`${semilla}-y-${k}`), [0, 1], [-10, 12]), interpolate(random(`${semilla}-z-${k}`), [0, 1], [-34, 10]));
      if (libre(pos, margen)) out.push(crea(pos, k));
      k++;
    }
    return out;
  };
  const OBJETOS: Objeto[] = genera(Math.round(26 * porUnidad), "vidrio", 1.4, (pos, k) => {
    const r0 = random(`vidrio-t-${k}`);
    return {
      tipo: r0 < 0.4 ? "esfera" : r0 < 0.7 ? "anillo" : "ico", pos, r: interpolate(random(`vidrio-r-${k}`), [0, 1], [0.45, 1.25]),
      rot: [random(`vr1-${k}`) * 6.28, random(`vr2-${k}`) * 6.28, random(`vr3-${k}`) * 6.28],
      vel: [(random(`vv1-${k}`) - 0.5) * 0.5, (random(`vv2-${k}`) - 0.5) * 0.5, (random(`vv3-${k}`) - 0.5) * 0.3], fase: random(`vf-${k}`) * 6.28,
    };
  });
  const ORBES: Orbe[] = genera(Math.round(90 * porUnidad), "orbe", 0.2, (pos, k) => ({
    pos, r: interpolate(random(`orbe-r-${k}`), [0, 1], [0.035, 0.11]), fase: random(`orbe-f-${k}`) * 6.28, brillo: interpolate(random(`orbe-b-${k}`), [0, 1], [2.2, 5.5]),
  }));

  // ---------- confeti: en la última escena, cuando su cifra termina de contar ----------
  const tConfeti = it.confeti ? (it.confeti_en !== undefined ? it.confeti_en / fps : tramo(n - 1)[1]) : Infinity;
  const colores = [acento, "#ffffff", "#2f7bff", acento];
  const CONFETI: Confeti[] = it.confeti ? Array.from({ length: 280 }, (_, k) => {
    const ang = random(`c-a-${k}`) * Math.PI * 2, abre = Math.pow(random(`c-o-${k}`), 0.6), vel = interpolate(random(`c-v-${k}`), [0, 1], [4, 10.5]);
    return {
      v0: v(Math.cos(ang) * abre * vel, 3.5 + Math.abs(Math.sin(ang)) * abre * vel * 0.8 + random(`c-y-${k}`) * 3, 1.5 + random(`c-z-${k}`) * 3.5),
      eje: v(random(`c-e1-${k}`) - 0.5, random(`c-e2-${k}`) - 0.5, random(`c-e3-${k}`) - 0.5).normalize(),
      w: interpolate(random(`c-w-${k}`), [0, 1], [5, 14]), color: colores[Math.floor(random(`c-c-${k}`) * colores.length)],
      tam: [interpolate(random(`c-s1-${k}`), [0, 1], [0.07, 0.11]), interpolate(random(`c-s2-${k}`), [0, 1], [0.13, 0.2])], retraso: random(`c-r-${k}`) * 0.08,
    };
  }) : [];

  return { n, dur, escenas, zona, lleno, kz, zc, ESC, PANELES, tCierre, centro, posePanel, camara, camaraThree, proyectar, vectorBlur, CURVA, progresoTubo, tramo, progreso, textoCifra, OBJETOS, ORBES, CONFETI, tConfeti };
};
