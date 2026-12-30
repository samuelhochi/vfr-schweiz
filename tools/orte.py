import csv,json,re
o={}
for r in csv.DictReader(open('work/AMTOVZ_CSV_LV95.csv',encoding='utf-8-sig'),delimiter=';'):
    n=re.sub(r' \d+$','',r['Ortschaftsname']);o.setdefault(n,[n,round(float(r['E'])),round(float(r['N']))])
open('data/places.json','w').write('[\n'+',\n'.join(json.dumps(v,ensure_ascii=False,separators=(',',':')) for v in sorted(o.values()))+'\n]');print(len(o))
