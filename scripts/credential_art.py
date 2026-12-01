"""Vector illustrations for the OQV credential."""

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
                dots.append(
                    f'<circle class="grain {tone}" cx="{cx:g}" cy="{cy:g}" r="{step * 0.37:g}"/>'
                )
    return f'<g class="monogram" transform="translate({x:g} {y:g})" aria-hidden="true">{"".join(dots)}</g>'
