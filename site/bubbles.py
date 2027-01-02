"""The H2 bubble of the homepages and the gas that rises from it and from the scroll pill when somebody touches them.

An element with data-gas="n" releases n bubbles at a touch, a click or the Enter key, and a few under the mouse.
They rise in its child .gas. Nobody who asked for less motion sees them move: they only fade in and out.
"""

import html

LABEL = {
    "en": "Release hydrogen bubbles",
    "de": "Wasserstoffblasen aufsteigen lassen",
    "it": "Fai salire le bolle di idrogeno",
    "pa": "ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਬੁਲਬੁਲੇ ਛੱਡੋ",
}

CSS = """<style>
.gas{position:absolute;inset:0;z-index:-1;pointer-events:none}
.gas i{position:absolute;left:50%;top:50%;width:var(--s);height:var(--s);margin:calc(var(--s)/-2);box-sizing:border-box;border:1.5px solid #14B8A6;border-radius:50%;background:radial-gradient(circle at 32% 28%,#fff 0 14%,rgba(153,246,228,.55) 32%,rgba(34,211,238,.28) 100%);opacity:0;animation:gas var(--t) var(--d) cubic-bezier(.3,.2,.5,1) both}
@keyframes gas{0%{opacity:0;transform:translate(var(--a),12px) scale(.3)}14%{opacity:.95}50%{transform:translate(calc(var(--x)*-.35 + var(--a)),calc(var(--y)*.5)) scale(.9)}82%{opacity:.8}100%{opacity:0;transform:translate(var(--x),var(--y)) scale(1.25)}}
.h2b{all:unset;box-sizing:border-box;position:relative;isolation:isolate;flex:none;display:block;width:var(--b);height:var(--b);border-radius:50%;color:var(--h2c,#F8FAFC);cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.h2b>svg{display:block;width:100%;height:100%;overflow:visible;transition:scale .25s;animation:h2f 5s ease-in-out infinite}
.h2b:hover>svg{scale:1.05}.h2b:active>svg{scale:.9}.h2b:focus-visible{outline:3px solid #0EA5E9;outline-offset:4px}
.h2b.pop>svg{animation:h2p .6s ease-out,h2f 5s .6s ease-in-out infinite}.h2b .in{animation:h2i 3s ease-in infinite}
@keyframes h2f{50%{transform:translateY(-6px)}}@keyframes h2p{0%{transform:scale(.86)}35%{transform:scale(1.12,.94)}65%{transform:scale(.96,1.05)}}@keyframes h2i{0%{transform:translateY(10px);opacity:0}30%{opacity:.9}100%{transform:translateY(-22px);opacity:0}}
.sl-hq .h2b{--b:96px;margin:-25px 0 -25px 22px}.words .h2b{--b:88px;--h2c:#0F172A;margin-top:22px}.words .h2b text{font:750 33px Inter,system-ui,sans-serif;fill:currentColor}
.sx .tk{cursor:pointer;touch-action:manipulation}
@media(max-width:600px){.sl-hq .h2b{--b:64px;margin:-9px 0 -9px 4px}.words .h2b{--b:72px;margin-inline:auto}}
@media(prefers-reduced-motion:reduce){.h2b>svg,.h2b.pop>svg{animation:none;transition:none}.h2b .in{animation:none;opacity:.8}.gas i{animation:gasf 1.4s var(--d) both;transform:translate(var(--x),calc(var(--y)*.5))}@keyframes gasf{50%{opacity:.9}}}
@media(forced-colors:active){.h2b{--h2c:ButtonText}}
@media print{.h2b,.gas{display:none}}
</style>"""

JS = """(()=>{const r=(a,b)=>a+Math.random()*(b-a),gas=(h,n)=>{const l=h.querySelector('.gas'),w=h.offsetWidth;if(h.classList.contains('h2b')){h.classList.remove('pop');void h.offsetWidth;h.classList.add('pop')}
for(let i=0;i<n&&l.childElementCount<48;i++){const b=document.createElement('i'),p={s:r(.1,.26)*Math.max(w,62),a:r(-.28,.28)*w,x:r(-.6,.6)*w,y:-Math.max(r(110,180),r(1.4,2.7)*w)};for(const k in p)b.style.setProperty('--'+k,p[k].toFixed(1)+'px');b.style.setProperty('--t',r(1.3,2.5).toFixed(2)+'s');b.style.setProperty('--d',(i*.045).toFixed(2)+'s');b.onanimationend=()=>b.remove();l.append(b)}};
document.querySelectorAll('[data-gas]').forEach(h=>{const n=+h.dataset.gas;h.addEventListener('pointerenter',e=>{if(e.pointerType=='mouse')gas(h,4)});h.addEventListener('click',()=>gas(h,n))})})()"""


def button(code):
    """A glass bubble with the formula of hydrogen."""
    name = html.escape(LABEL[code])
    return (
        f'<button type="button" class="h2b" data-gas="18" aria-label="{name}" title="{name}"><span class="gas" aria-hidden="true"></span>'
        '<svg viewBox="0 0 96 96" aria-hidden="true" focusable="false"><defs><radialGradient id="h2bg" cx=".36" cy=".3" r=".75"><stop offset="0" stop-color="#CCFBF1" stop-opacity=".5"/><stop offset=".55" stop-color="#22D3EE" stop-opacity=".2"/><stop offset="1" stop-color="#14B8A6" stop-opacity=".55"/></radialGradient></defs>'
        '<circle cx="48" cy="48" r="45" fill="url(#h2bg)" stroke="#2DD4BF" stroke-width="2"/><path d="M17 40a33 33 0 0 1 21-23" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".85"/><circle cx="74" cy="70" r="3.500" fill="#fff" opacity=".7"/>'
        '<g fill="none" stroke="#2DD4BF" stroke-width="1.500"><circle class="in" cx="30" cy="74" r="4"/><circle class="in" cx="62" cy="78" r="3" style="animation-delay:1.300s"/></g>'
        '<text x="47" y="58" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="33" font-weight="750" fill="currentColor">H<tspan font-size="20" dy="7">2</tspan></text></svg></button>'
    )
