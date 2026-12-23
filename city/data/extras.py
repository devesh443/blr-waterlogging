"""Ground file, raised roads and metro, and place names."""
import json,numpy as np,duckdb,collections as C
from pyproj import Transformer
from scipy.ndimage import map_coordinates
X0,Y0=766700,1419500; P=Transformer.from_crs(4326,32643,always_xy=True)
D=np.load('dem.npy')[::-1]  # row 0 = south
print('dem',D.min(),D.max()); base=float(np.floor(D.min())); q=np.round((D-base)*100).astype('<u2'); q.tofile('out/ground.bin'); np.save('g.npy',D)
gz=lambda x,y:map_coordinates(D,[np.asarray(y)/35,np.asarray(x)/35],order=1,mode='nearest')
E=[e for e in json.load(open('elev_raw.json')) if len(e[2])>1]; tgt=lambda c,z:(11.0 if z<2 else 15.0) if c==21 else (7.0 if c==20 else 6.5*min(z,3))
key=lambda p:(round(p[0]/3),round(p[1]/3)); nodes=C.defaultdict(list)
for i,(c,z,p) in enumerate(E):
    for e in(p[0],p[-1]): nodes[key(e)].append(tgt(c,z))
W={1:15,2:12,3:10,4:8.5,5:8,6:6.5,7:5.5,8:4.5,9:4,20:5,21:4.5}; out=[]
for c,z,p in E:
    p=np.array(p); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; L=d[-1]
    if L<30: continue
    n=max(3,int(L/12)+1); s=np.unique(np.r_[np.linspace(0,L,n)]); x=np.interp(s,d,p[:,0]); y=np.interp(s,d,p[:,1]); t=tgt(c,z)
    def end(e):
        v=nodes[key(e)]; return (np.mean(v) if len(v)>1 else (t if c==21 else 1.0))
    a,b=end(p[0]),end(p[-1]); r=min(110,L*.45); f=lambda u:np.clip(u/r,0,1)**1*(1)
    sm=lambda u:u*u*(3-2*u); zz=np.minimum(a+(t-a)*sm(f(s)),b+(t-b)*sm(f(L-s))) if max(a,b)<=t+.01 else np.where(s<L/2,a+(t-a)*sm(f(s)),b+(t-b)*sm(f(L-s)))
    k=np.array([1,2,3,2,1.]); g=np.convolve(np.pad(gz(x,y),2,'edge'),k/k.sum(),'valid')
    out.append([c,W.get(c,6),[round(float(v),1) for t3 in zip(x,y,g-base+zz) for v in t3],[round(float(v),1) for v in zz]])
json.dump(out,open('out/raised.json','w'),separators=(',',':')); print('raised',len(out),C.Counter(o[0] for o in out),round(sum(np.hypot(np.diff(o[2][0::3]),np.diff(o[2][1::3])).sum() for o in out if o[0]==21)/1000,1),'km metro (both tracks)')
c=duckdb.connect(); LAB=[]; asc=lambda s:s if s and all(ord(k)<0x250 or k in '’‘–' for k in s) else None
def add(rows,kind):
    seen=set()
    for n,x,y,r in rows:
        if not n: continue
        X,Y=P.transform(x,y); X-=X0;Y-=Y0; k=(n.lower(),round(X/800),round(Y/800))
        if k in seen or not(100<X<34900 and 100<Y<34900): continue
        seen.add(k); LAB.append([n,round(X),round(Y),kind,r])
import shapely
_g=[shapely.from_wkb(bytes(r[0])) for r in c.execute("select g from 'land_use.parquet' where subtype='military'").fetchall()]; MIL=shapely.union_all(shapely.make_valid(np.array(_g,object)))
R=lambda s:[(asc(b) or asc(a),x,y,r) for a,b,x,y,r in c.execute(s).fetchall()]
add(R("select nm,en,x,y,1 from 'lab/division.parquet' where subtype='macrohood'"),'area')
add(R("select nm,en,x,y,2 from 'lab/division.parquet' where subtype='neighborhood'"),'area')
add(R("select nm,en,x,y,1 from 'lab/infrastructure.parquet' where class='subway_station'"),'metro')
add(R("select nm,en,x,y,1 from 'lab/infrastructure.parquet' where class='railway_station'"),'rail')
add(R("select nm,en,x,y,case when a>400000 then 1 when a>120000 then 2 else 3 end from 'lab/water.parquet' where a>30000 and class in('lake','reservoir','water','pond') order by a desc"),'lake')
LM={'Vidhana Soudha':1,'Karnataka High Court':2,'Vikasa Soudha':2,'Sree Kanteerava Outdoor Stadium':2,'Orion mall':1,'World Trade Center Bangalore':1,'Bangalore Palace':1,'Sir Puttanna Chetty Town Hall':2,'Public Utility Building':2,"St. Francis Xavier's Cathedral":2,"Tippu's Summer Palace":2,'State Central Library':3,'Jamia Masjid':2,'Koramangala Indoor Stadium':2,'JRD Tata Memorial Library':3}
b={r[0]:r for r in R("select nm,en,x,y,1 from 'lab/building.parquet' order by a")}
add([(n,b[n][1],b[n][2],r) for n,r in LM.items() if n in b],'mark'); print('missing',[n for n in LM if n not in b])
GM={'M Chinnaswamy Stadium':1,'UB City':1,'ISKCON Sri Radha Krishna-Chandra Temple':1,'Phoenix Market City':1,'Jawaharlal Nehru Planetarium':2}
g=c.execute("select coalesce(en,nm),x,y from 'lab/land_use.parquet' order by a").fetchall(); g={r[0]:r for r in g}
add([(n,g[n][1],g[n][2],r) for n,r in GM.items()],'mark'); bs=c.execute("select x,y from 'lab/infrastructure.parquet' where nm='Kempegowda Bus Station' or en='Kempegowda Bus Station'").fetchone(); add([('Kempegowda Bus Station',*bs,1)],'mark')
pk=c.execute("select coalesce(en,nm),round(a),x,y,class from 'lab/land_use.parquet' where a>150000 and class in('park','stadium','university','garden','golf_course','cemetery','recreation_ground') order by a desc limit 60").fetchall()
for r in pk[:45]: print(r[0],r[1],r[4])
add([(asc(r[0]),r[2],r[3],1 if r[1]>400000 else 2) for r in pk if r[4] in('park','garden','university','golf_course')],'park')
print(C.Counter(l[3] for l in LAB)); print([l[0] for l in LAB if l[3]=='lake'][:30]); print([l[0] for l in LAB if l[3]=='metro'][:100])
LAB=[l for l in LAB if not l[0].startswith(('MEG ','ASC ')) and not (l[3]=='lake' and any(k in l[0] for k in('Vrishabhavati','Thorai')))]
Q=Transformer.from_crs(32643,4326,always_xy=True); LAB=[l for l in LAB if not shapely.contains_xy(MIL,*Q.transform(l[1]+X0,l[2]+Y0))]
keep=[]
for l in sorted(LAB,key=lambda l:l[4]): # the same name again within 2.5 km is the same place
    if not any(k[0].lower()==l[0].lower() and k[3]==l[3] and abs(k[1]-l[1])<2500 and abs(k[2]-l[2])<2500 for k in keep): keep.append(l)
LAB=keep+[['MG Road',16100,16250,'mark',2]]
LAB.sort(key=lambda l:l[4]); json.dump(LAB,open('out/names.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({'base':base},open('base.json','w')); print('base',base)
print(c.execute("select coalesce(en,nm),class,round(a) from 'lab/building.parquet' where regexp_matches(lower(coalesce(en,nm)),'chinnaswamy|iskcon|infosys|wipro|embassy|phoenix|lalbagh|visvesvaraya|museum|planetarium|ub |concorde|sbi|railway station|sky|nexus') order by a desc limit 50").fetchall())
