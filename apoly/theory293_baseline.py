"""Pin necessary Theory293 inputs; no historical trust replay."""
from hashlib import sha256
import subprocess
from theory257_adjudication import ROOT, install, json_data

def build():
    paths=['AGENTS.md','SETUP.md','theory293-plan.md','benchmark-halo-protocol.md',
      'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory292.md','theory292-validation.json',
      'theory292-successor-seed.md','theory292-hodge.md','theory292-hodge.json',
      'theory292-native-cycles.md','theory292-solid.md','theory292-work2.md','theory292-coherence.md',
      'theory292-spectral.md','theory292-mellin.md','theory292-ac.md','theory292-etp.md',
      'external/etp/theory290/manifest.json','atlas-deltas/theory292/atlas/manifest.json',
      'atlas-deltas/theory292/grammar-manifest.json','theory292-coordinate-delta.json',
      'halo-deltas/theory292/manifest.json','benchmark-clients/manifest-v31.json']
    value={'schema':'Theory293Baseline-v1','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'first_work':39591,'authorized_campaigns':1,'inherited_hard_obligations':15,
      'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in paths],
      'automatic_promotions':0}
    install('theory293-baseline.json',json_data(value));print(value['commit'],len(paths))
if __name__=='__main__':build()
