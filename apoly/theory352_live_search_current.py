"""Current actual-geometry backend; source and global comparisons stay guarded."""
from autonomous_runtime import backend
from theory352_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory352/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory352/grammar-manifest.json',
           'coordinates': 'theory352-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(352, CURRENT, engine, pins)
