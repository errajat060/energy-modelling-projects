"""New Year greeting in three languages. The page shows it on 31 December and 1 January. A new visitor sees it once."""
from pathlib import Path

GREET = {"en": "Happy New Year", "de": "Frohes neues Jahr", "it": "Buon anno"}
WORDS = {
    "en": {"WELCOME": "Welcome! The website opens in a moment. Tap the sky to stay.", "WISH": "I wish you health, peace and clean energy.", "HINT": "Tap the sky to light a firework.", "FIRE": "Light a firework",
           "SEND": "Send this greeting", "COPIED": "Greeting copied. Paste it into a message.", "CLOSE": "Close the New Year greeting"},
    "de": {"WELCOME": "Willkommen! Die Website öffnet sich gleich. Tippen Sie in den Himmel, um zu bleiben.", "WISH": "Ich wünsche Ihnen Gesundheit, Frieden und saubere Energie.", "HINT": "Tippen Sie in den Himmel und zünden Sie ein Feuerwerk.", "FIRE": "Feuerwerk zünden",
           "SEND": "Gruß verschicken", "COPIED": "Der Gruß ist kopiert. Fügen Sie ihn in eine Nachricht ein.", "CLOSE": "Neujahrsgruß schließen"},
    "it": {"WELCOME": "Benvenuti! Il sito si apre tra poco. Toccate il cielo per restare.", "WISH": "Vi auguro salute, pace ed energia pulita.", "HINT": "Toccate il cielo per accendere un fuoco.", "FIRE": "Accendere un fuoco",
           "SEND": "Inviare gli auguri", "COPIED": "Auguri copiati. Potete incollarli in un messaggio.", "CLOSE": "Chiudere gli auguri"},
}


def new_year(lang):
    page = (Path(__file__).parent / "newyear.html").read_text(encoding="utf-8")
    one, two = [code for code in GREET if code != lang]
    for key, value in {**WORDS[lang], "GREET": GREET[lang], "L1": one, "G1": GREET[one], "L2": two, "G2": GREET[two]}.items():
        page = page.replace(f"@N_{key}@", value)
    return page
