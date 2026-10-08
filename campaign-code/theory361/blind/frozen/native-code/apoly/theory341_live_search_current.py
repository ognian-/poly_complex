"""Current supplied native routing; proposed source contacts remain advisory."""
from autonomous_runtime import backend
from theory341_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory341/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory341/grammar-manifest.json',
           'coordinates': 'theory341-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(341, CURRENT, engine, pins)
