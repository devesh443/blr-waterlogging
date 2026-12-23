"""Join the heights, and compare them with buildings whose floors are mapped."""
import numpy as np,duckdb,glob
c=duckdb.connect(); d=c.execute("select row_number() over()-1 rn,height,num_floors,src from 'building.parquet'").fetchnumpy(); N=len(d['rn'])
h50=np.full(N,np.nan);h85=h50.copy()
for f in glob.glob('h/*.npz'):
    z=np.load(f); h50[z['rn']]=z['h50']; h85[z['rn']]=z['h85']
np.savez('hall.npz',h50=h50,h85=h85)
print('covered',np.isfinite(h50).mean(), 'median',np.nanmedian(h50),'p90,99,99.9',np.nanpercentile(h50,[90,99,99.9]))
fl=np.ma.filled(d['num_floors'].astype(float),np.nan); ht=np.ma.filled(d['height'].astype(float),np.nan)
for a,b in((1,1),(2,2),(3,3),(4,4),(5,6),(7,9),(10,14),(15,19),(20,29),(30,80)):
    k=(fl>=a)&(fl<=b)&np.isfinite(h50); 
    if k.sum(): print(a,b,k.sum(),'expected~',round(np.mean(fl[k])*3.1,1),'p50',np.median(h50[k]).round(1),'drawn',np.median((h50+h85)[k]/2).round(1),'iqr',np.percentile(h50[k],[25,75]).round(1))
k=np.isfinite(ht)&np.isfinite(h50); d2=(h50+h85)/2; print('mapped height n',k.sum(),'median gap',np.median(np.abs(ht-d2)[k]).round(1),'mean gap',np.abs(ht-d2)[k].mean().round(1),'bias',(d2-ht)[k].mean().round(1),'under half',(d2<ht/2)[k].mean().round(2)); q=fl>=30; print('30+ floors read under 15 m',(d2[q]<15).sum(),'of',np.isfinite(d2[q]).sum())
for s in ('OpenStreetMap','Google Open Buildings','Microsoft ML Buildings'):
    q=d['src']==s; print(s,np.isfinite(h50[q]).mean())
