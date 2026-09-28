"""Pin the fourth campaign only after the preceding closure is committed."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    subprocess.check_call(['git','cat-file','-e','HEAD:theory302-closure.json'],cwd=ROOT)
    config=json.loads((ROOT/'search-current.json').read_text())
    assert config['backend']=='theory302_live_search_current'
    paths=['four-campaigns-after-theory299.md','AGENTS.md','SETUP.md','theory303-plan.md',
      'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
      'mechanism-discovery-protocol.md','search-current.json','search-manual.md',
      'global-relation-complex-roadmap.md','theory302.md','theory302-successor-seed.md',
      'theory302-main-integration.md','theory302-validation.json','theory302-closure.json',
      'theory302-obligation-transitions.json','halo-deltas/theory302/manifest.json',
      'benchmark-clients/manifest-v31.json','theory303-halo-blind.md','theory303-halo-blind.json']+list(config['data'].values())
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    install('theory303-baseline.json',json_data({'schema':'Theory303Baseline-v1','commit':head,
      'first_work':39950,'authorized_campaigns':4,'sequence_index':4,
      'inherited_hard_obligations':15,'current_data':config['data'],
      'worktree_note':'only fresh fourth-campaign planning and frozen blind packet precede this baseline',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],'automatic_promotions':0}))
    print('PASS Theory303 baseline',head)

if __name__=='__main__':build()
