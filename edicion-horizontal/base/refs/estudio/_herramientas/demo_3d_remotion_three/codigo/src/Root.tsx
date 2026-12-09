import { Composition } from "remotion";
import "./fuentes";
import { Ironman } from "./demo/Ironman";
import { PruebaVidrio } from "./demo/PruebaVidrio";
import { DURACION, FPS, H, W } from "./demo/escena";

export const RemotionRoot = () => (
  <>
    <Composition id="Ironman703" component={Ironman} durationInFrames={DURACION} fps={FPS} width={W} height={H} />
    <Composition id="PruebaVidrio" component={PruebaVidrio} durationInFrames={30} fps={30} width={1920} height={1080} />
  </>
);
