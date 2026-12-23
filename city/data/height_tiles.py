"""Find the 2023 height tiles of Google Open Buildings 2.5D that touch the city box, and save them to gob/."""
import s2sphere as s,urllib.request,json
c=s.RegionCoverer(); 
toks=set()
import numpy as np
for lat in np.arange(12.82,13.16,.02):
    for lon in np.arange(77.45,77.80,.02):
        cell=s.CellId.from_lat_lng(s.LatLng.from_degrees(lat,lon))
        for L in range(6,11): toks.add((L,cell.parent(L).to_token()))
print(sorted(t for t in toks if len(t[1])==5))
out=[]
for L,t in sorted(toks):
    if len(t)!=5: continue
    d=json.load(urllib.request.urlopen(f"https://storage.googleapis.com/storage/v1/b/open-buildings-temporal-data/o?prefix=v1/geotiffs/{t}_2023_06_30/&fields=items(name,size)"))
    for i in d.get('items',[]): out.append((i['name'],int(i['size'])))
print(len(out),sum(x[1] for x in out)/1e6); json.dump(out,open('gob.json','w')); print(out[:3])
import json,sys,os,time,numpy as np,rasterio
from rasterio.windows import from_bounds
from concurrent.futures import ThreadPoolExecutor
from pyproj import Transformer
T=Transformer.from_crs(4326,32643,always_xy=True)
xs,ys=T.transform([77.46,77.78,77.46,77.78],[12.83,12.83,13.14,13.14]); B=(min(xs),min(ys),max(xs),max(ys)); print(B)
o=[x[0] for x in json.load(open('gob.json'))]
def bd(n):
    r=rasterio.open('/vsicurl/https://storage.googleapis.com/open-buildings-temporal-data/'+n); return n,r.crs.to_epsg(),r.bounds,r.crs.to_wkt()[8:35]
with ThreadPoolExecutor(12) as e: L=list(e.map(bd,o))
hit=[(n,tuple(b)) for n,_,b,w in L if '43N' in w and b.left<B[2] and b.right>B[0] and b.bottom<B[3] and b.top>B[1]]
print(len(L),len(hit)); json.dump({'B':B,'hit':hit},open('gob_hit.json','w')); print(hit)

import subprocess
os.makedirs('gob',exist_ok=True)
U='https://storage.googleapis.com/open-buildings-temporal-data/'
with ThreadPoolExecutor(6) as e: list(e.map(lambda t:subprocess.run(['curl','-fsS','--retry','3','-o','gob/'+t[0].split('/')[-1],U+t[0]],check=True),hit))
