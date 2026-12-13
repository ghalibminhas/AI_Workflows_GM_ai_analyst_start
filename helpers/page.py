"""Make a brief's HTML page self-contained for publishing.

Published pages may only load images from data: URIs, so a chart linked as
charts/<name>.png shows as a broken image. embed_charts swaps each such link
for the PNG itself, base64-encoded.

Usage from the repo root:
    poetry run python helpers/page.py outputs/<run>
"""

import base64
import re
import sys
from pathlib import Path


def embed_charts(run_folder: str | Path) -> int:
    """Rewrite <run_folder>/page/index.html with every charts/*.png embedded; return how many."""
    run = Path(run_folder)
    page = run / "page" / "index.html"
    html = page.read_text(encoding="utf-8")

    def embed(match: re.Match) -> str:
        data = base64.b64encode((run / "charts" / match.group(1)).read_bytes()).decode("ascii")
        return f'src="data:image/png;base64,{data}"'

    html, count = re.subn(r'src="charts/([^"]+\.png)"', embed, html)
    page.write_text(html, encoding="utf-8")
    return count


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python helpers/page.py <run folder>")
    n = embed_charts(sys.argv[1])
    print(f"Embedded {n} charts into {Path(sys.argv[1]) / 'page' / 'index.html'}.")
