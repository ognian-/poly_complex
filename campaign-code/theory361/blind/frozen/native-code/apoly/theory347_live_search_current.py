"""Six-lead native347 backend; source/global comparisons remain guarded."""
from autonomous_runtime import backend
from theory347_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory347/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory347/grammar-manifest.json',
           'coordinates': 'theory347-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(347, CURRENT, engine, pins)
