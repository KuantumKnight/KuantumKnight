"""A faint reflection passes across the silver logos, leaving labels still."""

from lib import (INK, SILVER, SILVER_DIM, MONO, font_css, film_defs,
                 film_overlay, write_svg)
from logos import LOGOS

W, H = 860, 108
ICON = 32
TOP = 22

# ordered as the stack flows: language → ml → models → serving → local
# runtime → backend → frontend → tooling → security
TECHS = [
    ("python", "python"), ("pytorch", "pytorch"),
    ("huggingface", "huggingface"), ("vllm", "vllm"), ("ollama", "ollama"),
    ("fastapi", "fastapi"), ("typescript", "typescript"), ("react", "react"),
    ("git", "git"), ("kali linux", "kalilinux"),
]


def build():
    step = (W - 48) / len(TECHS)
    marks, labels = [], []
    for i, (name, slug) in enumerate(TECHS):
        cx = 24 + step * (i + .5)
        marks.append(f'<path transform="translate({cx - ICON / 2:.1f} {TOP}) scale({ICON / 24:.4f})" '
                     f'd="{LOGOS[slug]}"/>')
        labels.append(f'<text x="{cx:.1f}" y="{TOP + ICON + 25}">{name}</text>')
    names = ", ".join(n for n, _ in TECHS)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="tools: {names}">
  <defs>
    {film_defs(W, H, seed=43)}
    <clipPath id="marks">{''.join(marks)}</clipPath>
    <linearGradient id="reflection">
      <stop stop-color="{SILVER}" stop-opacity="0"/>
      <stop offset=".36" stop-color="{SILVER_DIM}" stop-opacity=".28"/>
      <stop offset=".58" stop-color="#fffef8" stop-opacity=".96"/>
      <stop offset="1" stop-color="#fffef8" stop-opacity="0"/>
    </linearGradient>
  </defs>
  {font_css()}
  <style>
    @media (prefers-reduced-motion: no-preference) {{
      #light {{animation: pass 10s infinite}}
    }}
    @keyframes pass {{
      0%,72% {{transform:translateX(-210px) skewX(-24deg);animation-timing-function:cubic-bezier(.28,.1,.72,.9)}}
      100% {{transform:translateX(900px) skewX(-24deg)}}
    }}
  </style>
  <rect width="{W}" height="{H}" fill="{INK}"/>
  <g clip-path="url(#marks)">
    <rect width="{W}" height="{H}" fill="{SILVER}"/>
    <rect id="light" width="206" height="{H}" fill="url(#reflection)" transform="translate(-210 0)"/>
  </g>
  <g text-anchor="middle" font-family="{MONO}" font-size="11" fill="{SILVER_DIM}">{''.join(labels)}</g>
  {film_overlay(W, H, vignette=False)}
</svg>
'''
    write_svg("assets/stack.svg", svg)


if __name__ == "__main__":
    build()
