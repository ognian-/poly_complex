"""Write-once baseline for one authorized successor campaign."""
from theory257_adjudication import ROOT, install, json_data, file_sha
import subprocess

def build():
    paths=['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'theory279-plan.md','theory279-blind-halo.md','theory279-blind-halo.json',
      'theory278.md','theory278-main-integration.md','theory278-closure.json',
      'theory278-hodge.md','theory278-solid.md','theory278-spectral.md',
      'theory274-ac.md','theory272-ac.md','search-current.json','search-manual.md',
      'atlas-deltas/theory278/atlas/manifest.json','atlas-deltas/theory278/grammar-manifest.json',
      'theory278-coordinate-delta.json','halo-deltas/theory278/manifest.json']
    commit=subprocess.check_output(['git','rev-parse','bc224f561'],cwd=ROOT,text=True).strip()
    install('theory279-baseline.json',json_data({'schema':'Theory279Baseline-v1',
      'commit':commit,'first_work':39095,'authorized_campaigns':1,
      'inherited_hard_obligations':15,'mirror_read_only':True,'automatic_promotions':0,
      'chronology':'clean baseline inspected before goal; fresh blind agent has only inherited client state; main and separate AC/arithmetic agents develop independent questions concurrently',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths]}))

if __name__=='__main__':build()
