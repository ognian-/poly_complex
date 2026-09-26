"""Close only the first of four successors after reviewed publication and checks."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha

def build():
    v=json.loads((ROOT/'theory275-validation.json').read_text())
    assert v['atlas_roundtrip'] and len(v['current_seven_surfaces_eight_recipes'])==8
    assert v['global_benchmark_discharge']==0
    paths=set()
    for pattern in ('theory275*.md','theory275*.json','theory275*.jsonl','apoly/*theory275*.py',
      'env-lean/EnvLean/Theory275*.lean','atlas-deltas/theory275/**/*','halo-deltas/theory275/**/*',
      'evidence/Theory275-*.json','search-freezes/theory275*/**/*'):
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(38988,39014))
    paths.update(ROOT/p for p in ('search-manual.md','search-current.json','apoly/atlas_search.py',
      'global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory275-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory275-closure.json',json_data({'schema':'Theory275Closure-v1',
      'baseline':'ed4c5755048c9e8cfd70469de0dff74c7136ebdb','works':[38988,39013],
      'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,'automatic_promotions':0,
      'sequence':{'completed_campaign_number':1,'required_campaigns':4,'whole_goal_complete':False},
      'recurring_lanes':{'blind_halo':'fresh four-client frozen pass',
        'corpus':'read-only solid prerequisite and2026 commutator source',
        'orthogonal':'equation-reflection and finite-trace hostiles; historical ETP pair remains inactive',
        'independent_review':'Hodge, solid, spectral, search and final integration',
        'trajectory_policy':'five dependent groups/20actions; no ESS or holdout gain claimed',
        'ML_training':'deferred: no independent temporal/whole-lineage evaluation',
        'kahler':'no-change sentinel','AC':'no new mechanism, no replay'},
      'validation':'theory275-validation.json','synthesis':'theory275.md',
      'bulk_historical_review_percentage_changed':False,'history_rewritten':False,
      'sibling_mutations':False,'archives_split':False,
      'successor':'support Gysin descent, integral denominator classification, dependent spectral factors and fresh mixed-arity search'}))
    print({'closure_artifacts':len(rows)},flush=True)

if __name__=='__main__':build()
