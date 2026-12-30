import json,urllib.request,urllib.parse
def q(l,b,off=0):
    p=dict(geometryType='esriGeometryEnvelope',geometry=','.join(map(str,b)),tolerance=0,imageDisplay='100,100,96',mapExtent='0,0,1,1',sr=2056,geometryFormat='geojson',returnGeometry='true',lang='de',layers='all:ch.bazl.'+l,offset=off)
    return json.load(urllib.request.urlopen('https://api3.geo.admin.ch/rest/services/api/MapServer/identify?'+urllib.parse.urlencode(p),timeout=60))['results']
for l in ['luftraeume-nahkontrollbezirke','luftraeume-kontrollzonen','luftraeume-fluginformationszonen','luftraeume-kontrollbezirke','flugplaetze-heliports']:
    o={}
    for x in range(2443000,2855500,103125):
        for y in range(1048500,1308500,65000):
            off=0
            while 1:
                r=q(l,(x,y,x+103125,y+65000),off)
                for f in r:o[f['featureId']]=f
                off+=len(r)
                if len(r)<50:break
    json.dump(list(o.values()),open('work/'+l+'.all.json','w'));print(l,len(o))
    if 'heli' in l: print(sorted(f"{f['properties'].get('icao')} {f['properties'].get('name')} {f['properties'].get('elevation')}" for f in o.values()))
    elif len(o)<30: print([(f['properties']['name'],f['properties'].get('loli_value'),f['properties'].get('loli_type'),f['properties'].get('upli_value'),f['properties'].get('upli_type')) for f in o.values()])
