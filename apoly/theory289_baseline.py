"""Pin the necessary campaign input boundary without replaying old results."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
ROOT=Path(__file__).resolve().parents[1]
def main():
    names=['AGENTS.md','SETUP.md','theory289-plan.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md','search-current.json','search-manual.md',
      'theory288.md','theory288-closure.json','theory288-successor-seed.md','theory288-hodge.md',
      'theory288-solid.md','theory288-spectral.md','theory288-mellin.md','theory288-search-proof.md',
      'theory288-ac.md','theory288-ac.json','theory288-publication-clarifications.md',
      'atlas-deltas/theory288/atlas/manifest.json','atlas-deltas/theory288/grammar-manifest.json',
      'theory288-coordinate-delta.json','halo-deltas/theory288/manifest.json','benchmark-clients/manifest-v31.json']
    p=ROOT/'theory289-baseline.json';assert not p.exists()
    data={'schema':'Theory289Baseline-v1','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'first_work':39428,'authorized_campaigns':1,'inherited_hard_obligations':15,'automatic_promotions':0,
      'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in names]}
    p.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n');print(data['commit'],len(names))
if __name__=='__main__':main()
