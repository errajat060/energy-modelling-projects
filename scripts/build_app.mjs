// Copies the built website from docs/ to public/ for the iOS app. Run: npm run web
// The copy has working links without a web server, no tracking and no PDF files. docs/ is never changed.
import { createHash } from 'node:crypto';
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { dirname, extname, join, posix, relative, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..'), FROM = join(ROOT, 'docs'), TO = join(ROOT, 'public'), APP = join(ROOT, 'app');
const SKIP = /(\.pdf|(^|\/)(sw\.js|sitemap\.xml|manifest\.webmanifest|badge\.svg|robots\.txt|\.nojekyll))$/;
const SCHEME = 'capacitor://localhost';
const walk = d => readdirSync(d).flatMap(n => { const p = join(d, n); return statSync(p).isDirectory() ? walk(p) : [p]; });
const once = (text, pattern, value, what) => { if (!pattern.test(text)) throw new Error(what); return text.replace(pattern, () => value); };

// "hub/" and "../#top" become "hub/index.html" and "../index.html#top"
export const link = h => /^([a-z][a-z0-9+.-]*:|\/\/|#|\?)/i.test(h) ? h : h.replace(/^([^?#]*)(.*)$/s, (_, p, rest) => (p === '' || p.endsWith('/') ? p + 'index.html' : /(^|\/)\.{1,2}$/.test(p) ? p + '/index.html' : p) + rest);

// The app keeps every page below the clock and the notch (see app.css), so bars that stick to the top start there too.
export const edges = css => css.replace(/env\(safe-area-inset-top(?:,[^)]*)?\)/g, '0px').replace(/[^{}]*\{[^{}]*\}/g, r => /position:\s*(sticky|fixed)/.test(r) && !/\.mv-/.test(r.split('{')[0]) // the bar in the animation window moves with its window
  ? r.replace(/([{;]\s*)top:\s*(-?[\d.]+(?:px)?)(?=[;}])/, (_, a, v) => `${a}top:calc(${/px$/.test(v) ? v : v + 'px'} + env(safe-area-inset-top,0px))`) : r);

export function page(html, script, style) {
  const safe = html.split(/(<script\b[\s\S]*?<\/script>|<style\b[\s\S]*?<\/style>)/i);
  let out = safe.map((part, i) => {
    if (i % 2) {
      if (/^<script[^>]*\ssrc="https?:/i.test(part) || (/goatcounter/.test(part) && part.length < 1500)) return ''; // visitor counter
      if (/^<style/i.test(part)) return edges(part);
      return /serviceWorker/.test(part) && part.length < 400 ? '' : part;                         // iOS has the files already
    }
    return part.replace(/(<a\b[^>]*?\shref=")([^"]*)(")/gi, (_, a, h, z) => a + link(h) + z).replace(/<link rel="manifest"[^>]*>/gi, '');
  }).join('');
  out = once(out, /<meta name="viewport"[^>]*>/, '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">', 'no viewport');
  const hash = `'sha256-${createHash('sha256').update(script).digest('base64')}'`;
  out = out.replace(/(http-equiv="Content-Security-Policy" content=")([^"]*)"/g, (_, a, rules) => a + rules.split(';').map(r => r.trim()).filter(Boolean).map(r => {
    let x = r.replace(/ https:\/\/gc\.zgo\.at| https:\/\/\*\.goatcounter\.com/g, '');
    if (x.startsWith('script-src') && x.includes("'sha256-")) x += ' ' + hash;
    return x.includes("'self'") ? x + ' ' + SCHEME : x;
  }).join('; ') + '"');
  if (/style-src (?![^;]*'unsafe-inline')/.test(out)) throw new Error('styles need a hash');
  return once(once(out, /<\/head>/, `<style>${style}</style></head>`, 'no head'), /<\/body>(?![\s\S]*<\/body>)/, `<script>${script}</script></body>`, 'no body');
}

function main() {
  const script = readFileSync(join(APP, 'app.js'), 'utf8'), style = readFileSync(join(APP, 'app.css'), 'utf8');
  rmSync(TO, { recursive: true, force: true }); mkdirSync(TO);
  cpSync(FROM, TO, { recursive: true, filter: f => !SKIP.test(f.split(sep).join('/')) });
  for (const extra of ['plots', 'audio']) if (existsSync(join(ROOT, extra))) cpSync(join(ROOT, extra), join(TO, extra), { recursive: true, filter: f => !SKIP.test(f) });
  const pages = walk(TO).filter(f => extname(f) === '.html');
  for (const f of pages) writeFileSync(f, page(readFileSync(f, 'utf8'), script, style));
  writeFileSync(join(TO, 'offline.html'), readFileSync(join(APP, 'offline.html')));
  const bad = [];
  for (const f of pages) {
    const text = readFileSync(f, 'utf8').replace(/<script\b[\s\S]*?<\/script>/gi, '');
    for (const [, h] of text.matchAll(/\s(?:href|src)="([^"]*)"/g)) {
      if (/^([a-z][a-z0-9+.-]*:|#|\/\/)/i.test(h) || h === '') continue;
      const to = posix.join(dirname(relative(TO, f)).split(sep).join('/'), decodeURIComponent(h.split(/[?#]/)[0]));
      if (!existsSync(join(TO, to)) && !to.endsWith('.pdf')) bad.push(`${relative(TO, f)}: ${h}`);
    }
  }
  if (bad.length) { console.error(`${bad.length} links lead nowhere\n` + bad.slice(0, 20).join('\n')); process.exit(1); }
  const files = walk(TO), size = files.reduce((n, f) => n + statSync(f).size, 0);
  console.log(`public/: ${pages.length} pages, ${files.length} files, ${(size / 1e6).toFixed(1)} MB, all links inside the app work`);
}
if (process.argv[1] === fileURLToPath(import.meta.url)) main();
