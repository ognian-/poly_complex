"""Pin the inputs actually used by Theory286, without replaying old results."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]

def main():
    names = ['AGENTS.md', 'theory286-plan.md', 'SETUP.md',
        'benchmark-halo-protocol.md', 'corpus-observatory.md',
        'atlas-trajectory-synthesis-protocol.md', 'mechanism-discovery-protocol.md',
        'theory285.md', 'theory285-closure.json', 'theory285-hodge.md',
        'theory285-cycles.md', 'theory285-solid.md', 'theory285-guard-clarifications.md',
        'theory285-spectral.md', 'theory285-mellin.md', 'theory285-ac.md',
        'theory285-compression.md', 'search-current.json', 'search-manual.md',
        'atlas-deltas/theory285/atlas/manifest.json',
        'atlas-deltas/theory285/grammar-manifest.json',
        'theory285-coordinate-delta.json', 'halo-deltas/theory285/manifest.json',
        'benchmark-clients/manifest-v31.json']
    obj = dict(schema='Theory286Baseline-v1',
        commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        first_work=39286, authorized_campaigns=1, inherited_hard_obligations=15,
        mirror_read_only=True, automatic_promotions=0,
        pins=[dict(path=p,sha256=sha256((ROOT/p).read_bytes()).hexdigest()) for p in names])
    path=ROOT/'theory286-baseline.json'
    if path.exists(): raise RuntimeError('Frozen baseline exists; append instead')
    path.write_text(json.dumps(obj,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'commit':obj['commit'],'pins':len(obj['pins'])}))

if __name__=='__main__': main()
