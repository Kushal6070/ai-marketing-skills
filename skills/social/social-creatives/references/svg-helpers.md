# SVG Helpers

Python helpers for building and exporting visuals. Copy what you need into the generation script.

## Fonts and icons

```python
FONT = "'Helvetica Neue',Helvetica,Arial,sans-serif"  # replace with the Visual Brand font if set

def icon(x, y, color, label, fsize=15, rx=10):
    """44×44 coloured rounded square with a white label."""
    return (
        f'<rect x="{x}" y="{y}" width="44" height="44" rx="{rx}" fill="{color}"/>'
        f'<text x="{x+22}" y="{y+22}" text-anchor="middle" dominant-baseline="central" '
        f'font-family="{FONT}" font-size="{fsize}" font-weight="800" fill="#FFFFFF">{label}</text>'
    )

def icon_row(tools, cx, y, gap=14):
    """tools = list of (color, label). cx = horizontal centre of the row."""
    n = len(tools)
    total_w = n * 44 + (n - 1) * gap
    x0 = cx - total_w // 2
    return ''.join(icon(x0 + i * (44 + gap), y, c, l) for i, (c, l) in enumerate(tools))
```

### Example icon palette

Lettered squares stand in for logos. Extend the table with the tools your posts mention; pick each tool's recognisable brand colour.

| Tool | Colour | Label |
|---|---|---|
| LinkedIn | `#0077B5` | `in` |
| HubSpot | `#FF7A59` | `HS` |
| Salesforce | `#00A1E0` | `SF` |
| Slack | `#4A154B` | `Sl` |
| Notion | `#000000` | `N` |
| Google Sheets | `#0F9D58` | `GS` |
| Zapier | `#FF4F00` | `Z` |
| AI / LLM | `#B45309` | `AI` |

## Connectors

```python
CONNECTOR = "#F5A623"  # or the Visual Brand accent

def arrow_down(x, y1, y2, color=CONNECTOR):
    return (
        f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-9}" stroke="{color}" stroke-width="2.5"/>'
        f'<polygon points="{x-6},{y2-9} {x+6},{y2-9} {x},{y2}" fill="{color}"/>'
    )

def bracket(x_left, x_right, y, drop=18, color=CONNECTOR):
    """Horizontal bracket joining several cards above a single downward arrow."""
    mid = (x_left + x_right) // 2
    return (
        f'<line x1="{x_left}" y1="{y}" x2="{x_left}" y2="{y+drop}" stroke="{color}" stroke-width="2.5"/>'
        f'<line x1="{x_right}" y1="{y}" x2="{x_right}" y2="{y+drop}" stroke="{color}" stroke-width="2.5"/>'
        f'<line x1="{x_left}" y1="{y+drop}" x2="{x_right}" y2="{y+drop}" stroke="{color}" stroke-width="2.5"/>'
        + arrow_down(mid, y + drop, y + drop + 40, color)
    )
```

## Export SVG → JPEG

### Primary: Playwright (any OS)

```python
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image

def svg_to_jpeg(svg_path: str, jpeg_path: str, width: int, height: int) -> None:
    os.makedirs(os.path.dirname(jpeg_path) or ".", exist_ok=True)
    png_path = jpeg_path.rsplit(".", 1)[0] + ".png"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": height})
        page.goto(Path(svg_path).resolve().as_uri())
        page.screenshot(path=png_path, full_page=False)
        browser.close()
    Image.open(png_path).convert("RGB").save(jpeg_path, "JPEG", quality=95)
    os.remove(png_path)
```

### Fallback: cairosvg, then Inkscape

```python
import os, subprocess
from PIL import Image

def svg_to_jpeg_fallback(svg_path: str, jpeg_path: str, width: int = 1080) -> None:
    os.makedirs(os.path.dirname(jpeg_path) or ".", exist_ok=True)
    png_path = jpeg_path.rsplit(".", 1)[0] + ".png"
    try:
        import cairosvg  # pip install cairosvg (needs the Cairo system library)
        cairosvg.svg2png(url=svg_path, write_to=png_path, output_width=width)
    except (ImportError, OSError):
        subprocess.run(
            ["inkscape", svg_path, "--export-type=png",
             f"--export-filename={png_path}", f"--export-width={width}"],
            check=True, capture_output=True,
        )
    Image.open(png_path).convert("RGB").save(jpeg_path, "JPEG", quality=95)
    os.remove(png_path)
```
