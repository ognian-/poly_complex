"""Current literal receiver routing; metadata contacts remain advisory."""
from autonomous_runtime import backend
from theory342_interfaces import engine, pins
CURRENT = {'atlas': 'atlas-deltas/theory342/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory342/grammar-manifest.json',
           'coordinates': 'theory342-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(342, CURRENT, engine, pins)
