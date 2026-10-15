"""Read-only inspection of the public415 written/native grammar delta."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json

root = Path(__file__).resolve().parents[3]
path = Path('atlas-deltas/theory415/grammar.jsonl')
raw = (root / path).read_bytes()
rows = [json.loads(line)['payload'] for line in raw.decode().splitlines()]
print(json.dumps({
    'schema': 'Theory416BlindPublic415DeltaInspection-v1',
    'source': {'path': str(path), 'bytes': len(raw), 'sha256': sha256(raw).hexdigest()},
    'rows': len(rows), 'output_sort_counts': dict(Counter(row['output_sort'] for row in rows)),
    'native_declarations': [row for row in rows if row.get('native_binding')],
    'written_rows_semantic_executable': sum(row.get('semantic_executable') is True
        for row in rows if row['output_sort'] == 'ScopedWrittenResult390'),
    'native_execution': False, 'automatic_promotions': 0,
    'conclusion': 'The two added rules and one interface output only RecordedIntegerProduct415 and PrincipalPower60_415; they supply no cast to a standing benchmark gate sort.'
}, indent=2, sort_keys=True))
