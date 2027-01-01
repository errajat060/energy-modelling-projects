// The reader for all languages. It reads the page aloud, block by block, and shows which block it is reading.
// Few devices have a Punjabi voice, so a Hindi voice can read the same words written in Devanagari letters.
function devanagari(text){
  const soft={'ਖ':'ਕ','ਘ':'ਗ','ਛ':'ਚ','ਝ':'ਜ','ਠ':'ਟ','ਢ':'ਡ','ਥ':'ਤ','ਧ':'ਦ','ਫ':'ਪ','ਭ':'ਬ'};
  return text.replace(/’ਚੋਂ/g,'ਵਿੱਚੋਂ').replace(/’ਚ/g,'ਵਿੱਚ').replace(/’ਤੇ/g,'ਤੇ').normalize('NFD').replace(/ਸ਼/g,'श').replace(/ੜ੍ਹ/g,'ढ़').replace(/ੜ/g,'ड़')
    .replace(/ੱ([ਕ-ਹ])/g,(m,c)=>(soft[c]||c)+'੍'+c).replace(/ੱ/g,'').replace(/ੰ/g,'ं')
    .replace(/[ਁ-੍]/g,c=>String.fromCharCode(c.charCodeAt(0)-256))
    .replace(/%/g,' प्रतिशत').replace(/EUR\/MWh/g,'यूरो').replace(/EUR/g,'यूरो').replace(/(\d),(\d)/g,'$1$2').normalize('NFC');
}
// Voices stumble over "EUR/MWh", "1 435" or "CO₂". pronounce() writes such parts out in words. The text on the page stays as it is.
const SPEECH={
  en:{per:'per',year:'per year',to:'to',minus:'minus',about:'about',percent:'percent',names:{},u:{EUR:['euro','euros'],TWh:['terawatt hour','terawatt hours'],GWh:['gigawatt hour','gigawatt hours'],MWh:['megawatt hour','megawatt hours'],kWh:['kilowatt hour','kilowatt hours'],GW:['gigawatt','gigawatts'],MW:['megawatt','megawatts'],kW:['kilowatt','kilowatts'],TJ:['terajoule','terajoules'],Mt:['million tonnes','million tonnes'],kg:['kilogram','kilograms'],t:['tonne','tonnes'],g:['gram','grams'],bar:['bar','bar'],km:['kilometre','kilometres'],mm:['millimetre','millimetres'],'Nm³':['normal cubic metre','normal cubic metres'],'m³':['cubic metre','cubic metres'],m:['metre','metres'],'°C':['degrees Celsius','degrees Celsius'],K:['kelvin','kelvin'],h:['hour','hours'],min:['minute','minutes'],s:['second','seconds']}},
  de:{per:'pro',year:'pro Jahr',to:'bis',minus:'minus',about:'ungefähr',percent:'Prozent',names:{Rajat:'Radschat'},u:{EUR:['Euro','Euro'],TWh:['Terawattstunde','Terawattstunden'],GWh:['Gigawattstunde','Gigawattstunden'],MWh:['Megawattstunde','Megawattstunden'],kWh:['Kilowattstunde','Kilowattstunden'],GW:['Gigawatt','Gigawatt'],MW:['Megawatt','Megawatt'],kW:['Kilowatt','Kilowatt'],TJ:['Terajoule','Terajoule'],Mt:['Millionen Tonnen','Millionen Tonnen'],kg:['Kilogramm','Kilogramm'],t:['Tonne','Tonnen'],g:['Gramm','Gramm'],bar:['Bar','Bar'],km:['Kilometer','Kilometer'],mm:['Millimeter','Millimeter'],'Nm³':['Normkubikmeter','Normkubikmeter'],'m³':['Kubikmeter','Kubikmeter'],m:['Meter','Meter'],'°C':['Grad Celsius','Grad Celsius'],K:['Kelvin','Kelvin'],h:['Stunde','Stunden'],min:['Minute','Minuten'],s:['Sekunde','Sekunden']}},
  it:{per:'per',year:'all’anno',to:'a',minus:'meno',about:'circa',percent:'per cento',names:{Rajat:'Ragiat'},u:{EUR:['euro','euro'],TWh:['terawattora','terawattora'],GWh:['gigawattora','gigawattora'],MWh:['megawattora','megawattora'],kWh:['chilowattora','chilowattora'],GW:['gigawatt','gigawatt'],MW:['megawatt','megawatt'],kW:['chilowatt','chilowatt'],TJ:['terajoule','terajoule'],Mt:['milioni di tonnellate','milioni di tonnellate'],kg:['chilogrammo','chilogrammi'],t:['tonnellata','tonnellate'],g:['grammo','grammi'],bar:['bar','bar'],km:['chilometro','chilometri'],mm:['millimetro','millimetri'],'Nm³':['normal metro cubo','normal metri cubi'],'m³':['metro cubo','metri cubi'],m:['metro','metri'],'°C':['gradi Celsius','gradi Celsius'],K:['kelvin','kelvin'],h:['ora','ore'],min:['minuto','minuti'],s:['secondo','secondi']}},
  pa:{per:'ਪ੍ਰਤੀ',year:'ਪ੍ਰਤੀ ਸਾਲ',to:'ਤੋਂ',minus:'ਮਨਫ਼ੀ',about:'ਲਗਭਗ',percent:'ਪ੍ਰਤੀਸ਼ਤ',names:{'CO₂':'ਸੀ ਓ ਟੂ','H₂':'ਐਚ ਟੂ','N₂':'ਐਨ ਟੂ'},u:{EUR:['ਯੂਰੋ','ਯੂਰੋ'],TWh:['ਟੈਰਾਵਾਟ ਘੰਟਾ','ਟੈਰਾਵਾਟ ਘੰਟੇ'],GWh:['ਗੀਗਾਵਾਟ ਘੰਟਾ','ਗੀਗਾਵਾਟ ਘੰਟੇ'],MWh:['ਮੈਗਾਵਾਟ ਘੰਟਾ','ਮੈਗਾਵਾਟ ਘੰਟੇ'],kWh:['ਕਿਲੋਵਾਟ ਘੰਟਾ','ਕਿਲੋਵਾਟ ਘੰਟੇ'],GW:['ਗੀਗਾਵਾਟ','ਗੀਗਾਵਾਟ'],MW:['ਮੈਗਾਵਾਟ','ਮੈਗਾਵਾਟ'],kW:['ਕਿਲੋਵਾਟ','ਕਿਲੋਵਾਟ'],kg:['ਕਿਲੋ','ਕਿਲੋ'],t:['ਟਨ','ਟਨ'],bar:['ਬਾਰ','ਬਾਰ'],km:['ਕਿਲੋਮੀਟਰ','ਕਿਲੋਮੀਟਰ'],mm:['ਮਿਲੀਮੀਟਰ','ਮਿਲੀਮੀਟਰ'],m:['ਮੀਟਰ','ਮੀਟਰ'],'°C':['ਡਿਗਰੀ ਸੈਲਸੀਅਸ','ਡਿਗਰੀ ਸੈਲਸੀਅਸ'],h:['ਘੰਟਾ','ਘੰਟੇ']}}
};
function pronounce(text,lang){
  const S=SPEECH[lang],gap='[ \\u00a0\\u202f\\u2009]';if(!S)return text;
  const unit=Object.keys(S.u).sort((a,b)=>b.length-a.length).join('|');
  const many=/^(?:$|[^\sA-Za-z-]|\s+(?:$|[^a-z\s]|(?:a|an|the|of|and|or|for|in|at|to|is|are|was|were|from|per|with|when|by|on|as|than|over|each|every|that|it|but|if|goes|go|can|need|needs)\b))/;
  text=text.replace(/([।?!])(?=\p{L})/gu,'$1 ');
  text=text.replace(/(\d\s?)m3\b/g,'$1m³');
  for(const k in S.names)text=text.split(k).join(S.names[k]);
  text=text.replace(new RegExp('(\\d)'+gap+'(?=\\d{3}(?!\\d))','g'),'$1')
    .replace(/(\d[\s\u00a0\u202f]?%?)\s?–\s?([A-Z]{0,3}\d)/g,'$1 '+S.to+' $2')
    .replace(/(^|[\s(])[−–](?=\d)/g,'$1'+S.minus+' ').replace(/≈\s?/g,S.about+' ').replace(/[→↗]/g,' ');
  if(lang==='de')text=text.replace(/\bMio\./g,'Millionen').replace(/\bMrd\./g,'Milliarden').replace(/\bz\.\s?B\./g,'zum Beispiel').replace(/\bca\./g,'circa');
  text=text.replace(new RegExp('('+unit+')/(?:a|year)(?![A-Za-z])','g'),'$1 '+S.year).replace(/([a-zWh])\/day\b/g,'$1 per day');
  text=text.replace(new RegExp('(\\d[\\d.,]*)?('+gap+'?)('+unit+')(?:/('+unit+'))?(?![A-Za-z0-9₀-₉²³/])','g'),(m,n,space,a,b,at,all)=>{
    if(!n&&!space&&/[A-Za-z0-9₀-₉]/.test(all[at-1]||''))return m;
    const word=n?'':all.slice(0,at),each=/(?:^|\s)(?:per|pro|je|al|alla|ogni)$/.test(word),many_of=/(?:[mb]illions?|Millionen|Milliarden|milioni di|miliardi di)$/.test(word);
    if(!b&&!each&&!many_of&&(a.length===1&&!(n&&space)||!n&&!/^(EUR|[TGMk]Wh?|kg|°C)$/.test(a)))return m;
    const one=n==='1'||each||!b&&(all[at-1]==='-'||lang==='en'&&!many.test(all.slice(at+m.length)));
    return(n||'')+(n?' ':space)+S.u[a][one?0:1]+(b?' '+S.per+' '+S.u[b][0]:'')});
  return text.replace(new RegExp(gap+'?%','g'),' '+S.percent).replace(/(^|[^A-Z])(CO|H|N|O)₂(O?)/g,(m,p,x,o)=>p+(/[a-zäöüß]/.test(p)?' ':'')+x.split('').join(' ')+' 2'+(o?' O':''))
    .replace(/\b(PEM|AEM|ODE|BTU)\b/g,x=>x.split('').join(' '));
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
  const collect=()=>{blocks=[...document.querySelectorAll(W.blocks)].filter(b=>b.getClientRects().length&&!b.closest('.sl-hs:not(.on)'))};
  const find=l=>preferredVoice(s.getVoices(),l);
  let at=0,run=0,on=false,slow=false;
  const paint=()=>{$('rd-play').setAttribute('aria-label',on?W.pause:W.play);bar.classList.toggle('on',on);$('rd-where').textContent=(at+1)+' / '+blocks.length};
  const mark=()=>{document.querySelectorAll('.rd-now').forEach(e=>e.classList.remove('rd-now'));const b=blocks[at];b.classList.add('rd-now');const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,side=b.closest('.grid');
    if(side&&side.scrollWidth>side.clientWidth+4){b.closest('.card').scrollIntoView({inline:'start',block:'nearest',behavior:'instant'})}
    const r=b.getBoundingClientRect(),y=r.top-innerHeight*.28;if(r.top<90||r.bottom>innerHeight-130)scrollBy({top:y,behavior:calm||Math.abs(y)>innerHeight*1.5?'instant':'smooth'})};
  const pause=()=>{on=false;run++;s.cancel();paint()};
  const say=$('rd-say');
  // the Listen button is also the Stop button
  const label=open=>{say.classList.toggle('on',open);say.lastElementChild.textContent=open?W.stop:W.listen};
  const close=()=>{pause();bar.hidden=true;label(false);document.body.classList.remove('reading');document.querySelectorAll('.rd-now').forEach(e=>e.classList.remove('rd-now'))};
  document.addEventListener('site-card-start',()=>{if(!bar.hidden)close()});
  // a window that opens covers the bar, and a hidden page has no buttons: the voice waits in both cases
  const rest=()=>{if(on)pause()};
  document.querySelectorAll('dialog').forEach(d=>new MutationObserver(()=>{if(d.open)rest()}).observe(d,{attributes:true,attributeFilter:['open']}));
  document.addEventListener('visibilitychange',()=>{if(document.hidden)rest()});
  addEventListener('keydown',e=>{if(e.key==='Escape'&&!bar.hidden&&!document.querySelector('dialog[open]')){close();say.focus({preventScroll:true})}});
  const speak=()=>{
    const pa=find(W.lang),hi=W.lang==='pa'&&find('hi');
    if(!pa&&!hi&&s.getVoices().length){pause();$('rd-note').textContent=W.none;return}
    $('rd-note').textContent=hi&&!pa?W.hindi:'';
    document.dispatchEvent(new Event('site-reader-start'));
    const me=++run;s.cancel();on=true;paint();mark();
    const b=blocks[at],parts=[...b.querySelectorAll(':scope>b,:scope>span')],text=parts.length?[...b.childNodes].map(n=>n.textContent.trim()).filter(Boolean).join(W.lang==='pa'?'। ':'. '):b.getAttribute('aria-label')||b.textContent;
    const L=pronounce(text,W.lang).replace(/\s+/g,' ').split(/(?<=[।?!]|[^\d\s]{2}\.)\s+/).filter(x=>/[^\s।?]/.test(x));let i=0;
    const next=()=>{if(me!==run)return;if(i>=L.length){if(at<blocks.length-1){at++;speak()}else{at=0;pause()}return}
      const u=new SpeechSynthesisUtterance(W.lang!=='pa'||pa?L[i]:devanagari(L[i])),v=pa||hi;i++;if(v)u.voice=v;u.lang=v?v.lang.replace('_','-'):W.lang==='pa'?'hi-IN':W.lang;u.rate=slow?.65:.82;u.onend=next;u.onerror=()=>{if(me===run)pause()};s.speak(u)};
    next()};
  const go=n=>{at=Math.min(Math.max(n,0),blocks.length-1);if(on)speak();else{paint();mark()}};
  say.onclick=()=>{if(!bar.hidden){close();return}bar.hidden=false;label(true);document.body.classList.add('reading');document.querySelectorAll('.rest').forEach(d=>d.open=true);collect();at=0;speak();$('rd-play').focus({preventScroll:true})};
  $('rd-play').onclick=()=>on?pause():speak();$('rd-prev').onclick=()=>go(at-1);$('rd-next').onclick=()=>go(at+1);
  $('rd-slow').onclick=()=>{slow=!slow;$('rd-slow').setAttribute('aria-pressed',slow);if(on)speak()};
  $('rd-close').onclick=()=>{close();say.focus({preventScroll:true})};
  // while the reader is open, a tap on a text reads that text
  document.addEventListener('click',e=>{if($('rd-bar').hidden||e.target.closest('a,button,input,label,summary,dialog'))return;const i=blocks.findIndex(b=>b.contains(e.target));if(i>=0){at=i;speak()}});
  addEventListener('pagehide',()=>s.cancel());
})();
