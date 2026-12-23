"""Names of public buildings, and the counts shown on the page."""
import json,duckdb,numpy as np
from pyproj import Transformer
P=Transformer.from_crs(4326,32643,always_xy=True); c=duckdb.connect()
r=c.execute("select coalesce(en,nm),x,y,a from 'lab/building.parquet' where subtype in('commercial','education','medical','religious','civic','entertainment','transportation','industrial') and a>150").fetchall()
seen=set();out=[]
for n,x,y,a in r:
    if any(ch.isdigit() for ch in n) and len(n)<8: continue
    X,Y=P.transform(x,y); X-=766700;Y-=1419500
    if 0<X<35000 and 0<Y<35000: out.append([n,round(X),round(Y),round(min(40,(a**.5)*.3),1)])
for n in('Vidhana Soudha','Karnataka High Court','Vikasa Soudha','Bangalore Palace','World Trade Center Bangalore','Sir Puttanna Chetty Town Hall',"Tippu's Summer Palace"):
    if not any(o[0]==n for o in out):
        for m,x,y,a in c.execute("select coalesce(en,nm),x,y,a from 'lab/building.parquet' where coalesce(en,nm)=?",[n]).fetchall():
            X,Y=P.transform(x,y); out.append([m,round(X-766700),round(Y-1419500),25])
json.dump({'stats':json.load(open('stats.json')),'named':out},open('out/info.json','w'),ensure_ascii=False,separators=(',',':')); print(len(out),out[:5])
