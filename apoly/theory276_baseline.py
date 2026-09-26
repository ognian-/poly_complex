"""Freeze the second autonomous successor; no historical proof replay."""
from theory257_adjudication import ROOT, install, json_data, file_sha

PATHS = [
    'AGENTS.md', 'benchmark-halo-protocol.md', 'corpus-observatory.md',
    'atlas-trajectory-synthesis-protocol.md', 'mechanism-discovery-protocol.md',
    'theory276-plan.md', 'theory276-blind-halo.md', 'theory276-blind-halo.json',
    'theory275.md', 'theory275-closure.json', 'search-current.json',
    'search-manual.md', 'atlas-deltas/theory275/atlas/manifest.json',
    'atlas-deltas/theory275/grammar-manifest.json', 'theory275-coordinate-delta.json',
    'halo-deltas/theory275/manifest.json', 'autonomous-campaigns-275-278.md',
    'adjudication/theory267/operational-records-v1.jsonl.gz',
]

if __name__ == '__main__':
    install('theory276-baseline.json', json_data({
        'schema': 'Theory276Baseline-v1',
        'commit': 'b093fb46ba89cd06bb84a5631753ab3dd94b5049',
        'sequence': {'ordinal': 2, 'authorized_campaigns': 4},
        'inherited_hard_obligations': 15, 'first_work': 39014,
        'automatic_promotions': 0, 'mirror_read_only': True,
        'pins': [{'path': p, 'sha256': file_sha(ROOT / p)} for p in PATHS],
    }))
