"""The reader that reads a page aloud. One tool, four languages."""
import json
from pathlib import Path

HERE = Path(__file__).parent
SHORT = "h1,.lead,.who,main section h2,main section h2+p,.rows li,.checks li"
WORDS = {
    "en": {"listen": "Listen", "back": "Previous part", "next": "Next part", "play": "Play", "pause": "Pause", "slow": "Slow", "close": "Close the reader", "none": "This device has no English voice. You can add one in the settings.",
           "blocks": "h1,.lead,#work>h2,.card h4,.card .answer,#about h2,#about dt,#about dd,#how h2,#how dt,#how dd"},
    "de": {"listen": "Vorlesen", "back": "Voriger Abschnitt", "next": "Nächster Abschnitt", "play": "Abspielen", "pause": "Pause", "slow": "Langsam", "close": "Vorlesen schließen", "none": "Dieses Gerät hat keine deutsche Stimme. Sie lässt sich in den Einstellungen hinzufügen.", "blocks": SHORT},
    "it": {"listen": "Ascolta", "back": "Parte precedente", "next": "Parte successiva", "play": "Riproduci", "pause": "Pausa", "slow": "Lento", "close": "Chiudi la lettura", "none": "Questo dispositivo non ha una voce italiana. Potete aggiungerla nelle impostazioni.", "blocks": SHORT},
    "pa": {"listen": "ਸੁਣੋ", "back": "ਪਿਛਲਾ ਹਿੱਸਾ", "next": "ਅਗਲਾ ਹਿੱਸਾ", "play": "ਚਲਾਓ", "pause": "ਰੋਕੋ", "slow": "ਹੌਲੀ", "close": "ਬੰਦ ਕਰੋ",
           "hindi": "ਇੱਥੇ ਪੰਜਾਬੀ ਆਵਾਜ਼ ਨਹੀਂ ਮਿਲੀ, ਇਸ ਲਈ ਹਿੰਦੀ ਆਵਾਜ਼ ਪੰਜਾਬੀ ਪੜ੍ਹਦੀ ਹੈ।", "none": "ਇੱਥੇ ਪੰਜਾਬੀ ਜਾਂ ਹਿੰਦੀ ਆਵਾਜ਼ ਨਹੀਂ ਮਿਲੀ। ਸੈਟਿੰਗਾਂ ਵਿੱਚ ਆਵਾਜ਼ ਜੋੜੀ ਜਾ ਸਕਦੀ ਹੈ।",
           "blocks": ".words h1,.words p," + SHORT.split(",", 2)[2] + ",.steps li"},
}
ICON = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 19V5L7.500 9.500ZM15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg>'


def button(lang, css=""):
    return f'<button type="button" class="rd-say {css}" id="rd-say" hidden>{ICON}{WORDS[lang]["listen"]}</button>'


def reader(lang, blocks=None):
    """The bar at the bottom, its style and its script. Only the Punjabi page needs the letter conversion."""
    words = {**WORDS[lang], **({"blocks": blocks} if blocks else {})}
    script = (HERE / "reader.js").read_text(encoding="utf-8")
    if lang != "pa":
        a, b = script.index("// Few devices"), script.index("(()=>{")
        script = (script[:a] + script[b:]).replace("devanagari(L[i])", "L[i]")
    page = (HERE / "reader.html").read_text(encoding="utf-8").replace("@READERJS@", script)
    page = page.replace("@READER@", json.dumps({"lang": lang, **{k: words[k] for k in ("play", "pause", "none", "hindi", "blocks") if k in words}}, ensure_ascii=False))
    for key in ("listen", "back", "next", "pause", "slow", "close"):
        page = page.replace(f"@R_{key.upper()}@", words[key])
    return page
