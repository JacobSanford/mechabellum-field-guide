"""Original tech pictograms, drawn for this project on a 24-unit grid.

Every icon is one shared frame (a square with the top-right corner cut), one glyph
drawn inside it and, for some techs, a badge in the bottom-left corner. The shapes
echo the motifs players see in the game's tech screen (a ruler for range, chevrons
for elite, a gear for production) but are drawn from scratch: nothing here is
traced or copied from game files.

Glyph strokes use currentColor, so one icon prints black on paper and takes the
text colour on screen. Pages carry the sprite inline (see sprite()), which works
from file:// and in headless Chrome's PDF printing.
"""

from __future__ import annotations

from markupsafe import Markup

FRAME = '<path d="M2.5 2.5H17.5L21.5 6.5V21.5H2.5Z"/>'

# Glyphs sit inside roughly 6..18 on both axes. Paths are stroked; elements with
# class "f" are filled instead (sprite() turns the class into an inline style, which
# survives the copy a <use> element makes).
GLYPHS: dict[str, str] = {
    # reach and movement
    "range": '<path d="M6 10H18M8.5 7.5L6 10L8.5 12.5M15.5 7.5L18 10L15.5 12.5"/>'
    '<path d="M6 17.5H18M6 15.5V17.5M10 16.5V17.5M14 16.5V17.5M18 15.5V17.5"/>',
    "jump": '<path d="M6 18C7 10 14 9 17 14"/><path d="M14 14.5L17 14L17.5 11"/>',
    "transform": '<path d="M6 9H16M13 6L16 9L13 12"/><path d="M18 15H8M11 12L8 15L11 18"/>',
    "spread": '<circle cx="8" cy="8" r="1.6" class="f"/><circle cx="16" cy="8" r="1.6" class="f"/>'
    '<circle cx="8" cy="16" r="1.6" class="f"/><circle cx="16" cy="16" r="1.6" class="f"/>',
    "burrow": '<path d="M5 9H19"/><path d="M7.5 11C8 18 16 18 16.5 11"/><path d="M14 12.5L16.5 10.5L18.5 13"/>',
    "kinetic": '<circle cx="14.5" cy="12" r="3.8"/><path d="M5 9H9M4.5 12H8.5M5 15H9"/>',
    "rage": '<path d="M6 16.5A6 6 0 0 1 18 16.5"/><path d="M12 16.5L15.5 10.5"/>'
    '<circle cx="12" cy="16.5" r="1.3" class="f"/>',
    # damage
    "fire": '<path d="M12 19C8.7 19 7 16.8 7 14.3C7 11.8 8.6 10.6 9.4 8.6C10.2 10.2 11 10.6 11.6 10.4C11.4 8.6 12.3 6.6 14 5.2C14.3 8 17 10.4 17 14.3C17 16.8 15.3 19 12 19Z"/>',
    "fire-up": '<g transform="translate(-3 1) scale(.92)"><path d="M12 19C8.7 19 7 16.8 7 14.3C7 11.8 8.6 10.6 9.4 8.6C10.2 10.2 11 10.6 11.6 10.4C11.4 8.6 12.3 6.6 14 5.2C14.3 8 17 10.4 17 14.3C17 16.8 15.3 19 12 19Z"/></g>'
    '<path d="M17.5 17V7M15 9.5L17.5 7L20 9.5"/>',
    "fire-bomb": '<circle cx="10" cy="14" r="4.2"/><path d="M13 11L15.5 8.5"/>'
    '<path d="M16 5.5L16.8 7.2L18.5 8L16.8 8.8L16 10.5L15.2 8.8L13.5 8L15.2 7.2Z" class="f"/>',
    "napalm": '<g transform="translate(1.8 -0.6) scale(.85)"><path d="M12 19C8.7 19 7 16.8 7 14.3C7 11.8 8.6 10.6 9.4 8.6C10.2 10.2 11 10.6 11.6 10.4C11.4 8.6 12.3 6.6 14 5.2C14.3 8 17 10.4 17 14.3C17 16.8 15.3 19 12 19Z"/></g>'
    '<path d="M5 19H19"/>',
    "oil": '<path d="M12 5.5C12 5.5 7 11.5 7 14.3A5 5 0 0 0 17 14.3C17 11.5 12 5.5 12 5.5Z"/>'
    '<path d="M9.8 14.5A2.2 2.2 0 0 0 12 16.7"/>',
    "acid": '<path d="M10 6.5C10 6.5 6 11.3 6 13.6A4 4 0 0 0 14 13.6C14 11.3 10 6.5 10 6.5Z"/>'
    '<circle cx="16.5" cy="8.5" r="1.5"/><circle cx="17" cy="14.5" r="1.1" class="f"/>',
    "pierce": '<path d="M5 10.5H13L16.5 12L13 13.5H5Z" class="f"/><path d="M11 6C13.4 9 13.4 15 11 18"/>'
    '<path d="M16 6.5C18 9.5 18 14.5 16 17.5"/>',
    "doubleshot": '<path d="M6 8.5H16M13 6L16 8.5L13 11"/><path d="M6 15.5H16M13 13L16 15.5L13 18"/>',
    "reload": '<path d="M17 12A5 5 0 1 1 15.5 8.5"/><path d="M16 5V9H12"/>',
    "overload": '<path d="M6 7L10.5 12L6 17"/><path d="M11 7L15.5 12L11 17"/><path d="M18 7V17"/>',
    "charged": '<path d="M6 8.5H16V15.5H6Z"/><path d="M16 10.5H18V13.5H16"/>'
    '<path d="M8 10.5H12V13.5H8Z" class="f"/>',
    "explosive": '<path d="M12 5L13.5 9.5L18 8L15 12L18 16L13.5 14.5L12 19L10.5 14.5L6 16L9 12L6 8'
    'L10.5 9.5Z"/>',
    "lob": '<path d="M5 18C6.5 10 12.5 7.5 16 11"/><circle cx="16.5" cy="14.5" r="2.4" class="f"/>',
    "cull": '<circle cx="12" cy="12" r="6"/><path d="M9.5 9.5L14.5 14.5M14.5 9.5L9.5 14.5"/>',
    "drill": '<path d="M5.5 8.5H11L18 12L11 15.5H5.5Z"/><path d="M8 8.5L9.5 15.5M11 8.5L12.5 15"/>',
    "shockwave": '<circle cx="7" cy="12" r="1.6" class="f"/><path d="M10 8.5A5 5 0 0 1 10 15.5"/>'
    '<path d="M13.5 6A8.5 8.5 0 0 1 13.5 18"/>',
    "solid-shot": '<circle cx="14" cy="12" r="4" class="f"/><path d="M5 12H8.5M6 9H9M6 15H9"/>',
    "punch": '<path d="M5 12H12"/><path d="M12 8V16L18 12Z" class="f"/>',
    "counter": '<path d="M17 9H8M10.5 6.5L8 9L10.5 11.5"/><path d="M7 15H16M13.5 12.5L16 15L13.5 17.5"/>',
    # missiles and guns
    "missile": '<path d="M12 5L15 9V15.5H9V9Z"/><path d="M9 15.5L7 18.5M15 15.5L17 18.5M12 15.5V19"/>',
    "missile-heavy": '<path d="M12 5L15.5 9V15.5H8.5V9Z" class="f"/><path d="M8.5 15.5L6.5 18.5M15.5 15.5L17.5 18.5"/>',
    "volley": '<path d="M6 18L13 11M12 11H13V12"/><path d="M10 18.5L17 11.5M16 11.5H17V12.5"/>'
    '<path d="M5.5 13.5L12.5 6.5M11.5 6.5H12.5V7.5"/>',
    "artillery": '<path d="M5 18.5H19"/><path d="M7.5 18.5V14.5H14V18.5"/><path d="M11 14.5L17.5 7.5"/>',
    "intercept": '<circle cx="12" cy="12" r="6"/><path d="M7.8 16.2L16.2 7.8"/>',
    "anti-air": '<path d="M12 19V10M9 13L12 10L15 13"/><path d="M6 8C9 4.6 15 4.6 18 8"/>',
    "air": '<path d="M12 5V19"/><path d="M5.5 13L12 9.5L18.5 13"/><path d="M9.5 18.5L12 17L14.5 18.5"/>',
    "ground": '<path d="M5 18H19"/><path d="M7.5 15L12 9L16.5 15"/>',
    "reticle": '<circle cx="12" cy="12" r="5"/><path d="M12 5V8.5M12 15.5V19M5 12H8.5M15.5 12H19"/>',
    "sweep": '<path d="M12 5V19"/><path d="M8 7.5V16.5M16 7.5V16.5"/>',
    "beam-split": '<path d="M5 12H11"/><path d="M11 12L18 6.5M11 12H18M11 12L18 17.5"/>',
    "disintegrate": '<path d="M12 6A6 6 0 0 1 18 12"/><path d="M12 18A6 6 0 0 1 6 12"/>'
    '<path d="M15.5 16.5H17.5V18.5H15.5Z" class="f"/><path d="M6.5 5.5H8.5V7.5H6.5Z" class="f"/>',
    "emp": '<path d="M13.5 5L8 13H12L10.5 19L16 11H12Z"/>',
    "emp-cloud": '<path d="M8 16H16.5A3 3 0 0 0 16 10A4.2 4.2 0 0 0 8 10.5A2.8 2.8 0 0 0 8 16Z"/>'
    '<path d="M12.5 13L11 17.5L13.5 16.5L12.5 20" />',
    "control": '<path d="M12 19V12"/><circle cx="12" cy="11" r="1.4" class="f"/>'
    '<path d="M8.6 8.4A4.8 4.8 0 0 1 15.4 8.4"/><path d="M6.2 6A8.2 8.2 0 0 1 17.8 6"/>',
    "degenerate": '<circle cx="12" cy="12" r="6"/><path d="M12 8.5V15.5M9.5 13L12 15.5L14.5 13"/>',
    # protection and sustain
    "armor": '<path d="M7 7.5L12 5.5L17 7.5V12.5C17 15.5 14.6 17.4 12 18.5C9.4 17.4 7 15.5 7 12.5Z"/>'
    '<path d="M9.5 10.5L12 9.5L14.5 10.5"/>',
    "shield": '<path d="M12 5.5L17.5 8.7V15.3L12 18.5L6.5 15.3V8.7Z"/>',
    "barrier": '<path d="M5 17.5A7 7 0 0 1 19 17.5"/><path d="M4 17.5H20"/>'
    '<circle cx="12" cy="15.5" r="1.4" class="f"/>',
    "photon": '<circle cx="12" cy="12" r="2.6" class="f"/><circle cx="12" cy="12" r="6"/>',
    "absorb": '<path d="M12 9.5V14.5M9.5 12H14.5"/><path d="M5.5 5.5L8.5 8.5M18.5 5.5L15.5 8.5'
    'M5.5 18.5L8.5 15.5M18.5 18.5L15.5 15.5"/>',
    "repair": '<path d="M12 6.5V17.5M6.5 12H17.5"/>',
    "recycle": '<path d="M7 10.5A5.5 5.5 0 0 1 16.5 8"/><path d="M17 13.5A5.5 5.5 0 0 1 7.5 16"/>'
    '<path d="M16.5 5V8H13.5M7.5 19V16H10.5"/>',
    "share": '<circle cx="8" cy="8" r="2"/><circle cx="16" cy="8" r="2"/><circle cx="12" cy="16" r="2"/>'
    '<path d="M10 8H14M9 9.8L11 14.2M15 9.8L13 14.2"/>',
    "target-lock": '<path d="M6 9V6H9M15 6H18V9M18 15V18H15M9 18H6V15"/>'
    '<circle cx="12" cy="12" r="1.8" class="f"/>',
    "aura": '<circle cx="12" cy="12" r="6.5"/><path d="M12 15V9M9.5 11.5L12 9L14.5 11.5"/>',
    "grid": '<path d="M6 6H18V18H6Z"/><path d="M12 6V18M6 12H18"/>',
    "xp": '<path d="M7 12L12 7L17 12"/><path d="M7 17.5L12 12.5L17 17.5"/>',
    "cloak": '<path d="M5 12C7.5 8 16.5 8 19 12C16.5 16 7.5 16 5 12Z"/><path d="M7 18L17 6"/>',
    # units made by techs
    "summon": '<path d="M5.5 9.5H13.5V17.5H5.5Z"/><path d="M16 5.5V11.5M13 8.5H19"/>',
    "replicate": '<path d="M5.5 10H13V17.5H5.5Z"/><path d="M10 6.5H17.5V14H13"/>',
    "split": '<circle cx="8.5" cy="12" r="3"/><path d="M12 12H14"/>'
    '<circle cx="17" cy="7.5" r="1.5" class="f"/><circle cx="17" cy="12" r="1.5" class="f"/>'
    '<circle cx="17" cy="16.5" r="1.5" class="f"/>',
    "twin": '<path d="M9 6L13 10L9 14L5 10Z"/><path d="M15 10L19 14L15 18L11 14Z" class="f"/>',
}

BADGES: dict[str, str] = {
    "elite": '<path d="M4 19.5L6.5 17L9 19.5"/><path d="M4 16L6.5 13.5L9 16"/>',
    "production": '<circle cx="7" cy="17" r="2.2"/>'
    '<path d="M7 13.6V14.6M7 19.4V20.4M3.6 17H4.6M9.4 17H10.4"/>',
}

FILLED = 'style="fill:currentColor;stroke:none"'

STYLE = "fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round"


def sprite() -> Markup:
    """One hidden <svg> holding every glyph, badge and the frame as <symbol>s."""
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" class="tech-sprite" aria-hidden="true" '
        'style="position:absolute;width:0;height:0;overflow:hidden">',
        f'<symbol id="ti-frame" viewBox="0 0 24 24" style="{STYLE};stroke-width:1.2">'
        f"{FRAME}</symbol>",
    ]
    for key, body in GLYPHS.items():
        body = body.replace('class="f"', FILLED)
        parts.append(f'<symbol id="ti-g-{key}" viewBox="0 0 24 24" style="{STYLE}">{body}</symbol>')
    for key, body in BADGES.items():
        parts.append(
            f'<symbol id="ti-b-{key}" viewBox="0 0 24 24" style="{STYLE};stroke-width:1.4">'
            f"{body}</symbol>"
        )
    parts.append("</svg>")
    return Markup("".join(parts))


def icon(tech: dict | None) -> Markup:
    """The <svg> for one tech record: frame, glyph and optional badge."""
    if not tech or "icon" not in tech:
        return Markup("")
    glyph = tech["icon"]["glyph"]
    badge = tech["icon"].get("badge")
    if badge:
        # shrink the glyph towards the top right so the badge has its own corner
        uses = (
            '<use href="#ti-frame"/>'
            f'<use href="#ti-g-{glyph}" x="4" y="0" width="19" height="19"/>'
            f'<use href="#ti-b-{badge}"/>'
        )
    else:
        uses = f'<use href="#ti-frame"/><use href="#ti-g-{glyph}"/>'
    return Markup(
        f'<svg class="ti" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{uses}</svg>'
    )
