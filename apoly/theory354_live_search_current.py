"""Current actual-geometry backend; source and global comparisons stay guarded."""
from autonomous_runtime import backend
from theory354_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory354/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory354/grammar-manifest.json',
           'coordinates': 'theory354-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(354, CURRENT, engine, pins)
