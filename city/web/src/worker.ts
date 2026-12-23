import { decode } from './tile.ts';
import { paint } from './paint.ts';
import { polyMesh } from './mesh.ts';

interface Ask { id: number; job: 'load' | 'paint'; buf: ArrayBuffer; px: number; mask: number }
const post = self.postMessage.bind(self) as (m: unknown, t: Transferable[]) => void;

self.onmessage = (e: MessageEvent<Ask>) => {
  const { id, job, buf, px, mask } = e.data;
  try {
    const t = decode(buf);
    if (job === 'load') {
      const m = polyMesh(t.polys);
      post({ id, mesh: m }, [m.verts, m.index.buffer, m.upto.buffer, m.sizes.buffer]);
    } else {
      const a = new OffscreenCanvas(px, px), b = new OffscreenCanvas(mask, mask);
      paint(a.getContext('2d', { alpha: false })!, b.getContext('2d', { alpha: false })!, t, px, mask);
      const image = a.transferToImageBitmap(), masks = b.transferToImageBitmap();
      post({ id, image, masks }, [image, masks]);
    }
  } catch (err) { post({ id, error: String(err) }, []); }
};
