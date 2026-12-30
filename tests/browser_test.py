import json
# Oberflächentest. pip install playwright && playwright install chromium
# Aufruf vom Projektordner: python tests/browser_test.py   (CHROME=/pfad für einen vorhandenen Chrome)
import subprocess,sys,time,os,tempfile
from playwright.sync_api import sync_playwright
W=tempfile.mkdtemp();s=subprocess.Popen([sys.executable,'-m','http.server','8130'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1);n=[0,0]
def ok(name,v):n[0 if v else 1]+=1;print('ok    ' if v else 'FEHLER',name)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME'),args=['--no-sandbox']);c=b.new_context(viewport={'width':1360,'height':900},accept_downloads=True);g=c.new_page();g.set_default_timeout(10000);E=[];g.on('pageerror',lambda e:E.append(str(e)))
    T=g.text_content;go=lambda k:g.evaluate("k=>{if(document.body.dataset.page!==k){const t=document.querySelector(`[data-tab='${k}']`);t?t.click():(document.querySelector('[data-tab=M][aria-pressed=false]')?.click(),document.querySelector(`#secM [data-go='${k}']`).click())}}",k);idle=lambda:(g.wait_for_timeout(80),g.wait_for_function("!document.querySelector('#msg').textContent.includes('wird geplant')",timeout=30000))
    g.goto('http://localhost:8130');g.wait_for_selector('[data-new]:visible');ok('Startbild: Speck in der Mitte, Zürichsee sichtbar',g.evaluate("(()=>{const s=document.querySelector('.leaflet-tile-pane'),m=document.querySelector('#map').getBoundingClientRect(),i=[...s.querySelectorAll('img')].find(x=>/_0_0.webp|_\\d+_\\d+.webp/.test(x.src)),[z,c,r]=i.src.match(/(\\d)_(\\d+)_(\\d+)\\.webp/).slice(1).map(Number),b=i.getBoundingClientRect(),k=b.width/2048/2**z,p=(e,o)=>[b.left-m.left+((e-2443000)/50-c*2048*2**z)*k,b.top-m.top+((1308500-o)/50-r*2048*2**z)*k],l=p(2699599,1248127);return Math.abs(l[0]-m.width/2)<4&&Math.abs(l[1]-m.height/2)<4&&[[2683000,1247000],[2701000,1227500],[2715000,1231500]].every(q=>{const[x,y]=p(...q);return x>0&&y>0&&x<m.width&&y<m.height})})()"));ok('Start ohne Route',g.get_attribute('#start [data-new]','aria-label')=='Neue Flugroute erstellen' and g.evaluate("document.querySelector('#start').offsetWidth<170&&document.querySelector('#start').offsetHeight<60") and not g.is_visible('#rbar') and not g.locator('.lbl,.wp').count());ofn=lambda p,i:(p.evaluate("document.querySelector('#secM [data-go=N]').click()"),p.click(f'#routes [data-r] >> nth={i}'),p.wait_for_timeout(150));frag=lambda a:g.click(f'[data-ask={a}]') if g.is_visible('#ask') else None;go('H');ok('ohne Route erklärt',g.is_visible('#secO'));ofn(g,0);ok('Karte bleibt grösste Fläche',g.evaluate("document.querySelector('#map').clientWidth")>850)
    ok('LSPV 18.2 NM, 16 min','18.2 NM' in T('#sum') and '16 min' in T('#sum'))
    ok('nur CTR Dübendorf','Freigabe nötig, wenn aktiv: CTR DUEBENDORF.' in T('#rchk'))
    ok('Sicht und Wolken nie erfüllt','Sicht' in T('.it.pilot') and 'Sicht' not in T('.it.ok'))
    ok('Sperrgebiete ohne Datei ungeprüft','Nicht geprüft' in T('#rst'));ok('Warnung auf der Karte','Sperrgebiete ungeprüft' in T('#chips') and 'zu klären' in T('#chips'));ok('Geländeschnitt',g.locator('#tops tr').count()>4)
    go('N');g.click('#routes .star >> nth=1');ok('Favorit steht zuoberst','Hausen' in T('#routes .rt >> nth=0') and '★' in T('#routes .rt >> nth=0'));g.click('#routes [data-r] >> nth=0');go('R');ok('LSZN 20.9 NM, 17 min','20.9 NM' in T('#sum') and '17 min' in T('#sum'))
    g.fill('#find','moll');g.click('#sug button');idle();ok('mehrere Ziele','LSZM' in T('#stops') and 'Zwischenlandung' in T('#stops'))
    g.fill('#find','Einsiedeln');g.click('#sug button >> nth=-1');idle();ok('Zwischenpunkt','Einsiedeln' in T('#stops') and 'Vorschlag' in T('#stops'))
    k=g.locator('.stop:not(.auto)').count();g.click('#add');g.mouse.click(700,500);idle();ok('Punkt auf Karte',g.locator('.stop:not(.auto)').count()==k+1);g.click('#undo');ok('Rückgängig',g.locator('.stop:not(.auto)').count()==k)
    go('H');ok('Profil breit unter der Karte',g.evaluate("document.querySelector('#prof svg').clientWidth")>850);g.fill('#legs input >> nth=1','1500');g.keyboard.press('Tab');ok('zu tief wird gemeldet',g.locator('.it.bad').count()>0 and '⚠' in T('#chips'));go('R');g.click('#undo')
    ok('Speichern nur bei Änderung',g.is_visible('#rsave'));g.click('#rclose');ok('Schliessen fragt nach',g.is_visible('#ask'));frag('no');ok('Abbrechen lässt die Route offen',g.is_visible('#rbar'));go('N');g.click('#new');frag('save');ok('neue Route beginnt beim Start','Wähle jetzt dein Ziel' in T('#stops'));g.fill('#find','samedan');g.click('#sug button');idle();v0=(T('#stops'),T('#sum'));g.click('#stops .af >> nth=-1');ok('Flugplatzname öffnet die Flugplatzinfo','LSZS' in T('#pt') and 'underline' in g.evaluate("getComputedStyle(document.querySelector('.af')).textDecorationLine"));g.click('#gr');ok('zurück zur unveränderten, ungespeicherten Route',(T('#stops'),T('#sum'))==v0 and g.is_visible('#rsave') and g.is_visible('#secR'));g.click('#stops .af >> nth=0');g.click('#back');ok('Zurück-Pfeil führt auch zur Route',(T('#stops'),T('#sum'))==v0 and g.is_visible('#secR'));ok('Samedan ohne Verstoss',not g.locator('.it.bad').count() and '10500' in T('#sum'))
    go('F');g.select_option('#acr','HB-TDB');ok('Flugzeug ohne Werte = Annahme',(g.click('#ac [data-y]'),'709 ft/min' in T('#yd') and 'Offen' in T('#yd'))[1])
    for k,v in(('tas','110'),('roc','600'),('use','20'),('fu','10')):g.fill(f'[data-p={k}]',v);g.keyboard.press('Tab')
    ok('Treibstoff zu knapp gemeldet','Treibstoff reicht nicht' in T('#rchk'));g.fill('[data-p=fu]','100');g.keyboard.press('Tab');ok('Werte übernommen','Werten von HB-TDB' in g.inner_text('#yd .vals .note'))
    go('N');g.fill('#rn','Engadin');g.keyboard.press('Tab');ok('umbenannt',g.input_value('#rn')=='Engadin')
    with g.expect_download() as d:g.click('#exp')
    j=W+'/r.json';d.value.save_as(j);k=T('#sum');g.click('#del');g.click('#del');ok('Löschen schliesst die Route',not g.is_visible('#rbar'));g.set_input_files('#imp',j);g.wait_for_timeout(400);ok('Route als Datei übertragen',g.input_value('#rn')=='Engadin' and T('#sum')==k and g.input_value('#acr')=='HB-TDB')
    open(W+'/b.json','w').write('{"format":"vfr-route","version":1,"route":{"w":[{"n":"<img src=x>","e":1,"o":1}],"a":[]}}');g.set_input_files('#imp',W+'/b.json');g.wait_for_timeout(300);ok('kaputte Route abgelehnt','beschädigt' in T('#im2'))
    go('P');g.click('[data-k=wx]');g.wait_for_timeout(200);ok('Checkliste mit Zeit',g.is_checked('[data-k=wx]') and 'fehlt' in T('#dev'))
    go('H');g.fill('#legs input >> nth=0','5000');g.keyboard.press('Tab');go('P');g.wait_for_timeout(200);ok('Checkliste beginnt nach Änderung neu',not g.is_checked('[data-k=wx]'));go('R');g.click('#undo')
    g.click('#fg');ok('Flugansicht','ft AMSL' in T('#fd') and not g.is_visible('#side'));g.click('#ff');g.screenshot(path=W+'/f.png');g.click('#fc');g.wait_for_timeout(200);ok('fehlende VAC gemeldet','keine VAC' in T('#fn'));g.click('#fx')
    g.click('#pdf');g.wait_for_selector('#view:not([hidden]) canvas',timeout=30000)
    with g.expect_download() as d:g.click('#dl')
    f=W+'/r.pdf';d.value.save_as(f);ok('PDF gespeichert',open(f,'rb').read(5)==b'%PDF-' and os.path.getsize(f)>2e5);g.click('#vc')
    go('V');ok('Regeln-Tab',g.locator('.rule').count()==20);go('A');g.fill('#q','speck');g.click('#lst button');g.click('#idt summary')
    open(W+'/x.pdf','w').write('kein pdf')
    def imp(x):
        g.set_input_files('[name=file]',x);g.fill('[name=sheet]','TEST');g.fill('[name=amdt]','1');g.fill('#fi [name=from]','2026-01-01');g.click('#fi button');g.wait_for_timeout(500)
    imp(W+'/x.pdf');ok('falsche PDF abgelehnt','keine PDF' in T('#im'));imp(f);ok('PDF importiert, Status ungeprüft','Nicht geprüft' in T('#cards'))
    g.click('[data-open]');g.wait_for_selector('#view:not([hidden]) canvas');ok('PDF offen','TEST' in T('#vt'))
    g.click('#vc')
    # Logbuch
    save=lambda:g.click('#lf button.main');go('G');g.click('#lnew');g.fill('[name=reg]','hb-tda');g.keyboard.press('Tab');ok('Kennung setzt den Typ',g.input_value('[name=reg]')=='HB-TDA' and '172' in g.input_value('[name=type]'))
    g.fill('[name=to]','LSPV Wangen-Lachen');g.fill('[name=t1]','10:05');g.fill('[name=t2]','10:47');g.keyboard.press('Tab');ok('Flugzeit gerechnet',g.input_value('[name=min]')=='42');save();ok('echter Flug eingetragen','LSZK → LSPV' in T('#llist') and '0:42' in T('#lsum'))
    g.click('#lnew');g.check('[name=m][value=sim]');g.fill('[name=reg]','');g.fill('[name=type]','<b>C152</b>');g.check('[name=round]');g.fill('#lf [name=from]','LSZK');g.fill('[name=min]','60');save();ok('Rundflug im Simulator, Summe getrennt','Rundflug LSZK' in T('#llist') and '1:00' in T('#lsum') and '<b>C152</b>' in T('#llist'))
    g.check('[name=lm][value=real]');ok('Simulator zählt nicht zu echt','0:42' in T('#lsum') and 'Rundflug' not in T('#llist'))
    go('R');g.click('#lgr');save();ok('Art muss gewählt werden','Echt geflogen' in T('#lerr'));g.check('[name=m][value=real]');g.fill('[name=reg]','HB-TDB');g.fill('[name=type]','C172');g.fill('[name=d]','2999-01-01');save();ok('Zukunft abgelehnt','Zukunft' in T('#lerr'));g.fill('[name=d]','2026-06-01');save();ok('Route übernommen',g.locator('#llist .lg').count()==2)
    go('G');g.click('#llist .lg >> nth=1');g.click('#lmap');g.wait_for_timeout(200);ok('Route aus Logbuch auf Karte',g.get_attribute('body','data-page')=='R')
    # Stempeluhr: Zeitpunkte zurückdatieren statt warten
    go('G');g.click('#lclk');g.click('[data-c=go]');ok('Uhr läuft sichtbar auf der Karte','Planung' in T('#tchip'));g.click('[data-ph=out]');g.click('[data-ph=fly]');g.click('[data-ph=deb]')
    x=time.time()%60;time.sleep(61-x if x>45 else 0) # die Uhr rechnet in ganzen Minuten: nicht über einen Minutenwechsel testen
    g.evaluate("()=>{const v=JSON.parse(localStorage.vfrT),n=Date.now(),b=[120,90,75,15];v.m.forEach((x,i)=>x.t=n-b[i]*6e4);localStorage.vfrT=JSON.stringify(v)}");g.reload();g.wait_for_selector('#start');ok('nach Neustart wieder ohne Route',not g.is_visible('#rbar'));ok('Uhr übersteht Neustart','2:00 Debriefing' in T('#tchip'))
    go('N');ok('Favorit bleibt nach Ändern und Neustart',g.locator('.star[aria-pressed=true]').count()==1 and g.get_attribute('#routes .star >> nth=0','aria-pressed')=='true');g.click('#tchip');g.click('[data-c=end]');ok('Aufteilung nach Tippen',[g.input_value(f'[data-z={k}]') for k in('plan','out','deb')]==['30','15','15'] and g.input_value('[name=min]')=='60' and 'Alles zugeteilt' in T('#lzr'))
    g.check('[name=m][value=real]');g.check('[name=round]');g.fill('[name=reg]','HB-TDC');g.fill('[name=type]','C172');g.fill('[data-z=fuel]','10');save();ok('zu viel verteilt abgelehnt','10 Minuten länger' in T('#lerr'));g.fill('[data-z=plan]','15');ok('Rest sichtbar','5 Minuten noch nicht' in T('#lzr'));save();ok('Gesamtzeit getrennt von Flugzeit','Gesamtaufwand 2:00' in T('#lsum') and '1:42' in T('#lsum') and not g.is_visible('#tchip'))
    g.click('#lclk');g.click('[data-c=go]');g.click('[data-ph=fly]');g.evaluate("()=>{const v=JSON.parse(localStorage.vfrT);v.m.forEach(x=>x.t-=20*36e5);localStorage.vfrT=JSON.stringify(v)}");g.click('[data-c=end]');ok('vergessenes Beenden',g.input_value('[name=ze]')=='' and '16 Stunden' in T('#lerr'));go('G');g.click('#lclk');g.click('[data-c=del]');g.click('[data-c=del]')
    go('G');g.click('#secG [data-go=U]')
    with g.expect_download() as d:g.click('#lexp')
    L=W+'/l.zip';d.value.save_as(L);import zipfile,json;ok('ZIP ist gültig',zipfile.ZipFile(L).testzip() is None and json.loads(zipfile.ZipFile(L).read('vfr-daten.json'))['format']=='vfr-daten');g.wait_for_timeout(200)
    g.evaluate("document.querySelector('#lcsv').closest('details').open=true")
    with g.expect_download() as d:g.click('#lcsv')
    d.value.save_as(W+'/l.csv');ok('Tabelle für Excel',open(W+'/l.csv',encoding='utf-8-sig').read().count('\n')==4)
    go('G');g.click('#llist .lg');g.click('#ldel');g.click('#ldel');ok('gelöscht',g.locator('#llist .lg').count()==2);g.click('#secG [data-go=U]');g.set_input_files('#limp',L);g.wait_for_timeout(200);ok('alte Sicherung holt Gelöschtes nicht zurück','schon vorhanden' in T('#lmsg'))
    g.evaluate("localStorage.removeItem('vfrL')");g.set_input_files('#limp',L);g.wait_for_timeout(200);ok('Vorschau vor dem Laden','4 neue Flüge' in T('#lmsg') and g.evaluate("!localStorage.vfrL"));g.click('[data-x=ok]');ok('auf neuem Gerät geladen',g.evaluate("JSON.parse(localStorage.vfrL).length")==4);g.click('[data-x=undo]');ok('Laden rückgängig',g.evaluate("!localStorage.vfrL"));g.set_input_files('#limp',L);g.wait_for_timeout(200);g.click('[data-x=ok]');g.set_input_files('#limp',W+'/b.json');g.wait_for_timeout(200);ok('falsche Sicherung abgelehnt','beschädigt' in T('#lmsg') and g.evaluate("JSON.parse(localStorage.vfrL).length")==4)
    # Simulatorflüge aus einer Importdatei, erfundene Daten
    import json;SE=[{'id':f'msfstest{i:03}','u':1700000000000,'m':'sim','d':f'2025-0{1+i//10}-{10+i%10}','type':'Testflugzeug','from':'LSZK','to':'LSZK','t1':'10:00','t2':'10:01','min':1,'sec':80,'ldg':2,'st':0,'ldn':1,'nm2':1,'nsec':40} for i in range(30)]
    dop=dict(SE[0],id='anderekennung');imp2=lambda n,L:(open(W+n,'w').write(json.dumps({'format':'vfr-logbuch','version':1,'entries':L})),g.set_input_files('#limp',W+n),g.wait_for_timeout(250))
    imp2('/s.json',SE+[dop]);ok('Simulatorflüge geladen, Doppelter erkannt','30 neue Flüge' in T('#lmsg') and '1 Flug war schon' in T('#lmsg'));g.click('[data-x=ok]');imp2('/s.json',SE+[dop]);ok('zweites Laden verdoppelt nichts','Alles war schon vorhanden' in T('#lmsg'))
    go('G');g.check('[name=lm][value=sim]');ok('Sekunden genau summiert','1:40' in T('#lsum') and 'nachts 0:20' in T('#lsum'));g.fill('#lq','testflug 2025-01');ok('Logbuch durchsuchen',g.locator('#llist .lg').count()==10 and '0:13' in T('#lsum'));g.fill('#lq','')
    g.click('#lfb');g.select_option('[data-q=type]','Testflugzeug');g.fill('[data-q=from]','2025-02-01');g.fill('[data-q=to]','2025-02-28');g.keyboard.press('Tab');ok('Filter zählt Treffer','10 Flüge' in T('#lsh'));g.click('#lsh');ok('Filter gilt für Liste und Summen',g.locator('#llist .lg').count()==10 and '0:13' in T('#lsum') and '10 von 31' in T('#lfc'))
    g.click('[data-qx=type]');g.click('[data-qx=from]');ok('Filter einzeln entfernen',g.locator('#lfc .chip').count()==1);g.click('[data-qx=to]')
    g.click('#lfb');g.select_option('#lso','tl');g.click('#lsh');ok('nach Flugzeit sortiert','1:00' in T('#llist .lg >> nth=0') and g.locator('#llist h2').count()==0)
    g.click('#lfb');g.select_option('[data-q=dn]','d');g.select_option('[data-q=du]','a');g.click('#lsh');ok('keine Treffer verständlich','Kein Flug passt' in T('#llist'));g.click('#lfb');g.click('#lres');g.click('#lsh');ok('zurückgesetzt',g.locator('#llist .lg').count()==31)
    g.click('#llist .lg >> nth=1');ok('importierter Flug lässt sich öffnen',g.input_value('[name=nm2]')=='1');g.fill('[name=note]','x');save();ok('Bearbeiten behält die genaue Zeit','1:40' in T('#lsum'))
    # Abgleich zwischen zwei Geräten: g = PC, k2 = Handy
    n1=b.new_context(viewport={'width':402,'height':874},service_workers='block',has_touch=True).new_page();n1.set_default_timeout(10000);src=open('app.js').read().rstrip();n1.route('**/app.js',lambda x:x.fulfill(body=src[:-1]+';Object.assign(window,{R,pos,near,en});Object.defineProperty(window,"kt",{get:()=>map})}',content_type='text/javascript'));n1.goto('http://localhost:8130');n1.wait_for_selector('#start')
    frei="(()=>{const q=x=>{const e=document.querySelector(x);return e&&e.getClientRects().length?e.getBoundingClientRect():null},H=visualViewport.height,t=Math.max(q('#rbar')?.bottom||0,q('#start')?.bottom||0),b=Math.min(...['#side','nav','#fly'].map(x=>q(x)?.top??H));return (b-t)/H})()"
    n1.click('#start [data-new]');n1.fill('#find','LSZM');n1.wait_for_selector('#sug button');nf=[n1.evaluate(frei)];n1.click('#sug button >> nth=0');n1.wait_for_selector('.stop.auto')
    for x in 'RHCAGMTWLSVPNFUDIKQ':n1.evaluate(f"view('{x}')");nf.append(n1.evaluate(frei))
    ok('Handy: in jeder Ansicht mindestens halber Bildschirm freie Karte',min(nf)>=.5);print('frei',min(nf))
    n1.evaluate("view('R')");n1.click('#grab');ok('Routenseite nicht über die Hälfte ziehbar',n1.evaluate(frei)>=.5)
    n1.focus('.stop [data-h] >> nth=1');n1.evaluate("(()=>{const v=new EventTarget();Object.assign(v,{height:innerHeight-336,offsetTop:0,scale:1});Object.defineProperty(window,'visualViewport',{value:v,configurable:true});kbd()})()");n1.wait_for_timeout(150);ok('Handy: auch mit Tastatur halbe Fläche Karte, Eingabe sichtbar',n1.evaluate(frei)>=.5 and n1.evaluate("(()=>{const r=document.activeElement.getBoundingClientRect(),s=document.querySelector('#sb').getBoundingClientRect();return r.top>=s.top-1&&r.bottom<=s.bottom+1})()"));n1.evaluate("visualViewport.height=innerHeight;kbd()")
    ok('Alle Punkte mit Koordinaten, Zwischenpunkte mit Höhe',n1.evaluate("(()=>{const s=[...document.querySelectorAll('#stops .stop')],r=R();return s.length===r.w.length&&s.length>3&&s.every((x,i)=>x.innerText.includes(pos(r.w[i]))&&x.querySelector('em').textContent==i+1&&!!x.querySelector('[data-h]')===(i>0&&i<s.length-1))&&document.querySelectorAll('.wp span').length===s.length})()"))
    n1.evaluate("view('')");n1.wait_for_timeout(300);xp=n1.evaluate("(()=>{const b=document.querySelector('#map').getBoundingClientRect(),q=kt.containerPointToLatLng([110,560]);return{x:b.left+110,y:b.top+560,...en(q)}})()");n1.mouse.click(xp['x'],xp['y']);n1.click('[data-k=p]');n1.wait_for_timeout(300);ok('Neuer Punkt genau an der getippten Stelle, Name der nächsten Ortschaft',n1.evaluate("p=>R().w.some(w=>w.via===1&&Math.hypot(w.e-p.e,w.o-p.o)<2&&w.n===near(p))",xp))
    n1.evaluate("view('R')");ha=n1.locator('.stop.auto [data-h]').first;ha.fill('6300');ha.press('Tab');n1.wait_for_timeout(200);n1.evaluate("insert({e:2712000,o:1222000})");n1.wait_for_timeout(300);ok('Eigene Höhe an automatischem Punkt überlebt Neuplanung',n1.evaluate("R().w.some(w=>w.via===2&&w.h===6300&&w.hu)&&!R().n.includes('undefined')"))
    k2=b.new_context(viewport={'width':402,'height':874},accept_downloads=True,service_workers='block').new_page();k2.set_default_timeout(10000);k2.on('pageerror',lambda e:E.append(str(e)));k2.goto('http://localhost:8130');k2.wait_for_selector('#start')
    def senden(p,n):
        p.evaluate("document.querySelector('#secM [data-go=U]').click()")
        with p.expect_download() as d:p.click('#lexp')
        d.value.save_as(W+n);return W+n
    def laden(p,f):
        p.evaluate("document.querySelector('#secM [data-go=U]').click()");p.set_input_files('#limp',f);p.wait_for_timeout(300);x=p.text_content('#lmsg')
        if p.locator('[data-x=ok]').count():p.click('[data-x=ok]')
        return x
    st="()=>{const r=JSON.parse(localStorage.vfr1).routes;return JSON.stringify([JSON.parse(localStorage.vfrL||'[]').map(x=>[x.id,x.note||'',x.del||0]).sort(),[...new Set(Object.values(r).map(x=>JSON.stringify([x.n,x.a,!!x.fav])))].sort(),Object.entries(JSON.parse(localStorage.vfrP||'{}')).map(([k,v])=>[k,Object.entries(v).sort()])])}"
    laden(k2,senden(g,'/a.zip'));ok('Handy hat alles vom PC',k2.evaluate(st)==g.evaluate(st) and '100' in k2.evaluate(st))
    ok('nochmals laden ändert nichts','Alles war schon vorhanden' in laden(k2,W+'/a.zip'))
    ofn(k2,0);k2.evaluate("document.querySelector('#secM [data-go=N]').click()");k2.fill('#rn','Handyname');k2.keyboard.press('Tab');k2.click('#rsave');go('N');n0=g.locator('#routes .rt').count();g.click('#routes .rt >> nth=-1 >> [data-r]');frag('drop');weg=g.input_value('#rn');go('N');g.click('#del');g.click('#del');go('G');g.click('#llist .lg >> nth=0');g.click('#ldel');g.click('#ldel')
    laden(g,senden(k2,'/h.zip'));ok('Gelöschtes bleibt gelöscht, Name übernommen',(weg not in T('#routes') or g.locator('#routes .rt').count()==n0-1) and 'Handyname' in T('#routes'))
    laden(k2,senden(g,'/a2.zip'));ok('beide Geräte gleich',k2.evaluate(st)==g.evaluate(st))
    with zipfile.ZipFile(W+'/def.zip','w',zipfile.ZIP_DEFLATED) as z:z.writestr('Ordner/vfr-daten.json',zipfile.ZipFile(W+'/a2.zip').read('vfr-daten.json'))
    ok('neu gepackte ZIP lesbar','Alles war schon vorhanden' in laden(k2,W+'/def.zip'));x=bytearray(open(W+'/a2.zip','rb').read());x[200]^=1;open(W+'/kap.zip','wb').write(x);ok('kaputte ZIP abgelehnt','beschädigt' in laden(k2,W+'/kap.zip'))
    k2.evaluate("navigator.canShare=()=>false")
    with k2.expect_download():k2.click('#xsend')
    ok('Ersatzweg E-Mail',k2.locator('#lmsg a[href^="mailto:"]').count()==1);k2.context.close()
    # Eigene Höhen: Start und Ziel fest auf Platzhöhe, Zwischenpunkte wählbar, nie still geändert
    hp=b.new_context(viewport={'width':1100,'height':820}).new_page();hp.goto('http://localhost:8130');hp.set_default_timeout(6000);HX=lambda hq:hp.inner_text(hq)
    alt=json.dumps({'routes':{'alt':{'n':'Alt','a':[3000,5000,3500],'w':[{'n':'Speck-Fehraltorf','id':'LSZK','e':2699599,'o':1248127},{'n':'bei Rüti','e':2707161,'o':1235047},{'n':'Siebnen','e':2710728,'o':1226039},{'n':'Wangen-Lachen','id':'LSPV','e':2707800,'o':1229300}]}},'cur':'alt'})
    hp.wait_for_selector('#start');hp.evaluate('v=>localStorage.setItem("vfr1",v)',alt);hp.reload();hp.wait_for_selector('#start');ofn(hp,0);hp.click('[data-tab=H]');hh=[int(x.input_value()) for x in hp.locator('#legs [data-h]').all()]
    ok('alte Route bleibt, keine Teilstrecke tiefer',max(hh)==5000 and hh[0]>=3000 and hh[-1]>=3500 and not hp.is_visible('#rsave'));ok('Platzhöhen fest von der Karte','1759 ft' in HX('#legs') and '1335 ft' in HX('#legs') and len(hh)==2 and 'Luftfahrtkarte ICAO, Ausgabe 19.03.2026' in HX('#legs'))
    hp.click('#rclose');hp.click('#start [data-new]');fin=lambda hq:(hp.fill('#find',hq),hp.click('#sug button >> nth=0'),hp.wait_for_timeout(200),hp.wait_for_function("!document.querySelector('#msg').textContent.includes('geplant')"),hp.wait_for_timeout(100))
    fin('LSZM');fin('Schmerikon');hw=hp.locator('#stops .stop:not(.auto) [data-h]');ok('nur der Zwischenpunkt hat ein Höhenfeld',hw.count()==1 and 'Start, Platzhöhe 1759 ft' in HX('#stops') and 'Ziel, Platzhöhe 1467 ft' in HX('#stops'))
    se=lambda hv:(hw.first.fill(str(hv)),hw.first.press('Tab'),hp.wait_for_timeout(150));se(2200);ok('zu tiefe Höhe bleibt stehen und wird gemeldet',hw.first.input_value()=='2200' and '⚠' in HX('#chips'));hp.click('[data-tab=H]');hq=hp.locator('#legs [data-q]');ok('sichere Höhe vorgeschlagen',hq.count()==1);hn=int(hq.first.get_attribute('data-v'));hq.first.click();hp.wait_for_timeout(150);ok('Vorschlag behebt das Problem',hn>2200 and not hp.locator('#legs [data-q]').count() and '⚠' not in HX('#chips'))
    hp.click('[data-tab=R]');se(9500);hp.click('[data-tab=H]');ok('zu steiler Steigflug gemeldet','Steigflug zu steil' in HX('#legs') and '709 ft/min bei 70 kt' in HX('#legs'));hp.click('[data-tab=R]');se(4300);fin('LSZX');ok('eigene Höhe bleibt beim Neuplanen',hw.first.input_value()=='4300')
    hp.click('[data-tab=M]');hp.click('#secM [data-go=P]');ok('Checkpunkt Flughandbuch offen','Zuerst das Flugzeug wählen' in HX('#ckl'));hp.click('#ckl [data-go=F]');hp.select_option('#acr','HB-TDA');hp.click('#back');hp.check('[data-hb]');ok('Checkpunkt je Flugzeug abgehakt','HB-TDA' in HX('#ckl') and hp.evaluate("!!JSON.parse(localStorage.vfrP)['HB-TDA'].hb"));
    # Flugzeug-Datenbank: Muster, Kennungen, eigene PDF
    def mk(f,n):
        o=['<</Type/Catalog/Pages 2 0 R>>','<</Type/Pages/Count %d/Kids[%s]>>'%(n,' '.join(f'{3+i} 0 R' for i in range(n)))]+['<</Type/Page/Parent 2 0 R/MediaBox[0 0 420 595]>>']*n;b_=b'%PDF-1.4\n';x_=[]
        for i,q_ in enumerate(o):x_.append(len(b_));b_+=f'{i+1} 0 obj\n{q_}\nendobj\n'.encode()
        e_=len(b_);b_+=(f'xref\n0 {len(o)+1}\n0000000000 65535 f \n'+''.join(f'{i:010d} 00000 n \n' for i in x_)+f'trailer<</Size {len(o)+1}/Root 1 0 R>>\nstartxref\n{e_}\n%%EOF').encode();open(f,'wb').write(b_)
    mk(W+'/Handbuch JTA.pdf',40);hp.click('[data-tab=M]');hp.click('#secM [data-go=F]');ok('Muster Cessna 172 JT-A angelegt','Cessna 172 JT-A' in HX('#mus') and '4 Flugzeuge' in HX('#mus'));hp.click('#mus [data-j=c172]')
    def pd(o,f,k,ed):hp.wait_for_selector(o+' .dm',state='attached');hp.evaluate(f"document.querySelector('{o} .dm').textContent=''");hp.click(o+' details summary');hp.set_input_files(o+' input[type=file]',f);hp.select_option(o+' select',k);hp.fill(o+' [name=ed]',ed);hp.click(o+' form button');hp.wait_for_function(f"document.querySelector('{o} .dm').textContent.length>0")
    pd('#mdoc',W+'/Handbuch JTA.pdf','Flughandbuch','Rev. 5');pd('#mdoc',W+'/Handbuch JTA.pdf','Checkliste','');ok('Handbuch und Checkliste gespeichert','Stand Rev. 5' in HX('#mdoc') and 'Stand nicht erfasst' in HX('#mdoc') and hp.locator('#mdoc .doc').count()==2)
    open(W+'/x.pdf','w').write('kein PDF');pd('#mdoc',W+'/x.pdf','Sonstiges','');ok('falsche Datei abgelehnt','keine PDF-Datei' in HX('#mdoc'))
    hp.click('#mdoc [data-doc] >> nth=0');hp.wait_for_selector('#pages canvas');ok('Handbuch offen mit Seitenzahl','/ 40' in HX('#view') and 'Rev. 5' in HX('#vt'));hp.fill('#pgn','30');hp.press('#pgn','Enter');hp.wait_for_timeout(900);ok('zu Seite 30 gesprungen, nur nahe Seiten gezeichnet',hp.input_value('#pgn')=='30' and 0<hp.locator('#pages canvas').count()<8 and hp.locator('.pg[data-n="30"] canvas').count()==1);hp.click('#vc')
    hp.click('#mud [data-y=HB-TDC]');pd('#ydoc',W+'/Handbuch JTA.pdf','Wägebericht','2025');hp.click('#back');ok('Zurück zum Muster','Cessna 172 JT-A' in HX('#pt'));ok('PDF der Kennung nur dort','Wägebericht' not in HX('#mdoc'))
    hp.click('#back');hp.click('#mnew summary');hp.fill('#mf [name=n]','Piper PA-28');hp.click('#mf button');hp.click('#mud summary >> text=Kennung hinzufügen');hp.fill('#rf2 [name=r]','hb-pax');hp.click('#rf2 button');ok('eigenes Muster mit Kennung','HB-PAX' in HX('#mud') and 'Piper PA-28' in HX('#pt'));hp.click('#back');ok('neue Kennung wählbar',hp.locator('#acr option').count()==6)
    hp.click('[data-tab=G]');hp.evaluate("document.querySelector('[data-go=U]').click()")
    with hp.expect_download() as d:hp.click('#lexp')
    d.value.save_as(W+'/m.zip');k3=b.new_context(viewport={'width':1100,'height':820}).new_page();k3.goto('http://localhost:8130');k3.wait_for_selector('#start');k3.evaluate("document.querySelector('[data-go=U]').click()");k3.set_input_files('#limp',W+'/m.zip');k3.wait_for_selector('#lmsg [data-x=ok]');ok('Muster in der Vorschau','1 Flugzeugmuster' in k3.inner_text('#lmsg'));k3.click('#lmsg [data-x=ok]');k3.click('[data-tab=M]');k3.click('#secM [data-go=F]');ok('Muster auf dem zweiten Gerät','Piper PA-28' in k3.inner_text('#mus') and 'HB-PAX' in k3.inner_text('#acr'));k3.context.close()
    hp.click('[data-tab=R]');hp.click('[data-tab=M]');hp.click('#secM [data-go=P]');hp.wait_for_selector('#ckd [data-doc]');ok('Checkliste vor dem Flug erreichbar',hp.locator('#ckd [data-doc]').count()==1);hp.click('[data-tab=R]')
    hp.click('#rsave');hp.reload();hp.wait_for_selector('#start');ofn(hp,1) if 'Schmerikon' in hp.locator('#routes [data-r] >> nth=1').inner_text() else ofn(hp,0);hp.click('[data-tab=R]') if not hp.is_visible('#secR') else 0;ok('eigene Höhe gespeichert',hw.first.input_value()=='4300' and not hp.is_visible('#rsave'));hp.context.close()
    g.evaluate("navigator.serviceWorker.ready.then(()=>1)");g.wait_for_timeout(1500);s.kill();s.wait()
    g.set_viewport_size({'width':402,'height':874});g.reload();g.wait_for_selector('#start',timeout=20000);ok('offline gestartet',g.is_visible('#start'));ok('Handy startet nur mit Karte',not g.is_visible('#side') and g.evaluate("document.querySelector('#map').clientHeight")>780);g.mouse.click(200,600);g.click('[data-k=p], [data-k=f]');idle();ok('Route zu einem Ort ohne Flugplatz','NaN' not in T('#sum') and 'nicht geplant' not in T('#msg'));ok('Karte antippen führt weiter',g.locator('.stop:not(.auto)').count()>=2 or g.is_visible('#secX'))
    go('R') if g.locator('.stop:not(.auto)').count()>=2 else ofn(g,0)
    zu=[]
    for k in 'HRCAGQUKMTWLSVPNFDI':
        g.evaluate(f"document.querySelector('[data-go={k}],[data-tab={k}]').click()");g.wait_for_timeout(60)
        if not g.is_visible('#sec'+k) or g.evaluate("document.querySelector('#sb').scrollWidth-document.querySelector('#sb').clientWidth")>0:zu.append(k)
    ok('alle Seiten am Handy ohne Überbreite '+''.join(zu),not zu);go('R')
    ok('keine Überbreite am Handy',g.evaluate('document.documentElement.scrollWidth')<=402)
    g.click('#pdf');g.wait_for_selector('#view:not([hidden]) canvas',timeout=30000);ok('PDF offline',True);ok('keine Fehler '+'; '.join(E),not E)
finally:s.kill()
print(n[0],'bestanden,',n[1],'fehlgeschlagen');sys.exit(bool(n[1]))
