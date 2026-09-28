"""Pin inputs needed for the new proofs; not a historical replay."""
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
    paths=['AGENTS.md','SETUP.md','theory295-plan.md','benchmark-halo-protocol.md',
      'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory294.md','theory294-validation.json',
      'theory294-successor-seed.md','theory294-hodge.md','theory294-hodge.json',
      'theory294-mellin.md','theory294-circulation.md','theory294-solid.md','theory294-work2.md',
      'theory294-coherence.md','theory294-ac.md','theory294-native.md',
      'atlas-deltas/theory294/atlas/manifest.json','atlas-deltas/theory294/grammar-manifest.json',
      'theory294-coordinate-delta.json','halo-deltas/theory294/manifest.json',
      'benchmark-clients/manifest-v31.json','external/etp/theory290/manifest.json']
    result={'schema':'Theory295Baseline-v1','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'first_work':39675,'authorized_campaigns':1,'inherited_hard_obligations':15,'automatic_promotions':0,
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths]}
    install('theory295-baseline.json',json_data(result));print(result['commit'],len(paths))
if __name__=='__main__':build()
