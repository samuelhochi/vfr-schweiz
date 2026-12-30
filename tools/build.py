import numpy as np,re,json,base64,glob,math,sys
from pyproj import Transformer
from concurrent.futures import ProcessPoolExecutor
S='./';E0,N0=2443000,1308500;W,H=825,520
def tiles():
    import rasterio;from PIL import Image
    a=rasterio.open('work/icao.tif').read().transpose(1,2,0);im=Image.fromarray(a);n=0
    for z in(0,-1,-2):
        s=2**-z;q=im if s==1 else im.resize((im.width//s,im.height//s),Image.LANCZOS)
        for y in range(-(-q.height//2048)):
            for x in range(-(-q.width//2048)):
                T=Image.new('RGB',(2048,2048),'white');T.paste(q.crop((x*2048,y*2048,min(q.width,x*2048+2048),min(q.height,y*2048+2048))),(0,0))
                T.save(f'{S}tiles/{-z}_{x}_{y}.webp',quality=82,method=4);n+=1
    return n
def vec():
    from shapely.geometry import shape
    A=[]
    for l in['nahkontrollbezirke','kontrollzonen','fluginformationszonen']:
        for f in json.load(open(f'work/luftraeume-{l}.all.json')):
            p=f['properties'];g=shape(f['geometry']).simplify(20)
            polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
            A.append(dict(n=p['name'],t=p['type'],lo=p.get('loli_value') or 0,lt=p.get('loli_type'),up=p.get('upli_value'),ut=p.get('upli_type'),r=[[[round(c[0]),round(c[1])] for c in r.coords] for q in polys for r in [q.exterior,*q.interiors]]))
    K=json.load(open('tools/platzhoehen.json')) # von Hand aus der Luftfahrtkarte abgelesen, bei neuer Ausgabe prüfen
    F=[]
    for f in json.load(open('work/flugplaetze-heliports.all.json')):
        p=f['properties'];e=p.get('elevation')
        m=round(e/.3048) if e else None;k=K.get(p['icao'])
        F.append(dict(i=p['icao'],n=p['name'],e=round(p['arp_east']),o=round(p['arp_north']),ft=k or m,**({'c':1} if k else {}),**({'b':m} if k and m and abs(m-k)>3 else {})))
    F.sort(key=lambda f:f['i'])
    w=lambda n,L:open(S+'data/'+n,'w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in L)+'\n]')
    w('airspaces.json',A);w('airfields.json',F);print(set((a['lt'],a['ut']) for a in A),len(A))
if __name__=='__main__':
    with ProcessPoolExecutor(2) as x:
        a,v=x.submit(tiles),x.submit(vec);print('Kacheln',a.result());v.result()
