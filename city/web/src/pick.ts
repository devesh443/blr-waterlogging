import { metres, TILE, type Tile } from './tile.ts';

export interface Hit { t: number; x: number; y: number; h: number; kind: number }
type V = [number, number, number];

/** The first building a ray meets in one tile, among the first `boxes` and `polys`, which are the ones drawn. The ray is in metres from the tile's corner: x east, y north, z up. */
export function pickBox(tile: Tile, o: V, d: V, ground: (x: number, y: number) => number, best: number, boxes = tile.boxes.n, polys = tile.polys.n): Hit | null {
  const b = tile.boxes;
  let hit: Hit | null = null;
  for (let i = 0; i < boxes; i++) {
    const cx = metres(b.x[i]), cy = metres(b.y[i]), a = (b.a[i] / 256) * Math.PI, c = Math.cos(a), s = Math.sin(a);
    const w = b.w[i] / 8, l = b.d[i] / 8, rx = o[0] - cx, ry = o[1] - cy, r = Math.hypot(w, l);
    const m = d[0] * d[0] + d[1] * d[1];
    if (m > 1e-9) { const k = Math.max(0, -(rx * d[0] + ry * d[1]) / m); if (Math.hypot(rx + k * d[0], ry + k * d[1]) > r) continue; }
    else if (Math.hypot(rx, ry) > r) continue;
    const g = ground(cx, cy), h = b.h[i] / 10;
    const p = [rx * c + ry * s, -rx * s + ry * c, o[2] - g], q = [d[0] * c + d[1] * s, -d[0] * s + d[1] * c, d[2]];
    const lo = [-w, -l, -4], hi = [w, l, h];
    let t0 = 0, t1 = best;
    for (let k = 0; k < 3 && t0 <= t1; k++) {
      if (Math.abs(q[k]) < 1e-9) { if (p[k] < lo[k] || p[k] > hi[k]) t1 = -1; continue; }
      const u = (lo[k] - p[k]) / q[k], v = (hi[k] - p[k]) / q[k];
      t0 = Math.max(t0, Math.min(u, v)); t1 = Math.min(t1, Math.max(u, v));
    }
    if (t0 <= t1 && t0 < best) { best = t0; hit = { t: t0, x: cx, y: cy, h, kind: b.kind[i] }; }
  }
  const P = tile.polys;
  for (let i = 0, at = 0; i < polys; at += P.pts[i], i++) {
    const n = P.pts[i];
    let sx = 0, sy = 0;
    for (let j = 0; j < n; j++) { sx += P.x[at + j]; sy += P.y[at + j]; }
    const cx = metres(sx / n), cy = metres(sy / n), g = ground(cx, cy), h = P.h[i] / 10, low = P.low[i] / 10;
    if (Math.abs(d[2]) > 1e-9) { // the roof
      const t = (g + h - o[2]) / d[2];
      if (t > 0 && t < best && inside(P.x, P.y, at, n, o[0] + t * d[0], o[1] + t * d[1])) { best = t; hit = { t, x: cx, y: cy, h, kind: P.kind[i] }; }
    }
    for (let j = 0; j < n; j++) { // the walls
      const k = (j + 1) % n, ax = metres(P.x[at + j]), ay = metres(P.y[at + j]), ex = metres(P.x[at + k]) - ax, ey = metres(P.y[at + k]) - ay;
      const det = d[0] * ey - d[1] * ex;
      if (Math.abs(det) < 1e-9) continue;
      const t = ((ax - o[0]) * ey - (ay - o[1]) * ex) / det, u = ((ax - o[0]) * d[1] - (ay - o[1]) * d[0]) / det, z = o[2] + t * d[2] - g;
      if (t > 0 && t < best && u >= 0 && u <= 1 && z >= low - 0.1 && z <= h) { best = t; hit = { t, x: cx, y: cy, h, kind: P.kind[i] }; }
    }
  }
  return hit;
}

function inside(xs: Uint16Array, ys: Uint16Array, at: number, n: number, x: number, y: number): boolean {
  if (x < -300 || y < -300 || x > TILE + 300 || y > TILE + 300) return false;
  let c = false;
  for (let i = 0, j = n - 1; i < n; j = i++) {
    const xi = metres(xs[at + i]), yi = metres(ys[at + i]), xj = metres(xs[at + j]), yj = metres(ys[at + j]);
    if (yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) c = !c;
  }
  return c;
}
