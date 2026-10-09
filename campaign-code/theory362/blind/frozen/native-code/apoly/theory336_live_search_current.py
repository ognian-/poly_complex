"""Current supplied native receivers; inherited proposal services stay advisory."""
from autonomous_runtime import backend
from theory336_interfaces import engine,pins
CURRENT={'atlas':'atlas-deltas/theory336/atlas/manifest.json','grammar':'atlas-deltas/theory336/grammar-manifest.json','coordinates':'theory336-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch=backend(336,CURRENT,engine,pins)
