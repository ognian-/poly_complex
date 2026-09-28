"""Pin the second campaign in the authorized four-campaign sequence."""
import json, subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

def build():
    config=json.loads((ROOT/'search-current.json').read_text())
    paths=['four-campaigns-after-theory299.md','AGENTS.md','SETUP.md',
      'theory301-plan.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','global-relation-complex-roadmap.md',
      'theory300.md','theory300-successor-seed.md','theory300-main-integration.md',
      'theory300-validation.json','theory300-closure.json',
      'theory300-obligation-transitions.json','halo-deltas/theory300/manifest.json',
      'benchmark-clients/manifest-v31.json']+list(config['data'].values())
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert head.startswith('c065ac3cb')
    install('theory301-baseline.json',json_data({'schema':'Theory301Baseline-v1',
      'commit':head,'first_work':39905,'authorized_campaigns':4,'sequence_index':2,
      'inherited_hard_obligations':15,'current_data':config['data'],
      'worktree_note':'Theory300 closure committed; only new Theory301 planning/blind files permitted',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'automatic_promotions':0}))
    print('PASS Theory301 baseline',head)

if __name__=='__main__':build()
