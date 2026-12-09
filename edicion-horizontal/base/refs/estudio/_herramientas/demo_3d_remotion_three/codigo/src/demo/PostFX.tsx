// Posproceso propio con el EffectComposer de los addons de three: HDR HalfFloat + MSAA 4x → UnrealBloomPass (umbral alto)
// → OutputPass (tone mapping neutral + sRGB) → pase final (desenfoque del latigazo, aberración cromática, viñeta y grano).
//
// Por qué propio y no @react-three/postprocessing: aquel crea el composer en un useEffect + setState, así que el primer
// fotograma de cada pestaña de render sale NEGRO (advance() llega antes de que exista). Aquí se crea en useMemo y se pinta
// en un useLayoutEffect que depende del fotograma: sin useFrame. El render por defecto de R3F (el advance() que hace
// ThreeCanvas) se queda vacío porque la escena está invisible y autoClear=false fuera de este pase.
import { useThree } from "@react-three/fiber";
import { useLayoutEffect, useMemo } from "react";
import * as THREE from "three";
import { EffectComposer } from "three/examples/jsm/postprocessing/EffectComposer.js";
import { OutputPass } from "three/examples/jsm/postprocessing/OutputPass.js";
import { RenderPass } from "three/examples/jsm/postprocessing/RenderPass.js";
import { ShaderPass } from "three/examples/jsm/postprocessing/ShaderPass.js";
import { UnrealBloomPass } from "three/examples/jsm/postprocessing/UnrealBloomPass.js";

const PaseFinal = {
  uniforms: {
    tDiffuse: { value: null as THREE.Texture | null },
    uRes: { value: new THREE.Vector2(1920, 1080) },
    uSemilla: { value: 0 },
    uBlur: { value: new THREE.Vector2(0, 0) },
    uCA: { value: 0.0018 },
    uGrano: { value: 0.045 },
    uVineta: { value: 0.38 },
  },
  vertexShader: /* glsl */ `
    varying vec2 vUv;
    void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }
  `,
  fragmentShader: /* glsl */ `
    uniform sampler2D tDiffuse;
    uniform vec2 uRes;
    uniform float uSemilla;
    uniform vec2 uBlur;
    uniform float uCA;
    uniform float uGrano;
    uniform float uVineta;
    varying vec2 vUv;
    float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
    vec3 muestra(vec2 uv, vec2 d) {
      // aberración cromática radial muy leve
      vec2 off = d * uCA * (0.4 + 2.2 * dot(d, d));
      return vec3(texture2D(tDiffuse, uv + off).r, texture2D(tDiffuse, uv).g, texture2D(tDiffuse, uv - off).b);
    }
    void main() {
      vec2 d = vUv - 0.5;
      vec3 col = vec3(0.0);
      float pasos = length(uBlur) > 0.0005 ? 12.0 : 1.0;
      for (int i = 0; i < 12; i++) {
        if (float(i) >= pasos) break;
        float k = pasos > 1.0 ? (float(i) / (pasos - 1.0) - 0.5) : 0.0;
        col += muestra(clamp(vUv + uBlur * k, 0.0, 1.0), d);
      }
      col /= pasos;
      // viñeta suave
      float r = length(d * vec2(1.0, 0.82));
      col *= mix(1.0, smoothstep(0.86, 0.22, r), uVineta);
      // grano de película (depende del fotograma: determinista)
      float n = hash(vUv * uRes + vec2(uSemilla * 17.13, uSemilla * 5.71)) - 0.5;
      float lum = dot(col, vec3(0.2126, 0.7152, 0.0722));
      col += n * uGrano * (0.55 + 0.45 * (1.0 - clamp(lum, 0.0, 1.0)));
      gl_FragColor = vec4(max(col, vec3(0.0)), 1.0);
    }
  `,
};

export const PostFX: React.FC<{
  camera: THREE.PerspectiveCamera;
  width: number;
  height: number;
  frame: number;
  blur: [number, number];
  bloom?: { fuerza: number; radio: number; umbral: number };
}> = ({ camera, width, height, frame, blur, bloom = { fuerza: 0.7, radio: 0.45, umbral: 1.0 } }) => {
  const gl = useThree((s) => s.gl);
  const scene = useThree((s) => s.scene);

  const fx = useMemo(() => {
    const rt = new THREE.WebGLRenderTarget(width, height, { type: THREE.HalfFloatType, samples: 4 });
    const composer = new EffectComposer(gl, rt);
    composer.setPixelRatio(1);
    composer.setSize(width, height);
    composer.addPass(new RenderPass(scene, camera));
    const bloomPass = new UnrealBloomPass(new THREE.Vector2(width, height), bloom.fuerza, bloom.radio, bloom.umbral);
    composer.addPass(bloomPass);
    composer.addPass(new OutputPass());
    const final = new ShaderPass(PaseFinal);
    final.uniforms.uRes.value.set(width, height);
    composer.addPass(final);
    return { composer, final, bloomPass };
  }, [gl, scene, camera, width, height, bloom.fuerza, bloom.radio, bloom.umbral]);

  useLayoutEffect(() => {
    return () => fx.composer.dispose();
  }, [fx]);

  useLayoutEffect(() => {
    gl.toneMapping = THREE.NeutralToneMapping;
    gl.toneMappingExposure = 1.0;
    fx.final.uniforms.uSemilla.value = frame % 97;
    fx.final.uniforms.uBlur.value.set(blur[0], blur[1]);
    scene.visible = true;
    gl.autoClear = true;
    fx.composer.render();
    scene.visible = false;
    gl.autoClear = false;
  });

  return null;
};
