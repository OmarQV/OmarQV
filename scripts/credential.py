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
    description = f'{config["tagline"]}. La Paz, Bolivia. Portrait with a fine dotted texture.'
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


def stats(data: dict, config: dict, left: int, top: int, width: int) -> str:
    entries = (
        ("Public repos", data["public_repos"]),
        ("Followers", data["followers"]),
        ("Hackathons", config["hackathons"]),
        ("First places", config["first_places"]),
    )
    cells = []
    for index, (label, value) in enumerate(entries):
        x = left + index * width / len(entries)
        cells.append(
            f'<text class="mono mint" x="{x:g}" y="{top}" font-size="23" font-weight="700">{safe(value)}</text>'
            f'<text class="mono label" x="{x:g}" y="{top+20}">{label}</text>'
        )
    return "".join(cells)


def render_desktop(theme: str, data: dict, config: dict, user: str, today: date) -> str:
    rows = dict(config["rows"])
    role, base, track, method = (safe(rows[key]) for key in ("ROLE", "BASE", "TRACK", "METHOD"))
    width = 880
    body = f"""
<text class="mono label" x="26" y="34">DEVELOPER CREDENTIAL</text>
<text class="mono violet" x="854" y="34" text-anchor="end" font-size="13">@{safe(user)}</text>
<path d="M26 48H854M26 316H854M237 244H854" fill="none" stroke="var(--line)"/>
{portrait(26, 66, 184)}
<text class="mono peach" x="237" y="88" font-size="13">{role}</text>
<text class="name" x="235" y="133" font-size="45">{safe(config["name"].title())}</text>
<text class="mono violet" x="238" y="162" font-size="13">{safe(config["tagline"])}</text>
<text x="237" y="193" font-size="16">{base}<tspan class="muted"> · {track}</tspan></text>
<text class="mono muted" x="238" y="222" font-size="12">{method}</text>
<rect x="726" y="79" width="128" height="69" rx="10" fill="var(--fill)" stroke="var(--line)"/>
{monogram(743, 95, 5.8)}
{stats(data, config, 238, 275, 620)}
<circle class="mint" cx="31" cy="340" r="3.5"/>
<text class="mono muted" x="43" y="344" font-size="12"><tspan class="mint">{safe(config["status"])}</tspan> · {safe(config["current_focus"])}</text>
<text class="mono label" x="854" y="344" text-anchor="end">{safe(config["credential_id"])} / {today.isoformat()}</text>
"""
    return frame(width, 364, theme, config, body)


def render_mobile(theme: str, data: dict, config: dict, user: str, today: date) -> str:
    rows = dict(config["rows"])
    role, base, track, method = (safe(rows[key]) for key in ("ROLE", "BASE", "TRACK", "METHOD"))
    names = config["name"].title().split()
    first_line = safe(" ".join(names[:-1] or names))
    last_line = safe(names[-1]) if len(names) > 1 else ""
    body = f"""
<text class="mono label" x="22" y="32">DEVELOPER CREDENTIAL</text>
<text class="mono violet" x="398" y="32" text-anchor="end" font-size="12">@{safe(user)}</text>
<path d="M22 46H398M22 259H398M22 348H398M22 427H398" fill="none" stroke="var(--line)"/>
{portrait(22, 62, 144)}
<text class="mono peach" x="185" y="83" font-size="11">{role}</text>
<text class="name" x="184" y="123" font-size="31">{first_line}</text>
<text class="name" x="184" y="156" font-size="31">{last_line}</text>
<text x="185" y="180" font-size="14">{base}</text>
{monogram(188, 203, 5.5)}
<text class="mono violet" x="22" y="283" font-size="12">{safe(config["tagline"])}</text>
<text x="22" y="308" font-size="14">{track}</text>
<text class="mono muted" x="22" y="331" font-size="12">{method}</text>
{stats(data, config, 22, 379, 384)}
<circle class="mint" cx="26" cy="451" r="3"/>
<text class="mono muted" x="36" y="455" font-size="11"><tspan class="mint">{safe(config["status"])}</tspan> · {safe(config["current_focus"])}</text>
<text class="mono label" x="398" y="455" text-anchor="end">{safe(config["credential_id"])}</text>
<text class="mono label" x="398" y="472" text-anchor="end">{today.isoformat()}</text>
"""
    return frame(420, 487, theme, config, body)
