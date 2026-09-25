"""Append-only campaign artifact inventory after validation, excluding itself."""
from pathlib import Path
from theory257_adjudication import ROOT,file_sha,install,json_data
import json

def build():
    validation=json.loads((ROOT/'theory269-validation.json').read_text())
    assert validation['atlas_roundtrip'] and len(validation['current_seven_commands'])==7
    assert validation['hard_obligations_discharged']==0
    final=json.loads((ROOT/'theory269-annotation-validation.json').read_text())
    assert final['original_records_preserved'] and final['unchanged_endpoint_execution']['status']=='constructed'
    paths=set()
    for pattern in ('theory269*.md','theory269*.json','theory269*.jsonl','apoly/*theory269*.py',
      'env-lean/EnvLean/Theory269*.lean','atlas-deltas/theory269/**/*','halo-deltas/theory269/**/*',
      'search-examples/t269-*.json','evidence/Theory269-*.json'):
        paths.update(p for p in ROOT.glob(pattern)if p.is_file())
    paths.update(ROOT/f'work-{n}.md'for n in range(38795,38828))
    paths.add(ROOT/'evidence/theory269-live-search-reviewed-v1.py')
    paths.update(ROOT/p for p in ('search-manual.md','search-current.json','apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory269-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size}for p in sorted(paths)]
    assert all(p.exists()for p in paths)
    install('theory269-closure.json',json_data({'schema':'Theory269Closure-v1','baseline':'33ab367f6ba307a31ec868f85157ea780819ee3c',
      'works':[38795,38827],'artifacts':rows,'artifact_count':len(rows),
      'scope_complete':True,'mathematical_frontiers_still_open':True,'automatic_promotions':0,
      'recurring_lanes':{'blind_four_client_halo':'ran','read_only_corpus':'ran','independent_reviews':'ran',
        'orthogonal_surprise':'ran; finite inverse versus strict infinite tower','trajectory_policy':'exported and readiness evaluated',
        'ML_training':'deferred; no independent holdouts','kahler':'no-change sentinel','discrete_lie':'no-change sentinel'},
      'validation':'theory269-validation.json','synthesis':'theory269.md',
      'history_rewritten':False,'sibling_mutations':False,'archives_split':False}))
    print({'closure_artifacts':len(rows)})

if __name__=='__main__':build()
