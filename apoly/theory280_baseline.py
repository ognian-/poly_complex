"""Write-once baseline after a fresh blind packet; no research replay."""
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    paths=['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'theory280-plan.md','theory280-blind-halo.md','theory280-blind-halo.json',
      'theory279.md','theory279-main-integration.md','theory279-closure.json',
      'theory279-hodge.md','theory279-solid.md','theory279-spectral.md',
      'theory279-ac-proof.md','theory273-mellin.md','theory275-search.md',
      'search-current.json','search-manual.md',
      'atlas-deltas/theory279/atlas/manifest.json','atlas-deltas/theory279/grammar-manifest.json',
      'theory279-coordinate-delta.json','halo-deltas/theory279/manifest.json']
    mirror=['wave-37.md','wave-37-track5-deep.md','wave-37-track1-harness.md',
      'derived/arxiv/packets/wave37-track5-packets.jsonl']
    commit=subprocess.check_output(['git','rev-parse','e46e760af'],cwd=ROOT,text=True).strip()
    install('theory280-baseline.json',json_data({'schema':'Theory280Baseline-v1',
      'commit':commit,'first_work':39121,'authorized_campaigns':1,
      'inherited_hard_obligations':15,'mirror_read_only':True,'automatic_promotions':0,
      'chronology':'fresh blind packet frozen before current mirror exposure; independent internal AC and solid work in parallel; solid reviewer reused due thread limit',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'wave37_review_inputs':[{'path':'../poly-assist/'+p,'sha256':file_sha(ROOT.parent/'poly-assist'/p)} for p in mirror]}))

if __name__=='__main__':build()
