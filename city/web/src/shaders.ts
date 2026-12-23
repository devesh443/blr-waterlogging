/** GLSL shared by ground, buildings, trees and raised roads. World: x east, y up, z south, in metres. */
const COMMON = /* glsl */ `
precision highp float; precision highp int; precision highp sampler2D;
uniform sampler2D uGround; uniform float uEx, uDetail; uniform vec3 uEye;
uniform mat4 uProj, uView;
const float HALF = 17500.0;
float groundAt(vec2 p) { return texture(uGround, (p / 35.0 + 0.5) / 1001.0).r * uEx; }
vec3 place(vec2 p, float up) { return vec3(p.x - HALF, up, HALF - p.y); }
`;
const LIGHT = /* glsl */ `
precision highp float; precision highp int; precision highp sampler2D;
uniform vec3 uSun, uSunCol, uSky, uHaze, uEye; uniform float uNight, uFog, uShade;
uniform sampler2D uShadow; uniform mat4 uSunMat; uniform float uTexel, uBias, uStep;
in vec3 vPos; out vec4 outCol;
float hash(vec2 p) { p = fract(p * vec2(0.1031, 0.1030)); p += dot(p, p.yx + 33.33); return fract((p.x + p.y) * p.x); }
float lit(vec3 n) {
  if (uShade < 0.5) return 1.0;
  vec4 q = uSunMat * vec4(vPos + n * max(0.8, 1.9 * uStep), 1.0); vec3 c = q.xyz * 0.5 + 0.5;
  if (any(lessThan(c.xy, vec2(0.002))) || any(greaterThan(c.xy, vec2(0.998))) || c.z > 1.0) return 1.0;
  float s = 0.0;
  for (int i = 0; i < 9; i++) { vec2 o = vec2(float(i % 3) - 1.0, float(i / 3) - 1.0) * uTexel * 1.1; s += step(c.z - uBias, texture(uShadow, c.xy + o).r); }
  vec2 e = abs(c.xy - 0.5) * 2.0; return mix(s / 9.0, 1.0, smoothstep(0.85, 1.0, max(e.x, e.y)));
}
vec3 shade(vec3 col, vec3 n, float ao) {
  float d = max(dot(n, uSun), 0.0); if (d > 0.0) d *= lit(n);
  vec3 amb = mix(uHaze * 0.30, uSky * 0.62 + uHaze * 0.08, n.y * 0.5 + 0.5);
  return col * (uSunCol * d + amb * ao);
}
vec3 finish(vec3 c) {
  float r = distance(vPos, uEye); float f = 1.0 - exp(-pow(r * uFog, 1.35));
  vec3 dir = (vPos - uEye) / max(r, 1.0);
  vec3 haze = mix(uHaze, uSunCol * 0.6 + uHaze * 0.5, pow(max(dot(dir, uSun), 0.0), 8.0) * 0.35 * (1.0 - uNight));
  vec2 rim = 17500.0 - abs(vPos.xz); f = max(f, 1.0 - smoothstep(0.0, 1400.0, min(rim.x, rim.y)));
  c = mix(c, haze, clamp(f, 0.0, 1.0));
  c = c * (2.51 * c + 0.03) / (c * (2.43 * c + 0.59) + 0.14);
  return pow(clamp(c, 0.0, 1.0), vec3(1.0 / 2.2));
}
vec3 lin(vec3 c) { return pow(c, vec3(2.2)); }
`;
/** Small buildings grow out of the ground as you come closer, so nothing pops. */
const GROW = /* glsl */ `
float grow(float size, float dist) { float least = pow(dist / uDetail, 2.0); return smoothstep(least, least * 1.5 + 0.01, size); }
`;
const FACADE = /* glsl */ `
in vec3 vN; in vec4 vWall; flat in vec3 vId;
uniform float uPicked; flat in float vPick;
vec3 paintOf(float kind, float s) {
  if (kind < 0.5 || kind > 5.5) return s < 0.22 ? vec3(.90,.87,.80) : s < 0.40 ? vec3(.88,.80,.66) : s < 0.52 ? vec3(.80,.72,.63) : s < 0.64 ? vec3(.86,.85,.83) : s < 0.73 ? vec3(.83,.66,.55) : s < 0.80 ? vec3(.74,.80,.79) : s < 0.86 ? vec3(.86,.76,.52) : vec3(.78,.76,.72);
  if (kind < 1.5) return s < 0.5 ? vec3(.90,.86,.78) : s < 0.8 ? vec3(.87,.78,.67) : vec3(.80,.78,.76);
  if (kind < 2.5) return s < 0.6 ? vec3(.62,.70,.74) : vec3(.74,.75,.75);
  if (kind < 3.5) return s < 0.5 ? vec3(.68,.72,.74) : vec3(.76,.74,.70);
  if (kind < 4.5) return s < 0.5 ? vec3(.84,.66,.54) : vec3(.90,.86,.78);
  return vec3(.93,.88,.76);
}
void main() {
  float kind = vId.x, s = vId.y; vec3 n = normalize(vN), c = lin(paintOf(kind, s)), glow = vec3(0.0);
  float ao = 1.0;
  if (n.y > 0.5) {
    c = mix(c, vec3(dot(c, vec3(.33))), 0.55) * 0.92;
    if (kind == 3.0 || (kind == 0.0 && s > 0.93)) c = s < 0.35 ? lin(vec3(.45,.58,.66)) : s < 0.7 ? lin(vec3(.72,.74,.75)) : lin(vec3(.62,.44,.36));
    else if (s > 0.62 && s < 0.68) c = lin(vec3(.70,.42,.32));
    c *= 0.93 + 0.1 * hash(floor(vPos.xz / 3.0));
  } else {
    ao = mix(0.55, 1.0, smoothstep(0.0, 9.0, vWall.y));
    float far = max(fwidth(vWall.x), fwidth(vWall.y));
    float bay = kind == 2.0 ? 2.4 : 3.2; vec2 g = vec2(vWall.x / bay, vWall.y / 3.1), cell = floor(g), f = fract(g);
    float win = step(kind == 2.0 ? 0.06 : 0.24, f.x) * step(f.x, kind == 2.0 ? 0.94 : 0.76) * step(kind == 2.0 ? 0.2 : 0.32, f.y) * step(f.y, 0.82);
    win *= step(vWall.y + 0.6, vWall.z) * (kind == 3.0 ? 0.25 : 1.0);
    float cover = kind == 2.0 ? 0.55 : 0.26, seen = 1.0 - smoothstep(0.6, 1.8, far);
    float w = mix(cover * (kind == 3.0 ? 0.25 : 1.0), win, seen);
    vec3 glass = mix(vec3(.05,.07,.09), uSky * 0.35, kind == 2.0 ? 0.55 : 0.25);
    c = mix(c, glass, w * 0.8);
    float on = mix(0.05 + 0.13 * s, step(0.66, hash(cell + s * 91.0)), seen);
    glow = mix(vec3(1.0,.72,.38), vec3(.95,.93,.85), step(0.6, hash(cell.yy + s * 7.0)) * seen) * on * w * uNight * (kind == 2.0 ? 0.9 : 0.75);
  }
  vec3 o = shade(c, n, ao) + glow;
  if (vPick > 0.5) o = mix(o, vec3(.62,.16,.86), 0.55) + vec3(.10,.0,.16);
  outCol = vec4(finish(o), 1.0);
}`;
export const DEPTH_FS = `precision mediump float; out vec4 o; void main() { o = vec4(1.0); }`;

export const boxVS = COMMON + GROW + /* glsl */ `
in vec3 position, normal; in vec2 iP; in float iH; in vec4 iD;
uniform vec2 uO; uniform vec4 uPick;
out vec3 vN, vPos; out vec4 vWall; flat out vec3 vId; flat out float vPick;
void main() {
  vec2 at = iP * 3000.0 - 250.0 + uO, wd = iD.xy * 0.25; float a = iD.z * 0.012271846, h = iH * 0.1;
  float g = groundAt(at);
  float k = grow(h * sqrt(wd.x * wd.y), distance(uEye, place(at, g)));
  mat2 r = mat2(cos(a), sin(a), -sin(a), cos(a));
  vec2 p = at + r * (position.xy * wd); float z = position.z > 0.5 ? h * k : -4.0 - (uEx - 1.0) * 0.07 * length(wd);
  if (k <= 0.0) { gl_Position = vec4(0.0, 0.0, 2.0, 1.0); return; }
  vPos = place(p, g + z); vec2 n = r * normal.xy; vN = vec3(n.x, normal.z, -n.y);
  float along = abs(normal.x) > 0.5 ? (position.y + 0.5) * wd.y : (position.x + 0.5) * wd.x;
  vWall = vec4(along, z, h, 0.0); float kind = mod(iD.w, 16.0);
  vId = vec3(kind, fract(iP.x * 917.0 + iP.y * 613.0), 0.0);
  vPick = (uPick.w > 0.5 && distance(at, uPick.xy) < 0.3) ? 1.0 : 0.0;
  gl_Position = uProj * uView * vec4(vPos, 1.0);
}`;
export const boxFS = LIGHT + FACADE;

export const polyVS = COMMON + GROW + /* glsl */ `
in vec2 aP; in vec2 aZ; in vec2 aC; in float aRun; in vec3 aK; // aK: facing, kind + 256 * seed, side in 0.1 m
uniform vec2 uO; uniform vec4 uPick;
out vec3 vN, vPos; out vec4 vWall; flat out vec3 vId; flat out float vPick;
void main() {
  vec2 at = aC * 3000.0 - 250.0 + uO, p = aP * 3000.0 - 250.0 + uO; float h = aZ.y * 0.1, z = aZ.x * 0.1, g = groundAt(at);
  float k = grow(h * aK.z * 0.1, distance(uEye, place(at, g)));
  if (k <= 0.0) { gl_Position = vec4(0.0, 0.0, 2.0, 1.0); return; }
  if (z <= 0.0) z = min(-4.0, groundAt(p) - g - 1.0); else z *= k;
  float turn = aK.x / 65534.0 * 6.2831853, kind = mod(aK.y, 256.0);
  vPos = place(p, g + z); vN = aK.x > 65534.5 ? vec3(0.0, 1.0, 0.0) : vec3(cos(turn), 0.0, -sin(turn)); vWall = vec4(aRun * 0.1, z, h, 0.0);
  vId = vec3(mod(kind, 16.0), floor(aK.y / 256.0) / 255.0, 0.0); vPick = (uPick.w > 0.5 && distance(at, uPick.xy) < 0.3) ? 1.0 : 0.0;
  gl_Position = uProj * uView * vec4(vPos, 1.0);
}`;
export const polyFS = boxFS;

export const groundVS = COMMON + /* glsl */ `
in vec3 position; uniform vec2 uO; out vec3 vPos, vN; out vec2 vUv;
void main() {
  vec2 p = position.xy * 2500.0 + uO; float g = groundAt(p), e = 35.0;
  vN = normalize(vec3(groundAt(p - vec2(e, 0.0)) - groundAt(p + vec2(e, 0.0)), 2.0 * e, groundAt(p + vec2(0.0, e)) - groundAt(p - vec2(0.0, e))));
  vPos = place(p, g - position.z * 12.0 * uEx); vUv = vec2(position.x, 1.0 - position.y); gl_Position = uProj * uView * vec4(vPos, 1.0);
}`;
export const groundFS = LIGHT + /* glsl */ `
in vec3 vN; in vec2 vUv; uniform sampler2D uMap, uMask; uniform float uReady, uDrains, uTime;
float wave(vec2 p) { return sin(p.x * 0.31 + p.y * 0.17) + sin(p.x * 0.13 - p.y * 0.37 + 1.7) + 0.6 * sin(p.x * 0.71 + p.y * 0.59); }
void main() {
  vec3 n = normalize(vN), c = lin(vec3(.714,.671,.592)); vec3 m = vec3(0.0);
  if (uReady > 0.5) { c = lin(texture(uMap, vUv).rgb); m = texture(uMask, vUv).rgb; }
  vec3 o;
  float wet = smoothstep(0.35, 0.65, m.g);
  o = shade(c * (0.96 + 0.08 * hash(floor(vPos.xz * 0.7))), n, 0.9);
  if (wet > 0.0) {
    vec3 v = normalize(uEye - vPos); float far = distance(uEye, vPos), rough = 0.05 / (1.0 + far / 900.0); vec2 q = vPos.xz;
    vec3 w = normalize(vec3((wave(q + 0.5) - wave(q - vec2(0.5, 0.0))) * rough, 1.0, (wave(q.yx) - wave(q.yx + 0.7)) * rough));
    float fr = 0.03 + 0.97 * pow(1.0 - max(dot(w, v), 0.0), 5.0); vec3 r = reflect(-v, w);
    vec3 sky = mix(uHaze, uSky, clamp(r.y * 1.6, 0.0, 1.0)); float gl = pow(max(dot(r, uSun), 0.0), 220.0) * (1.0 - uNight) * lit(vec3(0.0, 1.0, 0.0));
    o = mix(o, lin(vec3(.13,.27,.29)) * (uSky * 0.7 + uSunCol * 0.25) * (1.0 - fr) + sky * fr + uSunCol * gl * 2.5, wet);
  }
  o += vec3(1.0,.58,.22) * m.r * m.r * uNight * 0.24 * (0.55 + 0.45 * exp(-distance(vPos, uEye) / 1500.0) + 0.6 * smoothstep(1500.0, 9000.0, distance(vPos, uEye)));
  if (uDrains > 0.5) { float d = smoothstep(0.25, 0.7, m.b); o = mix(o, vec3(.02,.42,.95) * mix(1.1, 0.8, uNight), d * 0.92); if (wet > 0.0) o = mix(o, vec3(.03,.35,.75) * mix(1.0, .55, uNight), wet * 0.45); }
  outCol = vec4(finish(o), 1.0);
}`;

export const treeVS = COMMON + /* glsl */ `
in vec3 position; in vec2 iP; in float iT; uniform vec2 uO; out vec3 vPos, vN; flat out float vS;
void main() {
  vec2 at = iP * 3000.0 - 250.0 + uO; float h = iT * 0.25, g = groundAt(at), far = distance(uEye, place(at, g));
  float k = 1.0 - smoothstep(uDetail * 0.3 * h * 0.75, uDetail * 0.3 * h, far); 
  if (k <= 0.0) { gl_Position = vec4(0.0, 0.0, 2.0, 1.0); return; }
  float s = fract(iP.x * 517.0 + iP.y * 911.0), r = h * (0.30 + 0.12 * s) + 0.6;
  vec3 q = position * (0.82 + 0.36 * fract(sin(dot(floor(position * 7.0), vec3(12.9, 78.2, 37.7)) + s * 40.0) * 437.5)) * vec3(r, h * 0.40, r) * k; vPos = place(at, g + h * 0.60 * k) + q;
  vN = normalize(position * vec3(1.0, 1.4, 1.0)); vS = s; gl_Position = uProj * uView * vec4(vPos, 1.0);
}`;
export const treeFS = LIGHT + /* glsl */ `
in vec3 vN; flat in float vS;
void main() {
  vec3 c = lin(mix(vec3(.19,.29,.14), vec3(.34,.40,.20), vS));
  vec3 n = normalize(mix(normalize(vN), normalize(cross(dFdx(vPos), dFdy(vPos))), 0.35));
  outCol = vec4(finish(shade(c, n, 0.45 + 0.5 * smoothstep(-0.8, 0.8, n.y))), 1.0);
}`;

export const deckVS = COMMON + /* glsl */ `
in vec3 position, normal; in float aKind; out vec3 vPos, vN; flat out float vK; uniform float uBase;
void main() { vec2 p = position.xy; vPos = place(p, position.z + normal.z * 0.0 + groundAt(p) - groundAt(p) / uEx); vN = vec3(normal.x, normal.z, -normal.y); vK = aKind; gl_Position = uProj * uView * vec4(vPos, 1.0); }`;
export const deckFS = LIGHT + /* glsl */ `
in vec3 vN; flat in float vK;
void main() {
  vec3 n = normalize(vN), c = lin(vK > 1.5 ? vec3(.74,.72,.69) : vK > 0.5 ? vec3(.80,.78,.74) : vec3(.50,.49,.47));
  if (vK == 1.0 && n.y > 0.5) c = lin(vec3(.58,.55,.52));
  if (vK > 1.5) c = mix(c, lin(vec3(.52,.51,.49)), smoothstep(350.0, 1100.0, distance(vPos, uEye)));
  vec3 g = n.y > 0.5 && vK < 0.5 ? vec3(1.0,.58,.22) * uNight * 0.13 : vec3(0.0);
  outCol = vec4(finish(shade(c, n, n.y < -0.5 ? 0.35 : 0.9) + g), 1.0);
}`;

export const skyVS = `precision highp float; in vec3 position; uniform mat4 uInv; out vec3 vDir;
void main() { vec4 p = uInv * vec4(position.xy, 1.0, 1.0); vDir = p.xyz / p.w; gl_Position = vec4(position.xy, 0.99999, 1.0); }`;
export const skyFS = /* glsl */ `
precision highp float; uniform vec3 uSun, uSunCol, uSky, uHaze, uEye; uniform float uNight; in vec3 vDir; out vec4 outCol;
void main() {
  vec3 d = normalize(vDir - uEye); float up = max(d.y, 0.0), s = max(dot(d, uSun), 0.0);
  vec3 c = mix(uHaze, uSky, pow(clamp(up * 1.9, 0.0, 1.0), 0.55));
  c += uSunCol * (pow(s, 900.0) * 6.0 + pow(s, 9.0) * 0.16) * (1.0 - uNight);
  vec3 g = floor(d * 260.0); float st = step(0.9985, fract(sin(dot(g, vec3(12.9898, 78.233, 37.719))) * 43758.5453)); c += vec3(.7,.75,.9) * st * uNight * smoothstep(0.05, 0.4, up) * 0.5;
  c = c * (2.51 * c + 0.03) / (c * (2.43 * c + 0.59) + 0.14);
  outCol = vec4(pow(clamp(c, 0.0, 1.0), vec3(1.0 / 2.2)), 1.0);
}`;
