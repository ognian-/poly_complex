"""Inventory the completed campaign without changing historical evidence."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
def build():
    v=json.loads((ROOT/'theory270-validation.json').read_text())
    assert v['atlas_roundtrip'] and len(v['current_seven_commands'])==7
    assert v['hard_obligations_discharged']==0
    paths=set()
    for pattern in('theory270*.md','theory270*.json','theory270*.jsonl','apoly/*theory270*.py',
      'env-lean/EnvLean/Theory270*.lean','atlas-deltas/theory270/**/*','halo-deltas/theory270/**/*',
      'search-examples/t270-*.json','evidence/Theory270-*.json','evidence/theory270-*'):
        paths.update(p for p in ROOT.glob(pattern)if p.is_file())
    paths.update(ROOT/f'work-{n}.md'for n in range(38828,38860))
    paths.update(ROOT/p for p in('search-manual.md','search-current.json','apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory270-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size}for p in sorted(paths)]
    install('theory270-closure.json',json_data({'schema':'Theory270Closure-v1',
      'baseline':'7aec3ae1f505b951c3fca1d8a63b52b3f71a7b2b','works':[38828,38859],
      'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,'mathematical_frontiers_still_open':True,
      'automatic_promotions':0,'recurring_lanes':{'blind_four_client_halo':'ran fresh',
      'read_only_corpus':'ran fresh exact sources after blind freeze','independent_reviews':'ran rotated',
      'orthogonal_surprise':'nonzero resolved exceptional class despite zero coarse image; actual common Mellin family',
      'trajectory_policy':'canonical trajectories exported and readiness evaluated',
      'ML_training':'intentionally deferred; no clean independent holdouts',
      'kahler':'no-change sentinel','discrete_lie':'no-change sentinel',
      'AC_attacker':'reused role under orchestration limit; independent reviewer distinct'},
      'validation':'theory270-validation.json','synthesis':'theory270.md',
      'bulk_historical_adjudication_percentage_changed':False,
      'history_rewritten':False,'sibling_mutations':False,'archives_split':False}))
    print({'closure_artifacts':len(rows)})
if __name__=='__main__':build()
