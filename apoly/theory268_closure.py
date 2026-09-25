"""Final bounded evidence inventory and campaign closure checks."""
from pathlib import Path
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    v=read('theory268-validation.json');pub=read('theory268-publication.json')
    assert len(v['current_six_commands'])==6 and v['automatic_promotions']==0
    assert {r['command'][0]for r in v['current_six_commands']}=={'info','query','grammar','coordinates','chart','native'}
    tests=sum(int(re.search(r'Ran (\d+) tests?',r['stderr']).group(1))for r in v['new_tests'])
    assert all(r['returncode']==0 for r in v['new_tests'])
    assert read('theory268-conditioned-halo.json')['all_fifteen_hard_gates_remain_open']
    assert read('theory268-policy.json')['training_readiness'] is False
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory268-search-manual-snapshot.md').read_bytes()
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory268-search-config.json').read_bytes()
    for p in v['pins']:assert file_sha(ROOT/p['path'])==p['sha256'],p['path']
    paths=set()
    for pattern in ('theory268*','apoly/*theory268*.py','atlas-deltas/theory268/**/*.json*',
       'halo-deltas/theory268/*.json','evidence/Theory268-*.json','tests/*theory268*.py'):
        paths.update(p.relative_to(ROOT).as_posix()for p in ROOT.glob(pattern)if p.is_file())
    paths.discard('theory268-closure.json')
    paths.update(f'work-{n}.md'for n in range(38764,38795))
    paths.update(['AGENTS.md','search-manual.md','search-current.json','apoly/atlas_search.py',
      'tests/test_search_manual.py','global-relation-complex-roadmap.md','env-lean/EnvLean/Theory268Toric.lean'])
    paths.update(p.relative_to(ROOT).as_posix()for p in (ROOT/'search-examples').glob('manual-*.json'))
    result={'schema':'Theory268Closure-v1','baseline_commit':'92f9a812d3531a80878ff65ad541db0a6b7bcedf',
      'preclosure_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'works':{'first':38764,'last':38794,'count':31},'new_python_tests':tests,'lean_kernels':4,
      'current_commands_passed':6,'publication':pin('theory268-publication.json'),
      'publication_independent_review':pin('theory268-publication-independent-review.json'),
      'recurrent_lanes':{'fresh_blind_halo':'ran, all four clients','corpus':'ran, two pinned read-only source families',
        'independent_review':'mathematics, native code, manual and publication',
        'trajectory_policy':'14 canonical episodes, three correlated families; evaluated/exported, no training',
        'categorical_kahler':'sentinel no-change','discrete_lie':'sentinel no-change'},
      'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,
      'automatic_promotions':0,'history_rewritten':False,'archive_split':False,'sibling_writes':False,
      'authority':'scoped proofs, finite computations, source foundations and four formal kernels kept distinct',
      'evidence_inventory':[pin(p)for p in sorted(paths)]}
    install('theory268-closure.json',json_data(result));print({'tests':tests,'evidence_files':len(paths),'works':31})

if __name__=='__main__':build()
