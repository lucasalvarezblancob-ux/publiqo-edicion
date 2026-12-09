// El mundo 3D de la pieza «3d» (motion3d/escena.ts dice dónde está todo en cada fotograma). Reglas de Remotion para three:
// nada se anima solo (todo sale de t, que sale del fotograma) y nada de useFrame. Materiales y posproceso, los de la demo
// (base/refs/estudio/_herramientas/demo_3d_remotion_three/), con lo que quedó pendiente al verla: sin el naranja de la
// cúpula (con el violeta daba tonos granates: nada de rosa) y el desenfoque del latigazo con 32 muestras y tramado (con
// 12 se veían los bordes de los paneles repetidos).
// Dos fondos (Pieza3D): «lienzo» (de serie) = transparente sobre el lienzo del bloque, sin cúpula ni objetos flotando, con
// paneles como las tarjetas del tema; «escena» = el fondo de la demo (cúpula de color, orbes y esferas de vidrio). Lucas,
// 2026-12-09, al ver la demo: «lo único que no me gusta es el fondo con las gotas… en los otros vídeos no ponen fondos así».
import { useThree } from "@react-three/fiber";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { Easing, interpolate } from "remotion";
import * as THREE from "three";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import { EffectComposer } from "three/examples/jsm/postprocessing/EffectComposer.js";
import { OutputPass } from "three/examples/jsm/postprocessing/OutputPass.js";
import { RenderPass } from "three/examples/jsm/postprocessing/RenderPass.js";
import { ShaderPass } from "three/examples/jsm/postprocessing/ShaderPass.js";
import { UnrealBloomPass } from "three/examples/jsm/postprocessing/UnrealBloomPass.js";
import { clamp01, local, Plan3D } from "./escena";

export const lin = (hex: string, k = 1) => new THREE.Color(hex).multiplyScalar(k);
const FRENTE = 0.17;      // z del frente del panel (donde van los gráficos)
const CL = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// ---------- materiales ----------
const materialCupula = () => new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false,
  uniforms: { uT: { value: 0 }, uGanancia: { value: 0.38 }, cBase: { value: lin("#04040c") }, cBase2: { value: lin("#0b0a24") }, cV: { value: lin("#5b3fd6") }, cB: { value: lin("#1f6feb") }, cT: { value: lin("#14b8a6") } },
  vertexShader: `varying vec3 vDir; void main() { vDir = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `
    uniform float uT, uGanancia; uniform vec3 cBase, cBase2, cV, cB, cT; varying vec3 vDir;
    float blob(vec3 d, vec3 c, float s) { return pow(clamp(dot(d, normalize(c)), 0.0, 1.0), s); }
    void main() {
      vec3 d = normalize(vDir); float w = uT * 0.08;
      vec3 col = mix(cBase, cBase2, clamp(0.5 - d.y * 0.6, 0.0, 1.0));
      col += cV * blob(d, vec3(-0.55 + 0.05 * sin(w), 0.32, -0.78), 5.0) * 0.52;
      col += cB * blob(d, vec3(0.42, -0.28 + 0.04 * cos(w), -0.86), 5.5) * 0.34;
      col += cT * blob(d, vec3(0.05, 0.6, -0.8), 9.0) * 0.30;
      col += cT * blob(d, vec3(0.78, 0.18, -0.6 + 0.04 * sin(w * 1.3)), 14.0) * 0.22;      // la demo: naranja (con el violeta daba granate)
      col += cV * blob(d, vec3(-0.12, -0.55, -0.82), 7.0) * 0.30;
      col += cB * blob(d, vec3(-0.88, -0.12, -0.46), 6.0) * 0.30;
      col += cT * blob(d, vec3(0.62, -0.6, -0.5), 10.0) * 0.22;
      col += cV * blob(d, vec3(0.3, 0.35, -0.9), 12.0) * 0.28;
      col += cV * blob(d, vec3(0.85, 0.05, -0.5), 8.0) * 0.26;      // violeta donde la demo tenía el granate de los bordes
      gl_FragColor = vec4(min(col * uGanancia, vec3(0.5)), 1.0);
    }`,
});

// línea que brilla: se dibuja hasta uProgreso (coordenada u del tubo), con la cabeza más brillante; con uAmp, ondula
const materialLinea = (o: { color: string; intensidad: number; cabeza: number; ancho: number; opacidad?: number; fundido?: number; transparente?: boolean }) => new THREE.ShaderMaterial({
  transparent: !!o.transparente, depthWrite: !o.transparente,
  uniforms: { uColor: { value: lin(o.color) }, uInt: { value: o.intensidad }, uCabeza: { value: o.cabeza }, uAncho: { value: o.ancho }, uProgreso: { value: 1 }, uOpacidad: { value: o.opacidad ?? 1 },
    uFundido: { value: o.fundido ?? 0 }, uFase: { value: 0 }, uCola: { value: 1 }, uMin: { value: 1 }, uAmp: { value: 0 }, uFrec: { value: 0 } },
  vertexShader: `
    uniform float uFase, uAmp, uFrec; varying vec2 vUv;
    void main() {
      vUv = uv; vec3 p = position; float env = sin(3.14159 * clamp(uv.x, 0.0, 1.0));
      p.y += uAmp * env * sin(uFrec * p.x + uFase) + uAmp * 0.35 * env * sin(uFrec * 2.3 * p.x - uFase * 1.4);
      gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0);
    }`,
  fragmentShader: `
    uniform vec3 uColor; uniform float uInt, uCabeza, uAncho, uProgreso, uOpacidad, uFundido, uCola, uMin; varying vec2 vUv;
    void main() {
      float u = vUv.x; if (u > uProgreso) discard;
      float dist = max(uProgreso - u, 0.0) / max(uAncho, 1e-4); float cab = exp(-dist * dist); float a = uOpacidad;
      if (uFundido > 0.0) a *= smoothstep(0.0, uFundido, u) * smoothstep(1.0, 1.0 - uFundido, u);
      float cola = mix(uMin, 1.0, exp(-max(uProgreso - u, 0.0) / max(uCola, 1e-4)));
      gl_FragColor = vec4(uColor * (uInt * cola + uCabeza * cab), a);
    }`,
});

// anillo de progreso: se llena por ángulo desde arriba en sentido horario
const materialAnillo = (color: string, intensidad: number, opacidad: number) => new THREE.ShaderMaterial({
  transparent: opacidad < 1, depthWrite: opacidad >= 1,
  uniforms: { uColor: { value: lin(color) }, uInt: { value: intensidad }, uProgreso: { value: 1 }, uOpacidad: { value: opacidad } },
  vertexShader: `varying vec3 vP; void main() { vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `
    uniform vec3 uColor; uniform float uInt, uProgreso, uOpacidad; varying vec3 vP;
    void main() {
      float a = atan(vP.x, vP.y); float f = (a < 0.0 ? a + 6.28318 : a) / 6.28318; if (f > uProgreso) discard;
      float cab = exp(-pow(max(uProgreso - f, 0.0) / 0.035, 2.0));
      gl_FragColor = vec4(uColor * (uInt + 5.0 * cab * step(0.001, uProgreso) * step(uProgreso, 0.999)), uOpacidad);
    }`,
});

// ---------- entorno, luces y cúpula ----------
export const Entorno: React.FC = () => {
  const gl = useThree((s) => s.gl), scene = useThree((s) => s.scene);
  const env = useMemo(() => { const pm = new THREE.PMREMGenerator(gl); const tex = pm.fromScene(new RoomEnvironment(), 0.04).texture; pm.dispose(); return tex; }, [gl]);
  useLayoutEffect(() => { scene.environment = env; scene.environmentIntensity = 0.85; }, [env, scene]);
  return (
    <>
      <hemisphereLight args={["#c3ccff", "#140f2a", 0.75]} />
      <directionalLight position={[8, 12, 10]} intensity={2.2} color="#ffffff" />
      <directionalLight position={[-10, -4, 6]} intensity={0.5} color="#7aa2ff" />
    </>
  );
};

export const Cupula: React.FC<{ t: number; P: Plan3D }> = ({ t, P }) => {
  const mat = useMemo(() => materialCupula(), []);
  mat.uniforms.uT.value = t;
  return <mesh position={[P.centro.x, 0, P.centro.z]} material={mat} frustumCulled={false} renderOrder={-10}><sphereGeometry args={[400, 64, 32]} /></mesh>;
};

// ---------- paneles de vidrio ----------
const losa = (w: number, h: number, r: number) => {
  const s = new THREE.Shape(), x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  return s;
};

// estilo de los paneles y del color de las líneas, según el fondo y el tema del bloque
export type Estilo3D = { fondo: "lienzo" | "escena"; claro: boolean; linea: string };

// sombra suave bajo una tarjeta blanca (tema claro o gris: «tarjetas blancas con sombra suave y sin borde»)
const materialSombra = () => new THREE.ShaderMaterial({
  transparent: true, depthWrite: false, uniforms: { uTam: { value: new THREE.Vector2(1, 1) } },
  vertexShader: `varying vec2 vP; void main() { vP = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `uniform vec2 uTam; varying vec2 vP;
    void main() { vec2 q = abs(vP) - uTam * 0.5 + 0.45; float d = length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - 0.45;
      gl_FragColor = vec4(vec3(0.0), 0.085 * (1.0 - smoothstep(-0.2, 0.5, d))); }`,
});

const PanelTema: React.FC<{ w: number; h: number; claro: boolean }> = ({ w, h, claro }) => {
  const geo = useMemo(() => { const g = new THREE.ExtrudeGeometry(losa(w, h, 0.3), { depth: 0.16, bevelEnabled: true, bevelThickness: 0.06, bevelSize: 0.06, bevelSegments: 6, curveSegments: 18 }); g.center(); return g; }, [w, h]);
  const borde = useMemo(() => {
    const pts = losa(w - 0.06, h - 0.06, 0.27).getPoints(24).map((p) => new THREE.Vector3(p.x, p.y, FRENTE - 0.03));
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true, "catmullrom", 0.05), 400, 0.009, 6, true);
  }, [w, h]);
  const sombra = useMemo(() => { const m = materialSombra(); m.uniforms.uTam.value.set(w + 0.5, h + 0.5); return m; }, [w, h]);
  if (claro) return (
    <>
      <mesh material={sombra} position={[0, -0.22, -0.3]}><planeGeometry args={[w + 2, h + 2]} /></mesh>
      <mesh geometry={geo}><meshStandardMaterial color="#ffffff" roughness={0.55} metalness={0} envMapIntensity={0.9} emissive="#ffffff" emissiveIntensity={0.55} /></mesh>
    </>
  );
  // oscuro: la tarjeta del tema (blanco al 7 % con filo al 16 %), con el bisel y el barniz cogiendo la luz
  return (
    <>
      <mesh geometry={geo}><meshPhysicalMaterial color="#ffffff" transparent opacity={0.06} roughness={0.3} clearcoat={0.6} clearcoatRoughness={0.15} envMapIntensity={0.5} depthWrite={false} /></mesh>
      <mesh geometry={borde}><meshBasicMaterial color={lin("#ffffff", 0.9)} transparent opacity={0.35} /></mesh>
    </>
  );
};

const PanelVidrio: React.FC<{ w: number; h: number }> = ({ w, h }) => {
  const geo = useMemo(() => { const g = new THREE.ExtrudeGeometry(losa(w, h, 0.3), { depth: 0.16, bevelEnabled: true, bevelThickness: 0.06, bevelSize: 0.06, bevelSegments: 6, curveSegments: 18 }); g.center(); return g; }, [w, h]);
  const borde = useMemo(() => {
    const pts = losa(w - 0.06, h - 0.06, 0.27).getPoints(24).map((p) => new THREE.Vector3(p.x, p.y, FRENTE - 0.03));
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true, "catmullrom", 0.05), 400, 0.009, 6, true);
  }, [w, h]);
  return (
    <>
      <mesh geometry={geo}>
        <meshPhysicalMaterial transmission={1} roughness={0.4} thickness={0.9} ior={1.5} dispersion={1.5} color="#ffffff" attenuationColor="#d9e1ff" attenuationDistance={4}
          clearcoat={0.7} clearcoatRoughness={0.12} specularIntensity={1} envMapIntensity={1.1} />
      </mesh>
      <mesh geometry={borde}><meshBasicMaterial color={lin("#ffffff", 0.85)} transparent opacity={0.55} /></mesh>
    </>
  );
};

// ondas (algo que fluye: agua, tiempo, señal)
const Ondas: React.FC<{ t: number; p: number; w: number; acento: string }> = ({ t, p, w, acento }) => {
  const geo = useMemo(() => new THREE.TubeGeometry(new THREE.LineCurve3(new THREE.Vector3(-w * 0.41, 0, 0), new THREE.Vector3(w * 0.41, 0, 0)), 220, 0.013, 6), [w]);
  const mats = useMemo(() => [0.62, 0.42, 0.26].map((o) => materialLinea({ color: acento, intensidad: 0.75, cabeza: 0, ancho: 1, opacidad: o, fundido: 0.08, transparente: true })), [acento]);
  return (
    <>
      {mats.map((m, i) => {
        m.uniforms.uProgreso.value = p; m.uniforms.uAmp.value = [0.075, 0.06, 0.05][i]; m.uniforms.uFrec.value = [3.0, 3.7, 4.4][i]; m.uniforms.uFase.value = t * (2.2 + i * 0.35) + i * 1.3;
        return <mesh key={i} geometry={geo} material={m} position={[0, -0.42 - i * 0.27, FRENTE]} />;
      })}
    </>
  );
};

// línea que sube y baja con relleno (evolución, perfil, recorrido)
const Linea: React.FC<{ p: number; w: number; acento: string; claro?: boolean }> = ({ p, w, acento, claro }) => {
  const X0 = -w * 0.41, X1 = w * 0.41;
  const perfilY = (x: number) => -0.76 + 0.26 * Math.sin((1.25 * x * 5) / w + 0.5) + 0.13 * Math.sin((3.2 * x * 5) / w + 1.4) + 0.05 * Math.sin((7.7 * x * 5) / w + 0.3);
  const curva = useMemo(() => new THREE.CatmullRomCurve3(Array.from({ length: 81 }, (_, k) => { const x = X0 + ((X1 - X0) * k) / 80; return new THREE.Vector3(x, perfilY(x), 0); })), [w]);    // eslint-disable-line react-hooks/exhaustive-deps
  const geo = useMemo(() => new THREE.TubeGeometry(curva, 400, 0.02, 8), [curva]);
  const mat = useMemo(() => materialLinea({ color: acento, intensidad: 0.95, cabeza: 5, ancho: 0.03 }), [acento]);
  const relleno = useMemo(() => {
    const n = 160, pos: number[] = [], uv: number[] = [], idx: number[] = [];
    for (let k = 0; k <= n; k++) {
      const x = X0 + ((X1 - X0) * k) / n; pos.push(x, perfilY(x), 0, x, -1.24, 0); uv.push(k / n, 1, k / n, 0);
      if (k < n) { const a = k * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
    return g;
  }, [w]);    // eslint-disable-line react-hooks/exhaustive-deps
  const matRelleno = useMemo(() => new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, uniforms: { uColor: { value: lin(acento) }, uProgreso: { value: 0 }, uK: { value: claro ? 1 : 0.55 } },
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
    fragmentShader: `uniform vec3 uColor; uniform float uProgreso, uK; varying vec2 vUv; void main(){ if (vUv.x > uProgreso) discard; gl_FragColor = vec4(uColor * uK, (uK > 0.9 ? 0.12 : 0.26) * vUv.y * vUv.y); }`,
  }), [acento, claro]);
  mat.uniforms.uProgreso.value = p;
  const cabeza = curva.getPointAt(clamp01(p));
  matRelleno.uniforms.uProgreso.value = (cabeza.x - X0) / (X1 - X0);      // el tubo va por longitud de arco; el relleno, por x
  return (
    <group position={[0, 0, FRENTE]}>
      <mesh geometry={relleno} material={matRelleno} position={[0, 0, -0.005]} />
      <mesh geometry={geo} material={mat} />
      {p > 0.001 && <mesh position={cabeza}><sphereGeometry args={[0.055, 24, 16]} /><meshBasicMaterial color={lin(acento, 7)} /></mesh>}
    </group>
  );
};

// anillo que se llena hasta «valor» (porcentaje, parte de un total)
const Anillo: React.FC<{ p: number; valor: number; w: number; acento: string; claro?: boolean }> = ({ p, valor, w, acento, claro }) => {
  const pista = useMemo(() => materialAnillo(claro ? "#0b0a12" : "#ffffff", claro ? 1 : 0.35, claro ? 0.1 : 0.22), [claro]);
  const lleno = useMemo(() => materialAnillo(acento, 1.0, 1), [acento]);
  lleno.uniforms.uProgreso.value = p * valor;
  return (
    <group position={[-w * 0.276, -0.02, FRENTE]}>
      <mesh material={pista}><torusGeometry args={[0.78, 0.022, 12, 160]} /></mesh>
      <mesh material={lleno}><torusGeometry args={[0.78, 0.058, 16, 200]} /></mesh>
    </group>
  );
};

// barra bajo la cifra que se llena hasta «valor» (un total, una meta)
const Barra: React.FC<{ p: number; valor: number; w: number; h: number; acento: string; claro?: boolean }> = ({ p, valor, w, h, acento, claro }) => {
  const geo = useMemo(() => new THREE.TubeGeometry(new THREE.LineCurve3(new THREE.Vector3(-w / 3, 0, 0), new THREE.Vector3(w / 3, 0, 0)), 200, 0.018, 6), [w]);
  const mat = useMemo(() => materialLinea({ color: acento, intensidad: 1.3, cabeza: 6, ancho: 0.04, fundido: 0.06, transparente: true }), [acento]);
  const pista = useMemo(() => materialLinea({ color: claro ? "#0b0a12" : "#ffffff", intensidad: claro ? 1 : 0.35, cabeza: 0, ancho: 1, opacidad: claro ? 0.1 : 0.18, transparente: true }), [claro]);
  mat.uniforms.uProgreso.value = p * valor;
  return (
    <>
      {valor < 1 && <mesh geometry={geo} material={pista} position={[0, -h * 0.287, FRENTE - 0.002]} />}
      <mesh geometry={geo} material={mat} position={[0, -h * 0.287, FRENTE]} />
    </>
  );
};

export const Paneles: React.FC<{ t: number; P: Plan3D; acento: string; E: Estilo3D }> = ({ t, P, acento, E }) => (
  <>
    {P.PANELES.map((p, i) => {
      const pose = P.posePanel(i, t);
      if (!pose.visible) return null;
      const g = P.escenas[i].grafico ?? "ninguno", pr = P.progreso(i, t), valor = clamp01(P.escenas[i].valor ?? 1);
      return (
        <group key={i} position={pose.pos} rotation={pose.rot} scale={pose.esc}>
          {E.fondo === "escena" ? <PanelVidrio w={p.w} h={p.h} /> : <PanelTema w={p.w} h={p.h} claro={E.claro} />}
          {g === "ondas" && <Ondas t={t} p={interpolate(pr, [0, 0.45], [0, 1], { ...CL, easing: Easing.out(Easing.cubic) })} w={p.w} acento={E.linea} />}
          {g === "linea" && <Linea p={pr} w={p.w} acento={E.linea} claro={E.claro} />}
          {g === "anillo" && <Anillo p={pr} valor={valor} w={p.w} acento={E.linea} claro={E.claro} />}
          {g === "barra" && <Barra p={pr} valor={valor} w={p.w} h={p.h} acento={E.linea} claro={E.claro} />}
        </group>
      );
    })}
  </>
);

// ---------- tubo conductor ----------
export const Tubo: React.FC<{ t: number; P: Plan3D; acento: string }> = ({ t, P, acento }) => {
  const geo = useMemo(() => new THREE.TubeGeometry(P.CURVA, 400 * P.n, 0.05, 10, false), [P]);
  const mat = useMemo(() => materialLinea({ color: acento, intensidad: 1.25, cabeza: 8, ancho: 0.012 }), [acento]);
  const u = P.progresoTubo(t);
  mat.uniforms.uProgreso.value = u;
  mat.uniforms.uCola.value = 0.07;      // la estela se apaga lejos de la cabeza (no distrae detrás de los títulos) y vuelve entera en el plano general
  mat.uniforms.uMin.value = interpolate(t, [P.tCierre + 0.2, P.tCierre + 1.2], [0.42, 1], CL);
  const cabeza = P.CURVA.getPointAt(clamp01(u));
  return (
    <>
      <mesh geometry={geo} material={mat} />
      {u > 0.002 && u < 0.999 && (
        <>
          <mesh position={cabeza}><sphereGeometry args={[0.13, 24, 16]} /><meshBasicMaterial color={lin(acento, 10)} /></mesh>
          <pointLight position={cabeza} color={acento} intensity={6} distance={7} decay={2} />
        </>
      )}
    </>
  );
};

// ---------- paralaje: vidrio y orbes ----------
const geoEsfera = new THREE.SphereGeometry(1, 64, 40), geoAnillo = new THREE.TorusGeometry(1, 0.26, 32, 128), geoIco = new THREE.IcosahedronGeometry(1, 0);

export const Paralaje: React.FC<{ t: number; P: Plan3D; acento: string }> = ({ t, P, acento }) => {
  const matVidrio = useMemo(() => new THREE.MeshPhysicalMaterial({ transmission: 1, roughness: 0.06, thickness: 1.4, ior: 1.5, dispersion: 4, color: "#ffffff", specularIntensity: 1, envMapIntensity: 1.3, clearcoat: 1, clearcoatRoughness: 0.05 }), []);
  const matIco = useMemo(() => { const m = matVidrio.clone(); m.flatShading = true; return m; }, [matVidrio]);
  const orbes = useRef<THREE.InstancedMesh>(null);
  const dummy = useMemo(() => new THREE.Object3D(), []), c = useMemo(() => new THREE.Color(), []);
  useLayoutEffect(() => {
    const m = orbes.current; if (!m) return;
    P.ORBES.forEach((o, k) => {
      dummy.position.set(o.pos.x, o.pos.y + 0.18 * Math.sin(t * 0.55 + o.fase), o.pos.z); dummy.scale.setScalar(o.r); dummy.updateMatrix(); m.setMatrixAt(k, dummy.matrix);
      c.set(acento).multiplyScalar(o.brillo * (0.75 + 0.25 * Math.sin(t * 1.8 + o.fase * 3))); m.setColorAt(k, c);
    });
    m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true;
  });
  return (
    <>
      {P.OBJETOS.map((o, k) => (
        <mesh key={k} geometry={o.tipo === "esfera" ? geoEsfera : o.tipo === "anillo" ? geoAnillo : geoIco} material={o.tipo === "ico" ? matIco : matVidrio}
          position={[o.pos.x, o.pos.y + 0.25 * Math.sin(t * 0.45 + o.fase), o.pos.z]} rotation={[o.rot[0] + o.vel[0] * t, o.rot[1] + o.vel[1] * t, o.rot[2] + o.vel[2] * t]} scale={o.r} />
      ))}
      {P.ORBES.length ? <instancedMesh ref={orbes} args={[geoEsfera, undefined, P.ORBES.length]} frustumCulled={false}><meshBasicMaterial color="#ffffff" /></instancedMesh> : null}
    </>
  );
};

// ---------- confeti instanciado con gravedad y rozamiento ----------
export const Confeti: React.FC<{ t: number; P: Plan3D; acento: string }> = ({ t, P, acento }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const geo = useMemo(() => new THREE.PlaneGeometry(1, 1), []), dummy = useMemo(() => new THREE.Object3D(), []);
  const ult = P.PANELES[P.n - 1];
  const origen = useMemo(() => local(ult, 0, 0.7, 0.6), [ult]), rot = useMemo(() => new THREE.Matrix4().makeRotationY(ult.yaw), [ult]);
  useLayoutEffect(() => {
    const m = ref.current; if (!m) return;
    const g = 9.0, k = 1.25;
    P.CONFETI.forEach((cf, i) => {
      const tau = t - P.tConfeti - cf.retraso;
      if (tau <= 0) { dummy.position.copy(origen); dummy.scale.setScalar(0.0001); }
      else {
        const e = (1 - Math.exp(-k * tau)) / k, v0 = cf.v0.clone().applyMatrix4(rot);
        dummy.position.set(origen.x + v0.x * e, origen.y + (v0.y + g / k) * e - (g / k) * tau, origen.z + v0.z * e);
        dummy.quaternion.setFromAxisAngle(cf.eje, cf.w * tau);
        const a = clamp01(tau / 0.06); dummy.scale.set(cf.tam[0] * a, cf.tam[1] * a, 1);
      }
      dummy.updateMatrix(); m.setMatrixAt(i, dummy.matrix);
    });
    m.instanceMatrix.needsUpdate = true;
  });
  useLayoutEffect(() => {
    const m = ref.current; if (!m) return;
    const c = new THREE.Color();
    P.CONFETI.forEach((cf, i) => m.setColorAt(i, c.set(cf.color).multiplyScalar(cf.color === acento ? 0.7 : 0.6)));
    if (m.instanceColor) m.instanceColor.needsUpdate = true;
  }, [P, acento]);
  if (!P.CONFETI.length) return null;
  return (
    <instancedMesh ref={ref} args={[geo, undefined, P.CONFETI.length]} frustumCulled={false}>
      <meshStandardMaterial color="#ffffff" side={THREE.DoubleSide} roughness={0.65} metalness={0} emissive="#0a0a0a" />
    </instancedMesh>
  );
};

// ---------- posproceso propio ----------
// HDR HalfFloat + MSAA 4× → bloom (umbral alto: solo lo que brilla de verdad) → tone mapping neutral + sRGB → pase final
// (desenfoque del latigazo, aberración cromática leve, viñeta y grano con semilla = fotograma). Propio y no el de
// @react-three/postprocessing: aquel crea el composer en un useEffect y el primer fotograma de cada pestaña salía NEGRO.
// Aquí se crea en useMemo y pinta en un useLayoutEffect en cada fotograma; fuera de este pase la escena queda invisible
// (y autoClear=false) para que el render por defecto de R3F no pise el resultado.
const PaseFinal = {
  uniforms: { tDiffuse: { value: null as THREE.Texture | null }, uRes: { value: new THREE.Vector2(1920, 1080) }, uSemilla: { value: 0 }, uBlur: { value: new THREE.Vector2(0, 0) },
    uCA: { value: 0.0018 }, uGrano: { value: 0.045 }, uVineta: { value: 0.38 }, uAlfa: { value: 0 } },
  vertexShader: `varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `
    uniform sampler2D tDiffuse; uniform vec2 uRes, uBlur; uniform float uSemilla, uCA, uGrano, uVineta, uAlfa; varying vec2 vUv;
    float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
    vec3 srgb(vec3 c) { return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(0.0031308, c)); }
    vec3 neutral(vec3 color) {      // NeutralToneMapping de three (Khronos PBR Neutral)
      float x = min(color.r, min(color.g, color.b)); float off = x < 0.08 ? x - 6.25 * x * x : 0.04; color -= off;
      float peak = max(color.r, max(color.g, color.b)); if (peak < 0.76) return color;
      float d = 0.24; float np = 1.0 - d * d / (peak + d - 0.76); color *= np / peak;
      return mix(color, vec3(np), 1.0 - 1.0 / (0.15 * (peak - np) + 1.0));
    }
    vec4 muestra(vec2 uv, vec2 d) { vec2 off = d * uCA * (1.0 - uAlfa) * (0.4 + 2.2 * dot(d, d));      // sobre el lienzo, sin aberración (filo rosa en los bordes)
      vec4 c = texture2D(tDiffuse, uv); return vec4(texture2D(tDiffuse, uv + off).r, c.g, texture2D(tDiffuse, uv - off).b, c.a); }
    void main() {
      vec2 d = vUv - 0.5; vec4 acc = vec4(0.0);
      float pasos = length(uBlur) > 0.0005 ? 32.0 : 1.0;
      float j = hash(vUv * uRes + uSemilla) - 0.5;      // tramado: cada píxel desplaza sus muestras un poco (sin escalones)
      for (int i = 0; i < 32; i++) {
        if (float(i) >= pasos) break;
        float k = pasos > 1.0 ? ((float(i) + 0.5 + j) / pasos - 0.5) : 0.0;
        acc += muestra(clamp(vUv + uBlur * k, 0.0, 1.0), d);
      }
      acc /= pasos; vec3 col = acc.rgb;
      if (uAlfa > 0.5) {
        // sobre el lienzo (transparente). Aquí llega LINEAL y premultiplicado (sin OutputPass): el tone mapping y el sRGB van
        // sobre el color SIN premultiplicar y luego se vuelve a multiplicar por el alfa. Hechos sobre el premultiplicado (el
        // OutputPass), las sombras suaves de las tarjetas salían como un halo violeta claro en vez de oscurecer el lienzo.
        float a = clamp(acc.a, 0.0, 1.0);
        vec3 nucleo = a > 0.0001 ? srgb(neutral(max(acc.rgb, vec3(0.0)) / a)) * a : vec3(0.0);
        vec3 brillo = srgb(neutral(max(acc.rgb - vec3(a), vec3(0.0))));      // la luz que sobra de lo que cubre el alfa (bloom donde no hay nada): se suma como luz
        float ab = max(brillo.r, max(brillo.g, brillo.b)) * (1.0 - a);
        gl_FragColor = vec4(nucleo + brillo * (1.0 - a), clamp(a + ab, 0.0, 1.0)); return;
      }
      float r = length(d * vec2(1.0, 0.82)); col *= mix(1.0, smoothstep(0.86, 0.22, r), uVineta);
      float n = hash(vUv * uRes + vec2(uSemilla * 17.13, uSemilla * 5.71)) - 0.5; float lum = dot(col, vec3(0.2126, 0.7152, 0.0722));
      col += n * uGrano * (0.55 + 0.45 * (1.0 - clamp(lum, 0.0, 1.0)));
      gl_FragColor = vec4(max(col, vec3(0.0)), 1.0);
    }`,
};

export const PostFX: React.FC<{ camera: THREE.PerspectiveCamera; width: number; height: number; frame: number; blur: [number, number]; alfa?: boolean; bloom?: boolean }> = ({ camera, width, height, frame, blur, alfa = false, bloom = true }) => {
  const gl = useThree((s) => s.gl), scene = useThree((s) => s.scene);
  const fx = useMemo(() => {
    const rt = new THREE.WebGLRenderTarget(width, height, { type: THREE.HalfFloatType, samples: 4 });
    const composer = new EffectComposer(gl, rt);
    composer.setPixelRatio(1); composer.setSize(width, height);
    composer.addPass(new RenderPass(scene, camera));
    if (bloom) composer.addPass(new UnrealBloomPass(new THREE.Vector2(width, height), 0.7, 0.45, 1.0));
    if (!alfa) composer.addPass(new OutputPass());      // con alfa, el tone mapping y el sRGB los hace el pase final
    const final = new ShaderPass(PaseFinal); final.uniforms.uRes.value.set(width, height); final.uniforms.uAlfa.value = alfa ? 1 : 0; composer.addPass(final);
    return { composer, final };
  }, [gl, scene, camera, width, height, alfa, bloom]);
  useLayoutEffect(() => () => fx.composer.dispose(), [fx]);
  useLayoutEffect(() => {
    gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.0;
    fx.final.uniforms.uSemilla.value = frame % 97; fx.final.uniforms.uBlur.value.set(blur[0], blur[1]);
    if (alfa) { gl.setClearColor(0x000000, 0); scene.background = null; }
    scene.visible = true; gl.autoClear = true; fx.composer.render(); scene.visible = false; gl.autoClear = false;
  });
  return null;
};
