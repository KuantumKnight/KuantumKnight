"""Short serif section headings on the profile's ink background."""

from lib import (INK, SILVER, BLOOD, SERIF, esc, font_css, film_defs,
                 film_overlay, write_svg)

W, H = 860, 64


def heading(filename, title):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}">
  <defs>{film_defs(W, H, seed=7)}</defs>
  {font_css(serif=True, mono=())}
  <rect width="{W}" height="{H}" fill="{INK}"/>
  <rect x="32" y="19" width="2" height="26" fill="{BLOOD}"/>
  <text x="49" y="43" font-family="{SERIF}" font-size="32" fill="{SILVER}">{esc(title)}</text>
  {film_overlay(W, H, vignette=False)}
</svg>
'''
    write_svg(f"assets/{filename}", svg)


def build():
    heading("banner_work.svg", "Projects")
    heading("banner_telemetry.svg", "Activity")
    heading("banner_stack.svg", "Tech stack")
    heading("banner_contact.svg", "Contact")


if __name__ == "__main__":
    build()
