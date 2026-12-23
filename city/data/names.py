"""Names with their English form, from Overture."""
import duckdb,sys
c=duckdb.connect(); c.execute("INSTALL httpfs;LOAD httpfs;INSTALL spatial;LOAD spatial;SET s3_region='us-west-2'")
import os
if os.environ.get('HTTPS_PROXY'): c.execute("SET http_proxy='"+os.environ['HTTPS_PROXY'].split('://')[-1]+"'")
R='s3://overturemaps-us-west-2/release/2026-12-16.0'
for th,ty,w in(('divisions','division','true'),('base','water','true'),('base','infrastructure',"class in('subway_station','railway_station','bus_station','airport')"),('base','land_use','true'),('buildings','building',"names.primary is not null"),('transportation','segment',"names.primary is not null and class in('motorway','trunk','primary','secondary')")):
    extra=",population" if ty=='division' else ''
    c.execute(f"copy (select id,names.primary nm,names.common['en'] en,subtype,class{extra},ST_X(ST_Centroid(geometry)) x,ST_Y(ST_Centroid(geometry)) y,ST_Area(geometry)*108560*110620 a from read_parquet('{R}/theme={th}/type={ty}/*',hive_partitioning=0) where bbox.xmin<77.78 and bbox.xmax>77.46 and bbox.ymin<13.14 and bbox.ymax>12.83 and names.primary is not null and {w}) to 'lab/{ty}.parquet' (format parquet)")
    print(ty,c.execute(f"select count(*),count(en) from 'lab/{ty}.parquet'").fetchall())
