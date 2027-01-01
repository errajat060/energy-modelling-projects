const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const root = path.join(__dirname, '..');
const helper = fs.readFileSync(path.join(root, 'site/reader.js'), 'utf8').split('(()=>{')[0];
const template = fs.readFileSync(path.join(root, 'site/template.html'), 'utf8');
const audio = template.split('const data=@AUDIO_DATA,')[1].split('</script>')[0];
const data = {pa: {one: ['ਪੰਜਾਬੀ', 'ਸਤ ਸ੍ਰੀ ਅਕਾਲ']}, de: {one: ['Deutsch', 'Guten Tag']}, it: {one: ['Costo', '5,84 EUR/kg']}};
const script = helper + '\n(()=>{const data=' + JSON.stringify(data) + ',' + audio;

function setup(voices, supported = true) {
  let handler, halt, gesture = false, spoken = [], cancelled = 0;
  const listeners = {};
  const speech = {
    getVoices: () => voices,
    cancel: () => { cancelled++; },
    speak: utterance => { assert.equal(gesture, true, 'speech must start in the click gesture'); spoken.push(utterance); },
  };
  const document = {
    getElementById: () => ({textContent: ''}),
    querySelectorAll: () => [],
    createElement: kind => { const e = {setAttribute() {}, textContent: ''}; if (kind === 'button') halt = e; return e; },
    body: {append() {}, classList: {add() {}, remove() {}}},
    addEventListener: (type, cb) => { if (type === 'click') handler = cb; else listeners[type] = cb; },
    dispatchEvent: event => { if (listeners[event.type]) listeners[event.type](event); },
  };
  function Utterance(text) { this.text = text; }
  const context = {window: {speechSynthesis: supported ? speech : null, SpeechSynthesisUtterance: Utterance},
    SpeechSynthesisUtterance: Utterance, document, Event: function(type) { this.type = type; }, addEventListener() {}};
  vm.createContext(context);
  vm.runInContext(script, context);
  function button(language) {
    return {
      dataset: {language, speak: 'one'}, attrs: {'aria-label': 'Listen'}, textContent: '', lastChild: {textContent: 'Name'}, focus() {},
      closest: what => what === 'dialog' ? null : true,
      setAttribute(k, v) { this.attrs[k] = v; },
      getAttribute(k) { return this.attrs[k]; },
      after(status) { this.status = status; },
    };
  }
  function click(b) { gesture = true; handler({target: {closest: () => b}}); gesture = false; }
  return {button, click, spoken, context, get halt() { return halt; }, get cancelled() { return cancelled; }};
}

const punjabi = {lang: 'pa-IN', name: 'Punjabi Enhanced', localService: true};
const hindi = {lang: 'hi-IN', name: 'Hindi', localService: true};
const german = {lang: 'de-DE', name: 'German Natural', localService: true};

{
  const app = setup([hindi, punjabi]), b = app.button('pa');
  app.click(b);
  assert.equal(app.spoken[0].voice, punjabi);
  assert.match(app.spoken[0].text, /ਪੰਜਾਬੀ/);
  assert.equal(b.attrs['aria-pressed'], 'true');
  app.click(b);
  assert.equal(b.attrs['aria-pressed'], 'false');
  assert.match(b.status.textContent, /stopped/);
  app.spoken[0].onend();
  assert.match(b.status.textContent, /stopped/);
  app.click(b);
  app.context.document.dispatchEvent({type: 'site-reader-start'});
  assert.equal(b.attrs['aria-pressed'], 'false');
  app.spoken[1].onerror();
  assert.match(b.status.textContent, /stopped/);
}
{
  const app = setup([hindi]), b = app.button('pa');
  app.click(b);
  assert.equal(app.spoken[0].voice, hindi);
  assert.match(app.spoken[0].text, /[\u0900-\u097f]/);
  assert.doesNotMatch(app.spoken[0].text, /[\u0a00-\u0a7f]/);
  assert.match(b.status.textContent, /approximation/);
  assert.match(b.status.textContent, /Doaba accent/);
  app.spoken[0].onerror();
  assert.equal(b.attrs['aria-pressed'], 'false');
  assert.match(b.status.textContent, /could not play/);
}
{
  const female = [
    {lang: 'en-US', name: 'Samantha'},
    {lang: 'de-DE', name: 'Anna'},
    {lang: 'it-IT', name: 'Alice'},
    {lang: 'pa-IN', name: 'Punjabi Female'},
    {lang: 'hi-IN', name: 'Lekha'},
  ];
  for (const [lang, voice] of [['en', female[0]], ['de', female[1]], ['it', female[2]], ['pa', female[3]], ['hi', female[4]]]) {
    const app = setup([{lang: voice.lang, name: 'Default Voice'}, voice]);
    assert.equal(app.context.preferredVoice([ {lang: voice.lang, name: 'Default Voice'}, voice ], lang), voice);
  }
}
{
  const app = setup([hindi]), b = app.button('pa');
  app.click(b);
  assert.equal(app.spoken[0].rate, .8);
}
{
  const app = setup([hindi, {lang: 'de-DE', name: 'German'}, german]), b = app.button('de');
  app.click(b);
  assert.equal(app.spoken[0].voice, german);
  const gb = {lang: 'en-GB', name: 'UK', localService: true};
  assert.equal(app.context.preferredVoice([{lang: 'en-US', name: 'Natural'}, gb], 'en'), gb);
}
{
  assert.match(fs.readFileSync(path.join(root, 'site/reader.js'), 'utf8'), /closest\('\.sl-hs:not\(\.on\)'\)/, 'hidden slides are not read');
  const say = setup([german]).context.pronounce;
  for (const [lang, text, spoken] of [
    ['en', 'Hydrogen costs 5.84 EUR/kg.', 'Hydrogen costs 5.84 euros per kilogram.'],
    ['en', 'A 100 MW electrolyser uses 52 kWh/kg at 80 °C.', 'A 100 megawatt electrolyser uses 52 kilowatt hours per kilogram at 80 degrees Celsius.'],
    ['en', 'It stores 1 t of CO₂ in the 2020s.', 'It stores 1 tonne of C O 2 in the 2020s.'],
    ['de', 'Bei 1\u202f435 EUR/MWh und 52 %', 'Bei 1435 Euro pro Megawattstunde und 52 Prozent'],
    ['de', 'Ein 100-MW-Elektrolyseur, 50–90 bar', 'Ein 100-Megawatt-Elektrolyseur, 50 bis 90 Bar'],
    ['de', 'Rajat Kumar, 5 Mio. EUR', 'Radschat Kumar, 5 Millionen Euro'],
    ['it', 'Costa 5,84 EUR/kg con 30 t di H₂', 'Costa 5,84 euro per chilogrammo con 30 tonnellate di H 2'],
    ['it', 'Rajat Kumar: −20 °C, 24 h', 'Ragiat Kumar: meno 20 gradi Celsius, 24 ore'],
    ['en', '250 million m³ per year, 90 EUR/a', '250 million cubic metres per year, 90 euros per year'],
    ['de', 'Bei 2 Millionen t und 3 kg pro t', 'Bei 2 Millionen Tonnen und 3 Kilogramm pro Tonne'],
    ['it', '5,0 kWh al kg, 54 kg per t di ferro', '5,0 chilowattora al chilogrammo, 54 chilogrammi per tonnellata di ferro'],
    ['de', 'Vereinte NationenCO₂ aus Kohle', 'Vereinte Nationen C O 2 aus Kohle'],
    ['pa', '35 EUR/MWh', '35 ਯੂਰੋ ਪ੍ਰਤੀ ਮੈਗਾਵਾਟ ਘੰਟਾ'],
  ]) assert.equal(say(text, lang), spoken);
  for (const text of ['GAMS, MATLAB and Python', 'a barrel at the bar', 'P31 and TC-04', 'Tests and maths']) assert.equal(say(text, 'en'), text);
}
{
  const italian = {lang: 'it-IT', name: 'Alice', localService: true};
  const app = setup([german, italian]), b = app.button('it');
  app.click(b);
  assert.equal(app.spoken[0].voice, italian);
  assert.equal(app.spoken[0].text, 'Costo. 5,84 euro per chilogrammo');
  assert.equal(b.attrs['aria-label'], 'Stop Italian narration');
  assert.match(b.status.textContent, /Playing in Italian/);
  app.click(b);
  assert.equal(b.attrs['aria-pressed'], 'false');
  const none = setup([german]), c = none.button('it');
  none.click(c);
  assert.equal(none.spoken.length, 0);
  assert.match(c.status.textContent, /No Italian voice/);
}
{
  // the red button and the pressed button both stop the voice, and the name of the language comes back
  const app = setup([german]), b = app.button('de');
  assert.equal(app.halt.hidden, true);
  app.click(b);
  assert.equal(app.halt.hidden, false);
  assert.equal(b.lastChild.textContent, 'Stop');
  const before = app.cancelled;
  app.halt.onclick();
  assert.equal(app.cancelled, before + 1);
  assert.equal(app.halt.hidden, true);
  assert.equal(b.lastChild.textContent, 'Name');
  assert.match(b.status.textContent, /stopped/);
}
for (const voices of [[], [german]]) {
  const app = setup(voices), b = app.button('pa');
  app.click(b);
  assert.equal(app.spoken.length, 0);
  assert.match(b.status.textContent, voices.length ? /No Punjabi or Hindi voice/ : /voices are still loading/);
}
{
  const app = setup([], false), b = app.button('pa');
  app.click(b);
  assert.match(b.status.textContent, /does not support spoken narration/);
}
