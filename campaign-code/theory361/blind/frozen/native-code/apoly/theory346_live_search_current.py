"""Versioned native346 backend; current routing is published separately."""
from autonomous_runtime import backend
from theory346_interfaces import engine,pins
CURRENT={'atlas':'atlas-deltas/theory346/atlas/manifest.json',
         'grammar':'atlas-deltas/theory346/grammar-manifest.json',
         'coordinates':'theory346-coordinate-delta.json',
         'registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch=backend(346,CURRENT,engine,pins)
