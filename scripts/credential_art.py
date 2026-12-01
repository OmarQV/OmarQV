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
  .portrait-still { animation: hold-portrait 16s infinite; }
  .portrait-mosaic { opacity: 0; animation: reveal-mosaic 16s infinite; }
  .portrait-tile { animation: shift-tile 16s var(--tile-delay) infinite; }
  @keyframes hold-portrait {
    0%, 29%, 59%, 100% { opacity: 1; }
    32%, 56% { opacity: 0; }
  }
  @keyframes reveal-mosaic {
    0%, 29%, 59%, 100% { opacity: 0; }
    32%, 56% { opacity: 1; }
  }
  @keyframes shift-tile {
    0%, 32%, 57%, 100% { transform: none; opacity: 1; }
    42%, 46% { transform: translate(var(--tile-x), var(--tile-y)); opacity: var(--tile-opacity); }
    51% { transform: translate(calc(var(--tile-x) * -.14), 0); opacity: .94; }
  }
  @media (prefers-reduced-motion: reduce) {
    .sand-stream, .portrait-still, .portrait-mosaic, .portrait-tile { animation: none; }
  }
"""


@cache
def portrait_data() -> str:
    """Embed the textured portrait so SVG image mode needs no other request."""
    return "data:image/webp;base64," + b64encode(PORTRAIT_PATH.read_bytes()).decode("ascii")


def portrait(x: int, y: int, width: int) -> str:
    """Animate a clipped mosaic while the original portrait stays the still frame."""
    height = width * 1.25
    columns, rows = 8, 10
    cell = width / columns
    rng = Random(82)
    clips = []
    tiles = []
    for row in range(rows):
        for column in range(columns):
            index = row * columns + column
            tile_x = x + column * cell
            tile_y = y + row * cell
            dx = rng.uniform(-1.48, 1.48) * cell
            dy = rng.uniform(-1.05, 1.05) * cell
            opacity = rng.uniform(.5, .92)
            delay = (row + rng.random() * 2) * .043
            clips.append(
                f'<clipPath id="portrait-tile-{index}"><rect x="{tile_x:g}" y="{tile_y:g}" '
                f'width="{cell + .25:g}" height="{cell + .25:g}"/></clipPath>'
            )
            tiles.append(
                f'<g class="portrait-tile" style="--tile-x:{dx:.2f}px;--tile-y:{dy:.2f}px;'
                f'--tile-opacity:{opacity:.2f};--tile-delay:-{delay:.3f}s">'
                f'<use href="#portrait-source" clip-path="url(#portrait-tile-{index})"/></g>'
            )

    return f"""<defs>
  <clipPath id="portrait-window"><rect x="{x}" y="{y}" width="{width}" height="{height:g}" rx="12"/></clipPath>
  <image id="portrait-source" href="{portrait_data()}" x="{x}" y="{y}" width="{width}" height="{height:g}"/>
  {"".join(clips)}
</defs>
<g clip-path="url(#portrait-window)">
  <rect x="{x}" y="{y}" width="{width}" height="{height:g}" fill="var(--surface)"/>
  <use class="portrait-still" href="#portrait-source"/>
  <g class="portrait-mosaic" aria-hidden="true">{"".join(tiles)}</g>
</g>
<rect x="{x}" y="{y}" width="{width}" height="{height:g}" rx="12" fill="none" stroke="var(--line)"/>"""
