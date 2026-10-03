"""Read-only decoding of one inline data figure; does not execute TeX.

This is a visual reading aid, not reproduction of the reported experiment.
The hand-built axes/labels are not claimed to be a faithful TeX typesetting.
"""
import hashlib
import json
import re
from pathlib import Path

from PIL import Image, ImageDraw

source = Path('../poly-assist/sources/arxiv/2609.24605v1/source/main_arxiv_msom.tex')
raw = source.read_bytes()
assert hashlib.sha256(raw).hexdigest() == '517dada9ff59d4be9305e2b6e3443f0f0e1761d736173578a9e93e51a2c15bfe'
lines = raw.decode().splitlines()
num = r'[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?'
point = re.compile(r'\s*\((' + num + r'),(' + num + r')\)\s*')
panels = []
for i in range(5393 - 1, 25531):
    line = lines[i]
    if line.startswith(r'\begin{scope}'):
        panels.append({'start_line': i + 1, 'series': []})
    elif line.startswith(r'\clip '):
        values = re.findall(num, line)
        panels[-1]['bounds'] = list(map(float, values))
    elif 'plot coordinates {' in line and len(panels) and i + 1 < 25484:
        pts = []
        end = i + 1
        while not lines[end].startswith('}'):
            match = point.fullmatch(lines[end])
            assert match, (end + 1, lines[end])
            pts.append(tuple(map(float, match.groups())))
            end += 1
        rgb = re.search(r'red,(' + num + r');green,(' + num + r');blue,(' + num + r')', line)
        color = tuple(round(float(x) * 255) for x in rgb.groups())
        panels[-1]['series'].append({'start_line': i + 1, 'end_line': end + 1,
                                    'filled': line.startswith(r'\fill'),
                                    'color': color, 'points': pts})
assert len(panels) == 6
titles = ['Mean price', 'Mean price difference (ours - baseline)', 'Minimum price',
          'Maximum price', 'Cumulative sales', 'Cumulative revenue']
img = Image.new('RGB', (1240, 900), 'white')
draw = ImageDraw.Draw(img)
receipts = []
for index, (p, title) in enumerate(zip(panels, titles)):
    left = 65 + (index % 2) * 620
    top = 40 + (index // 2) * 290
    right, bottom = left + 510, top + 230
    x0, y0, x1, y1 = p['bounds']
    def xy(pt):
        x, y = pt
        return (left + (x - x0) / (x1 - x0) * 510,
                bottom - (y - y0) / (y1 - y0) * 230)
    draw.text((left, top - 24), title, fill='black')
    draw.rectangle((left, top, right, bottom), outline='black')
    for s in p['series']:
        points = [xy(pt) for pt in s['points']]
        if s['filled']:
            pastel = tuple(round(255 * .88 + c * .12) for c in s['color'])
            draw.polygon(points, fill=pastel)
        else:
            draw.line(points, fill=s['color'], width=2)
    draw.text((left, bottom + 4), f't=0..600; y=[{y0:.3g}, {y1:.3g}]', fill='black')
    receipts.append({'title': title, 'start_line': p['start_line'], 'bounds': p['bounds'],
                     'series': [{k: v for k, v in s.items() if k != 'points'} |
                                {'point_count': len(s['points']), 'first': s['points'][0],
                                 'last': s['points'][-1]} for s in p['series']]})
destination = Path('literature/september-2026/reviews/24605-inline-figure.png')
img.save(destination)
print(json.dumps({'source_sha256': hashlib.sha256(raw).hexdigest(),
                  'source_lines': [5393, 25531], 'panels': receipts,
                  'image': str(destination), 'image_sha256': hashlib.sha256(destination.read_bytes()).hexdigest(),
                  'limitations': ['Visual decoding, not TeX rendering or experimental reproduction.',
                                  'Numeric rows were parsed for inspection; not read individually as prose.']}, indent=2))
