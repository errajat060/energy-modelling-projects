"""The sign of the website: two people hold hands and form the H of hydrogen. Own drawing."""
from urllib.parse import quote

PEOPLE = ('<path d="M6 15a3 3 0 0 1 6 0v1h4v4h-4v4a3 3 0 0 1-6 0Z" fill="#fff"/><circle cx="9" cy="7" r="3.500" fill="#fff"/>'
          '<path d="M26 15a3 3 0 0 0-6 0v1h-4v4h4v4a3 3 0 0 0 6 0Z" fill="#FDBA74"/><circle cx="23" cy="7" r="3.500" fill="#FDBA74"/>').replace(".500", ".5")


def sign(corner=7, scale=1):
    """The app icon needs a full square with a smaller drawing, because phones cut the corners themselves."""
    move = "" if scale == 1 else f' transform="translate({16 - 16 * scale:.2f} {16 - 15.25 * scale:.2f}) scale({scale})"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="{corner}" fill="#0F766E"/><g{move}>{PEOPLE}</g></svg>'


ICON = "data:image/svg+xml," + quote(sign().replace('"', "'"), safe=" ='/:.,-")


def h2(size=30):
    """The same two people with a small 2, for light and dark pages. It stands next to the name."""
    people = ('<g class="hsa" fill="var(--h2a,#0F766E)"><path d="M6 15a3 3 0 0 1 6 0v9a3 3 0 0 1-6 0Z"/><circle class="hsh" cx="9" cy="7" r="3.5"/><path class="hsm" d="M9 16h7.2v4H9Z"/></g>'
              '<g class="hsb" fill="var(--h2b,#C2410C)"><path d="M26 15a3 3 0 0 0-6 0v9a3 3 0 0 0 6 0Z"/><circle class="hsh" cx="23" cy="7" r="3.5"/><path class="hsm" d="M23 16h-7.2v4H23Z"/></g>')
    return (f'<svg class="h2s" width="{size}" height="{size * 22 / 31:.0f}" viewBox="5 2.5 31 22" aria-hidden="true">{people}'
            '<path d="M29 18.3a2.5 2.5 0 1 1 4.5 1.5L29 24h5.5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>')
