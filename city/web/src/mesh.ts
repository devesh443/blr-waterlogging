import earcut from 'earcut';
import type { Polys } from './tile.ts';

/** Walls and roofs for buildings that are not plain boxes. One vertex is ten 16-bit numbers. */
export interface PolyMesh { verts: ArrayBuffer; index: Uint32Array; upto: Uint32Array; sizes: Float32Array }
export const STRIDE = 20;
export const ROOF = 65535;

export function polyMesh(p: Polys): PolyMesh {
  let nv = 0, ni = 0;
  for (let i = 0; i < p.n; i++) { nv += p.pts[i] * 5; ni += p.pts[i] * 6 + (p.pts[i] - 2) * 3; }
  const verts = new ArrayBuffer(nv * STRIDE), u16 = new Uint16Array(verts);
  const index = new Uint32Array(ni), upto = new Uint32Array(p.n + 1), sizes = new Float32Array(p.n);
  let v = 0, k = 0, at = 0;
  for (let i = 0; i < p.n; i++) {
    const n = p.pts[i];
    let sx = 0, sy = 0, area = 0;
    for (let j = 0; j < n; j++) {
      const a = at + j, b = at + ((j + 1) % n);
      sx += p.x[a]; sy += p.y[a]; area += p.x[a] * p.y[b] - p.x[b] * p.y[a];
    }
    const cx = sx / n, cy = sy / n, ccw = area > 0, seed = (p.x[at] * 31 + p.y[at] * 17) & 255;
    const side = Math.sqrt(Math.abs(area) / 2) * (3000 / 65535);
    sizes[i] = (p.h[i] / 10) * side;
    const put = (x: number, y: number, z: number, nx: number, ny: number, nz: number, run: number) => {
      const h = (v * STRIDE) >> 1;
      u16[h] = x; u16[h + 1] = y; u16[h + 2] = z; u16[h + 3] = p.h[i]; u16[h + 4] = cx; u16[h + 5] = cy; u16[h + 6] = Math.min(run, 65535);
      u16[h + 7] = nz ? ROOF : Math.round(((Math.atan2(ny, nx) / (2 * Math.PI) + 1) % 1) * 65534); // which way the wall faces
      u16[h + 8] = p.kind[i] | (seed << 8); u16[h + 9] = Math.min(65535, side * 10);
      return v++;
    };
    let run = 0;
    for (let j = 0; j < n; j++) {
      const a = at + j, b = at + ((j + 1) % n), dx = p.x[b] - p.x[a], dy = p.y[b] - p.y[a], l = Math.hypot(dx, dy) || 1;
      const s = ccw ? 1 : -1, nx = (dy / l) * s, ny = (-dx / l) * s, len = l * (30000 / 65535);
      const q0 = put(p.x[a], p.y[a], p.low[i], nx, ny, 0, run), q1 = put(p.x[b], p.y[b], p.low[i], nx, ny, 0, run + len);
      const q2 = put(p.x[b], p.y[b], p.h[i], nx, ny, 0, run + len), q3 = put(p.x[a], p.y[a], p.h[i], nx, ny, 0, run);
      if (ccw) { index[k++] = q0; index[k++] = q1; index[k++] = q2; index[k++] = q0; index[k++] = q2; index[k++] = q3; }
      else { index[k++] = q1; index[k++] = q0; index[k++] = q3; index[k++] = q1; index[k++] = q3; index[k++] = q2; }
      run += len;
    }
    const flat: number[] = [], top = v;
    for (let j = 0; j < n; j++) { flat.push(p.x[at + j], p.y[at + j]); put(p.x[at + j], p.y[at + j], p.h[i], 0, 0, 1, 0); }
    const tri = earcut(flat);
    for (let j = 0; j < tri.length; j += 3) {
      const [a, b, c] = [tri[j], tri[j + 1], tri[j + 2]];
      const up = (flat[2 * b] - flat[2 * a]) * (flat[2 * c + 1] - flat[2 * a + 1]) - (flat[2 * c] - flat[2 * a]) * (flat[2 * b + 1] - flat[2 * a + 1]) > 0;
      index[k++] = top + a; index[k++] = top + (up ? b : c); index[k++] = top + (up ? c : b);
    }
    at += n; upto[i + 1] = k;
  }
  return { verts, index: index.slice(0, k), upto, sizes };
}
