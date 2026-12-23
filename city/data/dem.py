"""Ground heights from GEDTM30, on a 35 m grid."""
import numpy as np,rasterio
from rasterio.warp import reproject,Resampling
from rasterio.windows import from_bounds
from rasterio.transform import Affine
from scipy.ndimage import gaussian_filter
u='/vsicurl/https://s3.opengeohub.org/global/dtm/v1.2/gedtm_rf_m_30m_s_20060101_20151231_go_epsg.4326.3855_v1.2.tif'
r=rasterio.open(u); w=from_bounds(77.42,12.79,77.82,13.18,r.transform); a=r.read(1,window=w); print(r.dtypes,r.nodata,r.scales,a.min(),a.max(),a.shape)
a=a.astype('f4'); a[a==r.nodata]=np.nan
n=1001; X0,Y0=766700,1419500; T=Affine(35,0,X0-17.5,0,-35,Y0+35000+17.5); o=np.full((n,n),np.nan,'f4')
reproject(a,o,src_transform=r.window_transform(w),src_crs=r.crs,dst_transform=T,dst_crs='EPSG:32643',resampling=Resampling.cubic,src_nodata=np.nan,dst_nodata=np.nan)
print(np.isnan(o).sum(),np.nanmin(o),np.nanmax(o)); o=gaussian_filter(o,1.0); np.save('dem.npy',o) # row 0 = north
