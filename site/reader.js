// The reader for all languages. It reads the page aloud, block by block, and shows which block it is reading.
// Few devices have a Punjabi voice, so a Hindi voice can read the same words written in Devanagari letters.
function devanagari(text){
  const soft={'ਖ':'ਕ','ਘ':'ਗ','ਛ':'ਚ','ਝ':'ਜ','ਠ':'ਟ','ਢ':'ਡ','ਥ':'ਤ','ਧ':'ਦ','ਫ':'ਪ','ਭ':'ਬ'};
  return text.replace(/’ਚੋਂ/g,'ਵਿੱਚੋਂ').replace(/’ਚ/g,'ਵਿੱਚ').replace(/’ਤੇ/g,'ਤੇ').normalize('NFD').replace(/ਸ਼/g,'श').replace(/ੜ੍ਹ/g,'ढ़').replace(/ੜ/g,'ड़')
    .replace(/ੱ([ਕ-ਹ])/g,(m,c)=>(soft[c]||c)+'੍'+c).replace(/ੱ/g,'').replace(/ੰ/g,'ं')
    .replace(/[ਁ-੍]/g,c=>String.fromCharCode(c.charCodeAt(0)-256))
    .replace(/%/g,' प्रतिशत').replace(/EUR\/MWh/g,'यूरो').replace(/EUR/g,'यूरो').replace(/(\d),(\d)/g,'$1$2').normalize('NFC');
}
const FEMALE_VOICE_NAMES={
  en:['samantha','karen','moira','tessa','fiona','victoria','zira','aria','jenny','hazel','sonia','serena','kate','ava','amy','susan','emma','libby','eloise','nicky'],
  de:['anna','hedda','katja','vicki','marlene','petra','yvonne','steffi','amala','katrin','kathrin'],
  it:['alice','federica','elsa','lucia','bianca','paola','sofia','carla','sara','monica','silvia'],
  hi:['lekha','aditi','swara','raveena','kalpana','neerja','veena','kajal'],
  pa:['simran','jasleen','harleen','navdeep']
};
function isLikelyFemaleVoice(voice,lang){
  const name=voice.name.toLowerCase();
  if(/\b(female|woman|girl)\b/.test(name))return true;
  return (FEMALE_VOICE_NAMES[lang]||[]).some(candidate=>new RegExp('(^|[^a-z])'+candidate+'([^a-z]|$)','i').test(name));
}
function preferredVoice(voices,lang){
  const matching=voices.filter(v=>new RegExp('^'+lang+'([-_]|$)','i').test(v.lang));
  const score=v=>(isLikelyFemaleVoice(v,lang)?100:0)+
    (lang==='en'&&/^en[-_]gb$/i.test(v.lang)?12:0)+
    (lang==='pa'&&/^pa[-_]in$/i.test(v.lang)?12:0)+
    (/premium|enhanced|natural|neural/i.test(v.name)?4:0)+(v.localService?1:0);
  return matching.sort((a,b)=>score(b)-score(a))[0];
}
(()=>{
  const $=i=>document.getElementById(i),s=window.speechSynthesis,bar=$('rd-bar'),W=@READER@;
  if(!s||!window.SpeechSynthesisUtterance)return;
  $('rd-say').hidden=false;s.getVoices();
  let blocks=[];
  const collect=()=>{blocks=[...document.querySelectorAll(W.blocks)].filter(b=>b.getClientRects().length)};
  const find=l=>preferredVoice(s.getVoices(),l);
  let at=0,run=0,on=false,slow=false;
  const paint=()=>{$('rd-play').setAttribute('aria-label',on?W.pause:W.play);bar.classList.toggle('on',on);$('rd-where').textContent=(at+1)+' / '+blocks.length};
  const mark=()=>{document.querySelectorAll('.rd-now').forEach(e=>e.classList.remove('rd-now'));const b=blocks[at];b.classList.add('rd-now');const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,side=b.closest('.grid');
    if(side&&side.scrollWidth>side.clientWidth+4){b.closest('.card').scrollIntoView({inline:'start',block:'nearest',behavior:'instant'})}
    const r=b.getBoundingClientRect(),y=r.top-innerHeight*.28;if(r.top<90||r.bottom>innerHeight-130)scrollBy({top:y,behavior:calm||Math.abs(y)>innerHeight*1.5?'instant':'smooth'})};
  const pause=()=>{on=false;run++;s.cancel();paint()};
  document.addEventListener('site-card-start',()=>{if(on)pause()});
  const speak=()=>{
    const pa=find(W.lang),hi=W.lang==='pa'&&find('hi');
    if(!pa&&!hi&&s.getVoices().length){pause();$('rd-note').textContent=W.none;return}
    $('rd-note').textContent=hi&&!pa?W.hindi:'';
    document.dispatchEvent(new Event('site-reader-start'));
    const me=++run;s.cancel();on=true;paint();mark();
    const b=blocks[at],parts=[...b.querySelectorAll(':scope>b,:scope>span')],text=parts.length?[...b.childNodes].map(n=>n.textContent.trim()).filter(Boolean).join(W.lang==='pa'?'। ':'. '):b.getAttribute('aria-label')||b.textContent;
    const L=text.replace(/\s+/g,' ').split(/(?<=[।?!]|[^\d\s]{2}\.)\s+/).filter(x=>/[^\s।?]/.test(x));let i=0;
    const next=()=>{if(me!==run)return;if(i>=L.length){if(at<blocks.length-1){at++;speak()}else{at=0;pause()}return}
      const u=new SpeechSynthesisUtterance(W.lang!=='pa'||pa?L[i]:devanagari(L[i])),v=pa||hi;i++;if(v)u.voice=v;u.lang=v?v.lang.replace('_','-'):W.lang==='pa'?'hi-IN':W.lang;u.rate=slow?.65:.82;u.onend=next;u.onerror=()=>{if(me===run)pause()};s.speak(u)};
    next()};
  const go=n=>{at=Math.min(Math.max(n,0),blocks.length-1);if(on)speak();else{paint();mark()}};
  $('rd-say').onclick=()=>{bar.hidden=false;document.body.classList.add('reading');collect();at=0;speak();$('rd-play').focus({preventScroll:true})};
  $('rd-play').onclick=()=>on?pause():speak();$('rd-prev').onclick=()=>go(at-1);$('rd-next').onclick=()=>go(at+1);
  $('rd-slow').onclick=()=>{slow=!slow;$('rd-slow').setAttribute('aria-pressed',slow);if(on)speak()};
  $('rd-close').onclick=()=>{pause();bar.hidden=true;document.body.classList.remove('reading');document.querySelectorAll('.rd-now').forEach(e=>e.classList.remove('rd-now'));$('rd-say').focus()};
  // while the reader is open, a tap on a text reads that text
  document.addEventListener('click',e=>{if($('rd-bar').hidden||e.target.closest('a,button,input,label,summary,dialog'))return;const i=blocks.findIndex(b=>b.contains(e.target));if(i>=0){at=i;speak()}});
  addEventListener('pagehide',()=>s.cancel());
})();
