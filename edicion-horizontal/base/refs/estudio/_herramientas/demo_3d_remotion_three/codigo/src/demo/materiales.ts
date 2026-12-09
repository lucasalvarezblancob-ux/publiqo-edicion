import * as THREE from "three";
import { ACENTO } from "./escena";

export const lin = (hex: string, k = 1) => new THREE.Color(hex).multiplyScalar(k);

// Cúpula de fondo: manchas de degradado suaves (violeta, azul, verde azulado y un toque naranja). Nada de rosa.
export const materialCupula = () =>
  new THREE.ShaderMaterial({
    side: THREE.BackSide,
    depthWrite: false,
    uniforms: {
      uT: { value: 0 },
      uGanancia: { value: 0.38 },
      cBase: { value: lin("#04040c") },
      cBase2: { value: lin("#0b0a24") },
      cV: { value: lin("#5b3fd6") },
      cB: { value: lin("#1f6feb") },
      cT: { value: lin("#14b8a6") },
      cO: { value: lin("#ff8a4c") },
    },
    vertexShader: /* glsl */ `
      varying vec3 vDir;
      void main() { vDir = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }
    `,
    fragmentShader: /* glsl */ `
      uniform float uT;
      uniform vec3 cBase, cBase2, cV, cB, cT, cO;
      uniform float uGanancia;
      varying vec3 vDir;
      float blob(vec3 d, vec3 c, float s) { float x = clamp(dot(d, normalize(c)), 0.0, 1.0); return pow(x, s); }
      void main() {
        vec3 d = normalize(vDir);
        float w = uT * 0.08;
        vec3 col = mix(cBase, cBase2, clamp(0.5 - d.y * 0.6, 0.0, 1.0));
        col += cV * blob(d, vec3(-0.55 + 0.05 * sin(w), 0.32, -0.78), 5.0) * 0.42;
        col += cB * blob(d, vec3(0.42, -0.28 + 0.04 * cos(w), -0.86), 5.5) * 0.40;
        col += cT * blob(d, vec3(0.05, 0.6, -0.8), 9.0) * 0.30;
        col += cO * blob(d, vec3(0.78, 0.18, -0.6 + 0.04 * sin(w * 1.3)), 14.0) * 0.30;
        col += cV * blob(d, vec3(-0.12, -0.55, -0.82), 7.0) * 0.30;
        col += cB * blob(d, vec3(-0.88, -0.12, -0.46), 6.0) * 0.30;
        col += cT * blob(d, vec3(0.62, -0.6, -0.5), 10.0) * 0.22;
        col += cV * blob(d, vec3(0.3, 0.35, -0.9), 12.0) * 0.20;
        col += cO * blob(d, vec3(-0.35, 0.05, -0.94), 22.0) * 0.12;
        gl_FragColor = vec4(min(col * uGanancia, vec3(0.5)), 1.0);
      }
    `,
  });

// Línea que brilla: se dibuja hasta uProgreso (coordenada u del tubo), con la cabeza más brillante.
export const materialLinea = (o: { intensidad: number; cabeza: number; ancho: number; opacidad?: number; fundido?: number; transparente?: boolean; color?: string }) =>
  new THREE.ShaderMaterial({
    transparent: !!o.transparente,
    depthWrite: !o.transparente,
    uniforms: {
      uColor: { value: lin(o.color ?? ACENTO) },
      uInt: { value: o.intensidad },
      uCabeza: { value: o.cabeza },
      uAncho: { value: o.ancho },
      uProgreso: { value: 1 },
      uOpacidad: { value: o.opacidad ?? 1 },
      uFundido: { value: o.fundido ?? 0 },
      uFase: { value: 0 },
      uCola: { value: 1 },
      uMin: { value: 1 },
      uAmp: { value: 0 },
      uFrec: { value: 0 },
    },
    vertexShader: /* glsl */ `
      uniform float uFase, uAmp, uFrec;
      varying vec2 vUv;
      void main() {
        vUv = uv;
        vec3 p = position;
        // ondas: solo si uAmp > 0 (tubo recto a lo largo de x)
        float env = sin(3.14159 * clamp(uv.x, 0.0, 1.0));
        p.y += uAmp * env * sin(uFrec * p.x + uFase) + uAmp * 0.35 * env * sin(uFrec * 2.3 * p.x - uFase * 1.4);
        gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0);
      }
    `,
    fragmentShader: /* glsl */ `
      uniform vec3 uColor;
      uniform float uInt, uCabeza, uAncho, uProgreso, uOpacidad, uFundido, uCola, uMin;
      varying vec2 vUv;
      void main() {
        float u = vUv.x;
        if (u > uProgreso) discard;
        float dist = max(uProgreso - u, 0.0) / max(uAncho, 1e-4);
        float cab = exp(-dist * dist);
        float a = uOpacidad;
        if (uFundido > 0.0) a *= smoothstep(0.0, uFundido, u) * smoothstep(1.0, 1.0 - uFundido, u);
        float cola = mix(uMin, 1.0, exp(-max(uProgreso - u, 0.0) / max(uCola, 1e-4)));
        gl_FragColor = vec4(uColor * (uInt * cola + uCabeza * cab), a);
      }
    `,
  });

// Anillo de progreso: se llena por ángulo desde arriba en sentido horario.
export const materialAnillo = (intensidad: number, opacidad: number, color = ACENTO) =>
  new THREE.ShaderMaterial({
    transparent: opacidad < 1,
    depthWrite: opacidad >= 1,
    uniforms: { uColor: { value: lin(color) }, uInt: { value: intensidad }, uProgreso: { value: 1 }, uOpacidad: { value: opacidad } },
    vertexShader: /* glsl */ `
      varying vec3 vP;
      void main() { vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }
    `,
    fragmentShader: /* glsl */ `
      uniform vec3 uColor; uniform float uInt, uProgreso, uOpacidad;
      varying vec3 vP;
      void main() {
        float a = atan(vP.x, vP.y); // 0 arriba, positivo hacia la derecha
        float f = (a < 0.0 ? a + 6.28318 : a) / 6.28318;
        if (f > uProgreso) discard;
        float cab = exp(-pow(max(uProgreso - f, 0.0) / 0.035, 2.0));
        gl_FragColor = vec4(uColor * (uInt + 5.0 * cab * step(0.001, uProgreso) * step(uProgreso, 0.999)), uOpacidad);
      }
    `,
  });
