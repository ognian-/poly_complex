"""Pin necessary Theory294 inputs, without historical trust replay."""
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

def build():
    paths = ['AGENTS.md', 'SETUP.md', 'theory294-plan.md',
        'benchmark-halo-protocol.md', 'corpus-observatory.md',
        'atlas-trajectory-synthesis-protocol.md', 'mechanism-discovery-protocol.md',
        'search-current.json', 'search-manual.md', 'theory293.md',
        'theory293-validation.json', 'theory293-successor-seed.md',
        'theory293-hodge.md', 'theory293-hodge.json', 'theory293-work2.md',
        'theory293-solid.md', 'theory293-coherence.md', 'theory293-circulation.md',
        'theory293-spectral.md', 'theory293-mellin.md', 'theory293-ac.md',
        'atlas-deltas/theory293/atlas/manifest.json',
        'atlas-deltas/theory293/grammar-manifest.json',
        'theory293-coordinate-delta.json', 'halo-deltas/theory293/manifest.json',
        'benchmark-clients/manifest-v31.json', 'external/etp/theory290/manifest.json']
    data = {'schema': 'Theory294Baseline-v1',
        'commit': subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'first_work': 39629, 'authorized_campaigns': 1,
        'inherited_hard_obligations': 15, 'automatic_promotions': 0,
        'pins': [{'path':p,'sha256':file_sha(ROOT/p)} for p in paths]}
    install('theory294-baseline.json', json_data(data))
    print(data['commit'],len(paths))

if __name__ == '__main__': build()
