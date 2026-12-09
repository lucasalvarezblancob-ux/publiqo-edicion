// Fuentes de marca cargadas desde archivos locales (public/fonts, sacadas de @fontsource): nada de internet en el render.
import { loadFont } from "@remotion/fonts";
import { staticFile } from "remotion";

export const ANTON = "Anton";
export const MONT = "Montserrat";

loadFont({ family: ANTON, url: staticFile("fonts/anton-latin-400-normal.woff2"), weight: "400", format: "woff2" });
loadFont({ family: ANTON, url: staticFile("fonts/anton-latin-ext-400-normal.woff2"), weight: "400", format: "woff2", unicodeRange: "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF" });
loadFont({ family: MONT, url: staticFile("fonts/montserrat-latin-800-normal.woff2"), weight: "800", format: "woff2" });
loadFont({ family: MONT, url: staticFile("fonts/montserrat-latin-ext-800-normal.woff2"), weight: "800", format: "woff2", unicodeRange: "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF" });
