"""Vector illustrations for the OQV credential."""

from base64 import b64encode
from functools import cache
from pathlib import Path
from random import Random

PORTRAIT_PATH = Path(__file__).resolve().parents[1] / "assets" / "portrait-dots.webp"

MONOGRAM = (
    ("01110", "11011", "10001", "10001", "10001", "11011", "01110"),
    ("01110", "11011", "10001", "10001", "10101", "11011", "01111"),
    ("10001", "10001", "10001", "10001", "01010", "01010", "00100"),
)


def monogram(x: float, y: float, step: float) -> str:
    """Fill each letter with fine grains moving along staggered curved paths."""
    rng = Random(67)
    pitch = step / 3
    streams = [[[], []] for _ in range(30)]
    for letter, glyph in enumerate(MONOGRAM):
        for row, cells in enumerate(glyph):
            for column, cell in enumerate(cells):
                if cell == "0":
                    continue
                for subrow in (-1, 0, 1):
                    for subcol in (-1, 0, 1):
                        cx = (letter * 6 + column) * step + (subcol + rng.uniform(-.17, .17)) * pitch
                        cy = row * step + (subrow + rng.uniform(-.17, .17)) * pitch
                        stream = streams[rng.randrange(len(streams))]
                        stream[int(rng.random() < .21)].append(f"M{cx:.2f},{cy:.2f}h.03")

    artwork = []
    for index, stream in enumerate(streams):
        dx = rng.uniform(-2.6, 2.6) * step
        dy = rng.uniform(-1.9, 2.25) * step
        drift = -dx * .42 + rng.uniform(-.75, .75) * step
        stroke = pitch * rng.uniform(.70, .87)
        paths = "".join(
            f'<path d="{"".join(points)}" stroke="var(--{color})"/>'
            for color, points in zip(("violet", "mint"), stream)
            if points
        )
        artwork.append(
            f'<g class="sand-stream" stroke-width="{stroke:.2f}" '
            f'style="--sand-x:{dx:.2f}px;--sand-y:{dy:.2f}px;'
            f'--sand-drift:{drift:.2f}px;--sand-delay:-{index * .033:.3f}s">{paths}</g>'
        )
    return (
        f'<g class="monogram" transform="translate({x:g} {y:g})" aria-hidden="true" '
        f'fill="none" stroke-linecap="round">{"".join(artwork)}</g>'
    )


MOTION = """
  .sand-stream { animation: gather-sand 16s var(--sand-delay) infinite; }
  @keyframes gather-sand {
    0%, 59%, 96%, 100% { transform: none; opacity: 1; }
    68% { transform: translate(var(--sand-drift), 5px); opacity: .78; }
    77% { transform: translate(var(--sand-x), var(--sand-y)); opacity: .54; }
    87% { transform: translate(calc(var(--sand-x) * .29), calc(var(--sand-y) * -.37)); opacity: .79; }
  }
  .portrait-scan { opacity: 0; animation: scan-down 16s linear infinite; }
  @keyframes scan-down {
    0%, 14% { transform: translateY(0); opacity: 0; }
    18%, 36% { opacity: 1; }
    40%, 100% { transform: translateY(var(--scan-travel)); opacity: 0; }
  }
  @media (prefers-reduced-motion: reduce) {
    .sand-stream, .portrait-scan { animation: none; }
  }
"""


@cache
def portrait_data() -> str:
    """Embed the textured portrait so SVG image mode needs no other request."""
    return "data:image/webp;base64," + b64encode(PORTRAIT_PATH.read_bytes()).decode("ascii")


def portrait(x: int, y: int, width: int) -> str:
    """Scan the portrait from top to bottom with a fading trail of shifted dots."""
    height = width * 1.25
    band = height * .21
    travel = height + band + 4
    band_rect = f'<rect x="{x}" y="{y-band-2:g}" width="{width}" height="{band:g}"'
    scan = f'class="portrait-scan" style="--scan-travel:{travel:g}px"'

    return f"""<defs>
  <clipPath id="portrait-window"><rect x="{x}" y="{y}" width="{width}" height="{height:g}" rx="12"/></clipPath>
  <image id="portrait-source" href="{portrait_data()}" x="{x}" y="{y}" width="{width}" height="{height:g}"/>
  <filter id="portrait-grain-offset" color-interpolation-filters="sRGB">
    <feTurbulence type="fractalNoise" baseFrequency=".41 .49" numOctaves="2" seed="67" result="grain"/>
    <feDisplacementMap in="SourceGraphic" in2="grain" scale="{width * .017:g}" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
  <linearGradient id="portrait-offset-fade" x2="0" y2="1">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset=".45" stop-color="#fff" stop-opacity=".30"/>
    <stop offset=".74" stop-color="#fff" stop-opacity=".74"/>
    <stop offset=".90" stop-color="#fff" stop-opacity=".92"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="portrait-scan-light" x2="0" y2="1">
    <stop offset="0" stop-color="#74efcf" stop-opacity="0"/>
    <stop offset=".40" stop-color="#74efcf" stop-opacity=".10"/>
    <stop offset=".75" stop-color="#a1f8df" stop-opacity=".22"/>
    <stop offset=".92" stop-color="#d1fff1" stop-opacity=".35"/>
    <stop offset="1" stop-color="#d1fff1" stop-opacity="0"/>
  </linearGradient>
  <mask id="portrait-offset-band" maskUnits="userSpaceOnUse" x="{x}" y="{y}" width="{width}" height="{height:g}">
    <g {scan}>{band_rect} fill="url(#portrait-offset-fade)"/></g>
  </mask>
</defs>
<g clip-path="url(#portrait-window)">
  <use href="#portrait-source"/>
  <g mask="url(#portrait-offset-band)" aria-hidden="true">
    <use href="#portrait-source" filter="url(#portrait-grain-offset)"/>
  </g>
  <g {scan} aria-hidden="true">{band_rect} fill="url(#portrait-scan-light)"/></g>
</g>
<rect x="{x}" y="{y}" width="{width}" height="{height:g}" rx="12" fill="none" stroke="var(--line)"/>"""
