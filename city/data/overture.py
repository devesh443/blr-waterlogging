"""One Overture layer, cut to the city box."""
import duckdb,sys,time
R='s3://overturemaps-us-west-2/release/2026-12-16.0'
c=duckdb.connect(); c.execute("INSTALL spatial;LOAD spatial;INSTALL httpfs;LOAD httpfs;SET s3_region='us-west-2'")
import os
if os.environ.get('HTTPS_PROXY'): c.execute("SET http_proxy='"+os.environ['HTTPS_PROXY'].split('://')[-1]+"'")
theme,typ,cols=sys.argv[1:4]; t=time.time()
c.execute(f"""COPY (SELECT id,{cols},ST_AsWKB(geometry) g FROM read_parquet('{R}/theme={theme}/type={typ}/*',hive_partitioning=0)
WHERE bbox.xmin<77.785 AND bbox.xmax>77.455 AND bbox.ymin<13.145 AND bbox.ymax>12.825) TO '{typ}.parquet' (FORMAT PARQUET)""")
print(typ,c.execute(f"select count(*) from '{typ}.parquet'").fetchone(),round(time.time()-t))
