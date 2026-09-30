"""Current supplied native routing; heuristic discovery remains advisory."""
from autonomous_runtime import backend
from theory340_interfaces import engine,pins
CURRENT={'atlas':'atlas-deltas/theory340/atlas/manifest.json','grammar':'atlas-deltas/theory340/grammar-manifest.json','coordinates':'theory340-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch=backend(340,CURRENT,engine,pins)
