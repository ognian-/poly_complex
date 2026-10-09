"""Current literal receiver routing with opt-in prospective discovery tools."""
from autonomous_runtime import backend
from theory343_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory343/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory343/grammar-manifest.json',
           'coordinates': 'theory343-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(343, CURRENT, engine, pins)
