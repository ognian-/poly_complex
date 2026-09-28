"""Pin the authorized metric-extended successor before mathematical execution."""
import json, subprocess
from pathlib import Path
from theory257_adjudication import ROOT, install, json_data, file_sha

def build():
    config=json.loads((ROOT/'search-current.json').read_text())
    paths=['four-campaigns-after-theory299.md','AGENTS.md','SETUP.md','theory300-plan.md','benchmark-halo-protocol.md',
      'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
      'mechanism-discovery-protocol.md','search-current.json','search-manual.md',
      'global-relation-complex-roadmap.md','theory299.md','theory299-successor-seed.md',
      'theory299-main-integration.md','theory299-validation.json',
      'theory299-obligation-transitions.json','halo-deltas/theory299/manifest.json',
      'benchmark-clients/manifest-v31.json']+list(config['data'].values())
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert commit.startswith('92b9639a9')
    paper=Path('/home/ogi-agent/tmp/two-constructions-revised.pdf')
    install('theory300-baseline.json',json_data({'schema':'Theory300Baseline-v1',
      'commit':commit,'first_work':39878,'initial_worktree_observed_clean':True,
      'authorized_campaigns':4,'sequence_index':1,'inherited_hard_obligations':15,'current_data':config['data'],
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'user_supplied_source':{'path':str(paper),'sha256':file_sha(paper),'bytes':paper.stat().st_size,
        'authority':'source claims and local identities independently adjudicated separately'},
      'automatic_promotions':0}))
    print('PASS Theory300 baseline',commit)

if __name__=='__main__': build()
