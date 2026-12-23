/** Place names drawn over the scene, on a 2D canvas, without overlaps. */
export type Name = [text: string, x: number, y: number, kind: string, rank: number];
export interface Spot { sx: number; sy: number; far: number }

const REACH: Record<string, [number, number, number]> = {
  area: [90000, 5200, 0], metro: [5200, 5200, 5200], rail: [6500, 6500, 6500], lake: [22000, 9000, 4200], park: [12000, 6000, 3000], mark: [9000, 5000, 2600],
};
export const visibleAt = (n: Name, far: number) => far < (REACH[n[3]]?.[n[4] - 1] ?? 0);
const ORDER: Record<string, number> = { mark: 0, area: 1, lake: 2, park: 3, rail: 4, metro: 5 };

export function sortNames(names: Name[]): Name[] {
  return [...names].sort((a, b) => a[4] - b[4] || ORDER[a[3]] - ORDER[b[3]]);
}

export function drawNames(c: CanvasRenderingContext2D, w: number, h: number, names: Name[], where: (n: Name) => Spot | null, night: number, on: { places: boolean; metro: boolean }, covered: number[][] = [], high = 1e6): void {
  c.clearRect(0, 0, w, h);
  const taken = covered.map(c => [...c]); // never under the panel
  const reach = Math.max(2500, 14 * high); // near the ground, far names would sit on top of near buildings
  let left = w < 600 ? 26 : 60;
  c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
  for (const n of names) {
    const stop = n[3] === 'metro' || n[3] === 'rail';
    if (stop ? !on.metro : !on.places) continue;
    const s = where(n);
    if (!s || s.far > reach || !visibleAt(n, s.far)) continue;
    const big = n[3] === 'area' && n[4] === 1, size = big ? Math.max(14, Math.min(22, 26 - s.far / 1200)) : 13;
    c.font = `${big ? 700 : 600} ${size}px "Anek Latin", "Anek Kannada", system-ui, sans-serif`;
    const tw = c.measureText(n[0]).width / 2 + 7, th = size * 0.75 + 3, y = s.sy - (stop || n[3] === 'mark' ? 16 : 0);
    if (s.sx < tw || s.sx > w - tw || y < th || y > h - th) continue;
    if (taken.some(t => Math.abs(t[0] - s.sx) < t[2] + tw && Math.abs(t[1] - y) < t[3] + th)) continue;
    taken.push([s.sx, y, tw, th]);
    c.lineWidth = 4; c.strokeStyle = night > 0.5 ? 'rgba(10,10,18,.8)' : 'rgba(255,253,248,.86)';
    c.fillStyle = n[3] === 'lake' ? (night > 0.5 ? '#9fd3ea' : '#12566f') : n[3] === 'park' ? (night > 0.5 ? '#b7dba0' : '#34581f') : stop ? (night > 0.5 ? '#e3bdf5' : '#6a2390') : night > 0.5 ? '#f6efe2' : '#26201a';
    c.strokeText(n[0], s.sx, y); c.fillText(n[0], s.sx, y);
    if (stop || n[3] === 'mark') { c.beginPath(); c.arc(s.sx, s.sy, 4, 0, 7); c.lineWidth = 3; c.stroke(); c.fill(); }
    if (!--left) break;
  }
}

export const slug = (s: string) => s.toLowerCase().normalize('NFKD').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

export function search(names: Name[], q: string, most = 8): Name[] {
  const s = q.trim().toLowerCase();
  if (!s) return [];
  const score = (n: Name) => { const t = n[0].toLowerCase(), i = t.indexOf(s); return i < 0 ? 99 : i === 0 ? n[4] : t[i - 1] === ' ' ? 4 + n[4] : 8 + n[4]; };
  return names.map(n => [score(n), n] as const).filter(x => x[0] < 99).sort((a, b) => a[0] - b[0] || a[1][0].length - b[1][0].length).slice(0, most).map(x => x[1]);
}

/** A link for every name. Names that repeat get a number, so that each link opens one place. */
export function uniqueSlugs(names: Name[]): Map<Name, string> {
  const used = new Map<string, number>(), out = new Map<Name, string>();
  for (const n of names) { const s = slug(n[0]) || 'place', k = (used.get(s) ?? 0) + 1; used.set(s, k); out.set(n, k > 1 ? `${s}-${k}` : s); }
  return out;
}
