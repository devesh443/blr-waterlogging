import test from 'node:test';
import assert from 'node:assert/strict';
import { readdirSync, readFileSync, existsSync } from 'node:fs';
import { COUNT, SPAN, MARGIN, boxSize, countBig, decode, fromText, heightFrom, metres, unpack } from './tile.ts';
import { polyMesh } from './mesh.ts';
import { pickBox } from './pick.ts';
import { sun } from './sun.ts';
import { search, slug, sortNames, uniqueSlugs, visibleAt, type Name } from './names.ts';

const q = (m: number) => Math.round(((m + MARGIN) / SPAN) * 65535);
/** A made-up tile: one 10 x 20 m box, 12 m tall, at (1000, 1000), and one L-shaped building at (2000, 2000). */
function madeUp(): ArrayBuffer {
  const L = [[0, 0], [20, 0], [20, 10], [10, 10], [10, 30], [0, 30]].reverse(), out: number[] = [];
  const u16 = (...v: number[]) => { if (out.length % 2) out.push(0); for (const x of v) out.push(x & 255, x >> 8); };
  const u8 = (...v: number[]) => { if (out.length % 2) out.push(0); out.push(...v); };
  const u32 = (...v: number[]) => { for (const x of v) out.push(x & 255, (x >> 8) & 255, (x >> 16) & 255, x >>> 24); };
  u32(1, 1, 1, 6, 0, 0, 0, 0, 0, 0);
  u16(q(1000)); u16(q(1000)); u16(120); u8(40); u8(80); u8(0); u8(1 | (2 << 4));
  u16(90); u16(6); u16(0); u8(2 | (3 << 4)); u16(...L.map(p => q(2000 + p[0]))); u16(...L.map(p => q(2000 + p[1])));
  return new Uint8Array(out).buffer;
}

test('positions survive packing to within 3 cm', () => { for (const m of [-200, 0, 1234.5, 2700]) assert.ok(Math.abs(metres(q(m)) - m) < 0.03); });

test('a tile reads back as it was written', () => {
  const t = decode(madeUp());
  assert.equal(t.boxes.n, 1); assert.ok(Math.abs(metres(t.boxes.x[0]) - 1000) < 0.05); assert.equal(t.boxes.h[0], 120);
  assert.equal(heightFrom(t.boxes.kind[0]), 'floors'); assert.equal(heightFrom(t.polys.kind[0]), 'mapped'); assert.equal(t.polys.pts[0], 6);
  assert.ok(Math.abs(boxSize(t.boxes, 0) - 12 * Math.sqrt(200)) < 0.01);
  assert.equal(countBig(t.boxes, 100), 1); assert.equal(countBig(t.boxes, 1e6), 0);
});

test('an L-shaped roof covers its true area, and its walls face outward', () => {
  const t = decode(madeUp()), m = polyMesh(t.polys), v = new Uint16Array(m.verts), u = new Uint16Array(m.verts); let area = 0;
  const P = (i: number) => [metres(v[i * 10]), metres(v[i * 10 + 1])];
  for (let k = 36; k < m.index.length; k += 3) { const [a, b, c] = [P(m.index[k]), P(m.index[k + 1]), P(m.index[k + 2])]; area += ((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / 2; }
  assert.ok(Math.abs(area - 400) < 5, `roof ${area}`);
  let checked = 0;
  for (let w = 0; w < 6; w++) { const [x0, y0] = P(w * 4), [x1, y1] = P(w * 4 + 1), turn = (u[w * 4 * 10 + 7] / 65534) * 2 * Math.PI, nx = Math.cos(turn), ny = Math.sin(turn), x = (x0 + x1) / 2 + nx - 2000, y = (y0 + y1) / 2 + ny - 2000; assert.ok(!((x > 0 && x < 20 && y > 0 && y < 10) || (x > 0 && x < 10 && y > 0 && y < 30)), `wall ${w} faces inward`); checked++; }
  assert.equal(checked, 6);
});

test('a tap finds the building under it, on the wall or the roof, and nothing beside it', () => {
  const t = decode(madeUp()), flat = () => 0;
  const roof = pickBox(t, [1000, 1000, 100], [0, 0, -1], flat, 1e4)!; assert.ok(Math.abs(roof.t - 88) < 0.1); assert.equal(roof.h, 12);
  const wall = pickBox(t, [900, 1000, 6], [1, 0, 0], flat, 1e4)!; assert.ok(Math.abs(wall.t - 95) < 0.1);
  assert.equal(pickBox(t, [1020, 1000, 100], [0, 0, -1], flat, 1e4), null);
  assert.equal(pickBox(t, [2005, 2025, 100], [0, 0, -1], flat, 1e4)!.h, 9); assert.equal(pickBox(t, [2015, 2025, 100], [0, 0, -1], flat, 1e4), null);
});

test('the sun is where it should be over Bengaluru', () => {
  const noon = sun(2026, 6, 21, 12.35); assert.ok(noon.up > 0.97 && noon.north > 0, 'high and a little north in June');
  const dec = sun(2026, 12, 23, 12.3); assert.ok(Math.abs((Math.asin(dec.up) * 180) / Math.PI - 53.6) < 1, 'about 54 degrees high at noon in December'); assert.ok(dec.north < 0);
  assert.ok(sun(2026, 12, 23, 8).east > 0 && sun(2026, 12, 23, 16.5).east < 0); assert.ok(sun(2026, 12, 23, 21).up < -0.5);
});

test('search puts the best match first', () => {
  const N: Name[] = [['Chikka Bellandur', 0, 0, 'area', 2], ['Bellandur Lake', 0, 0, 'lake', 1], ['Hebbal', 0, 0, 'area', 1]];
  assert.equal(search(N, 'bell')[0][0], 'Bellandur Lake'); assert.equal(search(N, '').length, 0); assert.equal(slug('M.G. Road'), 'm-g-road');
  assert.equal(sortNames(N)[0][0], 'Hebbal'); assert.ok(visibleAt(N[2], 20000) && !visibleAt(N[0], 20000));
});

const real = new URL('../dist/map/', import.meta.url);
test('every real tile is whole and sorted', { skip: !existsSync(real) }, () => {
  const files = readdirSync(real); assert.equal(files.length * 4, COUNT * COUNT); let n = 0;
  for (const f of files) {
    for (const part of unpack(fromText(readFileSync(new URL(f, real), 'latin1')))) {
      const t = decode(part); n += t.boxes.n + t.polys.n;
      const sum = (a: Uint16Array) => { let s = 0; for (const k of a) s += k; return s; };
      assert.equal(sum(t.polys.pts), t.polys.x.length); assert.equal(sum(t.lines.pts), t.lines.x.length); assert.equal(sum(t.areas.pts), t.areas.x.length);
      for (let i = 0; i < t.boxes.n; i += 97) assert.ok(t.boxes.h[i] >= 24 && t.boxes.h[i] <= 2500, f);
      if (t.boxes.n > 9) assert.ok(boxSize(t.boxes, 0) * 1.05 + 1 >= boxSize(t.boxes, t.boxes.n - 1));
    }
  }
  assert.ok(n > 1_300_000, `${n} buildings`);
});

test('each link opens one place', () => {
  const N: Name[] = [['Kalkere', 1, 1, 'area', 2], ['Kalkere', 2, 2, 'area', 2], ['Hebbal', 0, 0, 'area', 1]];
  assert.deepEqual([...uniqueSlugs(N).values()], ['kalkere', 'kalkere-2', 'hebbal']);
});

test('a building that is not drawn cannot be tapped', () => {
  assert.equal(pickBox(decode(madeUp()), [1000, 1000, 100], [0, 0, -1], () => 0, 1e4, 0, 0), null);
});

const names = new URL('../dist/names.json', import.meta.url);
test('each quick button goes to the place it names', { skip: !existsSync(names) }, () => {
  const all = JSON.parse(readFileSync(names, 'utf8')) as Name[], html = readFileSync(new URL('../index.html', import.meta.url), 'utf8'), at: Record<string, string> = { 'Silk Board': 'Central Silk Board' }; let n = 0;
  for (const [, x, y, text] of html.matchAll(/data-go="(\d+),(\d+)[^"]*">([^<]+)</g)) { const p = all.filter(p => p[0] === (at[text] ?? text)).map(p => Math.hypot(p[1] - +x, p[2] - +y)); assert.ok(Math.min(...p) < 1500, `${text}: ${Math.min(...p)}`); n++; }
  assert.equal(n, 4);
});
