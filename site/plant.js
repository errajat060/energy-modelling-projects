// The model of the study electrolyzer-day-ahead-market-2025 (function annual_offtake): one plant that may sell hydrogen in any hour.
// The plant takes the cheapest hours first, and the lower half of its load needs less power per kg than the upper half.
function plantModel(a,price){
const n=price.length,k=a.kwh/53.6,s1=48.05*k,s2=60.6*k,crf=a.rate?a.rate/100/(1-Math.pow(1+a.rate/100,-a.life)):1/a.life;
const fixed=1000*a.capex*(crf+a.fom/100),h1=500/s1,h2=500/s2,full=h1+h2,N=2*n,cost=new Float64Array(N);
for(let i=0;i<n;i++){const p=price[i]+a.fee;cost[i]=p*s1/1000;cost[n+i]=p*s2/1000}
const order=Array.from({length:N},(_,i)=>i).sort((x,y)=>cost[x]-cost[y]||x-y),kg=new Float64Array(N+1),eur=new Float64Array(N+1);
for(let j=0;j<N;j++){const i=order[j],q=i<n?h1:h2;kg[j+1]=kg[j]+q;eur[j+1]=eur[j]+q*cost[i]}
// place in the order where the yearly amount of hours h is reached
const find=t=>{let lo=0,hi=N;while(lo<hi){const m=(lo+hi)>>1;if(kg[m]<t)lo=m+1;else hi=m}return Math.max(1,lo)};
const at=h=>{const t=Math.min(h*full,kg[N]),j=find(t),e=eur[j-1]+(t-kg[j-1])*cost[order[j-1]];return{kg:t,e,lcoh:(e+fixed)/t}};
const run=h=>{const r=at(h),j=find(r.kg),u=new Float64Array(n),q=new Float64Array(n);let mwh=0,paid=0;
for(let m=0;m<j;m++){const i=order[m],low=i<n,x=low?h1:h2,part=m===j-1?(r.kg-kg[m])/x:1,c=low?i:i-n;u[c]+=part/2;q[c]+=part*x;mwh+=part/2;paid+=part/2*price[c]}
let hours=0;for(let i=0;i<n;i++)if(u[i]>1e-9)hours++;
return{lcoh:r.lcoh,power:paid/r.kg,fee:a.fee*mwh/r.kg,plant:fixed/r.kg,kg:r.kg*a.mw,mwh:mwh*a.mw,paid:paid/mwh,hours,year:(r.e+fixed)*a.mw,load:u,make:q}};
// the lowest cost of all possible running times, from 1,000 hours on
let best=1000,low=at(1000).lcoh;for(let j=1;j<=N;j++){const h=kg[j]/full;if(h>=1000){const c=(eur[j]+fixed)/kg[j];if(c<low-1e-12){low=c;best=h}}}
return{at,run,best:{h:best,lcoh:low},n}}
// One price per line; the last column counts. Decimal comma and header lines are fine.
function readPrices(text){const out=[];for(const raw of text.split(/\r?\n/)){const l=raw.trim();if(!l)continue;const c=/[;\t]/.test(l)?l.split(/[;\t]/):/^"?-?\d+,\d+"?$/.test(l)?[l]:l.split(',');
let v=c[c.length-1].replace(/["\s]/g,'');if(/,/.test(v))v=v.replace(/\./g,'').replace(',','.');if(/^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(v))out.push(+v)}return out}
/*PAGE*/
(()=>{const T=@WORDS@,P25=@PRICES@,L=document.documentElement.lang,$=i=>document.getElementById(i),KEY='plants-1',
F=(v,d=0)=>v.toLocaleString(L,{minimumFractionDigits:d,maximumFractionDigits:d,useGrouping:'always'}),
IDS=['mw','kwh','h','fix','fee','capex','fom','rate','life'],START={mw:1,kwh:53.6,h:4000,fix:60,fee:0,capex:1886,fom:4,rate:7,life:25,src:'m'};
let own=null,M=null,R=null,key='',A=null;
const src=()=>document.querySelector('[name=src]:checked').value,setSrc=v=>{document.querySelector(`[name=src][value=${v}]`).checked=true},
prices=()=>{const s=src();return s==='f'?null:s==='o'&&own?own:P25};
function read(){let ok=true;const a={};for(const i of IDS){const e=$(i),off=i==='fix'&&src()!=='f',v=parseFloat(e.value),bad=!off&&!(v>=+e.min&&v<=+e.max),m=$('e-'+i);
e.setAttribute('aria-invalid',bad);m.hidden=!bad;if(bad){m.textContent=T.range.replace('{a}',F(+e.min,e.min.includes('.')?2:0)).replace('{b}',F(+e.max));ok=false}a[i]=v}return ok?a:null}
function el(t,x,c){const e=document.createElement(t);if(x!=null)e.textContent=x;if(c)e.className=c;return e}
function row(body,cells,head){const r=el('tr');cells.forEach((c,i)=>{const d=el(head||!i?'th':'td',c);if(head)d.scope='col';else if(!i)d.scope='row';r.append(d)});body.append(r)}
function update(){$('fixbox').hidden=src()!=='f';$('ownbox').hidden=src()!=='o';const a=read();$('pbad').hidden=!!a;$('pout').classList.toggle('stale',!a);if(!a)return;A=a;
const k=[a.kwh,a.fee,a.capex,a.fom,a.rate,a.life,src(),src()==='f'?a.fix:0,own&&src()==='o'?own.length+own[0]:0].join();if(k!==key){key=k;M=plantModel(a,prices()||new Array(8760).fill(a.fix))}
R=M.run(a.h);$('cost').textContent=$('pk').textContent=F(R.lcoh,2);const parts=[['power',R.power],['fee',R.fee],['plant',R.plant]],sum=parts.reduce((s,p)=>s+Math.max(0,p[1]),0);
parts.forEach(([n,v])=>{$('b-'+n).style.flexGrow=Math.max(0,v)/sum;$('b-'+n).hidden=v<=0;$('v-'+n).textContent=F(v,2)});$('feerow').hidden=!a.fee;
$('o-kg').textContent=F(R.kg/1000,R.kg<1e5?1:0)+' t';$('o-h').textContent=F(R.hours);$('o-mwh').textContent=F(R.mwh)+' MWh';$('o-paid').textContent=F(R.paid,1)+' EUR/MWh';$('o-year').textContent=F(R.year)+' EUR';$('o-water').textContent=F(R.kg*.00894)+' m³';
const gain=R.lcoh-M.best.lcoh;$('tip').textContent=gain<.005?T.isbest:T.better.replace('{h}',F(M.best.h)).replace('{c}',F(M.best.lcoh,2)).replace('{d}',F(gain,2));$('usebest').hidden=gain<.005;
curve();months();compare();history.replaceState(null,'',hash())}
function hash(whole){const q=new URLSearchParams();IDS.forEach(i=>{if(i!=='fix'||src()==='f')q.set(i,A[i])});q.set('src',src()==='o'&&!whole?'m':src());return'#'+q}
// cost for every running time; the line can be read with the mouse, a finger or the arrow keys
const W=600,H=300,X0=54,X1=588,Y0=14,Y1=262;let sx,sy,look=null;
function curve(){const top=M.n,pts=[];for(let h=1000;h<=top;h+=40)pts.push([h,M.at(h).lcoh]);const v=pts.map(p=>p[1]),lo=Math.min(...v),hi=Math.max(...v),step=[.05,.1,.25,.5,1,2,5,10,25,50,100,250,500].find(s=>(hi-lo)/s<=5)||1000,max=Math.ceil(hi/step)*step,min=Math.floor((lo-step*.3)/step)*step;
sx=h=>X0+(h-1000)/(top-1000)*(X1-X0);sy=c=>Y1-(c-min)/(max-min)*(Y1-Y0);let s='';for(let c=min;c<=max+1e-9;c+=step)s+=`<path class="g" d="M${X0} ${sy(c)}H${X1}"/><text x="${X0-8}" y="${sy(c)+4}" text-anchor="end">${F(c,step<1?step===.25||step===.05?2:1:0)}</text>`;
for(const h of [1000,3000,5000,7000,top])s+=`<text x="${h===top?W-2:sx(h)}" y="${Y1+22}" text-anchor="${h===top?'end':'middle'}">${F(h)}</text>`;
s+=`<path class="l" d="M${pts.map(p=>sx(p[0]).toFixed(1)+' '+sy(p[1]).toFixed(1)).join('L')}"/>`;
const mark=(h,c,k)=>`<circle class="${k}" cx="${sx(h)}" cy="${sy(c)}" r="6.500"/>`;s+=mark(M.best.h,M.best.lcoh,'best')+mark(A.h,R.lcoh,'you')+'<path class="c" id="cross" d=""/>';$('curve').innerHTML=s;if(look!=null)point(look,1)}
function point(h,keep){look=h=Math.max(1000,Math.min(M.n,Math.round(h/10)*10));const c=M.at(h).lcoh;$('cross').setAttribute('d',`M${sx(h)} ${Y0}V${Y1}`);$('ctip').textContent=T.at.replace('{h}',F(h)).replace('{c}',F(c,2));const s=$('curve');s.setAttribute('aria-valuenow',h);s.setAttribute('aria-valuetext',$('ctip').textContent)}
const svg=$('curve'),where=e=>{const r=svg.getBoundingClientRect();return 1000+((e.clientX-r.left)/r.width*W-X0)/(X1-X0)*(M.n-1000)};
svg.addEventListener('pointermove',e=>M&&point(where(e)));svg.addEventListener('click',e=>{if(!M)return;$('h').value=Math.max(1000,Math.min(8760,Math.round(where(e)/10)*10));sync();update()});
svg.addEventListener('keydown',e=>{const d={ArrowRight:100,ArrowUp:100,ArrowLeft:-100,ArrowDown:-100}[e.key];if(d&&M){e.preventDefault();point((look??A.h)+d)}else if(e.key==='Enter'&&look!=null){$('h').value=Math.min(8760,look);sync();update()}});
function months(){const leap=M.n===8784,d=[31,leap?29:28,31,30,31,30,31,31,30,31,30,31],sum=[];let i=0;for(const x of d){let s=0;for(let k=0;k<x*24;k++)s+=R.make[i++]||0;sum.push(s*A.mw/1000)}const max=Math.max(...sum),box=$('months');box.textContent='';
sum.forEach((v,m)=>{const name=new Date(Date.UTC(2025,m,1)).toLocaleDateString(L,{month:'short',timeZone:'UTC'}),c=el('li'),b=el('i');b.style.height=Math.max(1,v/max*100)+'%';c.append(el('b',F(v,max<100?1:0)),el('span'),el('em',name));c.children[1].append(b);box.append(c)});
$('mnote').textContent=src()==='f'?T.flat:''}
// saved plants stay in this browser
const saved=()=>{try{const x=JSON.parse(localStorage.getItem(KEY));return Array.isArray(x)?x.slice(0,4):[]}catch{return[]}},keep=x=>{try{localStorage.setItem(KEY,JSON.stringify(x));return true}catch{return false}};
function compare(){const s=saved(),b=$('cmp');$('cmpbox').hidden=!s.length;b.textContent='';if(!s.length)return;row(b,[T.plant,T.cols[0],T.cols[1],T.cols[2],''],true);b.firstChild.lastChild.append(el('span',T.del,'sr'));
row(b,[T.now,F(R.lcoh,2),F(R.kg/1000,1),F(A.h),'']);s.forEach((p,i)=>{row(b,[p.n,F(p.c,2),F(p.t,1),F(p.h),'']);const r=b.lastChild,o=el('button',T.open,'mini'),x=el('button',T.del,'mini');o.type=x.type='button';o.setAttribute('aria-label',T.open+': '+p.n);x.setAttribute('aria-label',T.del+': '+p.n);o.onclick=()=>{load(p.q);say(/src=o/.test(p.q)&&!own?T.again:T.opened.replace('{n}',p.n))};x.onclick=()=>{s.splice(i,1);keep(s);compare();say(T.gone.replace('{n}',p.n));$('save').focus()};r.lastChild.append(o,x)})}
let timer;function say(t){$('done').textContent=t;clearTimeout(timer);timer=setTimeout(()=>$('done').textContent='',5000)}
function sync(){$('hr').value=$('h').value}
function load(q){const g=new URLSearchParams(q.replace(/^#/,''));IDS.forEach(i=>{const v=parseFloat(g.get(i));if(Number.isFinite(v))$(i).value=v});const s=g.get('src');setSrc(s==='f'||s==='o'&&own?s:'m');sync();update()}
const name=()=>`${F(A.mw,A.mw%1?1:0)} MW, ${F(A.h)} h`,fields=()=>IDS.filter(i=>i!=='fix'||src()==='f').map(i=>`${$('l-'+i).textContent}: ${F(A[i],A[i]%1?2:0)} ${$('u-'+i).textContent}`),
text=()=>[T.sum,...fields(),T.price+': '+T.src[src()],'',`${T.cols[0]}: ${F(R.lcoh,2)}`,`${T.cols[1]}: ${F(R.kg/1000,1)}`,T.mail,location.origin+location.pathname+hash()].join('\n');
async function copy(t,m){try{await navigator.clipboard.writeText(t);say(m)}catch{const x=el('textarea',t);document.body.append(x);x.select();const ok=document.execCommand('copy');x.remove();say(ok?m:T.nocopy)}}
function file(n,t){const a=el('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+t],{type:'text/csv;charset=utf-8'}));a.download=n;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4000);say(T.filed.replace('{n}',n))}
const need=f=>()=>{if(!read()){$('pbad').focus();return}f()};
$('form').addEventListener('input',e=>{if(e.target.id==='hr')$('h').value=e.target.value;else if(e.target.id==='h')sync();if(e.target.id!=='file')update()});$('form').addEventListener('submit',e=>e.preventDefault());
document.querySelectorAll('[data-ex]').forEach(b=>b.onclick=()=>{load(new URLSearchParams({...START,...JSON.parse(b.dataset.ex)}).toString());say(T.filled)});
$('usebest').onclick=need(()=>{$('h').value=Math.min(8760,Math.round(M.best.h));sync();update();say(T.set)});
$('save').onclick=need(()=>{const s=saved();if(s.length>3){say(T.full);return}s.push({n:name()+(src()==='o'?', CSV':''),q:hash(1),c:R.lcoh,t:R.kg/1000,h:A.h});const ok=keep(s);compare();say(ok?T.saved:T.nosave)});
$('link').onclick=need(()=>copy(location.origin+location.pathname+hash(),src()==='o'?T.linkown:T.linked));$('copy').onclick=need(()=>copy(text(),T.copied));$('print').onclick=need(()=>print());
$('csv').onclick=need(()=>{const p=prices(),o=['hour;price_eur_mwh;load_percent;hydrogen_kg'];for(let i=0;i<M.n;i++)o.push([i,p?p[i]:A.fix,(R.load[i]*100).toFixed(1),(R.make[i]*A.mw).toFixed(2)].join(';'));file('plant_hours.csv',o.join('\n'))});
$('send').addEventListener('click',()=>{if(read())copy(text(),T.copied)});
$('file').addEventListener('change',async e=>{const f=e.target.files[0],m=$('fmsg');if(!f)return;if(f.size>5e6){m.textContent=T.big;return}const v=readPrices(await f.text());if(v.length!==8760&&v.length!==8784){own=null;m.textContent=T.count.replace('{n}',F(v.length));update();return}own=v;key='';m.textContent=T.fileok.replace('{f}',f.name).replace('{n}',F(v.length));update()});
if(location.hash.includes('='))load(location.hash);else{sync();update()}addEventListener('hashchange',()=>{if(location.hash.includes('=')&&location.hash!==hash())load(location.hash)})})();
