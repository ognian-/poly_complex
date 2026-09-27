"""Pin the inputs actually used by Theory285, without replaying old results."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]

def main():
    names = ['AGENTS.md', 'theory285-plan.md', 'SETUP.md',
        'benchmark-halo-protocol.md', 'corpus-observatory.md',
        'atlas-trajectory-synthesis-protocol.md', 'mechanism-discovery-protocol.md',
        'theory284.md', 'theory284-closure.json', 'theory284-hodge.md',
        'theory284-cycles.md', 'theory284-solid.md', 'theory284-solid-native-addendum.md',
        'theory284-spectral.md', 'theory284-mellin.md', 'theory284-ac.md',
        'theory284-search.md', 'search-current.json', 'search-manual.md',
        'atlas-deltas/theory284/atlas/manifest.json',
        'atlas-deltas/theory284/grammar-manifest.json',
        'theory284-coordinate-delta.json', 'halo-deltas/theory284/manifest.json',
        'benchmark-clients/manifest-v31.json']
    obj = dict(schema='Theory285Baseline-v1',
        commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        first_work=39285, authorized_campaigns=1, inherited_hard_obligations=15,
        mirror_read_only=True, automatic_promotions=0,
        pins=[dict(path=p,sha256=sha256((ROOT/p).read_bytes()).hexdigest()) for p in names])
    path=ROOT/'theory285-baseline.json'
    if path.exists(): raise RuntimeError('Frozen baseline exists; append instead')
    path.write_text(json.dumps(obj,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'commit':obj['commit'],'pins':len(obj['pins'])}))

if __name__=='__main__': main()
