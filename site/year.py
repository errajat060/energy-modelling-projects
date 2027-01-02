"""Three planned dates of 2027. Every number stands in a case study with its sources; a test compares them."""
YEAR = [
    ("case-lombardy", "Early 2027", "Trains", "14 hydrogen trains are planned to replace the diesel trains between Brescia, Iseo and Edolo.",
     '<path d="M7 3h10a3 3 0 0 1 3 3v9a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V6a3 3 0 0 1 3-3ZM4 11h16M12 3v8M8 21.500l2-3.500M16 21.500 14 18M8 14.500h.01M16 14.500h.01"/>'),
    ("case-salcos", "First half of 2027", "Steel", "Salzgitter plans to start the first stage of a plant that makes iron without a blast furnace.",
     '<path d="M3 21V10l5 3.500V10l5 3.500V3h4.500L19 21ZM3 21h18M7 17.500h1.500M12 17.500h1.500"/>'),
    ("case-lingen", "From 2027", "Electrolysis", "300 MW of electrolysis are planned in Lingen. A pipeline takes the hydrogen to industry.",
     '<path d="M12 2.500S5.500 10 5.500 15a6.500 6.500 0 0 0 13 0C18.500 10 12 2.500 12 2.500ZM12.800 10 10 15h4l-2.800 4"/>'),
]


def year_section():
    items = "".join(f'<li><a href="#{card}"><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{icon}</svg>'
                    f'<b>{when}</b><strong>{name}</strong><span>{text}</span><em>Facts, sources and my check</em></a></li>' for card, when, name, text, icon in YEAR)
    return ('<section class="wrap" id="h2027"><h2>What to watch in 2027</h2><p>Three real projects have a planned date in 2027. The plans belong to the companies and can move. '
            f'I am not part of them. Each case study has the sources and one check of a number.</p><ol class="y27">{items}</ol></section>')
