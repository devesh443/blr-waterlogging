import * as T from 'three';
import { MapControls } from 'three/examples/jsm/controls/MapControls.js';
import { boxFS, boxVS, deckFS, deckVS, DEPTH_FS, groundFS, groundVS, polyFS, polyVS, skyFS, skyVS, treeFS, treeVS } from './shaders.ts';
import { BLOCK, COUNT, SIZE, TILE, countBig, decode, fromText, heightFrom, unpack, type Tile } from './tile.ts';
import { STRIDE, polyMesh, type PolyMesh } from './mesh.ts';
import { paint } from './paint.ts';
import { drawNames, search, sortNames, uniqueSlugs, type Name } from './names.ts';
import { pickBox, type Hit } from './pick.ts';
import { sun } from './sun.ts';

const $ = <E extends HTMLElement = HTMLElement>(id: string) => document.getElementById(id) as E;
const HALF = SIZE / 2, STEP = 35, NODES = 1001;
const small = matchMedia('(max-width: 700px), (pointer: coarse)').matches;
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
let broken = false, early = false; // early: someone searched before the names were in
const json = async <X>(url: string): Promise<X> => { const r = await fetch(url); if (!r.ok) throw new Error(`${url}: ${r.status}`); return r.json() as Promise<X>; };
const say = (s: string) => { $('load').textContent = s; $('load').hidden = !s; };

type U = Record<string, T.IUniform>;
interface Cell {
  x: number; y: number; o: T.Vector2; buf?: ArrayBuffer; tile?: Tile; asked?: boolean; px: number; want: number; painting?: boolean;
  ground: T.Mesh; box?: T.Mesh; poly?: T.Mesh; tree?: T.Mesh; mesh?: PolyMesh; low: number; high: number; dist: number; seen: boolean;
}

async function get(url: string, tell?: (n: number) => void): Promise<ArrayBuffer> {
  const r = await fetch(url);
  if (!r.ok) throw new Error(`${url}: ${r.status}`);
  if (!tell || !r.body) return fromText(await r.text());
  const read = r.body.pipeThrough(new TextDecoderStream()).getReader();
  let text = '';
  for (;;) { const { done, value } = await read.read(); if (done) return fromText(text); text += value; tell(text.length * 0.75); }
}

class Helpers {
  private next = 1; private wait = new Map<number, (m: any) => void>(); private pool: Worker[] = []; private turn = 0;
  constructor(n: number) {
    try {
      if (typeof OffscreenCanvas === 'undefined' || !new OffscreenCanvas(1, 1).getContext('2d')) return;
      for (let i = 0; i < n; i++) {
        const w = new Worker(new URL('worker.js', document.baseURI), { type: 'module' });
        w.onmessage = e => { this.wait.get(e.data.id)?.(e.data); this.wait.delete(e.data.id); };
        w.onerror = () => { this.pool = []; for (const f of this.wait.values()) f({ error: 'no worker' }); this.wait.clear(); };
        this.pool.push(w);
      }
    } catch { this.pool = []; }
  }
  private ask(m: object): Promise<any> {
    const id = this.next++, w = this.pool[this.turn++ % this.pool.length];
    return new Promise(done => { this.wait.set(id, done); w.postMessage({ id, ...m }); });
  }
  async mesh(buf: ArrayBuffer): Promise<PolyMesh> {
    if (this.pool.length) { const r = await this.ask({ job: 'load', buf }); if (!r.error) return r.mesh; }
    return polyMesh(decode(buf).polys);
  }
  async paint(buf: ArrayBuffer, px: number, mask: number): Promise<[TexImageSource, TexImageSource]> {
    if (this.pool.length) { const r = await this.ask({ job: 'paint', buf, px, mask }); if (!r.error) return [r.image, r.masks]; }
    const a = document.createElement('canvas'), b = document.createElement('canvas'); a.width = a.height = px; b.width = b.height = mask;
    paint(a.getContext('2d')!, b.getContext('2d')!, decode(buf), px, mask);
    return [a, b];
  }
}

async function start(): Promise<void> {
  const view = $<HTMLCanvasElement>('view'), over = $<HTMLCanvasElement>('names');
  let gl: T.WebGLRenderer;
  try { gl = new T.WebGLRenderer({ canvas: view, antialias: !small, powerPreference: 'high-performance' }); }
  catch { say('This browser cannot draw 3D (WebGL 2 is off). Try a current Chrome, Edge, Firefox or Safari.'); return; }
  gl.outputColorSpace = T.LinearSRGBColorSpace; gl.autoClear = false; // the shaders write screen colours themselves

  say('Loading the ground');
  const [ground, raised, names, info] = await Promise.all([
    get('ground.txt', n => { if (!broken) say(`Loading the ground: ${(n / 1e6).toFixed(1)} MB`); }),
    json<[number, number, number[], number[]][]>('raised.json'),
    json<Name[]>('names.json'), json<{ stats: Record<string, number>; named: [string, number, number][] }>('info.json'),
  ]);
  const G = Float32Array.from(new Uint16Array(ground), v => v / 100);
  const halves = new Uint16Array(G.length); for (let i = 0; i < G.length; i++) halves[i] = T.DataUtils.toHalfFloat(G[i]);
  const gtex = new T.DataTexture(halves, NODES, NODES, T.RedFormat, T.HalfFloatType);
  gtex.magFilter = gtex.minFilter = T.LinearFilter; gtex.needsUpdate = true;
  const plain = (x: number, y: number) => { // metres above the lowest ground, not exaggerated
    const u = Math.min(Math.max(x / STEP, 0), NODES - 1.001), v = Math.min(Math.max(y / STEP, 0), NODES - 1.001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * NODES + i;
    return (G[k] * (1 - a) + G[k + 1] * a) * (1 - b) + (G[k + NODES] * (1 - a) + G[k + NODES + 1] * a) * b;
  };

  // ---- shared uniforms
  const u: U = {
    uGround: { value: gtex }, uEx: { value: 1 }, uDetail: { value: small ? 260 : 420 }, uEye: { value: new T.Vector3() }, uProj: { value: new T.Matrix4() }, uView: { value: new T.Matrix4() },
    uSun: { value: new T.Vector3(0, 1, 0) }, uSunCol: { value: new T.Vector3() }, uSky: { value: new T.Vector3() }, uHaze: { value: new T.Vector3() }, uNight: { value: 0 }, uFog: { value: 1 / 26000 },
    uShade: { value: 0 }, uShadow: { value: null }, uSunMat: { value: new T.Matrix4() }, uTexel: { value: 1 / 2048 }, uBias: { value: 0.001 }, uStep: { value: 1 }, uPick: { value: new T.Vector4() }, uDrains: { value: 0 }, uTime: { value: 0 }, uInv: { value: new T.Matrix4() }, uBase: { value: 0 },
  };
  const mat = (vs: string, fs: string, own: U = {}, more: Partial<T.ShaderMaterialParameters> = {}) =>
    new T.RawShaderMaterial({ vertexShader: vs, fragmentShader: fs, glslVersion: T.GLSL3, uniforms: { ...u, ...own }, ...more });
  const scene = new T.Scene(); scene.matrixWorldAutoUpdate = false;
  const cam = new T.PerspectiveCamera(42, 1, 5, 120000), dummy = new T.Camera();
  const mesh = (g: T.BufferGeometry, m: T.Material, vs?: string, own?: U) => {
    g.boundingSphere = new T.Sphere(new T.Vector3(), 1e6);
    const o = new T.Mesh(g, m); o.frustumCulled = false; o.matrixAutoUpdate = false;
    if (vs) o.userData.depth = mat(vs, DEPTH_FS, own, { side: T.DoubleSide });
    scene.add(o); return o;
  };

  const sky = mesh(new T.BufferGeometry().setAttribute('position', new T.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3)), mat(skyVS, skyFS, {}, { depthWrite: false, depthTest: false }));
  sky.renderOrder = -1;

  // ---- ground patches, fine and coarse, each with a skirt that hides the seams between them
  function patchOf(seg: number): T.BufferGeometry {
    const n = seg + 1, p: number[] = [], ix: number[] = [];
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { p.push(i / seg, j / seg, 0); if (i < seg && j < seg) { const k = j * n + i; ix.push(k, k + 1, k + n + 1, k, k + n + 1, k + n); } }
    const rim: number[] = []; for (let i = 0; i < seg; i++) rim.push(i); for (let j = 0; j < seg; j++) rim.push(j * n + seg); for (let i = seg; i > 0; i--) rim.push(seg * n + i); for (let j = seg; j > 0; j--) rim.push(j * n);
    const low = p.length / 3; for (const k of rim) p.push(p[3 * k], p[3 * k + 1], 1);
    rim.forEach((k, i) => { const m = (i + 1) % rim.length; ix.push(k, low + i, low + m, k, low + m, rim[m]); });
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array(p), 3)); g.setIndex(ix); return g;
  }
  const fine = patchOf(72), coarse = patchOf(24);

  // ---- a box without a floor: walls and roof
  const bp: number[] = [], bn: number[] = [], bi: number[] = [];
  const face = (n: number[], c: number[][]) => { const k = bp.length / 3; for (const p of c) { bp.push(...p); bn.push(...n); } bi.push(k, k + 1, k + 2, k, k + 2, k + 3); };
  const m = 0.5;
  face([0, -1, 0], [[-m, -m, 0], [m, -m, 0], [m, -m, 1], [-m, -m, 1]]); face([1, 0, 0], [[m, -m, 0], [m, m, 0], [m, m, 1], [m, -m, 1]]);
  face([0, 1, 0], [[m, m, 0], [-m, m, 0], [-m, m, 1], [m, m, 1]]); face([-1, 0, 0], [[-m, m, 0], [-m, -m, 0], [-m, -m, 1], [-m, m, 1]]);
  face([0, 0, 1], [[-m, -m, 1], [m, -m, 1], [m, m, 1], [-m, m, 1]]);
  const unit = { p: new T.BufferAttribute(new Float32Array(bp), 3), n: new T.BufferAttribute(new Float32Array(bn), 3), i: new T.BufferAttribute(new Uint16Array(bi), 1) };
  const ico = new T.IcosahedronGeometry(1, 1), icoP = ico.getAttribute('position');

  // ---- tiles
  const cells: Cell[] = [], blank = new T.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1); blank.needsUpdate = true;
  for (let x = 0; x < COUNT; x++) for (let y = 0; y < COUNT; y++) {
    const o = new T.Vector2(x * TILE, y * TILE), own: U = { uO: { value: o }, uMap: { value: blank }, uMask: { value: blank }, uReady: { value: 0 } };
    let low = 1e9, high = -1e9;
    for (let b = 0; b <= 10; b++) for (let a = 0; a <= 10; a++) { const h = plain(o.x + a * 250, o.y + b * 250); low = Math.min(low, h); high = Math.max(high, h); }
    cells.push({ x, y, o, px: 0, want: 0, ground: mesh(coarse, mat(groundVS, groundFS, own)), low, high, dist: 1e9, seen: true });
  }
  const helpers = new Helpers(small ? 1 : Math.min(3, Math.max(1, (navigator.hardwareConcurrency || 4) - 2)));
  let dirty = 3, shadowDirty = true, loaded = 0;
  const wake = (n = 2) => { dirty = Math.max(dirty, n); };

  function build(c: Cell, buf: ArrayBuffer): void {
    const t = c.tile = decode(buf); c.buf = buf; const own: U = { uO: { value: c.o } }; 
    const g = new T.InstancedBufferGeometry(), b = t.boxes;
    g.setAttribute('position', unit.p); g.setAttribute('normal', unit.n); g.setIndex(unit.i);
    const iP = new Uint16Array(b.n * 2), iD = new Uint8Array(b.n * 4);
    for (let i = 0; i < b.n; i++) { iP[2 * i] = b.x[i]; iP[2 * i + 1] = b.y[i]; iD[4 * i] = b.w[i]; iD[4 * i + 1] = b.d[i]; iD[4 * i + 2] = b.a[i]; iD[4 * i + 3] = b.kind[i]; }
    g.setAttribute('iP', new T.InstancedBufferAttribute(iP, 2, true)); g.setAttribute('iH', new T.InstancedBufferAttribute(b.h, 1)); g.setAttribute('iD', new T.InstancedBufferAttribute(iD, 4));
    g.instanceCount = 0; c.box = mesh(g, mat(boxVS, boxFS, own), boxVS, own);
    const f = new T.InstancedBufferGeometry(), r = t.trees; f.setAttribute('position', icoP);
    const tP = new Uint16Array(r.n * 2); for (let i = 0; i < r.n; i++) { tP[2 * i] = r.x[i]; tP[2 * i + 1] = r.y[i]; }
    f.setAttribute('iP', new T.InstancedBufferAttribute(tP, 2, true)); f.setAttribute('iT', new T.InstancedBufferAttribute(r.h, 1)); f.instanceCount = 0;
    c.tree = mesh(f, mat(treeVS, treeFS, own), treeVS, own);
    for (let i = 0; i < Math.min(b.n, 40); i++) c.high = Math.max(c.high, c.low + 20 + b.h[i] / 10);
    for (let i = 0; i < t.polys.n; i++) c.high = Math.max(c.high, c.low + 20 + t.polys.h[i] / 10);
    void helpers.mesh(buf).then(pm => {
      const q = new T.BufferGeometry(), n = pm.verts.byteLength / STRIDE;
      if (!n) return;
      const w = new T.InterleavedBuffer(new Uint16Array(pm.verts), STRIDE / 2), part = (size: number, at: number, unit = false) => new T.InterleavedBufferAttribute(w, size, at, unit);
      q.setAttribute('aP', part(2, 0, true)); q.setAttribute('aZ', part(2, 2)); q.setAttribute('aC', part(2, 4, true)); q.setAttribute('aRun', part(1, 6)); q.setAttribute('aK', part(3, 7));
      q.setIndex(new T.BufferAttribute(pm.index, 1)); q.setDrawRange(0, 0); c.mesh = pm; c.poly = mesh(q, mat(polyVS, polyFS, own), polyVS, own); shadowDirty = true; wake();
    });
    shadowDirty = true; wake();
  }

  // ---- raised roads and metro
  {
    const pos: number[] = [], nor: number[] = [], kin: number[] = [], idx: number[] = [];
    const quad = (a: number[], b: number[], c: number[], d: number[], n: number[], k: number) => { const s = kin.length; for (const p of [a, b, c, d]) { pos.push(...p); nor.push(...n); kin.push(k); } idx.push(s, s + 1, s + 2, s, s + 2, s + 3); };
    for (const [cls, wide, p, lift] of raised) {
      const n = p.length / 3, k = cls >= 20 ? 1 : 0, w = wide / 2; let run = 14;
      const L: number[][] = [], R: number[][] = [];
      for (let i = 0; i < n; i++) {
        const a = Math.max(0, i - 1) * 3, b = Math.min(n - 1, i + 1) * 3; let dx = p[b] - p[a], dy = p[b + 1] - p[a + 1]; const l = Math.hypot(dx, dy) || 1; dx /= l; dy /= l;
        L.push([p[3 * i] - dy * w, p[3 * i + 1] + dx * w, p[3 * i + 2] + 0.2]); R.push([p[3 * i] + dy * w, p[3 * i + 1] - dx * w, p[3 * i + 2] + 0.2]);
      }
      const up = (v: number[], z: number) => [v[0], v[1], v[2] + z];
      for (let i = 0; i + 1 < n; i++) {
        const dx = p[3 * i + 3] - p[3 * i], dy = p[3 * i + 4] - p[3 * i + 1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l;
        quad(R[i], R[i + 1], L[i + 1], L[i], [0, 0, 1], k);
        for (const [S, s] of [[L, 1], [R, -1]] as const) {
          quad(up(S[i], -1.4), up(S[i + 1], -1.4), up(S[i + 1], 0.9), up(S[i], 0.9), [nx * s, ny * s, 0], 2);
          quad(up(S[i], 0), up(S[i + 1], 0), up(S[i + 1], 0.9), up(S[i], 0.9), [-nx * s, -ny * s, 0], 2);
        }
        quad(up(L[i], -1.4), up(L[i + 1], -1.4), up(R[i + 1], -1.4), up(R[i], -1.4), [0, 0, -1], 2);
        run += l;
        if (run >= 28 && lift[i] > 4) { // a pier
          run = 0; const x = p[3 * i], y = p[3 * i + 1], t = p[3 * i + 2] - 1.2, b = t - lift[i] - 1, r = 1;
          for (const [ax, ay, bx, by, qx, qy] of [[-r, -r, r, -r, 0, -1], [r, -r, r, r, 1, 0], [r, r, -r, r, 0, 1], [-r, r, -r, -r, -1, 0]]) quad([x + ax, y + ay, b], [x + bx, y + by, b], [x + bx, y + by, t], [x + ax, y + ay, t], [qx, qy, 0], 2);
        }
      }
    }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array(pos), 3)); g.setAttribute('normal', new T.BufferAttribute(new Int8Array(nor.map(v => v * 127)), 3, true)); g.setAttribute('aKind', new T.BufferAttribute(new Float32Array(kin), 1)); g.setIndex(new T.BufferAttribute(new Uint32Array(idx), 1));
    var deck = mesh(g, mat(deckVS, deckFS, {}, { side: T.DoubleSide }), deckVS, {});
  }

  // ---- shadow map
  const SM = small ? 1024 : 2048, target = new T.WebGLRenderTarget(SM, SM, { depthTexture: new T.DepthTexture(SM, SM, T.UnsignedIntType), minFilter: T.NearestFilter, magFilter: T.NearestFilter });
  target.depthTexture!.minFilter = target.depthTexture!.magFilter = T.NearestFilter;
  u.uShadow.value = target.depthTexture; u.uTexel.value = 1 / SM;
  const sunCam = new T.OrthographicCamera(-1, 1, 1, -1, 1, 2);

  // ---- camera
  const ctl = new MapControls(cam, view);
  Object.assign(ctl, { enableDamping: !calm, dampingFactor: 0.09, maxPolarAngle: 1.5, minDistance: 60, maxDistance: 70000, zoomToCursor: true, screenSpacePanning: false, zoomSpeed: 1.1 });
  const on = { buildings: true, trees: true, places: true, metro: true, drains: false, shadows: !small };
  const groundY = (x: number, z: number) => plain(x + HALF, HALF - z) * (u.uEx.value as number);
  let fly: { t: number; a: T.Vector3; b: T.Vector3; p: T.Vector3; q: T.Vector3; ms: number } | null = null;
  function goTo(x: number, y: number, far: number, turn?: number, tilt = 1.02, quick = false): void {
    const now = new T.Spherical().setFromVector3(cam.position.clone().sub(ctl.target)), at = new T.Vector3(x - HALF, 0, HALF - y); at.y = groundY(at.x, at.z);
    const to = at.clone().add(new T.Vector3().setFromSpherical(new T.Spherical(far, tilt, turn ?? now.theta)));
    if (quick || calm) { ctl.target.copy(at); cam.position.copy(to); ctl.update(); } else fly = { t: performance.now(), a: ctl.target.clone(), b: at, p: cam.position.clone(), q: to, ms: Math.min(3200, 1100 + at.distanceTo(ctl.target) / 7) };
    wake(4);
  }
  ctl.addEventListener('change', () => wake(4)); ctl.addEventListener('start', () => { fly = null; });

  // ---- time of day
  const day = new Date(), num = (id: string) => Number($<HTMLInputElement>(id).value);
  const mix = (a: number[], b: number[], k: number) => a.map((v, i) => v + (b[i] - v) * k), smooth = (a: number, b: number, x: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
  function light(hour: number): void {
    const s = sun(day.getFullYear(), day.getMonth() + 1, day.getDate(), hour), gold = 1 - smooth(0.05, 0.42, s.up), dusk = 1 - smooth(-0.10, 0.10, s.up), night = 1 - smooth(-0.24, -0.05, s.up);
    const set = (n: string, v: number[]) => (u[n].value as T.Vector3).fromArray(v);
    set('uSunCol', night > 0.5 ? [0.05, 0.07, 0.13] : mix(mix([2.05, 1.88, 1.62], [2.2, 1.15, 0.5], gold), [0.0, 0.0, 0.0], smooth(0.08, -0.06, s.up) * 1));
    set('uSky', mix(mix(mix([0.30, 0.50, 0.86], [0.36, 0.45, 0.66], gold), [0.10, 0.13, 0.28], dusk), [0.012, 0.017, 0.04], night));
    set('uHaze', mix(mix(mix([0.72, 0.80, 0.88], [0.98, 0.70, 0.50], gold), [0.36, 0.25, 0.30], dusk), [0.045, 0.045, 0.07], night));
    const v = night > 0.5 ? new T.Vector3(-0.45, 0.75, 0.48) : new T.Vector3(s.east, Math.max(s.up, 0.02), -s.north); (u.uSun.value as T.Vector3).copy(v.normalize());
    u.uNight.value = 1 - smooth(-0.12, 0.06, s.up); shadowDirty = true; wake();
    const h = Math.floor(hour), min = Math.round((hour - h) * 60); $('clock').textContent = `${((h + 11) % 12) + 1}:${String(min).padStart(2, '0')} ${h % 24 < 12 ? 'am' : 'pm'}`;
    $('hour').setAttribute('aria-valuetext', $('clock').textContent!); document.body.classList.toggle('night', (u.uNight.value as number) > 0.5);
  }

  // ---- what to draw
  const box3 = new T.Box3(), frustum = new T.Frustum(), pv = new T.Matrix4(), tmp = new T.Vector3();
  function choose(): void {
    const ex = u.uEx.value as number, detail = u.uDetail.value as number, eye = cam.position;
    pv.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); frustum.setFromProjectionMatrix(pv);
    for (const c of cells) {
      box3.min.set(c.o.x - HALF - 120, c.low * ex - 10, HALF - c.o.y - TILE - 120); box3.max.set(c.o.x - HALF + TILE + 120, c.high * ex + 60, HALF - c.o.y + 120);
      c.dist = Math.max(1, box3.distanceToPoint(eye)); c.seen = c.ground.visible = frustum.intersectsBox(box3); c.ground.geometry = c.dist < 5000 ? fine : coarse;
      const least = (c.dist / detail) ** 2, near = small ? 1 : 2;
      c.want = c.dist < 450 ? 2048 : c.dist < 900 ? 1024 * near : c.dist < 3500 ? 512 * near : c.dist < 9000 ? 256 * near : 256;
      if (c.box) {
        const n = on.buildings ? countBig(c.tile!.boxes, least) : 0; (c.box.geometry as T.InstancedBufferGeometry).instanceCount = n; c.box.visible = c.seen && n > 0; c.box.userData.n = n;
        const h = c.tile!.trees, need = c.dist / (detail * 0.3) * 4; let a = 0, b = h.n; while (a < b) { const k = (a + b) >> 1; if (h.h[k] >= need) a = k + 1; else b = k; }
        const k = on.trees ? a : 0; (c.tree!.geometry as T.InstancedBufferGeometry).instanceCount = k; c.tree!.visible = c.seen && k > 0; c.tree!.userData.n = k;
      }
      if (c.poly) { const s = c.mesh!.sizes; let a = 0, b = s.length; while (a < b) { const k = (a + b) >> 1; if (s[k] >= least * 0.8) a = k + 1; else b = k; } const n = on.buildings ? c.mesh!.upto[a] : 0; c.poly.geometry.setDrawRange(0, n); c.poly.visible = c.seen && n > 0; c.poly.userData.n = n; c.poly.userData.count = on.buildings ? a : 0; }
    }
    deck.visible = on.metro;
  }

  function shadows(): void {
    const far = cam.position.distanceTo(ctl.target), ok = on.shadows && far < 9000 && (u.uSun.value as T.Vector3).y > 0.03; u.uShade.value = ok ? 1 : 0;
    if (!ok) return;
    const R = Math.min(3200, Math.max(350, far * 1.25)), s = u.uSun.value as T.Vector3, look = ctl.target.clone();
    const texel = (2 * R) / SM; look.x = Math.round(look.x / texel / 8) * texel * 8; look.z = Math.round(look.z / texel / 8) * texel * 8;
    sunCam.left = sunCam.bottom = -R; sunCam.right = sunCam.top = R; const D = R * 1.6 + 700; sunCam.near = 1; sunCam.far = 2 * D;
    sunCam.position.copy(look).addScaledVector(s, D); sunCam.up.set(0, 1, 0.001); sunCam.lookAt(look); sunCam.updateMatrixWorld(); sunCam.updateProjectionMatrix();
    (u.uSunMat.value as T.Matrix4).multiplyMatrices(sunCam.projectionMatrix, sunCam.matrixWorldInverse); u.uBias.value = (0.4 + texel * 0.5) / (2 * D); u.uStep.value = texel;
    (u.uProj.value as T.Matrix4).copy(sunCam.projectionMatrix); (u.uView.value as T.Matrix4).copy(sunCam.matrixWorldInverse);
    const swap: [T.Mesh, T.Material, boolean][] = [];
    for (const o of scene.children as T.Mesh[]) { swap.push([o, o.material as T.Material, o.visible]); if (o.userData.depth) o.material = o.userData.depth; else o.visible = false; }
    for (const c of cells) {
      const cx = c.o.x + TILE / 2 - HALF, cz = HALF - c.o.y - TILE / 2, close = Math.max(Math.abs(cx - look.x), Math.abs(cz - look.z)) < R + TILE / 2 + 200;
      for (const o of [c.box, c.poly, c.tree]) if (o) o.visible = close && o.userData.n > 0;
    }
    gl.setRenderTarget(target); gl.clear(); gl.render(scene, dummy); gl.setRenderTarget(null);
    for (const [o, k, v] of swap) { o.material = k; o.visible = v; }
  }

  // ---- loading, nearest first
  let busy = 0, failed = 0;
  function status(): void {
    const left = cells.length - loaded - failed, n = bare();
    say(left ? `Loading the city: ${Math.round((100 * loaded) / cells.length)}%` : n ? `Drawing the ground: ${n} parts left` : failed ? 'Part of the city did not load. Reload the page to try again.' : '');
  }
  function feed(): void {
    const max = small ? 3 : 4; if (busy >= max) return;
    const list = cells.filter(c => !c.asked).sort((a, b) => (a.seen === b.seen ? a.dist - b.dist : a.seen ? -1 : 1));
    for (const c of list) {
      if (busy >= max) break; if (c.asked) continue;
      const bx = Math.floor(c.x / BLOCK), by = Math.floor(c.y / BLOCK), four = [0, 1].flatMap(i => [0, 1].map(j => cells[(bx * BLOCK + i) * COUNT + by * BLOCK + j]));
      four.forEach(k => { k.asked = true; }); busy++;
      get(`map/${bx}${by}.txt`).then(b => { unpack(b).forEach((t, i) => build(four[i], t)); loaded += 4; }).catch(e => { console.error(e); failed += 4; }).finally(() => { busy--; status(); wake(); feed(); });
    }
  }
  let painting = 0;
  const bare = () => cells.filter(c => c.seen && c.buf && !c.px).length;
  function brush(): void {
    if (painting >= (small ? 1 : 3)) return;
    const open = cells.filter(c => c.buf && !c.painting), near = (a: Cell, b: Cell) => a.dist - b.dist;
    // every tile gets a rough picture first, then the near ones a sharp one; pictures far too sharp for their distance shrink again
    const c = open.filter(c => !c.px && c.seen).sort(near)[0] ?? open.filter(c => c.px && c.want > c.px && c.seen).sort(near)[0] ?? open.filter(c => !c.px).sort(near)[0] ?? open.filter(c => c.px >= 4 * c.want || (c.px >= 2 * c.want && !c.seen && c.px > 512)).sort((a, b) => b.dist - a.dist)[0];
    if (!c) return;
    const px = c.px ? c.want : Math.min(c.want, c.dist < 900 ? 1024 : 256); c.painting = true; painting++;
    void helpers.paint(c.buf!, px, Math.max(256, px / 2)).then(([a, b]) => {
      const w = (c.ground.material as T.RawShaderMaterial).uniforms;
      const tex = (s: TexImageSource) => { const t = new T.Texture(s as HTMLCanvasElement); t.flipY = false; t.generateMipmaps = true; t.minFilter = T.LinearMipmapLinearFilter; t.anisotropy = small ? 4 : 8; t.needsUpdate = true; t.onUpdate = () => { (s as ImageBitmap).close?.(); }; return t; };
      for (const [n, s] of [['uMap', a], ['uMask', b]] as const) { const was = w[n].value as T.Texture; w[n].value = tex(s); if (was !== blank) was.dispose(); }
      w.uReady.value = 1; c.px = px;
    }).catch(e => { console.error(e); c.px = 1e6; }).finally(() => { c.painting = false; painting--; status(); wake(); brush(); });
    brush();
  }
  // a phone may take the graphics away from a page in the background: paint everything again when it comes back
  view.addEventListener('webglcontextlost', () => say('The view was paused. It comes back by itself.'));
  view.addEventListener('webglcontextrestored', () => { for (const c of cells) { const w = (c.ground.material as T.RawShaderMaterial).uniforms; for (const n of ['uMap', 'uMask']) { if (w[n].value !== blank) (w[n].value as T.Texture).dispose(); w[n].value = blank; } w.uReady.value = 0; c.px = 0; } shadowDirty = true; status(); wake(6); });

  const card = $('card');
  // ---- names
  const list = sortNames(names), pen = over.getContext('2d')!; let W = 1, H = 1, dpr = 1;
  function size(): void {
    W = view.clientWidth; H = view.clientHeight; dpr = Math.min(devicePixelRatio || 1, small ? 1.5 : 1.75); gl.setPixelRatio(dpr); gl.setSize(W, H, false);
    over.width = W * dpr; over.height = H * dpr; pen.setTransform(dpr, 0, 0, dpr, 0, 0); cam.aspect = W / H; cam.fov = W < H ? 55 : 42; cam.updateProjectionMatrix(); wake(4);
  }
  new ResizeObserver(size).observe(view);
  const where = (n: Name) => {
    const y = plain(n[1], n[2]) * (u.uEx.value as number); tmp.set(n[1] - HALF, y + (n[3] === 'area' ? 25 : 14), HALF - n[2]); const far = tmp.distanceTo(cam.position);
    tmp.applyMatrix4(pv); return tmp.z > 1 || tmp.z < -1 ? null : { sx: (tmp.x * 0.5 + 0.5) * W, sy: (0.5 - tmp.y * 0.5) * H, far };
  };

  const covered = () => { const v = view.getBoundingClientRect(); return [$('panel'), card].filter(e => !e.hidden).map(e => { const r = e.getBoundingClientRect(); return [(r.left + r.right) / 2 - v.left, (r.top + r.bottom) / 2 - v.top, r.width / 2, r.height / 2]; }); };

  // ---- keys
  const keys = new Set<string>(), typing = (e: Event) => (e.target as HTMLElement).matches?.('input[type=search], textarea'), sliding = (e: Event) => (e.target as HTMLElement).matches?.('input[type=range]');
  addEventListener('keydown', e => { const k = e.key.toLowerCase(); if (k === 'escape') choice(null); if (typing(e) || e.ctrlKey || e.metaKey || e.altKey || (sliding(e) && k.startsWith('arrow'))) return; if (k.length === 1 || k.startsWith('arrow')) if ('wasdqerf'.includes(k) || k.startsWith('arrow')) { keys.add(k); fly = null; wake(); e.preventDefault(); } });
  addEventListener('keyup', e => keys.delete(e.key.toLowerCase())); addEventListener('blur', () => keys.clear());
  function walk(dt: number): void {
    const off = cam.position.clone().sub(ctl.target), sp = new T.Spherical().setFromVector3(off), v = sp.radius * 0.9 * dt, has = (a: string, b = a) => (keys.has(a) ? 1 : 0) || (keys.has(b) ? 1 : 0);
    const f = has('w', 'arrowup') - has('s', 'arrowdown'), r = has('d', 'arrowright') - has('a', 'arrowleft');
    const mv = new T.Vector3(-Math.sin(sp.theta) * f + Math.cos(sp.theta) * r, 0, -Math.cos(sp.theta) * f - Math.sin(sp.theta) * r).multiplyScalar(v);
    sp.theta += (has('q') - has('e')) * dt * 1.1; sp.radius = Math.min(70000, Math.max(60, sp.radius * (1 + (has('f') - has('r')) * dt * 1.2)));
    ctl.target.add(mv); cam.position.copy(ctl.target).add(new T.Vector3().setFromSpherical(sp));
  }

  // ---- tapping a building
  let down = [0, 0], fingers = 0, many = false;
  function choice(h: (Hit & { X: number; Y: number }) | null): void {
    (u.uPick.value as T.Vector4).set(h?.X ?? 0, h?.Y ?? 0, 0, h ? 1 : 0); card.hidden = !h; wake(); if (!h) return;
    const floors = Math.max(1, Math.round(h.h / 3.1)), from = heightFrom(h.kind), named = info.named.find(n => Math.abs(n[1] - h.X) < 0.7 && Math.abs(n[2] - h.Y) < 0.7);
    $('cardname').textContent = named ? named[0] : ['Building', 'Home or flats', 'Shops or offices', 'Industrial building', 'School, hospital or public building', 'Place of worship', 'Station or transport building', 'Shed or roof'][h.kind & 15] ?? 'Building';
    $('cardsize').textContent = `About ${h.h < 10 ? h.h.toFixed(1) : Math.round(h.h)} m tall, roughly ${floors} floor${floors > 1 ? 's' : ''}`;
    $('cardhow').textContent = { guess: 'No height is known. This is a guess from the buildings around it, 9 m at most.', satellite: 'Height estimated by Google from 2023 satellite pictures. Tall towers often read low.', floors: 'Worked out from the number of floors on OpenStreetMap, at 3.1 m each.', mapped: 'Height as mapped on OpenStreetMap.' }[from];
  }
  function tap(px: number, py: number): void {
    const d = new T.Vector3((px / W) * 2 - 1, 1 - (py / H) * 2, 0.5).unproject(cam).sub(cam.position).normalize(), o = cam.position, ex = u.uEx.value as number; let best = 12000, got: (Hit & { X: number; Y: number }) | null = null;
    if (on.buildings) for (const c of cells.filter(c => c.tile && c.seen).sort((a, b) => a.dist - b.dist)) {
      if (c.dist > best) break;
      const h = pickBox(c.tile!, [o.x + HALF - c.o.x, HALF - o.z - c.o.y, o.y], [d.x, -d.z, d.y], (x, y) => plain(x + c.o.x, y + c.o.y) * ex, best, c.box!.userData.n, c.poly?.userData.count ?? 0);
      if (h) { best = h.t; got = { ...h, X: h.x + c.o.x, Y: h.y + c.o.y }; }
    }
    choice(got);
  }
  view.addEventListener('pointerdown', e => { if (!fingers++) many = false; else many = true; down = [e.clientX, e.clientY]; }); view.addEventListener('pointercancel', () => { fingers = Math.max(0, fingers - 1); });
  view.addEventListener('pointerup', e => { fingers = Math.max(0, fingers - 1); if (!many && e.button === 0 && Math.hypot(e.clientX - down[0], e.clientY - down[1]) < 6) { const r = view.getBoundingClientRect(); tap(e.clientX - r.left, e.clientY - r.top); } });
  $('close').onclick = () => choice(null);

  // ---- panel
  const q = $<HTMLInputElement>('find'), found = $('found');
  const reach: Record<string, number> = { area: 2600, metro: 900, rail: 1000, lake: 2600, park: 1900, mark: 650 };
  const shut = () => { $('panel').classList.remove('open'); $('menu').setAttribute('aria-expanded', 'false'); $('menu').textContent = 'Controls'; wake(); };
  const links = uniqueSlugs(names);
  const visit = (n: Name) => { shut(); goTo(n[1], n[2], n[3] === 'lake' && n[4] === 1 ? 4200 : reach[n[3]] ?? 2000); q.value = ''; found.replaceChildren(); q.blur(); try { history.replaceState(null, '', '#' + links.get(n)); } catch { /* the frame may refuse */ } };
  const what: Record<string, string> = { area: 'Area', metro: 'Metro station', rail: 'Railway station', lake: 'Lake', park: 'Park or campus', mark: 'Landmark' };
  const near = (n: Name) => names.filter(a => a[3] === 'area' && a[4] === 1 && a !== n).sort((a, b) => Math.hypot(a[1] - n[1], a[2] - n[2]) - Math.hypot(b[1] - n[1], b[2] - n[2]))[0];
  function look(): void {
    const hits = search(names, q.value);
    if (!hits.length) { found.textContent = q.value.trim() ? 'No place found with that name.' : ''; wake(); return; }
    found.replaceChildren(...hits.map(n => {
      const b = document.createElement('button'), s = document.createElement('small'), twin = hits.some(o => o !== n && o[0] === n[0]);
      b.type = 'button'; b.textContent = n[0]; s.textContent = (what[n[3]] ?? '') + (twin ? `, near ${near(n)[0]}` : ''); b.append(s); b.onclick = () => visit(n); return b;
    })); wake();
  }
  q.oninput = look;
  const seek = () => { const n = search(names, q.value, 1)[0]; if (n) visit(n); else look(); };
  $<HTMLFormElement>('seek').onsubmit = e => { e.preventDefault(); seek(); };
  for (const b of document.querySelectorAll<HTMLButtonElement>('[data-go]')) b.onclick = () => { const [x, y, f, a, t] = b.dataset.go!.split(',').map(Number); shut(); goTo(x, y, f, a, t); };
  $('all').onclick = () => { shut(); const v = Math.tan((cam.fov * Math.PI) / 360); goTo(SIZE / 2 - (W > 900 ? 5200 : 0), SIZE / 2 - 1500, Math.min(ctl.maxDistance, 19500 / Math.min(v, v * cam.aspect)), 0, 0.42); };
  for (const k of Object.keys(on) as (keyof typeof on)[]) { const c = $<HTMLInputElement>(k); c.checked = on[k]; c.onchange = () => { on[k] = c.checked; u.uDrains.value = on.drains ? 1 : 0; shadowDirty = true; wake(); }; }
  $('hour').oninput = () => light(num('hour'));
  $('lift').oninput = () => { u.uEx.value = num('lift'); $('liftsay').textContent = num('lift') === 1 ? 'true height' : `${num('lift')} times`; $('lift').setAttribute('aria-valuetext', $('liftsay').textContent!); shadowDirty = true; choice(null); wake(4); };
  $('home').onclick = () => { shut(); goTo(...HOME); };
  $('menu').onclick = () => { const o = $('panel').classList.toggle('open'); $('menu').setAttribute('aria-expanded', String(o)); $('menu').textContent = o ? 'Close' : 'Controls'; wake(); };

  // ---- the loop: draws only when something changed
  const HOME: [number, number, number, number, number] = [14550, 15750, 1500, -0.75, 1.24];
  goTo(...HOME, true); light(num('hour')); size();
  const open = () => { const n = names.find(n => links.get(n) === location.hash.slice(1)); if (n) visit(n); }; if (early && q.value) seek(); else if (location.hash.length > 1) open(); if (fly) { const f = fly as { b: T.Vector3; q: T.Vector3 }; ctl.target.copy(f.b); cam.position.copy(f.q); fly = null; }
  addEventListener('hashchange', open); ctl.update(); cam.updateMatrixWorld(); choose(); feed();
  let last = performance.now(), slow = 0, fast = 0, lastEye = new T.Vector3();
  gl.setAnimationLoop(now => {
    const dt = Math.min(0.1, (now - last) / 1000); last = now;
    if (keys.size) { walk(dt); wake(3); }
    if (fly) { const k = Math.min(1, (now - fly.t) / fly.ms), e = k * k * (3 - 2 * k); ctl.target.lerpVectors(fly.a, fly.b, e); cam.position.lerpVectors(fly.p, fly.q, e); cam.position.y += Math.sin(Math.PI * e) * fly.a.distanceTo(fly.b) * 0.12; if (k >= 1) fly = null; wake(4); }
    ctl.update();
    if (dirty <= 0) return;
    dirty--;
    const tx = Math.min(HALF, Math.max(-HALF, ctl.target.x)), tz = Math.min(HALF, Math.max(-HALF, ctl.target.z)), ty = fly ? ctl.target.y : ctl.target.y + (groundY(tx, tz) - ctl.target.y) * 0.25;
    const by = new T.Vector3(tx - ctl.target.x, ty - ctl.target.y, tz - ctl.target.z); if (by.lengthSq() > 0.01) { ctl.target.add(by); cam.position.add(by); wake(); }
    const floor = groundY(cam.position.x, cam.position.z) + 12; if (cam.position.y < floor) cam.position.y = floor;
    const far = cam.position.distanceTo(ctl.target); cam.near = Math.max(1.5, Math.min(far * 0.02, (cam.position.y - floor + 12) * 0.25)); cam.far = 120000; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    u.uFog.value = 1 / (24000 + Math.max(0, cam.position.y - floor) * 6);
    (u.uEye.value as T.Vector3).copy(cam.position); choose();
    if (shadowDirty || lastEye.distanceTo(cam.position) > far * 0.02) { shadows(); shadowDirty = false; lastEye.copy(cam.position); }
    (u.uProj.value as T.Matrix4).copy(cam.projectionMatrix); (u.uView.value as T.Matrix4).copy(cam.matrixWorldInverse); (u.uInv.value as T.Matrix4).copy(pv).invert();
    gl.clear(); gl.render(scene, dummy); drawNames(pen, W, H, list, where, u.uNight.value as number, on, covered(), cam.position.y - floor + 12); feed(); brush();
    if (document.body.dataset.detail) u.uDetail.value = Number(document.body.dataset.detail); // fixed, for tests
    else if (dt > 0.045 && dirty > 0) { if (++slow > 12 && (u.uDetail.value as number) > 170) { u.uDetail.value = (u.uDetail.value as number) * 0.85; slow = 0; } fast = 0; } else if (dt < 0.02 && dirty > 0) { if (++fast > 90 && (u.uDetail.value as number) < (small ? 330 : 620)) { u.uDetail.value = (u.uDetail.value as number) * 1.1; fast = 0; } slow = 0; }
    document.body.dataset.ready = `${loaded}/${cells.length} ${cells.filter(c => c.seen && c.px < c.want && c.buf).length} ${gl.info.render.triangles}`;
  });
  (window as any).city = { goTo, light, wake };
  const n = info.stats; $('facts').textContent = `${n.buildings.toLocaleString('en-IN')} buildings. Heights: ${Math.round(100 * n.height_google / n.buildings)}% estimated from 2023 satellite pictures, ${Math.round(100 * (n.height_floors + n.height_map) / n.buildings)}% from mapped floors or heights, ${Math.round(100 * n.height_guess / n.buildings)}% guessed from the buildings around them.`;
}
$<HTMLFormElement>('seek').onsubmit = e => { e.preventDefault(); early = true; };
start().catch(e => { broken = true; console.error(e); say('The city did not load. Reload the page to try again.'); });
