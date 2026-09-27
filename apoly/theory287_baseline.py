"""Pin the actual campaign baseline once; no mathematical replay."""
import json,subprocess
from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[1]
def main():
    names=['AGENTS.md','SETUP.md','theory287-plan.md','benchmark-halo-protocol.md',
      'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory286.md','theory286-closure.json',
      'theory286-hodge.md','theory286-cycles.md','theory286-solid.md','theory286-spectral.md',
      'theory286-mellin.md','theory286-search-proof.md','theory286-ac.md',
      'theory286-policy-correction.json','theory286-baseline-erratum.md',
      'atlas-deltas/theory286/atlas/manifest.json','atlas-deltas/theory286/grammar-manifest.json',
      'theory286-coordinate-delta.json','halo-deltas/theory286/manifest.json','benchmark-clients/manifest-v31.json']
    data={'schema':'Theory287Baseline-v1','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'first_work':39361,'authorized_campaigns':1,'inherited_hard_obligations':15,'automatic_promotions':0,
      'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in names]}
    p=ROOT/'theory287-baseline.json'
    if p.exists():raise RuntimeError('frozen baseline exists')
    p.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n');print(data['commit'],len(names))
if __name__=='__main__':main()
