"""Pin necessary current inputs; no replay of unchanged results."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
ROOT=Path(__file__).resolve().parents[1]

def build():
    paths=['AGENTS.md','SETUP.md','theory291-plan.md','benchmark-halo-protocol.md',
      'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory290.md','theory290-validation.json',
      'theory290-successor-seed.md','theory290-hodge.md','theory290-hodge-gm.json',
      'theory290-native-cycles.md','theory290-solid.md','theory290-search.md','theory290-coherence.md',
      'theory290-spectral.md','theory290-mellin.md','theory290-ac.md','theory290-ac-design.json',
      'external/etp/theory290/manifest.json','atlas-deltas/theory290/atlas/manifest.json',
      'atlas-deltas/theory290/grammar-manifest.json','theory290-coordinate-delta.json',
      'halo-deltas/theory290/manifest.json','benchmark-clients/manifest-v31.json']
    works=[int(p.stem[5:]) for p in ROOT.glob('work-*.md') if p.stem[5:].isdigit()]
    value={'schema':'Theory291Baseline-v1','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'first_work':max(works)+1,'authorized_campaigns':1,'inherited_hard_obligations':15,
      'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in paths],
      'automatic_promotions':0}
    target=ROOT/'theory291-baseline.json';assert not target.exists()
    target.write_text(json.dumps(value,sort_keys=True,indent=2)+'\n')
    print(value['commit'],value['first_work'],len(paths))
if __name__=='__main__':build()
