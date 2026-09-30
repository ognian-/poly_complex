"""Current supplied native receivers; inherited advisory services retained."""
from autonomous_runtime import backend
from theory335_interfaces import engine,pins
CURRENT={'atlas':'atlas-deltas/theory335/atlas/manifest.json','grammar':'atlas-deltas/theory335/grammar-manifest.json','coordinates':'theory335-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch=backend(335,CURRENT,engine,pins)
