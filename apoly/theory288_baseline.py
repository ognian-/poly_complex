"""Pin necessary current evidence, not a ritual replay."""
import json,subprocess
from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[1]
def main():
    names=['AGENTS.md','SETUP.md','theory288-plan.md','benchmark-halo-protocol.md',
      'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory287.md','theory287-closure.json',
      'theory287-hodge.md','theory287-solid.md','theory287-spectral.md','theory287-mellin.md',
      'theory287-search-proof.md','theory287-ac.md','theory287-successor-seed.md',
      'theory287-polynomial-ideal-clarification.md','theory286-policy-correction.json',
      'atlas-deltas/theory287/atlas/manifest.json','atlas-deltas/theory287/grammar-manifest.json',
      'theory287-coordinate-delta.json','halo-deltas/theory287/manifest.json','benchmark-clients/manifest-v31.json']
    data={'schema':'Theory288Baseline-v1','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'first_work':39396,'authorized_campaigns':1,'inherited_hard_obligations':15,'automatic_promotions':0,
      'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in names]}
    p=ROOT/'theory288-baseline.json'
    if p.exists():raise RuntimeError('frozen baseline exists')
    p.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n');print(data['commit'],len(names))
if __name__=='__main__':main()
