// Todo lo que se mueve sale de aquí, en función de t = fotograma / fps.
// Funciones puras: las usan el 3D (ThreeCanvas) y la capa HTML (cifras pegadas a los paneles), así cuadran siempre.
import * as THREE from "three";
import { Easing, interpolate, random, spring } from "remotion";

export const FPS = 30;
export const DURACION = 450;
export const W = 1920;
export const H = 1080;
export const FOV = 35;
export const ACENTO = "#E6EC52";

// Ventanas de cada escena (s). Entre una y otra, latigazo de 0,3 s.
export const ESC = [
  { ini: 0.0, fin: 3.2 },
  { ini: 3.5, fin: 6.8 },
  { ini: 7.1, fin: 10.3 },
  { ini: 10.6, fin: 12.6 },
];
export const CIERRE = 12.6;
export const PULLBACK = 1.6; // s que tarda en alejarse al plano general

const v = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const clamp01 = (x: number) => Math.min(1, Math.max(0, x));
export const expoInOut = Easing.inOut(Easing.exp);

export type Panel = {
  c: THREE.Vector3; // centro
  yaw: number;
  w: number;
  h: number;
  dist: number; // distancia de la cámara
  off: [number, number]; // desplazamiento del punto de mira (deja el panel a la derecha/abajo y el título libre)
};

export const PANELES: Panel[] = [
  { c: v(0, 0, 0), yaw: -0.12, w: 5.0, h: 3.0, dist: 9.6, off: [-1.6, 0.55] },
  { c: v(17, 4.5, -13), yaw: -0.38, w: 5.0, h: 3.0, dist: 9.6, off: [-1.6, 0.55] },
  { c: v(32, -2, -3), yaw: -0.4, w: 5.0, h: 3.0, dist: 9.6, off: [-1.6, 0.55] },
  { c: v(47, 3.5, -15), yaw: -0.18, w: 6.6, h: 3.9, dist: 12.0, off: [-1.45, 0.5] },
];

const rotY = (yaw: number) => new THREE.Matrix4().makeRotationY(yaw);
export const local = (p: Panel, x: number, y: number, z: number) =>
  v(x, y, z).applyMatrix4(rotY(p.yaw)).add(p.c);

// ---------- Paneles: entrada con overshoot, flotan y giran poco ----------
export const entradaPanel = (i: number) => (i === 0 ? 0.05 : ESC[i].ini - 0.32);

export type PosePanel = { pos: THREE.Vector3; rot: THREE.Euler; esc: number; matriz: THREE.Matrix4 };
export const posePanel = (i: number, t: number): PosePanel => {
  const p = PANELES[i];
  const s = spring({
    frame: Math.max(0, (t - entradaPanel(i)) * FPS),
    fps: FPS,
    config: { damping: 10, stiffness: 95, mass: 0.9 },
  });
  const flotaY = 0.06 * Math.sin(t * 1.35 + i * 1.7);
  const zEntrada = (1 - s) * -2.4;
  const pos = local(p, 0, flotaY + (1 - s) * -0.5, zEntrada);
  const rot = new THREE.Euler(
    0.035 * Math.sin(t * 0.9 + i) + (1 - s) * 0.25,
    p.yaw + 0.055 * Math.sin(t * 0.7 + i * 2.1) + (1 - s) * 0.7,
    0.012 * Math.sin(t * 0.8 + i),
  );
  const esc = interpolate(s, [0, 1], [0.55, 1]);
  const matriz = new THREE.Matrix4().compose(pos, new THREE.Quaternion().setFromEuler(rot), v(esc, esc, esc));
  return { pos, rot, esc, matriz };
};

// ---------- Cámara ----------
export type PoseCam = { pos: THREE.Vector3; target: THREE.Vector3; up: THREE.Vector3; fov: number };

const poseEscena = (i: number, t: number): PoseCam => {
  const p = PANELES[i];
  const tau = t - ESC[i].ini;
  const target = local(p, p.off[0], p.off[1], 0);
  const ang = -0.075 + 0.045 * tau; // deriva lenta: órbita suave alrededor del punto de mira
  const d = p.dist * (1 - 0.014 * tau);
  const rel = v(Math.sin(ang) * d, 0.2 + 0.1 * Math.sin(tau * 0.8), Math.cos(ang) * d).applyMatrix4(rotY(p.yaw));
  return { pos: target.clone().add(rel), target, up: v(0, 1, 0), fov: FOV };
};

const GENERAL_T = v(23.5, 0.6, -7);
const poseGeneral = (t: number): PoseCam => {
  const k = t - CIERRE;
  return {
    pos: v(23.5 + 1.2 * k, 9.5 + 0.25 * k, 46 - 0.6 * k),
    target: GENERAL_T.clone().add(v(0.6 * k, 0, 0)),
    up: v(0, 1, 0),
    fov: FOV,
  };
};

const mezcla = (a: PoseCam, b: PoseCam, e: number, arco: number, giro: number): PoseCam => {
  const pos = a.pos.clone().lerp(b.pos, e);
  pos.y += Math.sin(Math.PI * e) * arco;
  const target = a.target.clone().lerp(b.target, e);
  const up = v(Math.sin(Math.PI * e) * giro, 1, 0).normalize();
  return { pos, target, up, fov: a.fov + (b.fov - a.fov) * e };
};

export const camara = (t: number): PoseCam => {
  for (let k = 0; k < ESC.length; k++) {
    if (t <= ESC[k].fin) {
      if (k > 0 && t < ESC[k].ini) {
        const p = (t - ESC[k - 1].fin) / (ESC[k].ini - ESC[k - 1].fin);
        return mezcla(poseEscena(k - 1, t), poseEscena(k, t), expoInOut(clamp01(p)), 1.4, k % 2 ? 0.06 : -0.06);
      }
      return poseEscena(k, t);
    }
  }
  const p = clamp01((t - CIERRE) / PULLBACK);
  const e = Easing.bezier(0.65, 0, 0.2, 1)(p);
  return mezcla(poseEscena(3, t), poseGeneral(t), e, 2.5, 0);
};

export const camaraThree = (pose: PoseCam, cam = new THREE.PerspectiveCamera(FOV, W / H, 0.1, 1200)) => {
  cam.fov = pose.fov;
  cam.aspect = W / H;
  cam.position.copy(pose.pos);
  cam.up.copy(pose.up);
  cam.lookAt(pose.target);
  cam.updateProjectionMatrix();
  cam.updateMatrixWorld(true);
  return cam;
};

// Proyecta un punto del mundo a píxeles. Devuelve también la escala (px por unidad del mundo a esa profundidad).
const camTmp = new THREE.PerspectiveCamera(FOV, W / H, 0.1, 1200);
export const proyectar = (punto: THREE.Vector3, pose: PoseCam) => {
  const cam = camaraThree(pose, camTmp);
  const enCam = punto.clone().applyMatrix4(cam.matrixWorldInverse);
  const ndc = punto.clone().project(cam);
  const focal = H / 2 / Math.tan(THREE.MathUtils.degToRad(cam.fov / 2));
  return { x: (ndc.x * 0.5 + 0.5) * W, y: (-ndc.y * 0.5 + 0.5) * H, escala: focal / Math.max(0.01, -enCam.z), delante: enCam.z < 0 };
};

// Desenfoque de movimiento del latigazo: cuánto se ha movido en pantalla el punto de mira respecto al fotograma anterior.
export const vectorBlur = (t: number): [number, number] => {
  const ahora = camara(t);
  const antes = camara(t - 1 / FPS);
  const a = proyectar(ahora.target, antes);
  const shutter = 0.55;
  let dx = ((W / 2 - a.x) / W) * shutter;
  let dy = (-(H / 2 - a.y) / H) * shutter;
  const len = Math.hypot(dx, dy);
  const max = 0.06;
  if (len > max) {
    dx *= max / len;
    dy *= max / len;
  }
  return [dx, dy];
};

// ---------- Tubo conductor ----------
const pts: THREE.Vector3[] = [];
const marcas: { a: number; b: number }[] = [];
{
  const p0 = PANELES[0];
  pts.push(local(p0, -10, -4.2, -3.5));
  pts.push(local(p0, -6, -2.6, -1.8));
  PANELES.forEach((p, i) => {
    const hw = p.w / 2;
    const hh = p.h / 2;
    marcas.push({ a: pts.length, b: pts.length + 2 });
    pts.push(local(p, -hw + 0.2, -hh - 0.42, -0.9));
    pts.push(local(p, 0.3, -hh - 0.55, -0.9));
    pts.push(local(p, hw + 0.55, -hh * 0.2, -1.0));
    if (i < PANELES.length - 1) {
      const q = PANELES[i + 1];
      const salida = local(p, hw + 2.6, i === 1 ? -hh * 1.4 : hh * 0.9, -2.2);
      const llegada = local(q, -q.w / 2 + 0.4, -q.h / 2 - 2.6, -4.5);
      const medio = salida.clone().lerp(llegada, 0.5).add(v(0, -3.2, -8.0));
      pts.push(salida, medio, llegada);
    }
  });
  const pf = PANELES[3];
  pts.push(local(pf, pf.w / 2 + 3.5, pf.h / 2 + 1.5, -2.5));
  pts.push(local(pf, pf.w / 2 + 9, pf.h / 2 + 2.5, -5));
}
export const CURVA = new THREE.CatmullRomCurve3(pts, false, "centripetal", 0.5);
const LONGS = CURVA.getLengths(4000);
const uDePunto = (k: number) => LONGS[Math.round((k / (pts.length - 1)) * 4000)] / LONGS[4000];
const U = marcas.map((m) => ({ a: uDePunto(m.a), b: uDePunto(m.b) }));

export const progresoTubo = (t: number) => {
  const io = Easing.inOut(Easing.cubic);
  if (t <= ESC[0].fin) return interpolate(t, [0, ESC[0].fin], [0, U[0].b], { easing: Easing.out(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  for (let k = 1; k < ESC.length; k++) {
    if (t < ESC[k].ini) return interpolate(expoInOut(clamp01((t - ESC[k - 1].fin) / (ESC[k].ini - ESC[k - 1].fin))), [0, 1], [U[k - 1].b, U[k].a]);
    if (t <= ESC[k].fin) return interpolate(io(clamp01((t - ESC[k].ini) / (ESC[k].fin - ESC[k].ini))), [0, 1], [U[k].a, U[k].b]);
  }
  return interpolate(t, [CIERRE, CIERRE + 1.2], [U[3].b, 1], { easing: Easing.inOut(Easing.cubic), extrapolateRight: "clamp" });
};

// ---------- Cifras ----------
export const fmt1 = (x: number) => x.toFixed(1).replace(".", ",");
export const cuenta = (t: number, t0: number, t1: number, hasta: number) =>
  interpolate(t, [t0, t1], [0, hasta], { easing: Easing.out(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp" });

// ---------- Objetos de paralaje (con semilla, lejos del camino de la cámara) ----------
const caminoCam: THREE.Vector3[] = [];
for (let f = 0; f <= DURACION; f += 2) caminoCam.push(camara(f / FPS).pos);
const distSeg = (p: THREE.Vector3, a: THREE.Vector3, b: THREE.Vector3) => {
  const ab = b.clone().sub(a);
  const tt = clamp01(p.clone().sub(a).dot(ab) / ab.lengthSq());
  return p.distanceTo(a.clone().add(ab.multiplyScalar(tt)));
};
const conos = PANELES.map((p, i) => ({ a: camara((ESC[i].ini + ESC[i].fin) / 2).pos, b: p.c }));
const libre = (p: THREE.Vector3, margen: number) => {
  for (const c of caminoCam) if (c.distanceTo(p) < margen + 1.5) return false;
  for (const c of conos) if (distSeg(p, c.a, c.b) < margen + 2.6) return false;
  for (const q of PANELES) if (q.c.distanceTo(p) < q.w / 2 + 1.2 + margen) return false;
  return true;
};

export type Objeto = { tipo: "esfera" | "anillo" | "ico"; pos: THREE.Vector3; r: number; rot: [number, number, number]; vel: [number, number, number]; fase: number };
export type Orbe = { pos: THREE.Vector3; r: number; fase: number; brillo: number };

const genera = <T,>(n: number, semilla: string, margen: (k: number) => number, crea: (pos: THREE.Vector3, k: number) => T) => {
  const out: T[] = [];
  let k = 0;
  while (out.length < n && k < n * 200) {
    const pos = v(
      interpolate(random(`${semilla}-x-${k}`), [0, 1], [-14, 62]),
      interpolate(random(`${semilla}-y-${k}`), [0, 1], [-10, 12]),
      interpolate(random(`${semilla}-z-${k}`), [0, 1], [-34, 10]),
    );
    if (libre(pos, margen(k))) out.push(crea(pos, k));
    k++;
  }
  return out;
};

export const OBJETOS: Objeto[] = genera(26, "vidrio", () => 1.4, (pos, k) => {
  const r0 = random(`vidrio-t-${k}`);
  return {
    tipo: r0 < 0.4 ? "esfera" : r0 < 0.7 ? "anillo" : "ico",
    pos,
    r: interpolate(random(`vidrio-r-${k}`), [0, 1], [0.45, 1.25]),
    rot: [random(`vr1-${k}`) * 6.28, random(`vr2-${k}`) * 6.28, random(`vr3-${k}`) * 6.28],
    vel: [(random(`vv1-${k}`) - 0.5) * 0.5, (random(`vv2-${k}`) - 0.5) * 0.5, (random(`vv3-${k}`) - 0.5) * 0.3],
    fase: random(`vf-${k}`) * 6.28,
  };
});

export const ORBES: Orbe[] = genera(90, "orbe", () => 0.2, (pos, k) => ({
  pos,
  r: interpolate(random(`orbe-r-${k}`), [0, 1], [0.035, 0.11]),
  fase: random(`orbe-f-${k}`) * 6.28,
  brillo: interpolate(random(`orbe-b-${k}`), [0, 1], [2.2, 5.5]),
}));

// ---------- Confeti ----------
export const T_CONFETI = 11.95;
export const N_CONFETI = 280;
export type Confeti = { v0: THREE.Vector3; eje: THREE.Vector3; w: number; color: string; tam: [number, number]; retraso: number };
const COLORES_CONFETI = [ACENTO, "#ffffff", "#2f7bff", ACENTO];
export const CONFETI: Confeti[] = Array.from({ length: N_CONFETI }, (_, k) => {
  const ang = random(`c-a-${k}`) * Math.PI * 2;
  const abre = Math.pow(random(`c-o-${k}`), 0.6);
  const vel = interpolate(random(`c-v-${k}`), [0, 1], [4, 10.5]);
  return {
    v0: v(Math.cos(ang) * abre * vel, 3.5 + Math.abs(Math.sin(ang)) * abre * vel * 0.8 + random(`c-y-${k}`) * 3, 1.5 + random(`c-z-${k}`) * 3.5),
    eje: v(random(`c-e1-${k}`) - 0.5, random(`c-e2-${k}`) - 0.5, random(`c-e3-${k}`) - 0.5).normalize(),
    w: interpolate(random(`c-w-${k}`), [0, 1], [5, 14]),
    color: COLORES_CONFETI[Math.floor(random(`c-c-${k}`) * COLORES_CONFETI.length)],
    tam: [interpolate(random(`c-s1-${k}`), [0, 1], [0.07, 0.11]), interpolate(random(`c-s2-${k}`), [0, 1], [0.13, 0.2])],
    retraso: random(`c-r-${k}`) * 0.08,
  };
});
