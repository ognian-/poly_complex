"""Close campaign two only after reviewed publication and changed-surface checks."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha

if __name__=='__main__':
    v=json.loads((ROOT/'theory276-validation.json').read_text())
    assert v['atlas_roundtrip'] and len(v['current_seven_surfaces_eight_recipes'])==8
    assert v['global_benchmark_discharge']==0
    paths=set()
    for pattern in ('theory276*.md','theory276*.json','theory276*.jsonl','theory276*.txt',
                    'apoly/*theory276*.py','env-lean/EnvLean/Theory276*.lean',
                    'atlas-deltas/theory276/**/*','halo-deltas/theory276/**/*',
                    'evidence/Theory276-*.json','search-freezes/theory276*/**/*'):
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39014,39041))
    paths.update(ROOT/p for p in ('search-manual.md','search-current.json',
                                  'apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory276-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size}
          for p in sorted(paths)]
    install('theory276-closure.json',json_data({
        'schema':'Theory276Closure-v1','baseline':'b093fb46ba89cd06bb84a5631753ab3dd94b5049',
        'works':[39014,39040],'artifacts':rows,'artifact_count':len(rows),
        'scope_complete':True,'automatic_promotions':0,
        'sequence':{'completed_campaign_number':2,'required_campaigns':4,'whole_goal_complete':False},
        'recurring_lanes':{
            'blind_halo':'fresh four-client packet before frontier and corpus',
            'corpus':'read-only2026 Gysin challenge plus primary classical Dyson input',
            'orthogonal':'local/global Gysin shortcut tested; historical ETP inactive without concrete trigger',
            'independent_review':'Hodge, solid, spectral, search/source and final integration',
            'trajectory_policy':'four grouped families/19actions, no ESS or holdout gain claim',
            'ML_training':'deferred: no independent temporal/whole-lineage readiness',
            'kahler':'no-change sentinel','AC':'no changed mechanism, no replay'},
        'validation':'theory276-validation.json','synthesis':'theory276.md',
        'bulk_historical_review_percentage_changed':False,'history_rewritten':False,
        'sibling_mutations':False,'archives_split':False,
        'successor':'explicit ambient Chow residual, repeated arithmetic response, weighted root strata and receiver-qualified constructor probes'}))
    print({'closure_artifacts':len(rows)})
