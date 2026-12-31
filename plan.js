// Routenplanung: sucht einen Weg durch Zellen von 1 km und Höhenstufen von 500 ft.
// Meidet Gelände und Hindernisse (1000 ft Reserve), Sperrgebiete und freigabepflichtige Lufträume.
const Geo={E0:2443000,N0:1308500,FT:.3048,GW:1650,GH:1040,
inRing(x,y,r){let c=false;for(let i=0,j=r.length-1;i<r.length;j=i++){const[a,b]=r[i],[d,e]=r[j];if((b>y)!==(e>y)&&x<(d-a)*(y-b)/(e-b)+a)c=!c}return c},
inside(s,x,y){const b=s.bb||(s.bb=Geo.box(s));if(x<b[0]||x>b[2]||y<b[1]||y>b[3])return false;return s.r.reduce((c,r)=>c!==Geo.inRing(x,y,r),false)},
box(s){const b=[1e9,1e9,-1e9,-1e9];for(const r of s.r)for(const[x,y]of r){b[0]=Math.min(b[0],x);b[1]=Math.min(b[1],y);b[2]=Math.max(b[2],x);b[3]=Math.max(b[3],y)}return b},
cell(g,x,y){const c=Math.floor((x-Geo.E0)/250),r=Math.floor((Geo.N0-y)/250);return c<0||r<0||c>=Geo.GW||r>=Geo.GH?0:g[r*Geo.GW+c]/Geo.FT},
// Höchster Wert im Umkreis: alle Felder, die den Kreis mit Radius m berühren. h: Fuss, e/o: Feldmitte
around(g,x,y,m){const k=Math.ceil(m/250),c=Math.floor((x-Geo.E0)/250),r=Math.floor((Geo.N0-y)/250),u=(x-Geo.E0)/250,v=(Geo.N0-y)/250,q=m/250;let b={h:0,e:x,o:y};for(let j=r-k;j<=r+k;j++)for(let i=c-k;i<=c+k;i++){if(i<0||j<0||i>=Geo.GW||j>=Geo.GH)continue;const dx=Math.max(i-u,0,u-i-1),dy=Math.max(j-v,0,v-j-1);if(dx*dx+dy*dy>q*q)continue;const z=g[j*Geo.GW+i];if(z/Geo.FT>b.h)b={h:z/Geo.FT,e:Geo.E0+(i+.5)*250,o:Geo.N0-(j+.5)*250}}return b},
ft(v,t,ground){return t==='FL'?v*100:t==='AGL'?v+ground:v},
low(s,g){const a=Geo.ft(s.lo,s.lt,g);return s.lo2?Math.max(a,s.lo2+g):a},
high(s,g){return Geo.ft(s.up,s.ut,g)},
// ban: nicht durchfliegen (solange aktiv), perm: nur mit Freigabe, warn: Achtung
kind(s){return s.t==='R'?'ban':/^(CTR|TMA|CTA|AWY)$/.test(s.t)?'perm':'warn'}};
class Planner{
constructor(T,O,AS,CH){this.W=413;this.H=260;this.L0=2000;this.N=24;const n=this.W*this.H;this.haz=new Float32Array(n);this.perm=new Int32Array(n);this.ban=new Int32Array(n);
for(let r=0;r<this.H;r++)for(let c=0;c<this.W;c++){let m=0;for(let y=4*r-4;y<=4*r+7;y++)for(let x=4*c-4;x<=4*c+7;x++)if(x>=0&&y>=0&&x<Geo.GW&&y<Geo.GH){const i=y*Geo.GW+x;m=Math.max(m,T[i],O[i])}this.haz[r*this.W+c]=m/Geo.FT}
this.out=new Uint8Array(n);if(CH)for(let i=0;i<n;i++)this.out[i]=Geo.inside(CH,...this.xy(i))?0:1;
for(const s of AS){const k=Geo.kind(s);if(k==='warn')continue;const b=Geo.box(s),M=k==='ban'?this.ban:this.perm;
for(let r=Math.max(0,Math.floor((Geo.N0-b[3])/1000)-1);r<=Math.min(this.H-1,Math.floor((Geo.N0-b[1])/1000)+1);r++)for(let c=Math.max(0,Math.floor((b[0]-Geo.E0)/1000)-1);c<=Math.min(this.W-1,Math.floor((b[2]-Geo.E0)/1000)+1);c++){
const[x,y]=this.xy(r*this.W+c);if(![[0,0],[450,450],[-450,450],[450,-450],[-450,-450]].some(([a,d])=>Geo.inside(s,x+a,y+d)))continue;
const i=r*this.W+c,g=Geo.cell(T,x,y),lo=Geo.low(s,g),up=Geo.high(s,g);for(let l=0;l<this.N;l++){const h=this.alt(l);if(h>=lo&&h<=up)M[i]|=1<<l}}}}
alt(l){return this.L0+500*l}
xy(i){return[Geo.E0+1000*(i%this.W)+500,Geo.N0-1000*Math.floor(i/this.W)-500]}
idx(x,y){const c=Math.floor((x-Geo.E0)/1000),r=Math.floor((Geo.N0-y)/1000);return c<0||r<0||c>=this.W||r>=this.H?-1:r*this.W+c}
field(ft){return Math.max(0,Math.min(this.N-1,Math.ceil((ft+1000-this.L0)/500)))}
// a, b: {e,o,ft}. Liefert [{e,o,alt}], alt gilt für die Strecke, die an diesem Punkt endet. null: kein Weg.
plan(a,b,maxFt,endAlt){const W=this.W,N=this.N,S=this.idx(a.e,a.o),Z=this.idx(b.e,b.o);if(S<0||Z<0)return null;
const top=Math.min(N-1,Math.floor((maxFt-this.L0)/500)),ls=Math.min(top,a.gate?Math.max(0,Math.round((a.alt-this.L0)/500)):this.field(a.ft)),lz=Math.min(top,endAlt?Math.max(0,Math.round((endAlt-this.L0)/500)):this.field(b.ft)),n=W*this.H*N;
const near=i=>{const[x,y]=this.xy(i);return Math.min(a.gate?1e9:Math.hypot(x-a.e,y-a.o),b.gate?1e9:Math.hypot(x-b.e,y-b.o))<4500};
// Vorgeschriebener Anflugpunkt mit fester Höhe (endAlt): bis 1.5 km darum genügen 500 ft, sonst wäre er nie erreichbar. Den Abstand meldet die Prüfung trotzdem.
const at=i=>{if(!endAlt)return false;const[x,y]=this.xy(i);return Math.hypot(x-b.e,y-b.o)<1500},free=(i,h)=>this.haz[i]>0&&h>=this.haz[i]+(near(i)?300:at(i)?500:1000);
// Schnelltest: Ist das Ziel auf der höchsten erlaubten Höhe überhaupt erreichbar?
const seen=new Uint8Array(W*this.H),Q=[S];seen[S]=1;while(Q.length&&!seen[Z]){const i=Q.pop(),c=i%W,r=Math.floor(i/W);for(let y=Math.max(0,r-1);y<=Math.min(this.H-1,r+1);y++)for(let x=Math.max(0,c-1);x<=Math.min(W-1,c+1);x++){const j=y*W+x;if(!seen[j]&&free(j,this.alt(top))){seen[j]=1;Q.push(j)}}}if(!seen[Z])return null;
// Zweiter Schnelltest rückwärts vom Ziel auf seiner Höhe: Ist es rundherum eingeschlossen, gibt es keinen Weg.
if(endAlt){const seen=new Set([Z*N+lz]),Q=[Z*N+lz];if(!free(Z,this.alt(lz)))return null;while(Q.length&&seen.size<4000){const u=Q.pop(),i=Math.floor(u/N),l=u%N,c=i%W,r=Math.floor(i/W);if(i===S)break;for(let y=Math.max(0,r-2);y<=Math.min(this.H-1,r+2);y++)for(let x=Math.max(0,c-2);x<=Math.min(W-1,c+2);x++)for(const m of[l-1,l,l+1]){const v=(y*W+x)*N+m;if(m<0||m>top||seen.has(v)||!free(y*W+x,this.alt(m)))continue;seen.add(v);Q.push(v)}}if(!Q.length&&seen.size<4000&&!seen.has(S*N+ls))return null}
const f=(i,l)=>(this.out[i]?6:0)+((this.ban[i]>>l&1)?60:(this.perm[i]>>l&1)?5:this.alt(l)<this.haz[i]+1500?1.1:1);
const cost=new Float32Array(n).fill(Infinity),from=new Int32Array(n).fill(-1),done=new Uint8Array(n),zc=Z%W,zr=Math.floor(Z/W),H=[],
push=(p,v)=>{let i=H.length;H.push([p,v]);while(i){const q=i-1>>1;if(H[q][0]<=p)break;H[i]=H[q];i=q}H[i]=[p,v]},
pop=()=>{const t=H[0],x=H.pop();if(H.length){let i=0;for(;;){let c=2*i+1;if(c>=H.length)break;if(c+1<H.length&&H[c+1][0]<H[c][0])c++;if(H[c][0]>=x[0])break;H[i]=H[c];i=c}H[i]=x}return t[1]};
const h=i=>Math.hypot(i%W-zc,Math.floor(i/W)-zr);for(let l=ls;l<=top;l++){cost[S*N+l]=.8*(l-ls);push(1.15*h(S)+cost[S*N+l],S*N+l)}let goal=-1;
const D=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1],[2,1],[2,-1],[-2,1],[-2,-1],[1,2],[1,-2],[-1,2],[-1,-2]];
while(H.length){const u=pop();if(done[u])continue;done[u]=1;const i=Math.floor(u/N),l=u%N;if(i===Z&&l>=lz&&(!endAlt||l===lz)){goal=u;break}const c=i%W,r=Math.floor(i/W);
for(const[dx,dy]of D){for(const dl of[0,1,-1]){const m=l+dl;if(m<0||m>top)continue;const k=dl?(Math.abs(dx)+Math.abs(dy)>2?2:3):1,X=c+k*dx,Y=r+k*dy;if(X<0||Y<0||X>=W||Y>=this.H)continue;
const j=Y*W+X,v=j*N+m;if(done[v])continue;const q=Math.hypot(dx,dy)*k,st=Math.ceil(q);let w=0,ok=true;
for(let s=1;s<=st&&ok;s++){const y=Math.round(r+k*dy*s/st)*W+Math.round(c+k*dx*s/st);if(!free(y,Math.min(this.alt(l),this.alt(m))))ok=false;w+=Math.max(f(y,l),f(y,m))}
if(!ok)continue;const g=cost[u]+q*w/st+(dl>0?1.2:dl<0?.6:0);if(g<cost[v]){cost[v]=g;from[v]=u;push(g+1.15*h(j)+(j===Z?.4*Math.abs(m-lz):0),v)}}}}
if(goal<0)return null;
const P=[];for(let u=goal;u>=0;u=from[u]){const i=Math.floor(u/N),[e,o]=this.xy(i);P.push({e,o,l:u%N})}P.reverse();P[0].e=a.e;P[0].o=a.o;P.at(-1).e=b.e;P.at(-1).o=b.o;
const bad=(x,y,z)=>{const i=this.idx(x,y);if(i<0||!free(i,z))return 1e6;const l=Math.max(0,Math.ceil((z-this.L0)/500)),k=Math.max(0,Math.floor((z-this.L0)/500)),t=1<<l|1<<k;return this.ban[i]&t?60:this.perm[i]&t?1:0};
const line=(p,q,A,B)=>{const d=Math.hypot(q.e-p.e,q.o-p.o)/1000,s=Math.max(1,Math.ceil(d/.4));let t=0;for(let i=1;i<=s;i++){const x=d*i/s,z=B>A?Math.min(B,A+170*x):Math.max(B,A-170*x);t+=bad(p.e+(q.e-p.e)*i/s,p.o+(q.o-p.o)*i/s,z)*d/s}return{t,end:B>A?Math.min(B,A+170*d):Math.max(B,A-170*d)}};
const base=[0];for(let i=1;i<P.length;i++)base[i]=base[i-1]+Math.min(1e5,line(P[i-1],P[i],this.alt(P[i-1].l),this.alt(P[i].l)).t);
const out=[];let i=0,z=this.alt(ls);while(i<P.length-1){let j=P.length-1,t;for(;j>i+1;j--){t=line(P[i],P[j],z,this.alt(P[j].l));if(Math.abs(t.end-this.alt(P[j].l))<=1000&&t.t<=base[j]-base[i]+.5)break}
if(j===i+1)t=line(P[i],P[j],z,this.alt(P[j].l));out.push({e:P[j].e,o:P[j].o,alt:this.alt(P[j].l)});z=t.end;i=j}
return out}}
if(typeof module!=='undefined')module.exports={Geo,Planner};
