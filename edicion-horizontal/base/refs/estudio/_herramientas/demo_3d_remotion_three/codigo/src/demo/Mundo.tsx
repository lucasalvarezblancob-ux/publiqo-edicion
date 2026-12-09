import { useThree } from "@react-three/fiber";
import { useLayoutEffect, useMemo, useRef } from "react";
import { Easing, interpolate, useCurrentFrame } from "remotion";
import * as THREE from "three";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import {
  ACENTO,
  CIERRE,
  CONFETI,
  CURVA,
  ESC,
  FPS,
  N_CONFETI,
  OBJETOS,
  ORBES,
  PANELES,
  T_CONFETI,
  entradaPanel,
  local,
  posePanel,
  progresoTubo,
} from "./escena";
import { lin, materialAnillo, materialCupula, materialLinea } from "./materiales";

const clamp01 = (x: number) => Math.min(1, Math.max(0, x));

// ---------- Entorno y luces ----------
export const Entorno: React.FC = () => {
  const gl = useThree((s) => s.gl);
  const scene = useThree((s) => s.scene);
  const env = useMemo(() => {
    const pm = new THREE.PMREMGenerator(gl);
    const tex = pm.fromScene(new RoomEnvironment(), 0.04).texture;
    pm.dispose();
    return tex;
  }, [gl]);
  useLayoutEffect(() => {
    scene.environment = env;
    scene.environmentIntensity = 0.85;
    const ctx = gl.getContext();
    const ext = ctx.getExtension("WEBGL_debug_renderer_info");
    const r = ext ? ctx.getParameter(ext.UNMASKED_RENDERER_WEBGL) : ctx.getParameter(ctx.RENDERER);
    console.log(`UNMASKED_RENDERER=${r} | WebGL2=${gl.capabilities.isWebGL2}`);
  }, [env, scene, gl]);
  return (
    <>
      <hemisphereLight args={["#c3ccff", "#140f2a", 0.75]} />
      <directionalLight position={[8, 12, 10]} intensity={2.2} color="#ffffff" />
      <directionalLight position={[-10, -4, 6]} intensity={0.5} color="#7aa2ff" />
    </>
  );
};

export const Cupula: React.FC<{ t: number }> = ({ t }) => {
  const mat = useMemo(() => materialCupula(), []);
  mat.uniforms.uT.value = t;
  return (
    <mesh position={[23, 0, -7]} material={mat} frustumCulled={false} renderOrder={-10}>
      <sphereGeometry args={[400, 64, 32]} />
    </mesh>
  );
};

// ---------- Paneles de vidrio ----------
const losa = (w: number, h: number, r: number) => {
  const s = new THREE.Shape();
  const x = -w / 2;
  const y = -h / 2;
  s.moveTo(x + r, y);
  s.lineTo(x + w - r, y);
  s.quadraticCurveTo(x + w, y, x + w, y + r);
  s.lineTo(x + w, y + h - r);
  s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h);
  s.quadraticCurveTo(x, y + h, x, y + h - r);
  s.lineTo(x, y + r);
  s.quadraticCurveTo(x, y, x + r, y);
  return s;
};

const FRENTE = 0.17; // z del frente del panel (donde van los gráficos)

const PanelVidrio: React.FC<{ w: number; h: number }> = ({ w, h }) => {
  const geo = useMemo(() => {
    const g = new THREE.ExtrudeGeometry(losa(w, h, 0.3), {
      depth: 0.16,
      bevelEnabled: true,
      bevelThickness: 0.06,
      bevelSize: 0.06,
      bevelSegments: 6,
      curveSegments: 18,
    });
    g.center();
    return g;
  }, [w, h]);
  const borde = useMemo(() => {
    const pts = losa(w - 0.06, h - 0.06, 0.27).getPoints(24).map((p) => new THREE.Vector3(p.x, p.y, FRENTE - 0.03));
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true, "catmullrom", 0.05), 400, 0.009, 6, true);
  }, [w, h]);
  return (
    <>
      <mesh geometry={geo}>
        <meshPhysicalMaterial
          transmission={1}
          roughness={0.4}
          thickness={0.9}
          ior={1.5}
          dispersion={1.5}
          color="#ffffff"
          attenuationColor="#d9e1ff"
          attenuationDistance={4}
          clearcoat={0.7}
          clearcoatRoughness={0.12}
          specularIntensity={1}
          envMapIntensity={1.1}
        />
      </mesh>
      <mesh geometry={borde}>
        <meshBasicMaterial color={lin("#ffffff", 0.85)} transparent opacity={0.55} />
      </mesh>
    </>
  );
};

// Ondas (NADAR)
const Ondas: React.FC<{ t: number }> = ({ t }) => {
  const geo = useMemo(() => new THREE.TubeGeometry(new THREE.LineCurve3(new THREE.Vector3(-2.05, 0, 0), new THREE.Vector3(2.05, 0, 0)), 220, 0.013, 6), []);
  const mats = useMemo(
    () => [0.62, 0.42, 0.26].map((o) => materialLinea({ intensidad: 0.75, cabeza: 0, ancho: 1, opacidad: o, fundido: 0.08, transparente: true })),
    [],
  );
  const p = interpolate(t, [ESC[0].ini + 0.25, ESC[0].ini + 1.1], [0, 1], { easing: Easing.out(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <>
      {mats.map((m, i) => {
        m.uniforms.uProgreso.value = p;
        m.uniforms.uAmp.value = [0.075, 0.06, 0.05][i];
        m.uniforms.uFrec.value = [3.0, 3.7, 4.4][i];
        m.uniforms.uFase.value = t * (2.2 + i * 0.35) + i * 1.3;
        return <mesh key={i} geometry={geo} material={m} position={[0, -0.42 - i * 0.27, FRENTE]} />;
      })}
    </>
  );
};

// Altimetría (BICI)
const perfilY = (x: number) => -1.18 + 0.42 + 0.26 * Math.sin(1.25 * x + 0.5) + 0.13 * Math.sin(3.2 * x + 1.4) + 0.05 * Math.sin(7.7 * x + 0.3);
const X0 = -2.05;
const X1 = 2.05;
const Perfil: React.FC<{ t: number }> = ({ t }) => {
  const curva = useMemo(() => {
    const pts: THREE.Vector3[] = [];
    for (let k = 0; k <= 80; k++) {
      const x = X0 + ((X1 - X0) * k) / 80;
      pts.push(new THREE.Vector3(x, perfilY(x), 0));
    }
    return new THREE.CatmullRomCurve3(pts);
  }, []);
  const geo = useMemo(() => new THREE.TubeGeometry(curva, 400, 0.02, 8), [curva]);
  const mat = useMemo(() => materialLinea({ intensidad: 0.95, cabeza: 5, ancho: 0.03 }), []);
  const relleno = useMemo(() => {
    const n = 160;
    const pos: number[] = [];
    const col: number[] = [];
    const uv: number[] = [];
    const idx: number[] = [];
    const base = -1.24;
    for (let k = 0; k <= n; k++) {
      const x = X0 + ((X1 - X0) * k) / n;
      const y = perfilY(x);
      pos.push(x, y, 0, x, base, 0);
      col.push(1, 1, 1, 0, 0, 0);
      uv.push(k / n, 1, k / n, 0);
      if (k < n) {
        const a = k * 2;
        idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));
    g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2));
    g.setIndex(idx);
    return g;
  }, []);
  const matRelleno = useMemo(
    () =>
      new THREE.ShaderMaterial({
        transparent: true,
        depthWrite: false,
        uniforms: { uColor: { value: lin(ACENTO) }, uProgreso: { value: 0 } },
        vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
        fragmentShader: `uniform vec3 uColor; uniform float uProgreso; varying vec2 vUv;
          void main(){ if (vUv.x > uProgreso) discard; gl_FragColor = vec4(uColor * 0.55, 0.26 * vUv.y * vUv.y); }`,
      }),
    [],
  );
  const p = interpolate(t, [ESC[1].ini + 0.2, ESC[1].fin - 0.45], [0, 1], { easing: Easing.inOut(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  mat.uniforms.uProgreso.value = p;
  matRelleno.uniforms.uProgreso.value = p;
  // la geometría del tubo usa u por longitud de arco; el relleno, por x. Para que cuadren, se busca el x de la cabeza.
  const cabeza = curva.getPointAt(p);
  matRelleno.uniforms.uProgreso.value = (cabeza.x - X0) / (X1 - X0);
  return (
    <group position={[0, 0, FRENTE]}>
      <mesh geometry={relleno} material={matRelleno} position={[0, 0, -0.005]} />
      <mesh geometry={geo} material={mat} />
      {p > 0.001 && (
        <mesh position={cabeza}>
          <sphereGeometry args={[0.055, 24, 16]} />
          <meshBasicMaterial color={lin(ACENTO, 7)} />
        </mesh>
      )}
    </group>
  );
};

// Anillo (CORRER)
const Anillo: React.FC<{ t: number }> = ({ t }) => {
  const pista = useMemo(() => materialAnillo(0.35, 0.22, "#ffffff"), []);
  const lleno = useMemo(() => materialAnillo(1.0, 1), []);
  const p = interpolate(t, [ESC[2].ini + 0.25, ESC[2].fin - 0.5], [0, 1], { easing: Easing.out(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  lleno.uniforms.uProgreso.value = p;
  return (
    <group position={[-1.38, -0.02, FRENTE]}>
      <mesh material={pista}>
        <torusGeometry args={[0.78, 0.022, 12, 160]} />
      </mesh>
      <mesh material={lleno}>
        <torusGeometry args={[0.78, 0.058, 16, 200]} />
      </mesh>
    </group>
  );
};

// Línea bajo la cifra (META)
const LineaMeta: React.FC<{ t: number }> = ({ t }) => {
  const geo = useMemo(() => new THREE.TubeGeometry(new THREE.LineCurve3(new THREE.Vector3(-2.2, 0, 0), new THREE.Vector3(2.2, 0, 0)), 200, 0.018, 6), []);
  const mat = useMemo(() => materialLinea({ intensidad: 1.3, cabeza: 6, ancho: 0.04, fundido: 0.06, transparente: true }), []);
  mat.uniforms.uProgreso.value = interpolate(t, [ESC[3].ini + 0.15, T_CONFETI], [0, 1], { easing: Easing.out(Easing.cubic), extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <mesh geometry={geo} material={mat} position={[0, -1.12, FRENTE]} />;
};

export const Paneles: React.FC<{ t: number }> = ({ t }) => (
  <>
    {PANELES.map((p, i) => {
      const pose = posePanel(i, t);
      if (t < entradaPanel(i) - 0.02) return null;
      return (
        <group key={i} position={pose.pos} rotation={pose.rot} scale={pose.esc}>
          <PanelVidrio w={p.w} h={p.h} />
          {i === 0 && <Ondas t={t} />}
          {i === 1 && <Perfil t={t} />}
          {i === 2 && <Anillo t={t} />}
          {i === 3 && <LineaMeta t={t} />}
        </group>
      );
    })}
  </>
);

// ---------- Tubo conductor ----------
export const Tubo: React.FC<{ t: number }> = ({ t }) => {
  const geo = useMemo(() => new THREE.TubeGeometry(CURVA, 1600, 0.05, 10, false), []);
  const mat = useMemo(() => materialLinea({ intensidad: 1.25, cabeza: 8, ancho: 0.012 }), []);
  const u = progresoTubo(t);
  mat.uniforms.uProgreso.value = u;
  // la estela se apaga lejos de la cabeza (no distrae detrás de los títulos) y vuelve entera en el plano general
  mat.uniforms.uCola.value = 0.07;
  mat.uniforms.uMin.value = interpolate(t, [CIERRE + 0.2, CIERRE + 1.2], [0.42, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const cabeza = CURVA.getPointAt(Math.min(1, Math.max(0, u)));
  return (
    <>
      <mesh geometry={geo} material={mat} />
      {u > 0.002 && u < 0.999 && (
        <>
          <mesh position={cabeza}>
            <sphereGeometry args={[0.13, 24, 16]} />
            <meshBasicMaterial color={lin(ACENTO, 10)} />
          </mesh>
          <pointLight position={cabeza} color={ACENTO} intensity={6} distance={7} decay={2} />
        </>
      )}
    </>
  );
};

// ---------- Paralaje: vidrio y orbes ----------
const geoEsfera = new THREE.SphereGeometry(1, 64, 40);
const geoAnillo = new THREE.TorusGeometry(1, 0.26, 32, 128);
const geoIco = new THREE.IcosahedronGeometry(1, 0);

export const Paralaje: React.FC<{ t: number }> = ({ t }) => {
  const matVidrio = useMemo(
    () =>
      new THREE.MeshPhysicalMaterial({
        transmission: 1,
        roughness: 0.06,
        thickness: 1.4,
        ior: 1.5,
        dispersion: 4,
        color: "#ffffff",
        specularIntensity: 1,
        envMapIntensity: 1.3,
        clearcoat: 1,
        clearcoatRoughness: 0.05,
      }),
    [],
  );
  const matIco = useMemo(() => {
    const m = matVidrio.clone();
    m.flatShading = true;
    return m;
  }, [matVidrio]);
  const orbes = useRef<THREE.InstancedMesh>(null);
  const dummy = useMemo(() => new THREE.Object3D(), []);
  const c = useMemo(() => new THREE.Color(), []);
  useLayoutEffect(() => {
    const m = orbes.current;
    if (!m) return;
    ORBES.forEach((o, k) => {
      dummy.position.set(o.pos.x, o.pos.y + 0.18 * Math.sin(t * 0.55 + o.fase), o.pos.z);
      dummy.scale.setScalar(o.r);
      dummy.updateMatrix();
      m.setMatrixAt(k, dummy.matrix);
      c.set(ACENTO).multiplyScalar(o.brillo * (0.75 + 0.25 * Math.sin(t * 1.8 + o.fase * 3)));
      m.setColorAt(k, c);
    });
    m.instanceMatrix.needsUpdate = true;
    if (m.instanceColor) m.instanceColor.needsUpdate = true;
  });
  return (
    <>
      {OBJETOS.map((o, k) => (
        <mesh
          key={k}
          geometry={o.tipo === "esfera" ? geoEsfera : o.tipo === "anillo" ? geoAnillo : geoIco}
          material={o.tipo === "ico" ? matIco : matVidrio}
          position={[o.pos.x, o.pos.y + 0.25 * Math.sin(t * 0.45 + o.fase), o.pos.z]}
          rotation={[o.rot[0] + o.vel[0] * t, o.rot[1] + o.vel[1] * t, o.rot[2] + o.vel[2] * t]}
          scale={o.r}
        />
      ))}
      <instancedMesh ref={orbes} args={[geoEsfera, undefined, ORBES.length]} frustumCulled={false}>
        <meshBasicMaterial color="#ffffff" />
      </instancedMesh>
    </>
  );
};

// ---------- Confeti instanciado con gravedad ----------
export const Confeti: React.FC<{ t: number }> = ({ t }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const geo = useMemo(() => new THREE.PlaneGeometry(1, 1), []);
  const dummy = useMemo(() => new THREE.Object3D(), []);
  const origen = useMemo(() => local(PANELES[3], 0, 0.7, 0.6), []);
  const rot = useMemo(() => new THREE.Matrix4().makeRotationY(PANELES[3].yaw), []);
  useLayoutEffect(() => {
    const m = ref.current;
    if (!m) return;
    const g = 9.0;
    const k = 1.25; // rozamiento
    CONFETI.forEach((cf, i) => {
      const tau = t - T_CONFETI - cf.retraso;
      if (tau <= 0) {
        dummy.position.copy(origen);
        dummy.scale.setScalar(0.0001);
      } else {
        const e = (1 - Math.exp(-k * tau)) / k;
        const v0 = cf.v0.clone().applyMatrix4(rot);
        dummy.position.set(
          origen.x + v0.x * e,
          origen.y + (v0.y + g / k) * e - (g / k) * tau,
          origen.z + v0.z * e,
        );
        dummy.quaternion.setFromAxisAngle(cf.eje, cf.w * tau);
        const aparece = clamp01(tau / 0.06);
        dummy.scale.set(cf.tam[0] * aparece, cf.tam[1] * aparece, 1);
      }
      dummy.updateMatrix();
      m.setMatrixAt(i, dummy.matrix);
    });
    m.instanceMatrix.needsUpdate = true;
  });
  const colores = useMemo(() => {
    const c = new THREE.Color();
    return CONFETI.map((cf) => c.set(cf.color).clone().multiplyScalar(cf.color === ACENTO ? 0.7 : 0.6));
  }, []);
  useLayoutEffect(() => {
    const m = ref.current;
    if (!m) return;
    colores.forEach((c, i) => m.setColorAt(i, c));
    if (m.instanceColor) m.instanceColor.needsUpdate = true;
  }, [colores]);
  return (
    <instancedMesh ref={ref} args={[geo, undefined, N_CONFETI]} frustumCulled={false}>
      <meshStandardMaterial color="#ffffff" side={THREE.DoubleSide} roughness={0.65} metalness={0} emissive="#0a0a0a" />
    </instancedMesh>
  );
};

export const useT = () => useCurrentFrame() / FPS;
