"""Build every map file from the open sources. About 12 GB of downloads and ten minutes.

Run: python3 build.py WORKING_FOLDER    then copy WORKING_FOLDER/out/{map,*.json,ground.txt} to web/dist
Needs: pip install duckdb rasterio pyproj shapely scipy s2sphere
"""
import os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); work=os.path.abspath(sys.argv[1]); os.makedirs(work,exist_ok=True)
for d in ('h','chm','lab','out/t'): os.makedirs(os.path.join(work,d),exist_ok=True)
def run(name,*a): print(name,*a,flush=True); subprocess.run([sys.executable,os.path.join(HERE,name),*a],cwd=work,check=True)
N='names.primary nm'
LAYERS=[('buildings','building','height,num_floors,min_height,class,subtype,names.primary nm,is_underground,roof_shape,facade_color,sources[1].dataset src'),
 ('buildings','building_part','height,num_floors,min_height,min_floor,roof_shape,building_id'),
 ('transportation','segment','subtype,class,subclass,names.primary nm,road_flags,rail_flags,level_rules,width_rules,road_surface'),
 ('base','water','subtype,class,names.primary nm,is_intermittent'),('base','land_use','subtype,class,names.primary nm'),
 ('base','land','subtype,class,names.primary nm'),('base','infrastructure','subtype,class,names.primary nm,height')]
for l in LAYERS: run('overture.py',*l)
run('names.py'); run('height_tiles.py')
with ThreadPoolExecutor(3) as e: list(e.map(lambda i:run('heights.py',str(i)),range(16)))
run('check_heights.py')
subprocess.run(['curl','-fsS','-o','chm/c.tif','https://dataforgood-fb-data.s3.amazonaws.com/forests/v1/alsgedi_global_v6_float/chm/123303312.tif'],cwd=work,check=True)
for s in ('trees.py','dem.py','tiles.py','extras.py','info.py','pack.py'): run(s)
