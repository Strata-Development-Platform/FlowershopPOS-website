"""Recreate responsive assets from the retained real-demo JPEG captures (Pillow)."""
from pathlib import Path
import json
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sizes = json.loads((ROOT/'site/optimized-screenshots.json').read_text())
for name in sizes:
    source = ROOT/f'dist/assets/demo/pos-demo-{name}.jpg'
    with Image.open(source) as image:
        for width in (640, 1280):
            if image.width < width:
                raise ValueError(f'{source.name} must be at least {width}px wide')
            result = image.resize((width, round(image.height*width/image.width)), Image.Resampling.LANCZOS)
            result.save(source.with_name(f'pos-demo-{name}-{width}.webp'), 'WEBP', quality=83, method=6)
print(f'Optimized {len(sizes)} original demo captures at two responsive sizes.')
