"""Responsive SVG layouts for Omar's developer credential."""

from __future__ import annotations

from datetime import date
from xml.sax.saxutils import escape

from credential_art import MOTION, monogram, portrait


PALETTES = {
    "dark": {
        "surface": "#14101d",
        "fill": "#1e162a",
        "ink": "#fff5eb",
        "muted": "#c5b5d0",
        "line": "#463953",
        "violet": "#c6a2ff",
        "mint": "#a9e8c6",
        "peach": "#ffb993",
    },
    "light": {
        "surface": "#fcf6ee",
        "fill": "#f1e6f2",
        "ink": "#251833",
        "muted": "#654f72",
        "line": "#d7c3db",
        "violet": "#653ba3",
        "mint": "#256248",
        "peach": "#994528",
    },
}

STYLE = """
  text { fill:var(--ink); font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif; }
  .mono { font-family:ui-monospace,'SFMono-Regular',Consolas,'Liberation Mono',monospace; }
  .label { fill:var(--muted); font-size:11px; letter-spacing:.065em; }
  .name { font-weight:750; letter-spacing:-.035em; }
  .muted { fill:var(--muted); }
  .violet { fill:var(--violet); }
  .peach { fill:var(--peach); }
  .mint { fill:var(--mint); }
"""


def safe(value: object) -> str:
    return escape(str(value))


def frame(width: int, height: int, theme: str, config: dict, body: str) -> str:
    palette = ";".join(f"--{name}:{value}" for name, value in PALETTES[theme].items())
    description = f'{config["tagline"]}. La Paz, Bolivia. Portrait drawn in colored dots.'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{safe(config["name"].title())} — developer credential</title>
<desc id="desc">{safe(description)}</desc>
<style>:root{{{palette}}}{STYLE}{MOTION}</style>
<defs>
  <radialGradient id="surface-light" cx=".83" cy=".08" r=".93">
    <stop stop-color="var(--fill)"/>
    <stop offset="1" stop-color="var(--surface)"/>
  </radialGradient>
</defs>
<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="18" fill="url(#surface-light)" stroke="var(--line)" stroke-width="2"/>
{body}
</svg>
"""
