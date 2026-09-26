"""Append-only campaign closure after successful validation."""
import json
from theory257_adjudication import ROOT, file_sha, install, json_data

def build():
    v=json.loads((ROOT/'theory274-validation.json').read_text())
    assert v['atlas_roundtrip'] and len(v['current_seven_surfaces_eight_recipes'])==8
    assert v['global_benchmark_discharge']==0
    paths=set()
    for pattern in ('theory274*.md','theory274*.json','theory274*.jsonl','apoly/*theory274*.py',
                    'env-lean/EnvLean/Theory274*.lean','atlas-deltas/theory274/**/*',
                    'halo-deltas/theory274/**/*','evidence/Theory274-*.json'):
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(38954,38988))
    paths.update(ROOT/p for p in ('search-manual.md','search-current.json',
                    'apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory274-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory274-closure.json',json_data({
        'schema':'Theory274Closure-v1','baseline':'edbb7273ac0c3ef3e5a08277ed281c5ee6b76edc',
        'works':[38954,38987],'artifacts':rows,'artifact_count':len(rows),
        'scope_complete':True,'mathematical_frontiers_still_open':True,
        'automatic_promotions':0,'recurring_lanes':{
          'blind_halo':'fresh four-client pass before conditioning and corpus',
          'corpus':'read-only mirrored Sanders diagonal proof; source-scoped theorem and local map deduction',
          'orthogonal_surprise':'labeled rational skyscraper reconstruction after value-only hostile',
          'independent_reviews':'Hodge, solid, Mellin correction, AC costs/certificates and integration',
          'trajectory_policy':'six grouped families; readiness and symbolic controls evaluated',
          'ML_training':'deferred: temporal and whole-lineage holdout evidence absent',
          'kahler':'no-change sentinel','discrete_lie':'no-change sentinel'},
        'validation':'theory274-validation.json','synthesis':'theory274.md',
        'bulk_historical_adjudication_percentage_changed':False,
        'history_rewritten':False,'sibling_mutations':False,'archives_split':False,
        'new_user_authorization':'After closing this goal, start a separate goal to autonomously deliver four further campaigns; each chosen from its predecessor frontier, not counted as part of Theory274.'}))
    print({'closure_artifacts':len(rows)},flush=True)

if __name__=='__main__': build()
