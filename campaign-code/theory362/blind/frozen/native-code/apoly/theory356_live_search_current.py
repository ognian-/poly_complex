"""Current actual-geometry backend; source and global comparisons stay guarded."""
from autonomous_runtime import backend
from theory356_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory356/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory356/grammar-manifest.json',
           'coordinates': 'theory356-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(356, CURRENT, engine, pins)
