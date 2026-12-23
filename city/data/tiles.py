"""Buildings, trees, land, water, roads and drains, packed into 2.5 km tiles. See web/src/tile.ts for the format."""
import numpy as np,duckdb,shapely,time,json,math,os
from pyproj import Transformer
from multiprocessing import Pool
from scipy.spatial import cKDTree
X0,Y0,S,N,M=766700,1419500,2500,14,250; t0=time.time()
P=Transformer.from_crs(4326,32643,always_xy=True)
def load(q,c=duckdb.connect()):
    d=c.execute(q).fetchnumpy(); g=shapely.from_wkb([bytes(b) for b in d.pop('g')])
    return d,shapely.transform(g,lambda x:np.column_stack(P.transform(x[:,0],x[:,1]))-[X0,Y0])
F=lambda a:np.ma.filled(a.astype('f8'),np.nan); ST=lambda a:np.array([v if isinstance(v,str) else '' for v in np.ma.filled(a.astype(object),None)],object)
# ---------- buildings
d,g=load("select row_number() over()-1 rn,height,num_floors,min_height,class,subtype,id,coalesce(is_underground,false) ug,g from 'building.parquet'")
hz=np.load('hall.npz'); H=hz['h50']*.5+hz['h85']*.5; mh,fl=F(d['height']),F(d['num_floors'])
STOREY=3.1
h=H.copy(); src=np.where(np.isfinite(h),1,0); k=np.isfinite(fl)&(fl>0)&(fl<80); h[k]=np.maximum(fl[k]*STOREY,3); src[k]=2; k=np.isfinite(mh)&(mh>2)&(mh<260); h[k]=mh[k]; src[k]=3
cen=shapely.get_coordinates(shapely.centroid(g)); ok=np.isfinite(h)&(src==1); tree=cKDTree(cen[ok]); miss=np.nonzero(src==0)[0]
_,nb=tree.query(cen[miss],k=9,workers=4); h[miss]=np.minimum(np.median(h[ok][nb],axis=1),9)
h=np.clip(h,2.4,250); area=shapely.area(g)
pd,pg=load("select height,num_floors,min_height,min_floor,building_id bid,g from 'building_part.parquet'")
at={v:i for i,v in enumerate(d['id'].tolist())}; parent=np.array([at.get(b,-1) for b in pd['bid'].tolist()]); hasp=np.zeros(len(g),bool); hasp[parent[parent>=0]]=True
inbox=(cen>=0).all(1)&(cen<S*N).all(1); keep=~d['ug'].astype(bool)&~hasp&(area>6); real=~d['ug'].astype(bool)&(area>6)&inbox
print('buildings in the box',real.sum(),'height from: map',(src[real]==3).sum(),'floors',(src[real]==2).sum(),'google',(src[real]==1).sum(),'neighbours',(src[real]==0).sum(),round(time.time()-t0))
CL,SB=ST(d['class']),ST(d['subtype']); kind=np.zeros(len(g),'u1')
for i,(cs,ss) in enumerate([((),('residential',)),((),('commercial','office')),((),('industrial',)),((),('education','medical','civic','military')),((),('religious',)),((),('transportation',)),((),('outbuilding',))],1):
    kind[np.isin(SB,ss)]=i
kind[np.isin(SB,['service'])]=2
ld,lg=load("select class,subtype,g from 'land_use.parquet'")
mil=shapely.STRtree(cen_pts:=shapely.points(cen)).query(shapely.make_valid(lg[ST(ld['subtype'])=='military']),'contains')[1]; kind[mil]=0 # said to be just a building
json.dump({'buildings':int(real.sum()),'height_map':int((src[real]==3).sum()),'height_floors':int((src[real]==2).sum()),'height_google':int((src[real]==1).sum()),'height_guess':int((src[real]==0).sum())},open('stats.json','w'))
kind=kind|(src.astype('u1')<<4); whole,wh,wk=g,h,kind; rows=np.nonzero(keep)[0]
g=shapely.simplify(g[keep],.4); h=h[keep];kind=kind[keep];cen=cen[keep];area_all=area;area=area[keep]
env=shapely.oriented_envelope(g); ea=shapely.area(env); poly1=shapely.get_type_id(g)==3; hol=np.where(poly1,shapely.get_num_interior_rings(g),1)
box=poly1&(hol==0)&(shapely.get_type_id(env)==3)&(area/np.maximum(ea,1e-6)>.84)
ec=np.full((len(g),2,2),np.nan); idx=np.nonzero(box)[0]; co=shapely.get_coordinates(env[idx]).reshape(-1,5,2)
u=co[:,1]-co[:,0]; v=co[:,2]-co[:,1]; w=np.hypot(*u.T); dd=np.hypot(*v.T); ang=np.arctan2(u[:,1],u[:,0])%math.pi; r=np.sqrt(area[idx]/ea[idx]); w*=r; dd*=r; bc=co[:,:4].mean(1)
small=(w<63.7)&(dd<63.7); box[idx[~small]]=False; idx=idx[small]; bx=np.column_stack([bc,w[:,None],dd[:,None],ang[:,None]])[small]
print('boxes',len(idx),'polys',(~box).sum(),round(time.time()-t0))
imp=h*np.sqrt(area); q16=lambda a:np.clip(np.round((a+M)/(S+2*M)*65535),0,65535).astype('<u2')
btile=(np.clip(bx[:,0]//S,-1,N)*100+np.clip(bx[:,1]//S,-1,N)).astype(int)
pi=np.nonzero(~box)[0]; PG=g[pi]; PH=h[pi]; PM=np.zeros(len(pi)); PK=kind[pi]
fh=F(pd['height']); ff=F(pd['num_floors']); m0=np.nan_to_num(F(pd['min_height'])); m1=np.nan_to_num(F(pd['min_floor']))*STOREY; hp=np.where(parent>=0,wh[parent],8.); kp=np.where(parent>=0,wk[parent],0).astype('u1')
ph=np.where(np.isfinite(fh),fh,np.where(np.isfinite(ff),ff*STOREY,hp)); pk=np.where(np.isfinite(fh),(kp&15)|(3<<4),np.where(np.isfinite(ff),(kp&15)|(2<<4),kp)).astype('u1')
rest,rp=[],[]  # what the parts leave uncovered of their building is drawn too
for q in np.nonzero(hasp)[0]:
    o=shapely.difference(shapely.make_valid(whole[q]),shapely.buffer(shapely.union_all(shapely.make_valid(pg[parent==q])),.3))
    if shapely.area(o)>max(15,.08*area_all[q]):
        for piece in shapely.get_parts(o):
            if shapely.get_type_id(piece)==3 and shapely.area(piece)>10: rest.append(piece); rp.append(q)
rp=np.array(rp,int); print('left over from parts',len(rest))
PO=np.concatenate([rows[pi],parent,rp]); PG=np.concatenate([PG,pg,np.array(rest,object)]);PH=np.concatenate([PH,ph,wh[rp]]);PM=np.concatenate([PM,np.minimum(np.maximum(m0,m1),ph-1).clip(0),np.zeros(len(rp))]);PK=np.concatenate([PK,pk,wk[rp]])
pp,own=shapely.get_parts(PG,return_index=True); PG,PH,PM,PK,PO=pp,PH[own],PM[own],PK[own],PO[own]; k=shapely.area(PG)>6; PG,PH,PM,PK,PO=PG[k],PH[k],PM[k],PK[k],PO[k]
pc=shapely.get_coordinates(shapely.centroid(PG)); ptile=(np.clip(pc[:,0]//S,-1,N)*100+np.clip(pc[:,1]//S,-1,N)).astype(int); pimp=PH*np.sqrt(shapely.area(PG))
# ---------- trees outside buildings
tr=np.load('trees.npy')-[X0,Y0,0]; tr=tr[tr[:,2]>=5]; near=cKDTree(cen); dist,ni=near.query(tr[:,:2],workers=4); inb=dist<np.sqrt(area[ni])*.55+1; tr=tr[~inb]
wd,wg=load("select class,subtype,g from 'water.parquet'"); lk=np.isin(ST(wd['class']),['lake','reservoir','water','pond','basin'])&np.isin(shapely.get_type_id(wg),[3,6]); lakes=shapely.buffer(shapely.make_valid(wg[lk]),-3)
wet=shapely.STRtree(shapely.points(tr[:,:2])).query(lakes,'contains')[1]; dry=np.ones(len(tr),bool); dry[wet]=False; tr=tr[dry]
ttile=(np.clip(tr[:,0]//S,-1,N)*100+np.clip(tr[:,1]//S,-1,N)).astype(int); print('trees',len(tr),round(time.time()-t0))
# ---------- ground polygons
G=[]
def add(d,g,m,line=None):
    c,s=ST(d['class']),ST(d['subtype'])
    for i in range(len(g)):
        kk=m.get(c[i],m.get(s[i]+'/*'))
        if kk and shapely.get_type_id(g[i]) in(3,6): G.append((kk,g[i]))
add(ld,lg,{**dict.fromkeys(['park','garden','grass','village_green','flowerbed','golf_course','green','plant_nursery'],2),**dict.fromkeys(['farmland','orchard','meadow','farmyard'],4),**dict.fromkeys(['pitch','playground','recreation_ground','track','stadium'],5),**dict.fromkeys(['cemetery','grave_yard'],6),**dict.fromkeys(['industrial','works','railway'],8),**dict.fromkeys(['construction','quarry','landfill','brownfield','greenfield','bunker'],9),'water_hazard':1})
ad,ag=load("select class,subtype,g from 'land.parquet'"); add(ad,ag,{**dict.fromkeys(['wood','forest'],3),**dict.fromkeys(['scrub','shrubbery','grassland','tree_row'],7),'wetland':10,'bare_rock':9,'sand':9})
add(wd,wg,{**dict.fromkeys(['lake','reservoir','water','pond','basin','river','swimming_pool','fishpond','wastewater','stream','drain','canal'],1)})
id_,ig=load("select class,subtype,g from 'infrastructure.parquet' where class in('runway','taxiway','apron')"); add(id_,ig,{'runway':11,'taxiway':11,'apron':11})
order=[4,8,9,7,3,2,6,5,10,11,1]; G.sort(key=lambda t:order.index(t[0])); GK=np.array([t[0] for t in G]); GG=shapely.make_valid(np.array([t[1] for t in G],object)); gt=shapely.STRtree(GG)
# ---------- roads and drains
rd,rg=load("select class,subtype,subclass,road_flags,rail_flags,level_rules,g from 'segment.parquet'")
RC,RS,SUB=ST(rd['class']),ST(rd['subtype']),ST(rd['subclass'])
code={'motorway':1,'trunk':2,'primary':3,'secondary':4,'tertiary':5,'residential':6,'unclassified':6,'living_street':7,'unknown':7,'service':8,'pedestrian':9,'footway':10,'path':10,'track':10,'cycleway':10,'steps':10}
L=[];EL=[]
def cut(l,a,b): return shapely.ops.substring(l,a,b,normalized=True)
import shapely.ops
def spans(fl,key):
    out=[]
    for f in fl:
        if key in (f['values'] or []): out.append(tuple(f['between']) if f['between'] is not None else (0.,1.))
    return sorted(out)
_r=duckdb.connect().execute("select road_flags,rail_flags,level_rules from 'segment.parquet'").fetchall(); RF,RL,LV=[[r[k] for r in _r] for k in range(3)]
Z=lambda x:x if x is not None else []
for i,l in enumerate(rg):
    rail=RS[i]=='rail'
    if rail and RC[i]=='unknown': continue # planned lines, not built
    c=(21 if RC[i]=='subway' else 20) if rail else code.get(RC[i],7)
    if c==10 and SUB[i] in('sidewalk','crosswalk'): continue
    f=list(Z(RL[i] if rail else RF[i])); LN=shapely.length(l)
    if LN<.5: continue
    br=spans(f,'is_bridge'); tu=spans(f,'is_tunnel'); lv=[(r['value'],tuple(r['between']) if r['between'] is not None else (0,1)) for r in Z(LV[i])]
    ev=[]
    for a,b in br:
        if (b-a)*LN>=45 and c not in(10,):
            m=(a+b)/2; z=max([v for v,(p,q) in lv if p<=m<=q] or [1]); ev.append((a,b,max(z,1)))
    if c==21 and not br and not tu and any(v<0 for v,_ in lv): tu=[(0,1)]
    for a,b,z in ev: EL+=[(c,z,q) for q in shapely.get_parts(shapely.intersection(cut(l,a,b),shapely.box(0,0,S*N,S*N))) if shapely.get_type_id(q)==1]
    ex=sorted([(a,b) for a,b,_ in ev]+(tu if rail else [])); p=0; 
    for a,b in ex+[(1,1)]:
        if a-p>1e-6: L.append((c,cut(l,p,a) if ex else l))
        p=max(p,b)
    if not rail:
        for a,b in tu: L.append((12,cut(l,a,b)))
wc=ST(wd['class']);
for i,l in enumerate(wg):
    if shapely.get_type_id(l) in(1,5) and wc[i] in('drain','ditch','stream','river','canal'): L.append(({'drain':30,'ditch':30,'canal':30,'stream':31,'river':32}[wc[i]],l))
LC=np.array([c for c,_ in L]); LG=shapely.simplify(np.array([l for _,l in L],object),.6); lt=shapely.STRtree(LG); print('lines',len(LG),'elevated',len(EL),round(time.time()-t0))
json.dump([[c,z,[[round(float(x),1),round(float(y),1)] for x,y in shapely.get_coordinates(shapely.simplify(l,.5))]] for c,z,l in EL],open('elev_raw.json','w'))
BAD=__import__('re').compile(r'DRDO|\bCAIR\b|\bASC\b|\bMEG\b|Ramanna Complex|Hatsoff|Hostel|\bPG\b|Quarter|Residence|Lodge|Bungalow|\bSpa\b|Air ?Force|\bArmy\b|Defence|Military|Regiment',2)
nm=duckdb.connect().execute("select id,coalesce(en,nm),subtype from 'lab/building.parquet'").fetchall()
FAMOUS={'Vidhana Soudha','Karnataka High Court','Vikasa Soudha','Bangalore Palace','World Trade Center Bangalore','Sir Puttanna Chetty Town Hall',"Tippu's Summer Palace"}
ok={'commercial','education','medical','religious','civic','entertainment','transportation','industrial'}; ms=set(mil.tolist())
nam={at[i]:n for i,n,t in nm if i in at and (t in ok or n in FAMOUS) and not BAD.search(n) and at[i] not in ms}
bo=rows[idx]; named=[[nam[o],round(float(x),1),round(float(y),1)] for o,(x,y) in zip(bo.tolist(),bx[:,:2]) if o in nam]
for o,p in zip(PO.tolist(),PG):
    if o in nam: c=shapely.get_coordinates(shapely.get_exterior_ring(p))[:-1].mean(0); named.append([nam[o],round(float(c[0]),1),round(float(c[1]),1)])
named=[n for n in named if 0<n[1]<S*N and 0<n[2]<S*N]; json.dump(named,open('named.json','w'),ensure_ascii=False); print('named',len(named))
def one(a):
    x,y=a; o=np.array([x*S,y*S]); t=x*100+y; b=shapely.box(o[0]-6,o[1]-6,o[0]+S+6,o[1]+S+6)
    k=np.nonzero(btile==t)[0]; k=k[np.argsort(-imp[idx[k]],kind='stable')]; B=bx[k]; I=idx[k]
    bl=[q16(B[:,0]-o[0]),q16(B[:,1]-o[1]),np.round(h[I]*10).astype('<u2'),np.clip(np.round(B[:,2]*4),4,255).astype('u1'),np.clip(np.round(B[:,3]*4),4,255).astype('u1'),(np.round(B[:,4]/math.pi*256).astype(int)%256).astype('u1'),kind[I]]
    k=np.nonzero(ptile==t)[0]; k=k[np.argsort(-pimp[k],kind='stable')]; ph_,pn,pm,pk,px=[],[],[],[],[]
    for i in k:
        c=shapely.get_coordinates(shapely.get_exterior_ring(PG[i]))[:-1]
        if len(c)<3: continue
        if len(c)>250: c=c[::len(c)//250+1]
        if shapely.area(shapely.polygons(c))<4: continue
        if (np.roll(c[:,0],-1)*c[:,1]-c[:,0]*np.roll(c[:,1],-1)).sum()>0: c=c[::-1]
        ph_.append(PH[i]);pn.append(len(c));pm.append(PM[i]);pk.append(PK[i]);px.append(c-o)
    px=np.concatenate(px) if px else np.zeros((0,2))
    k=np.nonzero(ttile==t)[0]; T=tr[k]; T=T[np.argsort(-T[:,2],kind='stable')]
    rk,rn,rx=[],[],[]
    for i in sorted(gt.query(b,'intersects')):
        q=shapely.simplify(shapely.intersection(GG[i],b),.7)
        for p in shapely.get_parts(q):
            if shapely.get_type_id(p)!=3 or shapely.area(p)<15: continue
            rings=[shapely.get_exterior_ring(p)]+[r for r in shapely.get_rings(p)[1:]]
            for j,r in enumerate(rings):
                c=shapely.get_coordinates(r)[:-1]
                if len(c)>60000: c=c[::2]
                rk.append(GK[i]|(128 if j else 0)); rn.append(len(c)); rx.append(c-o)
    lk,ln,lx=[],[],[]
    for i in lt.query(b,'intersects'):
        for p in shapely.get_parts(shapely.intersection(LG[i],b)):
            if shapely.get_type_id(p)!=1: continue
            c=shapely.get_coordinates(p); lk.append(LC[i]); ln.append(len(c)); lx.append(c-o)
    cat=lambda a:np.concatenate(a) if a else np.zeros((0,2)); rx,lx=cat(rx),cat(lx)
    parts=bl+[np.round(np.array(ph_)*10).astype('<u2'),np.array(pn,'<u2'),np.round(np.array(pm)*10).astype('<u2'),np.array(pk,'u1'),q16(px[:,0]),q16(px[:,1]),q16(T[:,0]-o[0]),q16(T[:,1]-o[1]),np.round(T[:,2]*4).clip(0,255).astype('u1'),np.array(rk,'u1'),np.array(rn,'<u2'),q16(rx[:,0]),q16(rx[:,1]),np.array(lk,'u1'),np.array(ln,'<u2'),q16(lx[:,0]),q16(lx[:,1])]
    out=bytearray(np.array([1,len(B),len(pn),len(px),len(T),len(rk),len(rx),len(lk),len(lx),0],'<u4').tobytes())
    for p in parts:
        if len(out)%2: out+=b'\0'
        out+=p.tobytes()
    open(f'out/t/{x}_{y}.bin','wb').write(out); return len(out),len(B),len(pn),len(T),len(lx),len(rx)
if __name__=='__main__':
    with Pool(4) as p: r=np.array(p.map(one,[(x,y) for x in range(N) for y in range(N)],chunksize=4))
    print('MB',r[:,0].sum()/1e6,'max',r[:,0].max()/1e6,'totals',r.sum(0),round(time.time()-t0))
