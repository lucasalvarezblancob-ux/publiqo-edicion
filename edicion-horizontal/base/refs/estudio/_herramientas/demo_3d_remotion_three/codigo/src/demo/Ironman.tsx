import { ThreeCanvas } from "@remotion/three";
import { useMemo } from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import * as THREE from "three";
import { FOV, FPS, H, W, camara, camaraThree, vectorBlur } from "./escena";
import { Confeti, Cupula, Entorno, Paneles, Paralaje, Tubo } from "./Mundo";
import { PostFX } from "./PostFX";
import { Textos } from "./Textos";

const Escena3D: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const cam = useMemo(() => new THREE.PerspectiveCamera(FOV, W / H, 0.1, 1200), []);
  camaraThree(camara(t), cam);
  return (
    <>
      <Entorno />
      <Cupula t={t} />
      <Paralaje t={t} />
      <Tubo t={t} />
      <Paneles t={t} />
      <Confeti t={t} />
      {/* Siempre el último: pinta cuando todo lo demás ya está actualizado */}
      <PostFX camera={cam} width={W} height={H} frame={frame} blur={vectorBlur(t)} />
    </>
  );
};

export const Ironman: React.FC = () => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "#04040c" }}>
      <ThreeCanvas
        width={width}
        height={height}
        frameloop="never"
        dpr={1}
        gl={{ antialias: false, alpha: false, powerPreference: "high-performance", stencil: false }}
      >
        <Escena3D />
      </ThreeCanvas>
      <Textos t={frame / FPS} frame={frame} />
    </AbsoluteFill>
  );
};
