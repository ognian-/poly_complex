"""Pin the third campaign only after the preceding closure is committed."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    subprocess.check_call(['git','cat-file','-e','HEAD:theory301-closure.json'],cwd=ROOT)
    config=json.loads((ROOT/'search-current.json').read_text())
    assert config['backend']=='theory301_live_search_current'
    paths=['four-campaigns-after-theory299.md','AGENTS.md','SETUP.md','theory302-plan.md',
      'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
      'mechanism-discovery-protocol.md','search-current.json','search-manual.md',
      'global-relation-complex-roadmap.md','theory301.md','theory301-successor-seed.md',
      'theory301-main-integration.md','theory301-validation.json','theory301-closure.json',
      'theory301-obligation-transitions.json','halo-deltas/theory301/manifest.json',
      'benchmark-clients/manifest-v31.json','theory302-halo-blind.md','theory302-halo-blind.json']+list(config['data'].values())
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    install('theory302-baseline.json',json_data({'schema':'Theory302Baseline-v1','commit':head,
      'first_work':39928,'authorized_campaigns':4,'sequence_index':3,
      'inherited_hard_obligations':15,'current_data':config['data'],
      'worktree_note':'only fresh third-campaign planning and frozen blind packet precede this baseline',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],'automatic_promotions':0}))
    print('PASS Theory302 baseline',head)

if __name__=='__main__':build()
