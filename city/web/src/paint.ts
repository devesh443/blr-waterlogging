import { metres, MARGIN, SPAN, TILE, type Shapes, type Tile } from './tile.ts';

type Ctx = OffscreenCanvasRenderingContext2D | CanvasRenderingContext2D;
const AREA: Record<number, string> = {
  1: '#4d7f8c', 2: '#8fae6a', 3: '#6f9256', 4: '#b9b983', 5: '#a9bb7c', 6: '#a3ae86', 7: '#a5ab78', 8: '#c2bdb2', 9: '#c9b394', 10: '#7d9b7a', 11: '#a3a39e',
};
/** Width in metres and colour by kind of road. Widths are drawn by road class, not measured. */
export const ROAD: Record<number, [number, string]> = {
  1: [16, '#6e6d6b'], 2: [14, '#72716e'], 3: [12, '#767571'], 4: [9.5, '#7c7b76'], 5: [8, '#83817b'], 6: [5.5, '#8d8a82'], 7: [4.5, '#96928a'],
  8: [3.6, '#99958c'], 9: [4, '#b8ad9a'], 10: [2, '#b3a68c'], 12: [9, '#a79d8c'], 20: [5, '#8a7f72'], 21: [8, '#9c978d'],
  30: [4, '#5f7f80'], 31: [6, '#5a8088'], 32: [12, '#55808c'],
};
const ORDER = [30, 31, 32, 12, 10, 9, 8, 7, 20, 6, 5, 4, 3, 2, 1, 21];

/** Paints one tile's ground: land, water, roads, and flat footprints so that far-off streets still look built up. */
export function paint(ctx: Ctx, mask: Ctx, t: Tile, px: number, mpx: number): void {
  const k = px / TILE;
  ctx.fillStyle = '#a99c84'; ctx.fillRect(0, 0, px, px);
  mask.fillStyle = '#000'; mask.fillRect(0, 0, mpx, mpx);
  const trace = (c: Ctx, s: Shapes, from: number, n: number, z: number) => {
    for (let i = 0; i < n; i++) {
      const x = metres(s.x[from + i]) * z, y = (TILE - metres(s.y[from + i])) * z;
      if (i) c.lineTo(x, y); else c.moveTo(x, y);
    }
  };
  let at = 0;
  for (let i = 0; i < t.areas.n;) {
    const kind = t.areas.kind[i], start = at;
    let j = i;
    do { at += t.areas.pts[j]; j++; } while (j < t.areas.n && t.areas.kind[j] & 128);
    const draw = (c: Ctx, z: number, fill: string) => {
      c.beginPath();
      let p = start;
      for (let r = i; r < j; r++) { trace(c, t.areas, p, t.areas.pts[r], z); c.closePath(); p += t.areas.pts[r]; }
      c.fillStyle = fill; c.fill('evenodd');
    };
    draw(ctx, k, AREA[kind] ?? '#a99c84');
    if (kind === 1) draw(mask, mpx / TILE, '#0f0');
    else if (kind === 11) draw(mask, mpx / TILE, '#000');
    i = j;
  }
  // roofs, flat
  ctx.fillStyle = '#d9d1c4';
  for (let i = 0; i < t.boxes.n; i++) {
    const b = t.boxes, a = (b.a[i] / 256) * Math.PI, w = (b.w[i] / 8) * k, d = (b.d[i] / 8) * k;
    const x = metres(b.x[i]) * k, y = (TILE - metres(b.y[i])) * k, c = Math.cos(a), s = -Math.sin(a);
    ctx.beginPath();
    ctx.moveTo(x + c * w - s * d, y + s * w + c * d); ctx.lineTo(x - c * w - s * d, y - s * w + c * d);
    ctx.lineTo(x - c * w + s * d, y - s * w - c * d); ctx.lineTo(x + c * w + s * d, y + s * w - c * d);
    ctx.fill();
  }
  at = 0;
  const P = t.polys;
  for (let i = 0; i < P.n; i++) {
    ctx.beginPath(); trace(ctx, P as unknown as Shapes, at, P.pts[i], k); ctx.fill(); at += P.pts[i];
  }
  // trees as dots of green
  ctx.fillStyle = 'rgba(92,120,66,.55)';
  for (let i = 0; i < t.trees.n; i++) {
    const r = (t.trees.h[i] / 4 * 0.3 + 1) * k;
    ctx.fillRect(metres(t.trees.x[i]) * k - r, (TILE - metres(t.trees.y[i])) * k - r, 2 * r, 2 * r);
  }
  const starts = new Uint32Array(t.lines.n + 1);
  for (let i = 0; i < t.lines.n; i++) starts[i + 1] = starts[i] + t.lines.pts[i];
  for (const c of [ctx, mask]) { c.lineCap = 'round'; c.lineJoin = 'round'; }
  for (const kind of ORDER) {
    const [w, colour] = ROAD[kind];
    ctx.strokeStyle = colour; ctx.lineWidth = Math.max(w * k, kind < 6 ? 0.9 : 0.5);
    ctx.beginPath();
    for (let i = 0; i < t.lines.n; i++) if (t.lines.kind[i] === kind) trace(ctx, t.lines, starts[i], t.lines.pts[i], k);
    ctx.stroke();
    if (kind >= 7 && kind < 30) continue;
    const z = mpx / TILE;
    mask.strokeStyle = kind >= 30 ? '#00f' : kind <= 3 ? '#f00' : kind <= 5 ? '#a00' : '#400';
    mask.globalCompositeOperation = 'lighter';
    mask.lineWidth = Math.max((kind >= 30 ? Math.max(w, 7) : w * 1.5) * z, kind >= 30 ? 2.2 : 1);
    mask.beginPath();
    for (let i = 0; i < t.lines.n; i++) if (t.lines.kind[i] === kind) trace(mask, t.lines, starts[i], t.lines.pts[i], z);
    mask.stroke();
    mask.globalCompositeOperation = 'source-over';
  }
}

export const inTile = (x: number, y: number) => x > -MARGIN && y > -MARGIN && x < SPAN && y < SPAN;
