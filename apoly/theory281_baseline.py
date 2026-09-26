"""Pin the prospective campaign and blind packet without historical replay."""
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    paths=['AGENTS.md','theory281-plan.md','theory281-blind-halo.md','theory281-blind-halo.json',
      'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
      'mechanism-discovery-protocol.md','theory280.md','theory280-closure.json',
      'theory280-hodge.md','theory280-hodge-clarification.md','theory280-solid.md',
      'theory280-ac-proof.md','theory280-spectral.md','theory280-mellin.md',
      'search-current.json','search-manual.md','atlas-deltas/theory280/atlas/manifest.json',
      'atlas-deltas/theory280/grammar-manifest.json','theory280-coordinate-delta.json',
      'halo-deltas/theory280/manifest.json']
    install('theory281-baseline.json',json_data({'schema':'Theory281Baseline-v1',
      'commit':subprocess.check_output(['git','rev-parse','72ab2b6ac'],cwd=ROOT,text=True).strip(),
      'first_work':39155,'authorized_campaigns':1,'inherited_hard_obligations':15,
      'mirror_read_only':True,'automatic_promotions':0,
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths]}))

if __name__=='__main__':build()
