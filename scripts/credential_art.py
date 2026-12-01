"""Vector illustrations for the OQV credential."""

from base64 import b64encode
from functools import cache
from pathlib import Path

PORTRAIT_PATH = Path(__file__).resolve().parents[1] / "assets" / "portrait-dots.webp"

MONOGRAM = (
    ("01110", "11011", "10001", "10001", "10001", "11011", "01110"),
    ("01110", "11011", "10001", "10001", "10101", "11011", "01111"),
    ("10001", "10001", "10001", "10001", "01010", "01010", "00100"),
)


def monogram(x: float, y: float, step: float) -> str:
    """Draw OQV as circular cells that share the credential's portrait grid."""
    dots = []
    for letter, glyph in enumerate(MONOGRAM):
        for row, cells in enumerate(glyph):
            for column, cell in enumerate(cells):
                if cell == "0":
                    continue
                cx = (letter * 6 + column) * step
                cy = row * step
                tone = "mint" if (column + row) % 5 == 0 else "violet"
                seed = (letter * 71 + row * 37 + column * 113) % 197
                dx = (seed % 17 - 8) * step * 0.37
                dy = (seed % 13 + 4) * step * 0.31
                delay = (seed % 11) * 0.045
                dots.append(
                    f'<circle class="grain {tone}" cx="{cx:g}" cy="{cy:g}" r="{step * 0.37:g}" '
                    f'style="--dx:{dx:.2f}px;--dy:{dy:.2f}px;--delay:{delay:.3f}s"/>'
                )
    return f'<g class="monogram" transform="translate({x:g} {y:g})" aria-hidden="true">{"".join(dots)}</g>'


MOTION = """
  .grain { animation: scatter 12s var(--delay) infinite; }
  .portrait-light { animation: scan 12s infinite; }
  @keyframes scatter {
    0%, 57%, 95%, 100% { transform: none; opacity: 1; }
    73%, 77% { transform: translate(var(--dx), var(--dy)); opacity: .14; }
  }
  @keyframes scan {
    0%, 10% { transform: translateX(0); opacity: 0; }
    19% { opacity: .85; }
    34%, 100% { transform: translateX(340px); opacity: 0; }
  }
  @media (prefers-reduced-motion: reduce) {
    .grain, .portrait-light { animation: none; }
  }
"""


@cache
def portrait_data() -> str:
    """Embed the dot illustration so SVG image mode needs no other request."""
    return "data:image/webp;base64," + b64encode(PORTRAIT_PATH.read_bytes()).decode("ascii")


def portrait(x: int, y: int, width: int) -> str:
    height = width * 1.25
    return f"""<defs>
  <clipPath id="portrait-window"><rect x="{x}" y="{y}" width="{width}" height="{height:g}" rx="12"/></clipPath>
  <linearGradient id="portrait-sheen">
    <stop stop-color="#ffead7" stop-opacity="0"/>
    <stop offset=".52" stop-color="#ffead7" stop-opacity=".38"/>
    <stop offset="1" stop-color="#d1b4ff" stop-opacity="0"/>
  </linearGradient>
</defs>
<g clip-path="url(#portrait-window)">
  <image href="{portrait_data()}" x="{x}" y="{y}" width="{width}" height="{height:g}"/>
  <path class="portrait-light" opacity="0" d="M{x-148} {y}h78l-50 {height:g}h-78z" fill="url(#portrait-sheen)"/>
</g>
<rect x="{x}" y="{y}" width="{width}" height="{height:g}" rx="12" fill="none" stroke="var(--line)"/>"""
