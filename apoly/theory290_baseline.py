"""Freeze necessary Theory290 inputs without re-running unchanged mathematics."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]

def main():
    paths = ['AGENTS.md', 'SETUP.md', 'theory290-plan.md',
             'benchmark-halo-protocol.md', 'corpus-observatory.md',
             'atlas-trajectory-synthesis-protocol.md', 'mechanism-discovery-protocol.md',
             'search-current.json', 'search-manual.md', 'theory289.md',
             'theory289-closure.json', 'theory289-successor-seed.md',
             'theory289-hodge.md', 'theory289-solid.md', 'theory289-search.md',
             'theory289-spectral.md', 'theory289-mellin.md', 'theory289-ac.md',
             'theory261-hodge-reopening.md', 'theory284-hodge.md',
             'theory224-etp-regression.json', 'theory173-k7-smith-panel.json',
             'atlas-deltas/theory289/atlas/manifest.json',
             'atlas-deltas/theory289/grammar-manifest.json',
             'theory289-coordinate-delta.json', 'halo-deltas/theory289/manifest.json',
             'benchmark-clients/manifest-v31.json']
    works = [int(p.stem[5:]) for p in ROOT.glob('work-*.md') if p.stem[5:].isdigit()]
    data = {'schema': 'Theory290Baseline-v1', 'authorized_campaigns': 1,
            'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
            'first_work': max(works)+1, 'automatic_promotions': 0,
            'inherited_hard_obligations': 15,
            'pins': [{'path': p, 'sha256': sha256((ROOT/p).read_bytes()).hexdigest()} for p in paths]}
    target = ROOT/'theory290-baseline.json'
    assert not target.exists()
    target.write_text(json.dumps(data, indent=2, sort_keys=True)+'\n')
    print(data['commit'], data['first_work'], len(paths))

if __name__ == '__main__':
    main()
