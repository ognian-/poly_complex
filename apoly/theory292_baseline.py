"""Pin current inputs and obligations, without ritual replay."""
from hashlib import sha256
import json,subprocess
from theory257_adjudication import ROOT,install,json_data

def build():
    paths=['AGENTS.md','SETUP.md','theory292-plan.md','benchmark-halo-protocol.md',
      'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory291.md','theory291-validation.json',
      'theory291-successor-seed.md','theory291-hodge.md','theory291-hodge.json',
      'theory291-native-cycles.md','theory291-solid.md','theory291-work2.md','theory291-coherence.md',
      'theory291-spectral.md','theory291-mellin.md','theory291-ac.md','theory291-ac-design.json',
      'external/etp/theory290/manifest.json','atlas-deltas/theory291/atlas/manifest.json',
      'atlas-deltas/theory291/grammar-manifest.json','theory291-coordinate-delta.json',
      'halo-deltas/theory291/manifest.json','benchmark-clients/manifest-v31.json']
    value={'schema':'Theory292Baseline-v1','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'first_work':39548,'authorized_campaigns':1,'inherited_hard_obligations':15,
      'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in paths],
      'automatic_promotions':0}
    install('theory292-baseline.json',json_data(value));print(value['commit'],len(paths))
if __name__=='__main__':build()
