"""Current supplied native receivers; inherited advisory services retained."""
from autonomous_runtime import backend
from theory334_interfaces import engine,pins
CURRENT={'atlas':'atlas-deltas/theory334/atlas/manifest.json','grammar':'atlas-deltas/theory334/grammar-manifest.json','coordinates':'theory334-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch=backend(334,CURRENT,engine,pins)
