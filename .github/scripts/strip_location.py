"""Remove the location line (pin icon + text) from the profile-details card."""
import pathlib
import re
import sys

PIN_PATH = "M11.536 3.464"

for path in sys.argv[1:]:
    p = pathlib.Path(path)
    svg = p.read_text()
    icon = re.search(
        r'<g class="gpsc-item" style="--gpsc-i: (\d+);"><g [^>]*><path [^>]*d="' + re.escape(PIN_PATH) + r'[^"]*"></path></g></g>',
        svg,
    )
    if not icon:
        continue
    idx = icon.group(1)
    svg = svg.replace(icon.group(0), "")
    svg = re.sub(r'<text [^>]*--gpsc-i: ' + idx + r';[^>]*>[^<]*</text>', "", svg, count=1)
    p.write_text(svg)
