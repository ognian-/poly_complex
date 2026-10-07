"""Current actual-geometry backend; source and global comparisons stay guarded."""
from autonomous_runtime import backend
from theory350_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory350/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory350/grammar-manifest.json',
           'coordinates': 'theory350-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(350, CURRENT, engine, pins)
