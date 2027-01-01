"""The reader that reads a page aloud. One tool, four languages."""
import json
from pathlib import Path

HERE = Path(__file__).parent
# On pages with slides only the slide that is shown is read.
TOP = "h1:not(.sl-hl),.sl-hs.on .sl-hl,.sl-hs.on .lead,.lead:not(.sl-hs .lead)"
REST = ".who,main section h2,main section h2+p,.rows li,.checks li"
SHORT = TOP + "," + REST
WORDS = {
    "en": {"listen": "Listen", "back": "Previous part", "next": "Next part", "play": "Play", "pause": "Pause", "slow": "Slow", "stop": "Stop", "close": "Close the reader", "none": "This device has no English voice. You can add one in the settings.",
           "blocks": TOP + ",#work>h2,.card h4,.card .answer,#about h2,#about dt,#about dd,#how h2,#how dt,#how dd"},
    "de": {"listen": "Vorlesen", "back": "Voriger Abschnitt", "next": "Nächster Abschnitt", "play": "Abspielen", "pause": "Pause", "slow": "Langsam", "stop": "Stopp", "close": "Vorlesen schließen", "none": "Dieses Gerät hat keine deutsche Stimme. Sie lässt sich in den Einstellungen hinzufügen.", "blocks": SHORT},
    "it": {"listen": "Ascolta", "back": "Parte precedente", "next": "Parte successiva", "play": "Riproduci", "pause": "Pausa", "slow": "Lento", "stop": "Ferma", "close": "Chiudi la lettura", "none": "Questo dispositivo non ha una voce italiana. Potete aggiungerla nelle impostazioni.", "blocks": SHORT},
    "pa": {"listen": "ਸੁਣੋ", "back": "ਪਿਛਲਾ ਹਿੱਸਾ", "next": "ਅਗਲਾ ਹਿੱਸਾ", "play": "ਚਲਾਓ", "pause": "ਰੋਕੋ", "slow": "ਹੌਲੀ", "stop": "ਬੰਦ ਕਰੋ", "close": "ਬੰਦ ਕਰੋ",
           "hindi": "ਇੱਥੇ ਪੰਜਾਬੀ ਆਵਾਜ਼ ਨਹੀਂ ਮਿਲੀ, ਇਸ ਲਈ ਹਿੰਦੀ ਆਵਾਜ਼ ਪੰਜਾਬੀ ਪੜ੍ਹਦੀ ਹੈ।", "none": "ਇੱਥੇ ਪੰਜਾਬੀ ਜਾਂ ਹਿੰਦੀ ਆਵਾਜ਼ ਨਹੀਂ ਮਿਲੀ। ਸੈਟਿੰਗਾਂ ਵਿੱਚ ਆਵਾਜ਼ ਜੋੜੀ ਜਾ ਸਕਦੀ ਹੈ।",
           "blocks": ".words h1,.words p," + REST + ",.steps li"},
}
ICON = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 19V5L7.500 9.500ZM15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg>'

STOP = '<svg class="rd-sq" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="5" width="14" height="14" rx="2.500" fill="currentColor"/></svg>'


def button(lang, css=""):
    return f'<button type="button" class="rd-say {css}" id="rd-say" hidden>{ICON}{STOP}<span>{WORDS[lang]["listen"]}</span></button>'


def reader(lang, blocks=None):
    """The bar and script, including shared voice selection for the card narrator."""
    words = {**WORDS[lang], **({"blocks": blocks} if blocks else {})}
    script = (HERE / "reader.js").read_text(encoding="utf-8")
    page = (HERE / "reader.html").read_text(encoding="utf-8").replace("@READERJS@", script)
    page = page.replace("@READER@", json.dumps({"lang": lang, **{k: words[k] for k in ("play", "pause", "listen", "stop", "none", "hindi", "blocks") if k in words}}, ensure_ascii=False))
    for key in ("listen", "back", "next", "pause", "slow", "stop", "close"):
        page = page.replace(f"@R_{key.upper()}@", words[key])
    return page
