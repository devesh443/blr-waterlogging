/** The packed tile format written by city/data/tiles.py. All numbers are little-endian. */
export const TILE = 2500; // metres on a side
export const COUNT = 14; // tiles on a side
export const MARGIN = 250; // a tile also holds things that cross its edge by this much
export const SPAN = TILE + 2 * MARGIN;
export const SIZE = TILE * COUNT;

export interface Boxes {
  n: number; x: Uint16Array; y: Uint16Array; h: Uint16Array; w: Uint8Array; d: Uint8Array; a: Uint8Array; kind: Uint8Array;
}
export interface Polys {
  n: number; h: Uint16Array; pts: Uint16Array; low: Uint16Array; kind: Uint8Array; x: Uint16Array; y: Uint16Array;
}
export interface Trees { n: number; x: Uint16Array; y: Uint16Array; h: Uint8Array }
export interface Shapes { n: number; kind: Uint8Array; pts: Uint16Array; x: Uint16Array; y: Uint16Array }
export interface Tile { boxes: Boxes; polys: Polys; trees: Trees; areas: Shapes; lines: Shapes }

/** Metres from the tile's south-west corner. */
export const metres = (q: number): number => (q / 65535) * SPAN - MARGIN;

export function decode(buf: ArrayBuffer): Tile {
  const [version, nb, np, npp, nt, na, nap, nl, nlp] = new Uint32Array(buf, 0, 10);
  if (version !== 1) throw new Error(`unknown tile version ${version}`);
  let at = 40;
  const u8 = (n: number) => { at += at % 2; const v = new Uint8Array(buf, at, n); at += n; return v; };
  const u16 = (n: number) => { at += at % 2; const v = new Uint16Array(buf, at, n); at += 2 * n; return v; };
  const boxes = { n: nb, x: u16(nb), y: u16(nb), h: u16(nb), w: u8(nb), d: u8(nb), a: u8(nb), kind: u8(nb) };
  const polys = { n: np, h: u16(np), pts: u16(np), low: u16(np), kind: u8(np), x: u16(npp), y: u16(npp) };
  const trees = { n: nt, x: u16(nt), y: u16(nt), h: u8(nt) };
  const areas = { n: na, kind: u8(na), pts: u16(na), x: u16(nap), y: u16(nap) };
  const lines = { n: nl, kind: u8(nl), pts: u16(nl), x: u16(nlp), y: u16(nlp) };
  return { boxes, polys, trees, areas, lines };
}

/** How big a building looks: height times the side of a square of the same area, in square metres. */
export const boxSize = (b: Boxes, i: number): number => (b.h[i] / 10) * (Math.sqrt(b.w[i] * b.d[i]) / 4);

/** Boxes are sorted from big to small. Returns how many are at least `least` big. */
export function countBig(b: Boxes, least: number): number {
  let lo = 0, hi = b.n;
  while (lo < hi) { const m = (lo + hi) >> 1; if (boxSize(b, m) >= least) lo = m + 1; else hi = m; }
  return lo;
}

/** Where a building's height comes from: bits 4 and 5 of its kind. */
export const HEIGHT_FROM = ['guess', 'satellite', 'floors', 'mapped'] as const;
export const heightFrom = (kind: number) => HEIGHT_FROM[(kind >> 4) & 3];

/** One downloaded file holds 2 x 2 tiles, in the order (0,0), (0,1), (1,0), (1,1). */
export const BLOCK = 2;
export function unpack(buf: ArrayBuffer): ArrayBuffer[] {
  const n = new Uint32Array(buf, 0, 4), out: ArrayBuffer[] = [];
  let at = 16;
  for (let i = 0; i < 4; i++) { out.push(buf.slice(at, at + n[i])); at += n[i]; }
  if (at !== buf.byteLength) throw new Error('a file of tiles is cut short');
  return out;
}

/** The map files are base64 text, because the page's host does not serve raw binary files to every visitor. */
export function fromText(text: string): ArrayBuffer {
  const raw = atob(text), out = new Uint8Array(raw.length);
  for (let i = 0; i < raw.length; i++) out[i] = raw.charCodeAt(i);
  return out.buffer;
}
