"""Pin only inputs used by the new campaign; no replay or source mutation."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def main():
    names = [
        'AGENTS.md', 'theory284-plan.md', 'benchmark-halo-protocol.md',
        'corpus-observatory.md', 'atlas-trajectory-synthesis-protocol.md',
        'mechanism-discovery-protocol.md', 'SETUP.md', 'theory283.md',
        'theory283-closure.json', 'theory283-hodge.md', 'theory283-solid.md',
        'theory283-spectral.md', 'theory283-mellin.md', 'theory283-ac.md',
        'theory283-search.md', 'search-current.json', 'search-manual.md',
        'atlas-deltas/theory283/atlas/manifest.json',
        'atlas-deltas/theory283/grammar-manifest.json',
        'theory283-coordinate-delta.json', 'halo-deltas/theory283/manifest.json',
        'benchmark-clients/manifest-v31.json',
        '../poly-assist/wave-38.md', '../poly-assist/wave-38-track6-cards.md',
        '../poly-assist/wave-38-track7-rollup.md', '../poly-assist/wave-37-erratum.md',
    ]
    pins = [{'path': p, 'sha256': hashlib.sha256((ROOT / p).read_bytes()).hexdigest()}
            for p in names]
    value = dict(schema='Theory284Baseline-v1', commit=subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        first_work=39249, authorized_campaigns=1, inherited_hard_obligations=15,
        mirror_read_only=True, automatic_promotions=0,
        fresh_agent_attempt='rejected: agent thread limit reached',
        blind_status='reused-thread pre-frontier sentinel; prior wave38 exposure disclosed',
        pins=pins)
    path = ROOT / 'theory284-baseline.json'
    if path.exists():
        raise RuntimeError('Frozen baseline already exists; append an addendum instead')
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'pins': len(pins), 'commit': value['commit']}))


if __name__ == '__main__':
    main()
