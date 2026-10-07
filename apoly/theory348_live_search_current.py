"""Six-lead native348 backend; source/global comparisons remain guarded."""
from autonomous_runtime import backend
from theory348_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory348/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory348/grammar-manifest.json',
           'coordinates': 'theory348-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(348, CURRENT, engine, pins)
