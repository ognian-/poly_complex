"""Current supplied native receivers; inherited proposal services stay advisory."""
from autonomous_runtime import backend
from theory337_interfaces import engine,pins
CURRENT={'atlas':'atlas-deltas/theory337/atlas/manifest.json','grammar':'atlas-deltas/theory337/grammar-manifest.json','coordinates':'theory337-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch=backend(337,CURRENT,engine,pins)
