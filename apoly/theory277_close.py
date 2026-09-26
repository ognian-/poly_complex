"""Close campaign three only after reviewed publication and changed-surface checks."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha

if __name__=='__main__':
    v=json.loads((ROOT/'theory277-validation.json').read_text())
    assert v['atlas_roundtrip'] and len(v['current_seven_surfaces_nine_recipes'])==9
    assert v['global_benchmark_discharge']==0
    paths=set()
    for pattern in ('theory277*.md','theory277*.json','theory277*.jsonl','theory277*.txt',
                    'apoly/*theory277*.py','env-lean/EnvLean/Theory277*.lean',
                    'atlas-deltas/theory277/**/*','halo-deltas/theory277/**/*',
                    'evidence/Theory277-*.json','search-freezes/theory277*/**/*','search-examples/t277-*.json'):
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39041,39067))
    paths.update(ROOT/p for p in ('search-manual.md','search-current.json',
                                  'apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory277-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size}
          for p in sorted(paths)]
    install('theory277-closure.json',json_data({
        'schema':'Theory277Closure-v1','baseline':'c94227d06f53c51fafcf741b5cd1ff0f49ddc5b5',
        'works':[39041,39066],'artifacts':rows,'artifact_count':len(rows),
        'scope_complete':True,'automatic_promotions':0,
        'sequence':{'completed_campaign_number':3,'required_campaigns':4,'whole_goal_complete':False},
        'recurring_lanes':{
            'blind_halo':'fresh four-client packet before frontier and corpus',
            'corpus':'read-only2026 Saito shifted/twisted vanishing cycles plus primary Dixon input',
            'orthogonal':'historical Theory121 nested-boundary spectral reopening; ETP inactive without concrete trigger',
            'independent_review':'Hodge, solid, spectral, search/source and final integration',
            'trajectory_policy':'four grouped families/23actions, no ESS or holdout gain claim',
            'ML_training':'deferred: no independent temporal/whole-lineage readiness',
            'kahler':'no-change sentinel','AC':'no changed mechanism, no replay'},
        'validation':'theory277-validation.json','synthesis':'theory277.md',
        'bulk_historical_review_percentage_changed':False,'history_rewritten':False,
        'sibling_mutations':False,'archives_split':False,
        'successor':'embedding-sensitive proper cycle response, primitive irreducible native recurrences, real-weight/resolved-arrangement spectra and mechanism-to-constructor probes'}))
    print({'closure_artifacts':len(rows)})
