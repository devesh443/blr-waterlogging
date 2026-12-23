"""Tree tops from the Meta and WRI canopy height map: local peaks of 4 m or more."""
import numpy as np,rasterio,time
from rasterio.windows import Window
from pyproj import Transformer
from scipy.ndimage import maximum_filter,gaussian_filter
t=time.time(); r=rasterio.open('chm/c.tif'); P=Transformer.from_crs(4326,3857,always_xy=True); x0,y0=P.transform(77.455,12.825); x1,y1=P.transform(77.785,13.145)
c0,r1=[int(v) for v in ~r.transform*(x0,y0)]; c1,r0=[int(v) for v in ~r.transform*(x1,y1)]; out=[]
Q=Transformer.from_crs(3857,32643,always_xy=True)
for a in range(r0,r1,3000):
    n=min(3000,r1-a); A=r.read(1,window=Window(0,a,65536,n))[:,c0:c1]
    s=gaussian_filter(A.astype('f4'),1.0); m=(maximum_filter(s,size=7)==s)&(A>=4)&(A<60)
    i,j=np.nonzero(m); X,Y=Q.transform(*(r.transform*(j+c0+.5,i+a+.5))); out.append(np.column_stack([X,Y,A[i,j]]))
o=np.concatenate(out); np.save('trees.npy',o); print(len(o),np.percentile(o[:,2],[10,50,90,99]),round(time.time()-t))
