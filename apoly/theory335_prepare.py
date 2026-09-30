"""Generate the pinned baseline receipt; no mathematical authority change."""
import subprocess
import json
from theory257_adjudication import ROOT, file_sha, install, json_data


def run():
    expected = '356588eb99e2352a48da994fb4ac23d5d40635b0'
    head = subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    if head != expected:
        raise ValueError('freeze the declared Theory334 closure baseline first')
    config = json.loads((ROOT/'search-current.json').read_text())
    paths = list(config['data'].values()) + [
        'theory334-closure.json','theory334-successor-seed.md',
        'theory334-delivery-provenance-amendment.md','theory334-final-delivery-review.md',
        'AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
        'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md']
    value = {'schema':'Theory335Baseline-v1','commit':head,'data':config['data'],
        'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
        'automatic_promotions':0}
    install('theory335-baseline.json',json_data(value))
    print('PASS Theory335 pinned baseline',head)


if __name__ == '__main__':
    run()
