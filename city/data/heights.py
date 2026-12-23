"""Height of each footprint: the median and 85th percentile of the 2023 satellite estimate inside it. Run once per height tile."""
# median 2023 height per footprint (Google Open Buildings 2.5D), one 12.5 km tile per process
import sys,json,numpy as np,duckdb,shapely,rasterio,time
from rasterio.features import rasterize
from shapely import wkb
from pyproj import Transformer
i=int(sys.argv[1]); n,b=json.load(open('gob_hit.json'))['hit'][i]; t0=time.time()
T=Transformer.from_crs(32643,4326,always_xy=True); lo=T.transform([b[0],b[2],b[0],b[2]],[b[1],b[1],b[3],b[3]])
c=duckdb.connect(); c.execute("SET threads=1;INSTALL spatial;LOAD spatial")
q=c.execute(f"select rn,g from (select row_number() over()-1 rn,g,ST_Centroid(ST_GeomFromWKB(g)) p from 'building.parquet') where ST_X(p) between {min(lo[0])} and {max(lo[0])} and ST_Y(p) between {min(lo[1])} and {max(lo[1])}").fetchnumpy()
rn=np.asarray(q['rn']); g=shapely.from_wkb([bytes(x) for x in q['g']]); P=Transformer.from_crs(4326,32643,always_xy=True)
g=shapely.transform(g,lambda x:np.column_stack(P.transform(x[:,0],x[:,1])))
cx=shapely.get_coordinates(shapely.centroid(g)); k=(cx[:,0]>=b[0])&(cx[:,0]<b[2])&(cx[:,1]>=b[1])&(cx[:,1]<b[3]); g=g[k]; rn=rn[k]
f=rasterio.open('gob/'+n.split('/')[-1]); H=f.read(2,out_shape=(12500,12500)); Q=f.read(3,out_shape=(12500,12500))
tr=rasterio.transform.from_bounds(*b,12500,12500)
ids=rasterize(((x,j+1) for j,x in enumerate(g)),out_shape=(12500,12500),transform=tr,fill=0,dtype='int32') if len(g) else np.zeros((12500,12500),'i4')
m=ids.ravel()>0; I=ids.ravel()[m]; V=H.ravel()[m]; W=Q.ravel()[m]; N=len(g)+1
def med(I,V,q):
    o=np.lexsort((V,I)); I=I[o];V=V[o]; s=np.searchsorted(I,np.arange(1,N)); e=np.searchsorted(I,np.arange(1,N),'right'); r=np.full(N-1,np.nan,'f4'); ok=e>s; r[ok]=V[(s+(e-s-1)*q).astype(int)[ok]]; return r,e-s
ok=(W>.3)&(V>0); a50,cnt=med(I[ok],V[ok],.5); a85,_=med(I[ok],V[ok],.85); tot=np.bincount(I,minlength=N)[1:]
np.savez(f'h/{i}.npz',rn=rn,h50=a50,h85=a85,cnt=cnt,tot=tot); print(i,len(g),np.nanmedian(a50),(cnt==0).mean().round(3),round(time.time()-t0))
