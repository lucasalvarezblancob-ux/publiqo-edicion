// Entrada propia (el Root.tsx entero no compila: la limpieza borró archivos de public/ que importan otros edits).
import React from "react";
import { registerRoot } from "remotion";
import { PrimeraSalidaBiciComp } from "./PrimeraSalidaBici";
registerRoot(() => React.createElement(PrimeraSalidaBiciComp));
