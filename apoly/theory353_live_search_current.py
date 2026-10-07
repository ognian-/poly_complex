"""Current actual-geometry backend; source and global comparisons stay guarded."""
from autonomous_runtime import backend
from theory353_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory353/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory353/grammar-manifest.json',
           'coordinates': 'theory353-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(353, CURRENT, engine, pins)
