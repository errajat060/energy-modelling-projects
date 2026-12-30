// Draws one small model: a chart, one or two sliders and the answer in words. The table comes from the project itself.
function tool(box,d){
const N='http://www.w3.org/2000/svg',W=360,H=150,[a,b]=d.s,n=a[2].length,all=d.val.flat(),bar=typeof a[2][0]=='string';
let lo=Math.min(...all),hi=Math.max(...all);if(bar||lo>=0&&lo<hi*.35)lo=0;const pad=(hi-lo)*.08;hi+=pad;if(lo)lo-=pad;
const el=(t,o,p)=>{const e=document.createElementNS(N,t);for(const k in o)e.setAttribute(k,o[k]);p.append(e);return e},h=(t,c,p)=>{const e=document.createElement(t);if(c)e.className=c;p.append(e);return e};
box.textContent='';box.classList.add('tool');h('p','ty',box).textContent=d.y;
const s=el('svg',{viewBox:`0 0 ${W} ${H}`,'aria-hidden':'true'},box),x=k=>bar?(k+.5)*W/n:11+(W-22)*(a[2][k]-a[2][0])/(a[2][n-1]-a[2][0]),y=v=>H-1-(v-lo)/(hi-lo)*(H-10);
el('line',{x1:0,x2:W,y1:H-1,y2:H-1,class:'tb'},s);
const bars=bar?a[2].map((_,k)=>el('rect',{x:x(k)-W/n*.3,width:W/n*.6,y:y(d.val[k][0]),height:H-1-y(d.val[k][0]),rx:4},s)):0,line=bar?0:el('path',{class:'tl'},s),drop=bar?0:el('line',{class:'td'},s),dot=bar?0:el('circle',{r:7,class:'to'},s);
const say=document.createElement('p');say.className='ts';say.setAttribute('aria-live','polite');
const R=d.s.map(q=>{const l=h('label','',box),t=h('span','',l);t.textContent=q[0]+' ';const o=h('output','',t),i=h('input','',l);i.type='range';i.min=0;i.max=q[2].length-1;i.step=1;i.value=q[3];i.oninput=draw;return{i,o,q}});box.append(say);if(d.n)h('p','tn',box).textContent=d.n;
function draw(){const k=+R[0].i.value,j=R[1]?+R[1].i.value:0;for(const r of R){const v=r.q[2][r.i.value]+(r.q[1]?' '+r.q[1]:'');r.o.textContent=v;r.i.setAttribute('aria-valuetext',v);r.i.style.setProperty('--v',100*r.i.value/r.i.max+'%')}
if(bar)bars.forEach((e,m)=>e.setAttribute('class',m==k?'ta':'tr'));else{const X=x(k),Y=y(d.val[k][j]);line.setAttribute('d',d.val.map((v,m)=>(m?'L':'M')+x(m).toFixed(1)+' '+y(v[j]).toFixed(1)).join(''));dot.setAttribute('cx',X);dot.setAttribute('cy',Y);for(const[q,v]of[['x1',X],['x2',X],['y1',Y],['y2',H-1]])drop.setAttribute(q,v)}
say.textContent=d.text[k][j]}
draw();return{n,start:a[3],set(k){R[0].i.value=k;draw()},live(v){say.setAttribute('aria-live',v?'polite':'off')}}}
