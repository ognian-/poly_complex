"""Theory333 current data and supplied local constructions."""
from autonomous_runtime import backend
from theory333_interfaces import engine,pins
CURRENT={'atlas':'atlas-deltas/theory333/atlas/manifest.json','grammar':'atlas-deltas/theory333/grammar-manifest.json','coordinates':'theory333-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch=backend(333,CURRENT,engine,pins)
