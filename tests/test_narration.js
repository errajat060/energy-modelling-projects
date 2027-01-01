const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const root = path.join(__dirname, '..');
const helper = fs.readFileSync(path.join(root, 'site/reader.js'), 'utf8').split('(()=>{')[0];
const template = fs.readFileSync(path.join(root, 'site/template.html'), 'utf8');
const audio = template.split('const data=@AUDIO_DATA,')[1].split('</script>')[0];
const data = {pa: {one: ['ਪੰਜਾਬੀ', 'ਸਤ ਸ੍ਰੀ ਅਕਾਲ']}, de: {one: ['Deutsch', 'Guten Tag']}};
const script = helper + '\n(()=>{const data=' + JSON.stringify(data) + ',' + audio;

function setup(voices, supported = true) {
  let handler, gesture = false, spoken = [], cancelled = 0;
  const listeners = {};
  const speech = {
    getVoices: () => voices,
    cancel: () => { cancelled++; },
    speak: utterance => { assert.equal(gesture, true, 'speech must start in the click gesture'); spoken.push(utterance); },
  };
  const document = {
    getElementById: () => ({textContent: ''}),
    querySelectorAll: () => [],
    createElement: () => ({setAttribute() {}, textContent: ''}),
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
      dataset: {language, speak: 'one'}, attrs: {'aria-label': 'Listen'}, textContent: '',
      closest: () => true,
      setAttribute(k, v) { this.attrs[k] = v; },
      getAttribute(k) { return this.attrs[k]; },
      after(status) { this.status = status; },
    };
  }
  function click(b) { gesture = true; handler({target: {closest: () => b}}); gesture = false; }
  return {button, click, spoken, context, get cancelled() { return cancelled; }};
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
