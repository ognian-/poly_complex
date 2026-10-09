"""Current actual-geometry backend; source and global comparisons stay guarded."""
from autonomous_runtime import backend
from theory351_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory351/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory351/grammar-manifest.json',
           'coordinates': 'theory351-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(351, CURRENT, engine, pins)
