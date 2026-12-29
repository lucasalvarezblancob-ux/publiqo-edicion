import React from "react";
import { Composition } from "remotion";
void Composition; // con ningún vídeo todavía, tsc paraba: «'Composition' is declared but its value is never read»
// IMPORTS-VIDEOS (herramientas/montaje/nuevo_video.py añade aquí una línea por vídeo; no borres este comentario)

// Cada vídeo vive en src/videos/<slug>/ (Capas.tsx + capas.json) y sus archivos en public/<slug>/.
// Solo se registran CAPAS gráficas con transparencia: el montaje lo hace ffmpeg (herramientas/montaje/paso4_render.py).
export const RemotionRoot: React.FC = () => {
  return (
    <>
      {/* COMPOSICIONES (nuevo_video.py añade aquí una línea por vídeo; no borres este comentario) */}
    </>
  );
};
