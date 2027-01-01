"""The electrolysis cell as a moving drawing: two water molecules become two hydrogen molecules and one oxygen molecule.
Every atom that goes in comes out again. The drawing and the code are my own."""

CSS = """<style>
.cell{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.7fr);gap:18px clamp(20px,3vw,40px);align-items:center;padding:clamp(16px,2.2vw,28px);border-radius:28px;background:radial-gradient(70% 90% at 78% 30%,rgba(34,211,238,.17),transparent 70%),#0B1222;color:#F1F5F9;border:1px solid #33415588}
.cell h2{margin:0;font-size:clamp(25px,2.7vw,36px);line-height:1.12;letter-spacing:-.03em;color:#F8FAFC;max-width:none}.cell p{margin:8px 0 0;color:#CBD5E1;line-height:1.5;font-size:16px;max-width:44em}
.cell canvas{display:block;width:100%;height:clamp(250px,25vw,330px);border-radius:20px;cursor:pointer;touch-action:pan-y;margin:0}
.cl-n{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;list-style:none;margin:16px 0 0;padding:0}.cl-n li{padding:8px 10px;border-radius:14px;border:1px solid var(--k);background:#111B30;font-size:14px;line-height:1.3;color:#CBD5E1}.cl-n b{display:block;font-size:22px;line-height:1.25;color:#F8FAFC;font-variant-numeric:tabular-nums}
.cell label{display:flex;justify-content:space-between;gap:10px;margin-top:14px;font-weight:600;font-size:16px}.cell output{color:#F8FAFC;font-size:16px}.cell input{width:100%;height:44px;margin:0;accent-color:#22D3EE;cursor:pointer}.cl-b{display:flex;flex-wrap:wrap;gap:8px}
.cell .cl-b button{min-height:46px;padding:0 18px;border-radius:23px;border:1px solid #64748B;background:#111B30;color:#F1F5F9;font:600 15px/1.2 Inter,system-ui,sans-serif;cursor:pointer}.cell .cl-b button:first-child{background:#22D3EE;border-color:#22D3EE;color:#04212A}.cell .cl-b button:active{transform:scale(.96)}.cell :focus-visible{outline:3px solid #FBBF24;outline-offset:3px}
@media(max-width:760px){.cell{grid-template-columns:minmax(0,1fr)}.cell canvas{order:-1;height:250px}}
</style>"""

JS = r"""<script>(()=>{const B=document.querySelector('.cell'),c=B.querySelector('canvas'),x=c.getContext('2d'),S=B.querySelector('input'),O=B.querySelector('output'),N=B.querySelectorAll('.cl-n b'),[more,hold]=B.querySelectorAll('button'),calm=matchMedia('(prefers-reduced-motion:reduce)'),T=Math.PI*2;
let w=0,h=0,last=0,run=!calm.matches,seen=false,id=0,clock=0,made=0;const R=[0,.34,.67].map((t,i)=>({t,s:i*2.1,y:i*26}));
const ball=(r,a,b,g)=>{const q=document.createElement('canvas'),n=q.width=q.height=r*8,y=q.getContext('2d'),m=n/2;let G=y.createRadialGradient(m,m,r,m,m,m);G.addColorStop(0,g);G.addColorStop(1,'transparent');y.fillStyle=G;y.fillRect(0,0,n,n);G=y.createRadialGradient(m-r*.7,m-r*.8,r*.2,m,m,r*2);G.addColorStop(0,'#fff');G.addColorStop(.35,a);G.addColorStop(1,b);y.fillStyle=G;y.beginPath();y.arc(m,m,r*2,0,T);y.fill();return q};
const H=ball(8,'#67E8F9','#0891B2','rgba(34,211,238,.42)'),X=ball(12,'#FDE68A','#D97706','rgba(251,191,36,.42)');
const put=(s,r,a,b,z=1,al=1)=>{const d=r*4*z;x.globalAlpha=al;x.drawImage(s,a-d,b-d,d*2,d*2);x.globalAlpha=1},bond=(a,b,d,e,al=1,n=1)=>{x.globalAlpha=al;x.strokeStyle='#E2E8F0';x.lineWidth=n>1?5:3;x.beginPath();x.moveTo(a,b);x.lineTo(d,e);x.stroke();x.globalAlpha=1};
const ease=u=>u<0?0:u>1?1:u*u*(3-2*u),mix=(a,b,u)=>a+(b-a)*u,step=(t,a,b)=>ease((t-a)/(b-a));
function water(a,b,g,al,z=1){const P=[-1,1].map(k=>[a+Math.cos(g+k*.91)*15*z,b+Math.sin(g+k*.91)*15*z]);P.forEach(p=>bond(a,b,p[0],p[1],al));put(X,5.5,a,b,z,al);P.forEach(p=>put(H,3.7,p[0],p[1],z,al));return P}
function reaction(r){const t=r.t,cy=h*.56+r.y-18,L=w*.2+20,Q=w*.8-20,a=step(t,0,.28),go=step(t,.36,.6),up=step(t,.64,1),al=Math.min(1,t/.08)*(1-step(t,.9,1)),sh=t>.27&&t<.37?Math.sin(clock*70)*2:0,C=[-1,1].map(k=>[mix(w/2+k*w*.1+Math.sin(r.s*3+k)*14,w/2+k*25,a)+sh,mix(h-34,cy+k*5,a)]),g=k=>1.57+Math.sin(clock*1.7+r.s+k)*.5;
if(go<=0){C.forEach((p,k)=>water(p[0],p[1],g(k),al));if(t>.27){const f=step(t,.27,.33);x.strokeStyle='#FDE68A';x.lineWidth=2;x.globalAlpha=f*.85;for(const side of[w*.2,w*.8]){x.beginPath();const p=C[side<w/2?0:1];for(let i=0;i<=7;i++){const j=i&&i<7?Math.sin(clock*40+i*9+side)*7:0;x[i?'lineTo':'moveTo'](mix(side,p[0],i/7),mix(cy+10,p[1],i/7)+j)}x.stroke()}x.globalAlpha=1}return}
const path=(i,ox,u)=>{const k=ox?i:i>>1,q=i&1,p=C[k],an=g(k)+(q?1:-1)*.91,sx=ox?p[0]:p[0]+Math.cos(an)*15,sy=ox?p[1]:p[1]+Math.sin(an)*15,m=ox?0:i&1,o=ox?k:q,tx=ox?Q:L,ty=cy+(ox?0:m?24:-16),dx=(ox?10:7.5)*(o?1:-1);return[mix(sx,tx+dx,u),mix(sy,ty,u)-Math.sin(u*Math.PI)*(ox?30:22+i*9)]};
const rise=(ox,m)=>{const ty=cy+(ox?0:m?24:-16);return[Math.sin(clock*2.3+r.s+m*2)*7*up,(30-ty)*up*(ox?1:1-.08*m)]};const at=(i,ox,u)=>{const p=path(i,ox,u),v=rise(ox,ox?0:i&1);return[p[0]+v[0],p[1]+v[1]]};
// the two atoms of a molecule: hydrogen pairs 0+2 and 1+3, one from each water
const hs=[0,1,2,3].map(i=>{const p=at(i,0,go),s=path(i,0,go),m=i&1,o=i>>1,e=step(go,.55,1);return[mix(p[0],L+(o?7.5:-7.5)+rise(0,m)[0],e),p[1]]}),os=[0,1].map(i=>at(i,1,go));
if(go<1)for(let n=1;n<7;n++){const u=Math.max(0,go-n*.035);[0,1,2,3].forEach(i=>{const p=path(i,0,u);put(H,2.6,p[0],p[1],1-n*.1,al*.2)});[0,1].forEach(i=>{const p=path(i,1,u);put(X,3.6,p[0],p[1],1-n*.1,al*.2)})}
if(go>.9){bond(hs[0][0],hs[0][1],hs[2][0],hs[2][1],al);bond(hs[1][0],hs[1][1],hs[3][0],hs[3][1],al);bond(os[0][0],os[0][1],os[1][0],os[1][1],al,2)}const z=1+.28*Math.sin(step(go,.8,1)*Math.PI);hs.forEach(p=>put(H,4.2,p[0],p[1],z,al));os.forEach(p=>put(X,6,p[0],p[1],z,al))}
function paint(){const p=+S.value/100;x.clearRect(0,0,w,h);let G=x.createLinearGradient(0,48,0,h);G.addColorStop(0,'rgba(56,189,248,.2)');G.addColorStop(1,'rgba(14,116,144,.5)');x.fillStyle=G;x.beginPath();x.moveTo(10,h-26);x.quadraticCurveTo(10,h-8,28,h-8);x.lineTo(w-28,h-8);x.quadraticCurveTo(w-10,h-8,w-10,h-26);for(let a=w-10;a>=10;a-=12)x.lineTo(a,56+Math.sin(a*.03+clock*1.6)*3);x.closePath();x.fill();x.strokeStyle='#64748B';x.lineWidth=2;x.beginPath();x.moveTo(10,40);x.lineTo(10,h-26);x.quadraticCurveTo(10,h-8,28,h-8);x.lineTo(w-28,h-8);x.quadraticCurveTo(w-10,h-8,w-10,h-26);x.lineTo(w-10,40);x.stroke();
// wire with moving charge, and the two plates
x.lineWidth=3;x.strokeStyle='#475569';const wire=()=>{x.beginPath();x.moveTo(w*.2,74);x.lineTo(w*.2,16);x.lineTo(w*.8,16);x.lineTo(w*.8,74);x.stroke()};wire();if(p){x.strokeStyle='#FDE68A';x.globalAlpha=.35+p*.65;x.setLineDash([5,15]);x.lineDashOffset=clock*60;wire();x.setLineDash([]);x.globalAlpha=1}
for(const[a,k,g]of[[w*.2,'#22D3EE','34,211,238'],[w*.8,'#FBBF24','251,191,36']]){const e=x.createRadialGradient(a,h*.56,4,a,h*.56,h*.42);e.addColorStop(0,`rgba(${g},${.1+p*.28})`);e.addColorStop(1,'transparent');x.fillStyle=e;x.fillRect(a-h*.45,40,h*.9,h-48);x.fillStyle=k;x.beginPath();x.roundRect(a-5,74,10,h-108,5);x.fill();
for(let i=0;i<Math.round(p*13);i++){const f=(clock*(.16+(i%4)*.05)+i*.37)%1;x.globalAlpha=(1-f)*.7;x.strokeStyle=k;x.lineWidth=1.4;x.beginPath();x.arc(a+(i%2?12:-12)+Math.sin(f*9+i)*5,mix(h-36,60,f),1.6+(i%3)*1.2+f*2,0,T);x.stroke()}x.globalAlpha=1}
x.strokeStyle='#94A3B8';x.lineWidth=2;x.setLineDash([3,8]);x.globalAlpha=.6;x.beginPath();x.moveTo(w/2,66);x.lineTo(w/2,h-14);x.stroke();x.setLineDash([]);x.globalAlpha=1;
for(let i=0;i<5;i++)water(w*(.33+.085*i)+Math.sin(clock*.5+i*2)*12,h-40-(i%3)*34+Math.cos(clock*.6+i)*8,clock*.4*(i%2?1:-1)+i,.26,.62);
R.forEach(reaction);x.fillStyle='#0B1222';x.beginPath();x.arc(w/2,20,19,0,T);x.fill();x.strokeStyle='#FBBF24';x.lineWidth=2;x.stroke();x.fillStyle='#FDE68A';x.globalAlpha=.3+p*.7;x.beginPath();[[2,-11],[-7,3],[-1,3],[-3,11],[7,-3],[1,-3]].forEach((q,i)=>x[i?'lineTo':'moveTo'](w/2+q[0],20+q[1]));x.fill();x.globalAlpha=1;
x.font='700 17px Inter,system-ui,sans-serif';x.textAlign='center';x.fillStyle='#A5F3FC';x.fillText('H₂',w*.2-30,46);x.fillStyle='#FDE68A';x.fillText('O₂',w*.8+30,46)}
const tell=()=>{N[0].textContent=N[1].textContent=(made*2).toLocaleString('en');N[2].textContent=made.toLocaleString('en')};
function tick(now){id=0;const d=Math.min(.05,(now-last)/1000||0);last=now;clock+=d;const v=S.value/100*.55;for(let i=R.length-1;i>=0;i--){const r=R[i];r.t+=d*(r.one?.42:v);if(r.t>=1){made++;tell();if(r.one)R.splice(i,1);else r.t%=1}}paint();plan()}
const plan=()=>{if(run&&seen&&!document.hidden&&!id){id=requestAnimationFrame(tick)}},size=()=>{const r=c.getBoundingClientRect(),q=Math.min(2,devicePixelRatio||1);if(!r.width)return;w=r.width;h=r.height;c.width=w*q;c.height=h*q;x.setTransform(q,0,0,q,0,0);paint()};
const set=on=>{run=on;hold.textContent=on?hold.dataset.a:hold.dataset.b;last=performance.now();if(!on&&id){cancelAnimationFrame(id);id=0}plan()};set(run);if(!run){R[0].t=.16;R[1].t=.46;R[2].t=.78}
const burst=()=>{if(R.length<9)R.push({t:0,s:Math.random()*6,y:Math.random()*50-10,one:1});if(!run)set(true)};
S.oninput=()=>{O.textContent=S.value+' %';if(!run)paint()};more.onclick=burst;c.onclick=burst;hold.onclick=()=>set(!run);document.addEventListener('visibilitychange',()=>{last=performance.now();plan()});
new ResizeObserver(size).observe(c);new IntersectionObserver(a=>{seen=a[0].isIntersecting;last=performance.now();plan()}).observe(c)})()</script>"""


def cell(css=""):
    return (f'{CSS}<section class="{css}" id="electrolysis"><div class="cell"><div><h2>What an electrolyzer does</h2><p>Electricity splits water into hydrogen and oxygen. Two water molecules become two hydrogen molecules and one oxygen molecule.</p>'
            '<ul class="cl-n" aria-label="Molecules so far"><li style="--k:#64748B"><b>0</b>H₂O split</li><li style="--k:#22D3EE"><b>0</b>H₂ made</li><li style="--k:#FBBF24"><b>0</b>O₂ made</li></ul>'
            '<label for="volt"><span>Electricity</span><output for="volt">60 %</output></label><input id="volt" type="range" min="0" max="100" step="5" value="60">'
            '<div class="cl-b"><button type="button">Split more water</button><button type="button" data-a="Pause" data-b="Play">Pause</button></div><p>By weight, about 9 kg of water give 1 kg of hydrogen and 8 kg of oxygen.</p></div>'
            '<canvas role="img" aria-label="An electrolysis cell. Water molecules split in the middle. Hydrogen pairs rise at the left plate and oxygen pairs at the right plate."></canvas></div></section>' + JS)
