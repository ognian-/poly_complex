"""Current actual-geometry backend; source and global comparisons stay guarded."""
from autonomous_runtime import backend
from theory355_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory355/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory355/grammar-manifest.json',
           'coordinates': 'theory355-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(355, CURRENT, engine, pins)
