"""Render the profile banner from its SVG source to a GitHub-safe PNG.

GitHub does not render SVG <img> in READMEs, so the profile header points at
the PNG produced here. The SVG stays the editable source of truth.

    uv run --project ../tracezero --extra branding python scripts/make_assets.py

Outputs:
  assets/banner.png
"""

from __future__ import annotations

from pathlib import Path

import cairosvg

ROOT = Path(__file__).resolve().parent.parent
SVG = ROOT / "assets" / "banner.svg"
PNG = ROOT / "assets" / "banner.png"


def main() -> None:
    cairosvg.svg2png(
        url=str(SVG), write_to=str(PNG), output_width=1600, output_height=453
    )
    print(f"wrote {PNG.relative_to(ROOT)} (1600x453)")


if __name__ == "__main__":
    main()
