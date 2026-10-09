"""Current data routing: explicitly supplied native inputs, no automatic casts."""
from autonomous_runtime import backend
from theory344_interfaces import engine,pins
CURRENT={'atlas':'atlas-deltas/theory344/atlas/manifest.json',
    'grammar':'atlas-deltas/theory344/grammar-manifest.json',
    'coordinates':'theory344-coordinate-delta.json',
    'registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}
AtlasObjectBoundSearch=backend(344,CURRENT,engine,pins)
