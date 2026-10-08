"""Current strict-literal routing; inherited discovery services stay advisory."""
from autonomous_runtime import backend
from theory339_interfaces import engine,pins
CURRENT={'atlas':'atlas-deltas/theory339/atlas/manifest.json','grammar':'atlas-deltas/theory339/grammar-manifest.json','coordinates':'theory339-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch=backend(339,CURRENT,engine,pins)
