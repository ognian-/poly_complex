"""Versioned345 backend draft; this file does not change the active config."""
from autonomous_runtime import backend
from theory345_interfaces import engine, pins

CURRENT = {'atlas': 'atlas-deltas/theory345/atlas/manifest.json',
           'grammar': 'atlas-deltas/theory345/grammar-manifest.json',
           'coordinates': 'theory345-coordinate-delta.json',
           'registry': 'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch = backend(345, CURRENT, engine, pins)
