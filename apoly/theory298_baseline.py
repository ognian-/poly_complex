"""Freeze inherited source versions for the authorized Theory298 campaign."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    config=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','theory298-plan.md','benchmark-halo-protocol.md',
      'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','global-relation-complex-roadmap.md',
      'theory297.md','theory297-successor-seed.md','theory297-validation.json',
      'theory297-main-integration.md','theory297-obligation-transitions.json',
      'halo-deltas/theory297/manifest.json','benchmark-clients/manifest-v31.json']
    paths+=list(config['data'].values())
    paths += ['theory297-'+s+'.md' for s in ['geometry','review-geometry','native-work2',
      'native-solid','native-coherence','rdic','circulation','kahler','search','ac']]
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert commit.startswith('27a479523')
    install('theory298-baseline.json',json_data({'schema':'Theory298Baseline-v1','commit':commit,
      'first_work':39794,'authorized_campaigns':1,'initial_worktree_observed_clean':True,
      'inherited_hard_obligations':15,'current_data':config['data'],
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],'automatic_promotions':0}))
    print('PASS baseline',commit,len(paths))

if __name__=='__main__':build()
