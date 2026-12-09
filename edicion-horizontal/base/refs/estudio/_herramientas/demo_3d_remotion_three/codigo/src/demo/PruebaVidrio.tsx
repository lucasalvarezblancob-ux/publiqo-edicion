// Prueba mínima de la vía: un panel de vidrio con bloom, para comprobar que el WebGL del render no sale negro.
import { ThreeCanvas } from "@remotion/three";
import { useMemo } from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import * as THREE from "three";
import { Cupula, Entorno } from "./Mundo";
import { PostFX } from "./PostFX";
import { lin } from "./materiales";

const Contenido: React.FC = () => {
  const frame = useCurrentFrame();
  const cam = useMemo(() => {
    const c = new THREE.PerspectiveCamera(35, 16 / 9, 0.1, 1200);
    c.position.set(0, 0, 9);
    c.lookAt(0, 0, 0);
    return c;
  }, []);
  return (
    <>
      <Entorno />
      <Cupula t={frame / 30} />
      <mesh position={[0.6, 0.2, -2.5]}>
        <sphereGeometry args={[0.7, 32, 32]} />
        <meshBasicMaterial color={lin("#E6EC52", 6)} />
      </mesh>
      <mesh rotation={[0.08, 0.25 + frame * 0.01, 0]}>
        <boxGeometry args={[4, 2.4, 0.2]} />
        <meshPhysicalMaterial transmission={1} roughness={0.4} thickness={0.8} ior={1.5} clearcoat={0.7} />
      </mesh>
      <PostFX camera={cam} width={1920} height={1080} frame={frame} blur={[0, 0]} />
    </>
  );
};

export const PruebaVidrio: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "red" }}>
      <ThreeCanvas width={width} height={height} frameloop="never" dpr={1} gl={{ antialias: false }}>
        <Contenido />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
