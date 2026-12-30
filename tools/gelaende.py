# Hoechster Punkt je 250-m-Feld aus swissALTIRegio (10 m). Leere Felder = keine Daten (0).
import os,numpy as np,rasterio,sys,time
from rasterio.windows import Window
from concurrent.futures import ThreadPoolExecutor
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_MULTIRANGE='YES',GDAL_HTTP_MERGE_CONSECUTIVE_RANGES='YES',GDAL_CACHEMAX='200',CPL_VSIL_CURL_CACHE_SIZE='1000000',GDAL_HTTP_MAX_RETRY='4',GDAL_HTTP_RETRY_DELAY='1')
U='/vsicurl/https://data.geo.admin.ch/ch.swisstopo.swissaltiregio/swissaltiregio/swissaltiregio_2056_5728.tif'
E0,N0=2443000,1308500;C0=(E0-2385000)//10;R0=(1404000-N0)//10
import threading;L=threading.local()
def job(k):
    r,c=k;f=f'work/t250/{r}_{c}.npy'
    if os.path.exists(f):return 0
    if not hasattr(L,'d'):L.d=rasterio.open(U)
    a=L.d.read(1,window=Window(C0+c*1250,R0+r*1250,1250,1250));a=np.where((a>-100)&(a<5000),a,0)
    np.save(f,np.ceil(a.reshape(50,25,50,25).max((1,3))/.3048*.3048).astype('<u2'));return 1
os.makedirs('work/t250',exist_ok=True)
K=[(r,c) for r in range(21) for c in range(33)]
t=time.time()
with ThreadPoolExecutor(24) as x:print(sum(x.map(job,K)),time.time()-t)

# Teil 2: Hindernisse, Landesgrenze, Gipfel
import numpy as np,json,base64,csv,importlib.util,re,glob,math
from shapely.geometry import shape,Point
from shapely.ops import unary_union
from pyproj import Transformer
S='data/';E0,N0=2443000,1308500;W,H=1650,1040
T=np.zeros((1050,1650),'<u2')
for r in range(21):
    for c in range(33):T[r*50:r*50+50,c*50:c*50+50]=np.load(f'work/t250/{r}_{c}.npy')
T=T[:1040].copy()
t=Transformer.from_crs(4326,2056,always_xy=True);P=[]
for l in open(glob.glob('work/*.kml')[0],encoding='utf8'):
    if '<kml:coordinates>' in l:
        c=[tuple(map(float,q.split(','))) for q in re.sub('<[^>]+>','',l).split()]
        if len(c)==1:P.append(c[0])
        for a,b in zip(c,c[1:]):
            n=int(math.hypot((a[0]-b[0])*76000,(a[1]-b[1])*111000)//100)+1;z=max(a[2],b[2]);P+=[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n,z) for k in range(n+1)]
P=np.array(P);x,y=t.transform(P[:,0],P[:,1]);O=np.zeros((H,W),'<u2');ix=((x-E0)//250).astype(int);iy=((N0-y)//250).astype(int);k=(ix>=0)&(ix<W)&(iy>=0)&(iy<H);np.maximum.at(O,(iy[k],ix[k]),np.ceil(P[k,2]).astype('<u2'))
enc=lambda g:[base64.b64encode(r.astype('<u2').tobytes()).decode() for r in g]
f=json.load(open('work/land.json'))['feature']['geometry'];g=shape(f).simplify(60);ps=list(g.geoms) if g.geom_type=='MultiPolygon' else [g]
json.dump([[[round(a),round(b)] for a,b,*_ in r.coords] for p in ps for r in [p.exterior,*p.interiors]],open(S+'border.json','w'),separators=(',',':'))
Q={}
for r in csv.DictReader(open('work/swissNAMES3D_PKT.csv',encoding='utf-8-sig'),delimiter=';'):
    if r['OBJEKTART'] in('Alpiner Gipfel','Hauptgipfel','Gipfel','Haupthuegel','Huegel','Felskopf','Pass','Strassenpass') and float(r['Z'])>0:Q.setdefault((r['E'],r['N']),[r['NAME'],int(float(r['E'])),int(float(r['N'])),round(float(r['Z']))])
open(S+'peaks.json','w').write('[\n'+',\n'.join(json.dumps(v,ensure_ascii=False,separators=(',',':')) for v in sorted(Q.values()))+'\n]')
for v in Q.values():
    a,b=(N0-v[2])//250,(v[1]-E0)//250;T[a,b]=max(T[a,b],v[3])
json.dump([{'k':'terrain','rows':enc(T)},{'k':'obst','rows':enc(O)}],open(S+'grids.json','w'))
