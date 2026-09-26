"""Close fourth and final campaign only after reviewed publication and changed-surface checks."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha

if __name__=='__main__':
    v=json.loads((ROOT/'theory278-validation.json').read_text())
    assert v['atlas_roundtrip'] and len(v['current_seven_surfaces_nine_recipes'])==9
    assert v['global_benchmark_discharge']==0
    paths=set()
    for pattern in ('theory278*.md','theory278*.json','theory278*.jsonl','theory278*.txt',
                    'apoly/*theory278*.py','env-lean/EnvLean/Theory278*.lean',
                    'atlas-deltas/theory278/**/*','halo-deltas/theory278/**/*',
                    'evidence/Theory278-*.json','search-freezes/theory278*/**/*','search-examples/t278-*.json'):
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39067,39095))
    paths.update(ROOT/p for p in ('search-manual.md','search-current.json',
                                  'apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory278-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size}
          for p in sorted(paths)]
    install('theory278-closure.json',json_data({
        'schema':'Theory278Closure-v1','baseline':'56c4207159f7116aa81ad7d44ff27d1cbebd8709',
        'works':[39067,39094],'artifacts':rows,'artifact_count':len(rows),
        'scope_complete':True,'automatic_promotions':0,
        'sequence':{'completed_campaign_number':4,'required_campaigns':4,'whole_goal_complete':True},
        'recurring_lanes':{
            'blind_halo':'fresh four-client packet before frontier and corpus',
            'corpus':'read-only2026 Saito twisted TS adapter and Kloosterman local Hilbert numerator falsifier',
            'orthogonal':'rank-two divisor/measure refinement and orthogonal source Hilbert control; ETP/AC inactive without native trigger',
            'independent_review':'Hodge, solid, spectral, search/source and final integration',
            'trajectory_policy':'four grouped families/26actions, no ESS or holdout gain claim',
            'ML_training':'deferred: no independent temporal/whole-lineage readiness',
            'kahler':'no-change sentinel','AC':'no changed mechanism, no replay'},
        'validation':'theory278-validation.json','synthesis':'theory278.md',
        'bulk_historical_review_percentage_changed':False,'history_rewritten':False,
        'sibling_mutations':False,'archives_split':False,
        'successor':'actual two-coordinate periods, repeated mixed arithmetic places, controlled higher-arrangement and finite-cover limits, and reviewed mechanisms with a genuine missing producer'}))
    print({'closure_artifacts':len(rows)})
