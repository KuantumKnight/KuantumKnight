"""Single row of silver tool marks, revealed from left to right."""

from lib import (INK, SILVER, SILVER_DIM, MONO, font_css, film_defs,
                 film_overlay, write_svg, reveal)
from logos import LOGOS

W, H = 860, 108
ICON = 32

# ordered as the stack flows: language → ml → models → serving → local
# runtime → backend → frontend → tooling → security
TECHS = [
    ("python", "python"), ("pytorch", "pytorch"),
    ("huggingface", "huggingface"), ("vllm", "vllm"), ("ollama", "ollama"),
    ("fastapi", "fastapi"), ("typescript", "typescript"), ("react", "react"),
    ("git", "git"), ("kali linux", "kalilinux"),
]


def item(i, cx, name, slug):
    s = ICON / 24.0
    top = 22
    body = (f'<g transform="translate({cx - ICON / 2:.1f},{top}) scale({s:.4f})">'
            f'<path d="{LOGOS[slug]}" fill="{SILVER}"/></g>'
            f'<text x="{cx}" y="{top + ICON + 25}" text-anchor="middle" font-family="{MONO}" '
            f'font-size="11" fill="{SILVER_DIM}">{name}</text>')
    return reveal(0.3 + i * 0.12, body, dur=0.8)


def build():
    step = (W - 48) / len(TECHS)
    items = "".join(item(i, 24 + step * (i + 0.5), n, s)
                    for i, (n, s) in enumerate(TECHS))
    names = ", ".join(n for n, _ in TECHS)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="tools: {names}">
  <defs>{film_defs(W, H, seed=43)}</defs>
  {font_css()}
  <rect width="{W}" height="{H}" fill="{INK}"/>
  {items}
  {film_overlay(W, H, vignette=False)}
</svg>
'''
    write_svg("assets/stack.svg", svg)


if __name__ == "__main__":
    build()
