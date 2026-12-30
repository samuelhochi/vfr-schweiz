const fs=require('fs'),{Geo,Planner}=require('../plan.js'),D=__dirname+'/../data/',J=n=>JSON.parse(fs.readFileSync(D+n+'.json'));
const g=J('grids').map(x=>{const a=new Uint16Array(1650*1040);x.rows.forEach((s,r)=>{const b=Buffer.from(s,'base64');for(let i=0;i<1650;i++)a[r*1650+i]=b.readUInt16LE(2*i)});return a}),AS=J('airspaces'),AF=Object.fromEntries(J('airfields').map(f=>[f.i,f])),PL=J('places');
let t=Date.now();const P=new Planner(g[0],g[1],AS,{r:J("border")});console.log('init',Date.now()-t,'ms');
const nm=p=>PL.reduce((b,q)=>{const d=Math.hypot(q[1]-p.e,q[2]-p.o);return d<b[0]?[d,q[0]]:b},[1e9])[1];
for(const[a,b]of[['LSZK','LSZM'],['LSZK','LSZF'],['LSZK','LSZB'],['LSZK','LSPF'],['LSZK','LSZR'],['LSZK','LSZS'],['LSZK','LSZL'],['LSPV','LSZN'],['LSZK','LSGS'],['LSZK','LSZT']]){t=Date.now();const A=AF[a],B=AF[b],r=P.plan({e:A.e,o:A.o,ft:A.ft||1500},{e:B.e,o:B.o,ft:B.ft||1500},9500);
if(!r){console.log(a,b,'null',Date.now()-t);continue}let d=0,p=A;for(const q of r){d+=Math.hypot(q.e-p.e,q.o-p.o)/1852;p=q}console.log(a,b,Date.now()-t+'ms',d.toFixed(1),'direkt',(Math.hypot(A.e-B.e,A.o-B.o)/1852).toFixed(1),r.map(q=>nm(q)+'@'+q.alt).join(' > '))}
