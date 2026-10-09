"""Current actual-geometry backend; source and global comparisons stay guarded."""
from autonomous_runtime import backend
from theory349_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory349/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory349/grammar-manifest.json',
           'coordinates': 'theory349-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(349, CURRENT, engine, pins)
