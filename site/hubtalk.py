"""Questions and answers of the hub in German, Italian and Punjabi. The texts about the projects are the ones of the language pages."""
import re

# what people call a topic when they ask about it
TOPIC = {
    "price": ("kosten kostet preis teuer billig günstig euro geld", "costo costa prezzo caro economico euro soldi", "ਖ਼ਰਚਾ ਕੀਮਤ ਭਾਅ ਮਹਿੰਗੀ ਸਸਤੀ ਯੂਰੋ ਪੈਸੇ"),
    "power": ("strom strompreis strommarkt energie", "elettricità corrente energia mercato", "ਬਿਜਲੀ"),
    "machine": ("elektrolyseur elektrolyse anlage", "elettrolizzatore elettrolisi impianto", "ਮਸ਼ੀਨ ਕਾਰਖ਼ਾਨਾ"),
    "press": ("druck verdichten verdichter kompressor", "pressione comprimere compressore", "ਦਬਾਅ"),
    "heat": ("wärme abwärme heiß heizen temperatur", "calore caldo scaldare temperatura", "ਗਰਮੀ ਗਰਮ"),
    "pipe": ("pipeline leitung rohr transport", "gasdotto condotta tubo trasporto", "ਪਾਈਪ"),
    "sea": ("meer offshore windpark", "mare offshore parco eolico", "ਸਮੁੰਦਰ"),
    "wind": ("wind windstrom windrad", "vento eolico", "ਹਵਾ ਪੌਣ ਚੱਕੀ"),
    "water": ("wasser meerwasser", "acqua", "ਪਾਣੀ"),
    "steel": ("stahl eisen stahlwerk", "acciaio ferro acciaieria", "ਲੋਹਾ ਸਟੀਲ"),
    "train": ("zug züge bahn bus busse", "treno treni ferrovia autobus bus", "ਰੇਲ ਗੱਡੀ ਬੱਸ"),
    "home": ("haus häuser wohnung wohnungen heizung", "casa case riscaldamento", "ਘਰ"),
    "tank": ("tank behälter flasche füllen", "serbatoio bombola riempire", "ਸਿਲੰਡਰ ਟੈਂਕੀ ਭਰਨ"),
    "risk": ("risiko unsicher schlimmster fall", "rischio incertezza caso peggiore", "ਖ਼ਤਰਾ ਮਾੜਾ ਬੀਮਾ"),
    "co2": ("co2 emissionen kohle kraftwerk klima", "co2 emissioni carbone centrale clima", "ਧੂੰਆਂ ਕੋਲਾ ਪ੍ਰਦੂਸ਼ਣ"),
    "sun": ("solar sonne photovoltaik insel", "solare sole fotovoltaico isola", "ਸੂਰਜ ਸੋਲਰ ਧੁੱਪ"),
    "store": ("speicher speichern lager batterie akku", "accumulo stoccaggio deposito batteria", "ਗੋਦਾਮ ਜਮ੍ਹਾਂ ਬੈਟਰੀ"),
    "ship": ("schiff hafen", "nave porto", "ਜਹਾਜ਼ ਕਿਸ਼ਤੀ ਬੰਦਰਗਾਹ"),
    "italy": ("italien", "italia", "ਇਟਲੀ"), "germany": ("deutschland deutsch", "germania tedesco", "ਜਰਮਨੀ"),
}
ABOUT = {
    "electrolyzer-day-ahead-market-2025": "price power machine germany", "high-pressure-aem-stack-design": "price press machine", "pem-electrolyzer-model": "machine", "offshore-wind-hydrogen-water": "sea wind water",
    "hydrogen-pipeline-vs-onsite-germany": "price pipe germany", "hydrogen-dri-steel-balance": "steel power", "italy-h2-valley-rail-refueling-opt": "price train italy", "electrolyzer-waste-heat-district-energy": "heat home",
    "metal-hydride-compressor-screening": "press heat", "alkaline-electrolysis-plant-balance": "machine power", "compressed-hydrogen-bunkering": "tank heat press", "risk-averse-investment-planner-gams": "risk price",
    "co2-price-investment-gams": "co2 price power", "solar-hydrogen-microgrid-sizing": "sun store power", "cavern": "store price power", "soec": "machine heat", "carrier": "heat", "methanol": "store price", "wind": "wind power",
    "green-hydrogen-cost-sensitivity": "price", "hydrogen-compression-staging": "press power", "battery-vs-hydrogen-storage": "store price", "italy-solar": "sun italy", "italy-rail": "train italy", "italy-bus": "train italy", "italy-vessel": "ship italy",
    "italy-water": "water italy", "lingen": "germany machine", "salcos": "steel germany", "core-grid": "pipe germany price", "wilhelmshaven": "ship germany", "puglia": "italy sun", "lombardy": "train italy",
}
LINKS = {"de": ("Projekt öffnen", "Karte öffnen (Englisch)", "Zu den Projekten", "Lebenslauf öffnen", "LinkedIn-Profil"),
         "it": ("Apri il progetto", "Apri la scheda (in inglese)", "Vai ai progetti", "Apri il CV", "Profilo LinkedIn"),
         "pa": ("ਪ੍ਰੋਜੈਕਟ ਖੋਲ੍ਹੋ", "ਕਾਰਡ ਖੋਲ੍ਹੋ (ਅੰਗਰੇਜ਼ੀ)", "ਪ੍ਰੋਜੈਕਟ ਵੇਖੋ", "ਸੀਵੀ ਖੋਲ੍ਹੋ", "LinkedIn ਪ੍ਰੋਫ਼ਾਈਲ")}
# heading, sentences, extra words, kind of link. The numbers are the ones of the projects named in the sentence.
GENERAL = {
    "de": [("Was Wasserstoff in den Modellen kostet", "Ein flexibler Elektrolyseur senkt die Kosten von 6,24 auf 5,84 EUR/kg, wenn alle Strompreise von 2025 vorher bekannt sind. Für einen großen Verbraucher in Südwestdeutschland sind es 5,49 EUR/kg per Pipeline und 9,40 EUR/kg vor Ort. Jedes Modell hat eigene Annahmen, die Zahlen lassen sich nicht direkt vergleichen.", "was kostet wasserstoff preis kosten teuer", "work"),
           ("Was ist Wasserstoff?", "Wasserstoff ist ein Gas. Ein Elektrolyseur spaltet Wasser mit Strom in Wasserstoff und Sauerstoff.", "elektrolyse herstellen hergestellt entsteht", "work"),
           ("Wer das gemacht hat", "@WHO", "wer gemacht autor rajat kumar student studium studiert universität master arbeit stelle", "cv"),
           ("Berufserfahrung und Ausbildung", "Beides steht im Lebenslauf auf einer Seite.", "lebenslauf beruf erfahrung firma arbeit ausbildung", "cv"),
           ("Welche Software benutzt wurde", "{py} der 14 Projekte nutzen Python, {ga} nutzen GAMS und {ma} nutzen MATLAB.", "programm programmiersprache werkzeug python gams matlab software", "work"),
           ("Woher die Daten kommen", "Die Strompreise kommen von der Bundesnetzagentur, SMARD.de. @DATA", "daten quelle quellen amtlich smard", "work"),
           ("Ist die Arbeit geprüft?", "Die Arbeiten sind Entwürfe und nicht von Fachleuten begutachtet. Der Code ist offen, und jedes Projekt hat eigene Tests.", "geprüft begutachtet test vertrauen richtig fehler", "work"),
           ("Wurde KI benutzt?", "Ja, KI-Werkzeuge haben bei Code und Text geholfen. Die Übersetzungen entstanden auch mit KI-Hilfe.", "ki künstliche intelligenz chatgpt claude", "work"),
           ("Kontakt", "Rajat Kumar ist über LinkedIn erreichbar.", "kontakt schreiben nachricht erreichen", "mail")],
    "it": [("Quanto costa l’idrogeno nei modelli", "Un elettrolizzatore flessibile riduce il costo da 6,24 a 5,84 EUR/kg, se tutti i prezzi elettrici del 2025 sono noti in anticipo. Per un grande consumatore nel sud-ovest della Germania sono 5,49 EUR/kg via gasdotto e 9,40 EUR/kg sul posto. Ogni modello ha le sue ipotesi, quindi i numeri non si confrontano direttamente.", "quanto costa idrogeno prezzo costo caro", "work"),
           ("Che cos’è l’idrogeno?", "L’idrogeno è un gas. Un elettrolizzatore usa l’elettricità per dividere l’acqua in idrogeno e ossigeno.", "elettrolisi produrre produce", "work"),
           ("Chi ha fatto questo sito", "@WHO", "chi fatto autore rajat kumar studente studia studi università laurea lavoro", "cv"),
           ("Esperienza e formazione", "Tutto è nel curriculum di una pagina.", "curriculum cv lavoro esperienza azienda formazione", "cv"),
           ("Quale software è stato usato", "{py} dei 14 progetti usano Python, {ga} usano GAMS e {ma} usano MATLAB.", "programma linguaggio strumento python gams matlab software", "work"),
           ("Da dove vengono i dati", "I prezzi dell’elettricità vengono dalla Bundesnetzagentur, SMARD.de. @DATA", "dati fonte fonti ufficiali smard", "work"),
           ("Il lavoro è stato verificato?", "I lavori sono bozze, senza revisione di esperti. Il codice è aperto e ogni progetto ha i suoi test.", "verificato revisione test fiducia giusto errore", "work"),
           ("È stata usata l’IA?", "Sì, strumenti di IA hanno aiutato con codice e testo. Anche le traduzioni sono state fatte con l’aiuto dell’IA.", "ia intelligenza artificiale chatgpt claude", "work"),
           ("Contatto", "Potete raggiungere Rajat Kumar su LinkedIn.", "contatto scrivere messaggio contattare", "mail")],
    "pa": [("ਹਾਈਡ੍ਰੋਜਨ ਕਿੰਨੇ ਦੀ ਬਣਦੀ ਆ?", "ਸਸਤੀ ਬਿਜਲੀ ਵੇਲੇ ਮਸ਼ੀਨ ਚਲਾਈਏ ਤਾਂ ਇੱਕ ਕਿਲੋ 6.24 ਦੀ ਥਾਂ 5.84 ਯੂਰੋ ’ਚ ਬਣਦੀ ਆ। ਪਾਈਪ ਰਾਹੀਂ ਆਵੇ ਤਾਂ 5.49 ਯੂਰੋ, ਤੇ ਉੱਥੇ ਬਣਾਈਏ ਤਾਂ 9.40 ਯੂਰੋ। ਹਰ ਹਿਸਾਬ ਵੱਖਰਾ ਆ, ਇਸ ਲਈ ਅੰਕੜੇ ਸਿੱਧੇ ਨਾ ਮਿਲਾਓ।", "ਖ਼ਰਚਾ ਕੀਮਤ ਭਾਅ ਸਸਤੀ ਮਹਿੰਗੀ ਕਿੰਨੇ", "work"),
           ("ਹਾਈਡ੍ਰੋਜਨ ਕੀ ਆ?", "@STEPS", "ਗੈਸ ਹਾਈਡ੍ਰੋਜਨ ਕਿਵੇਂ ਬਣਦੀ", "work"),
           ("ਰੱਜਤ ਦੀ ਪੜ੍ਹਾਈ ਕੀ ਆ?", "@WHO @FAR", "ਰੱਜਤ ਕੁਮਾਰ ਪੜ੍ਹਾਈ ਪੜ੍ਹਦਾ ਯੂਨੀਵਰਸਿਟੀ ਜਰਮਨੀ ਕੌਣ ਕਿਸ ਬਣਾਇਆ ਕੰਮ", "cv"),
           ("ਅੰਕੜੇ ਕਿੱਥੋਂ ਆਏ?", "@DATA", "ਅੰਕੜੇ ਸਰਕਾਰੀ ਸਰੋਤ", "work"),
           ("ਕੀ AI ਦੀ ਮਦਦ ਲਈ ਆ?", "ਹਾਂ, ਲਿਖਣ ਤੇ ਕੋਡ ’ਚ AI ਦੀ ਮਦਦ ਲਈ ਆ।", "ai ਏਆਈ ਮਦਦ ਕੰਪਿਊਟਰ", "work"),
           ("ਗੱਲ ਕਿਵੇਂ ਕਰੀਏ?", "ਰੱਜਤ ਕੁਮਾਰ ਨੂੰ LinkedIn ’ਤੇ ਲਿਖ ਸਕਦੇ ਓ।", "ਗੱਲ ਲਿਖਣਾ ਸੁਨੇਹਾ ਸੰਪਰਕ", "mail")],
}
WORDS = {
    "en": dict(hear=["en-US"], listening="Listening. Ask your question.", reading="Reading the answer", stop="Stop", ask="Ask", hint="Search or ask anything", speak="Speak your question", nothing="I heard nothing. Try again or type your question.", again="I could not hear you. Try again or type your question.",
               blocked="The microphone is blocked. Allow it in your browser, or type your question.", nospeech="This browser does not understand speech here. Please type your question.", nomic="No microphone was found. Please type your question.", net="The speech service did not answer. Please type your question.",
               novoice="This device has no English voice. You can add one in its settings.", none="I found nothing about this on the website. Try other words or one of these questions.", empty="What would you like to know?", also="Also related", model="Try the model", aloud="Read aloud", quiet="Stop reading", copy="Copy for your own AI", copied="Copied. Paste it into Claude, ChatGPT or Gemini.", nocopy="Your browser did not allow copying.", close="Close", google="Ask Google (new tab)",
               note="These sentences are taken from this website. No chatbot writes them. A typed question stays in your browser unless you choose Google. For speaking, your browser may use its own online speech service.", tap="Tap a question to hear the answer", q=["What does hydrogen cost?", "Where does the data come from?", "Why does a vessel get hot?"]),
    "de": dict(hear=["de-DE"], listening="Ich höre zu. Stellen Sie Ihre Frage.", reading="Die Antwort wird vorgelesen", stop="Stopp", ask="Fragen", hint="Suchen oder fragen", speak="Frage sprechen", nothing="Ich habe nichts gehört. Versuchen Sie es noch einmal oder tippen Sie die Frage.", again="Das habe ich nicht verstanden. Versuchen Sie es noch einmal oder tippen Sie die Frage.",
               blocked="Das Mikrofon ist gesperrt. Erlauben Sie es im Browser oder tippen Sie die Frage.", nospeech="Dieser Browser versteht hier keine deutsche Sprache. Bitte tippen Sie die Frage.", nomic="Kein Mikrofon gefunden. Bitte tippen Sie die Frage.", net="Der Sprachdienst antwortet nicht. Bitte tippen Sie die Frage.",
               novoice="Dieses Gerät hat keine deutsche Stimme. Sie lässt sich in den Einstellungen hinzufügen.", none="Dazu steht nichts auf der Website. Versuchen Sie andere Wörter oder eine dieser Fragen.", empty="Was möchten Sie wissen?", also="Passt auch dazu", model="Modell ausprobieren (Englisch)", aloud="Vorlesen", quiet="Vorlesen beenden", copy="Für die eigene KI kopieren", copied="Kopiert. Fügen Sie den Text in Claude, ChatGPT oder Gemini ein.", nocopy="Der Browser hat das Kopieren nicht erlaubt.", close="Schließen", google="Google fragen (neuer Tab)",
               note="Diese Sätze stammen von dieser Website, kein Chatbot schreibt sie. Mit KI-Hilfe übersetzt, es gilt die englische Seite. Eine getippte Frage bleibt im Browser, außer Sie wählen Google. Beim Sprechen nutzt der Browser eventuell einen eigenen Online-Dienst.", tap="Frage antippen und Antwort hören", q=["Was kostet Wasserstoff?", "Wer hat das gemacht?", "Warum wird ein Tank heiß?"]),
    "it": dict(hear=["it-IT"], listening="Vi ascolto. Fate la vostra domanda.", reading="Leggo la risposta", stop="Ferma", ask="Chiedi", hint="Cerca o chiedi", speak="Fai una domanda a voce", nothing="Non ho sentito nulla. Riprovate o scrivete la domanda.", again="Non ho capito. Riprovate o scrivete la domanda.",
               blocked="Il microfono è bloccato. Consentitelo nel browser o scrivete la domanda.", nospeech="Questo browser qui non capisce l’italiano parlato. Scrivete la domanda.", nomic="Nessun microfono trovato. Scrivete la domanda.", net="Il servizio vocale non risponde. Scrivete la domanda.",
               novoice="Questo dispositivo non ha una voce italiana. Potete aggiungerla nelle impostazioni.", none="Sul sito non c’è nulla su questo. Provate altre parole o una di queste domande.", empty="Che cosa volete sapere?", also="Argomenti vicini", model="Prova il modello (in inglese)", aloud="Leggi ad alta voce", quiet="Ferma la lettura", copy="Copia per la vostra IA", copied="Copiato. Incollate il testo in Claude, ChatGPT o Gemini.", nocopy="Il browser non ha permesso la copia.", close="Chiudi", google="Chiedi a Google (nuova scheda)",
               note="Queste frasi vengono da questo sito, non le scrive un chatbot. Tradotte con l’aiuto dell’IA: fa fede la pagina inglese. Una domanda scritta resta nel browser, a meno che non scegliate Google. Per la voce il browser può usare un proprio servizio online.", tap="Toccate una domanda e ascoltate", q=["Quanto costa l’idrogeno?", "Chi ha fatto questo?", "Perché un serbatoio si scalda?"]),
    "pa": dict(hear=["pa-Guru-IN", "pa-IN"], listening="ਮੈਂ ਸੁਣਦਾ ਆਂ। ਸਵਾਲ ਪੁੱਛੋ।", reading="ਜਵਾਬ ਸੁਣੋ", stop="ਬੰਦ ਕਰੋ", ask="ਪੁੱਛੋ", hint="ਲੱਭੋ ਜਾਂ ਪੁੱਛੋ", speak="ਬੋਲ ਕੇ ਪੁੱਛੋ", nothing="ਕੁਝ ਸੁਣਿਆ ਨਹੀਂ। ਫਿਰ ਬੋਲੋ ਜਾਂ ਹੇਠਾਂ ਕੋਈ ਸਵਾਲ ਦੱਬੋ।", again="ਸਮਝ ਨਹੀਂ ਆਈ। ਫਿਰ ਬੋਲੋ ਜਾਂ ਹੇਠਾਂ ਕੋਈ ਸਵਾਲ ਦੱਬੋ।",
               blocked="ਮਾਈਕ ਬੰਦ ਆ। ਬ੍ਰਾਊਜ਼ਰ ’ਚ ਮਾਈਕ ਚਾਲੂ ਕਰੋ ਜਾਂ ਹੇਠਾਂ ਕੋਈ ਸਵਾਲ ਦੱਬੋ।", nospeech="ਇਹ ਬ੍ਰਾਊਜ਼ਰ ਬੋਲੀ ਹੋਈ ਪੰਜਾਬੀ ਨਹੀਂ ਸਮਝਦਾ। ਹੇਠਾਂ ਕੋਈ ਸਵਾਲ ਦੱਬੋ।", nomic="ਮਾਈਕ ਨਹੀਂ ਮਿਲਿਆ। ਹੇਠਾਂ ਕੋਈ ਸਵਾਲ ਦੱਬੋ।", net="ਇੰਟਰਨੈੱਟ ਤੋਂ ਜਵਾਬ ਨਹੀਂ ਆਇਆ। ਹੇਠਾਂ ਕੋਈ ਸਵਾਲ ਦੱਬੋ।",
               hindi="ਇੱਥੇ ਪੰਜਾਬੀ ਆਵਾਜ਼ ਨਹੀਂ ਮਿਲੀ, ਇਸ ਲਈ ਹਿੰਦੀ ਆਵਾਜ਼ ਪੰਜਾਬੀ ਪੜ੍ਹਦੀ ਆ।", novoice="ਇੱਥੇ ਪੰਜਾਬੀ ਜਾਂ ਹਿੰਦੀ ਆਵਾਜ਼ ਨਹੀਂ ਮਿਲੀ। ਫ਼ੋਨ ਦੀ ਸੈਟਿੰਗ ’ਚ ਆਵਾਜ਼ ਜੋੜੀ ਜਾ ਸਕਦੀ ਆ।", none="ਇਹਦੇ ਬਾਰੇ ਇੱਥੇ ਕੁਝ ਨਹੀਂ ਲਿਖਿਆ। ਹੋਰ ਸ਼ਬਦ ਵਰਤੋ ਜਾਂ ਇਨ੍ਹਾਂ ’ਚੋਂ ਕੋਈ ਸਵਾਲ ਦੱਬੋ।", empty="ਕੀ ਜਾਣਨਾ ਚਾਹੁੰਦੇ ਓ?", also="ਇਹ ਵੀ ਵੇਖੋ", model="ਆਪ ਚਲਾ ਕੇ ਵੇਖੋ (ਅੰਗਰੇਜ਼ੀ)", aloud="ਸੁਣੋ", quiet="ਬੰਦ ਕਰੋ", copy="ਆਪਣੀ AI ਲਈ ਕਾਪੀ ਕਰੋ", copied="ਕਾਪੀ ਹੋ ਗਿਆ।", nocopy="ਕਾਪੀ ਨਹੀਂ ਹੋਇਆ।", close="ਹਟਾਓ", google="Google ਨੂੰ ਪੁੱਛੋ (ਨਵਾਂ ਸਫ਼ਾ)",
               note="ਇਹ ਗੱਲਾਂ ਇਸੇ ਵੈੱਬਸਾਈਟ ਤੋਂ ਨੇ। ਪੰਜਾਬੀ ਲਿਖਤ AI ਦੀ ਮਦਦ ਨਾਲ ਬਣੀ ਆ। ਫ਼ਰਕ ਹੋਵੇ ਤਾਂ ਅੰਗਰੇਜ਼ੀ ਸਫ਼ਾ ਸਹੀ ਮੰਨਿਆ ਜਾਵੇ।", tap="ਸਵਾਲ ਦੱਬੋ ਤੇ ਜਵਾਬ ਸੁਣੋ", q=["ਹਾਈਡ੍ਰੋਜਨ ਕਿੰਨੇ ਦੀ ਬਣਦੀ ਆ?", "ਰੱਜਤ ਦੀ ਪੜ੍ਹਾਈ ਕੀ ਆ?", "ਸਿਲੰਡਰ ਗਰਮ ਕਿਉਂ ਹੁੰਦਾ ਆ?"]),
}
NAMES = {"en": "English", "de": "Deutsch", "it": "Italiano", "pa": "ਪੰਜਾਬੀ"}
# words without a topic, and words that tell which language a question is written in
SKIP = {"de": "der die das den dem ein eine einen einem ist sind war wird werden und oder von vom zu zum zur in im mit für auf bei aus wie was wer wo warum wieso woher welche welcher welches viel viele ich du sie es hat haben kann man mir bitte sich nicht so",
        "it": "il lo la i gli le l un una uno è e di del della dei delle da dal in nel con per su a al che chi cosa cos come dove perché quale quali quanto quanta quanti mi si ha hanno può sono questo questa",
        "pa": "ਦਾ ਦੇ ਦੀ ਦੀਆਂ ਨੂੰ ਨੇ ਆ ਹੈ ਹਨ ਕੀ ਤੇ ਤੋਂ ਨਾਲ ਲਈ ਚ ਵਿੱਚ ਇਹ ਉਹ ਕਿਉਂ ਕਿਵੇਂ ਕਿੱਥੇ ਕਿੱਥੋਂ ਜਾਂ ਵੀ ਹੁੰਦਾ ਹੁੰਦੀ ਆਂ ਓ ਦੱਸੋ ਮੈਨੂੰ ਕਰਦਾ ਬਣ ਬਣਦਾ ਬਣਦੀ ਬਣਦੇ ਸਕਦਾ ਸਕਦੀ"}
MARK = {"en": "what how is are the a where which why does do much who can", "de": "wie ist der die das und ein eine wer wo welche warum kostet wird woher für mit viel", "it": "che cosa come è il un una quanto costa perché dove quale chi sono per di"}


def answers(code, t, projects, studies, cases, tools, web, git, home, linkedin):
    """Everything the hub can answer in one language: h heading, x sentences, k extra words, l link, a its text, p project."""
    at = ("de", "it", "pa").index(code)
    words = lambda key: " ".join(TOPIC[w][at] for w in ABOUT[key].split())
    split = lambda s: [x for x in re.split(r"(?<=[।?!])\s+" if code == "pa" else r"(?<=[^\d\s]{2}[.?!:])\s+(?=[A-ZÄÖÜÈ0-9])|(?<=[?!])\s+", s.strip()) if x]
    go = dict(zip(("project", "card", "work", "cv", "mail"), LINKS[code]))
    target = {"work": f"{home}{code}/", "cv": f"{home}cv/{code}/", "mail": linkedin}
    steps = " ".join(x[1] for x in t["steps"][:3]) if "steps" in t else ""
    out = []
    for h, x, k, kind in GENERAL[code]:
        x = x.format(**tools).replace("@WHO", t["who"]).replace("@DATA", t["datatext"]).replace("@STEPS", steps).replace("@FAR", t.get("far", "").split("।")[0] + "।" if t.get("far") else "")
        out.append({"h": h, "x": split(x), "k": k, "l": target[kind], "a": go[kind], "b": int(h == GENERAL[code][0][0])})
    for repo, live in projects:
        h, x = t["projects"][repo]
        out.append({"h": h, "x": split(x), "k": words(repo), "l": f"{web}{repo}/{code}/" if live else git + repo, "a": go["project"], "p": repo})
    for name, items in (("studies", studies), ("cases", cases)):
        for c in items:
            h, x = t[name][c["i"]]
            out.append({"h": h, "x": split(x), "k": words(c["i"]), "l": f"{home}hub/#{c['a']}", "a": go["card"]})
    return out


def picker(flag):
    """One choice for the microphone, the answers and the reading voice."""
    row = "".join(f'<button type="button" data-l="{c}" lang="{c}" aria-pressed="{"true" if c == "en" else "false"}">{flag(c)}<span>{name}</span></button>' for c, name in NAMES.items())
    return f'<div class="tongue" role="group" aria-label="Language of the voice and the answers">{row}</div><p class="m tap" id="tap"></p><div class="try3" id="try3"></div>'


CSS = """
@font-face{font-family:Gurmukhi;src:url(../fonts/gurmukhi.woff2) format("woff2");font-display:swap;unicode-range:U+0964-0965,U+0A00-0A7F}:lang(pa){font-family:Inter,Gurmukhi,sans-serif;line-height:1.7}.tongue{display:inline-flex;gap:4px;margin-top:14px;padding:4px;border:1px solid var(--line);border-radius:26px;background:var(--solid)}.tongue button{display:flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:0 14px;border:0;border-radius:22px;background:none;font-size:15px;font-weight:600;line-height:1.2}.tongue button[aria-pressed=true]{background:#115E59!important;color:#fff}.tongue .fl{width:22px;height:15px}
.tap{margin:12px 0 0!important;font-size:14px}.try3{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}.try3 button{display:inline-flex;align-items:center;gap:8px;border-radius:22px;padding:6px 15px;text-align:left;font-size:15px;line-height:1.35;font-weight:550}.try3 svg{flex:none;color:var(--acc)}@media(max-width:620px){.tongue{display:grid;grid-template-columns:repeat(4,1fr)}.tongue button{flex-direction:column;gap:3px;padding:6px 2px;font-size:13px;min-height:52px}}@media(max-width:340px){.tongue button{font-size:12px}}
"""
