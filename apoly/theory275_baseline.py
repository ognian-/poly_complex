"""Freeze the first autonomous successor, without replaying old mathematics."""
from theory257_adjudication import ROOT, install, json_data, file_sha

paths = [
    'AGENTS.md', 'benchmark-halo-protocol.md', 'corpus-observatory.md',
    'atlas-trajectory-synthesis-protocol.md', 'mechanism-discovery-protocol.md',
    'theory275-plan.md', 'theory275-blind-halo.md', 'theory275-blind-halo.json',
    'theory274.md', 'theory274-closure.json', 'search-current.json',
    'search-manual.md', 'atlas-deltas/theory274/atlas/manifest.json',
    'atlas-deltas/theory274/grammar-manifest.json', 'theory274-coordinate-delta.json',
    'halo-deltas/theory274/manifest.json',
    'adjudication/theory267/operational-records-v1.jsonl.gz',
]

if __name__ == '__main__':
    install('theory275-baseline.json', json_data({
        'schema': 'Theory275Baseline-v1',
        'commit': 'ed4c5755048c9e8cfd70469de0dff74c7136ebdb',
        'sequence': {'ordinal': 1, 'authorized_campaigns': 4},
        'inherited_hard_obligations': 15, 'first_work': 38988,
        'automatic_promotions': 0, 'mirror_read_only': True,
        'pins': [{'path': p, 'sha256': file_sha(ROOT / p)} for p in paths],
    }))
