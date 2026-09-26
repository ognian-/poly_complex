"""Pin current parent, new scope and already frozen blind packet."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

if __name__=='__main__':
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert commit.startswith('1fd7628b9')
    paths=['AGENTS.md','theory283-plan.md','theory283-blind-halo.md','theory283-blind-halo.json',
      'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
      'mechanism-discovery-protocol.md','SETUP.md','theory282.md','theory282-closure.json',
      'theory282-hodge.md','theory282-hodge-review.md','theory282-solid.md','theory282-solid-review.md',
      'theory282-spectral.md','theory282-mellin.md','theory282-ac-proof.md','theory282-search.md',
      'theory282-search-independent-review.md','search-current.json','search-manual.md',
      'atlas-deltas/theory282/atlas/manifest.json','atlas-deltas/theory282/grammar-manifest.json',
      'theory282-coordinate-delta.json','halo-deltas/theory282/manifest.json','benchmark-clients/manifest-v31.json']
    install('theory283-baseline.json',json_data({'schema':'Theory283Baseline-v1','commit':commit,
      'authorized_campaigns':1,'first_work':39217,'automatic_promotions':0,'mirror_read_only':True,
      'inherited_hard_obligations':15,'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths]}))
