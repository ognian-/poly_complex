"""Close only after publication, current-endpoint validation and final review."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

if __name__=='__main__':
    v=json.loads((ROOT/'theory282-validation.json').read_text())
    assert v['atlas_roundtrip'] and v['parent_prefixes_preserved'] and len(v['commands'])==9
    review=json.loads((ROOT/'theory282-final-review.json').read_text())
    assert review['verdict']=='accept scoped proof-to-schema integration for publication'
    assert all(file_sha(ROOT/p)==h for p,h in review['pins'].items())
    assert review['reviewed_schema_count']==10 and review['reviewed_coordinate_count']==7
    assert all(row['status']=='resolved_before_publication' for row in review['findings'])
    assert v['configuration_snapshot_matches'] and v['manual_snapshot_matches']
    paths=set()
    for pattern in ['theory282*','test_theory282*','apoly/*theory282*.py','env-lean/EnvLean/Theory282*.lean',
       'atlas-deltas/theory282/**/*','halo-deltas/theory282/**/*','evidence/Theory282-*',
       'evidence/theory282/**/*','search-examples/t282-*']:
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39186,39217))
    paths.update(ROOT/p for p in ['search-manual.md','search-current.json','global-relation-complex-roadmap.md'])
    paths.discard(ROOT/'theory282-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory282-closure.json',json_data({'schema':'Theory282Closure-v1',
      'baseline':'da1eb8ff9b0bdb38f0e3dd9560a8582b238d0802',
      'works':[39186,39216],'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,
      'authorization':'one requested successor campaign','synthesis':'theory282.md','validation':'theory282-validation.json',
      'recurring_lanes':{'blind_halo':'fresh four-client before frontier/source',
        'corpus':'read-only exact-source, adapter and historical-surprise roles; main source supplement',
        'conditioned_halo':'15 hard ASTs unchanged/open; scoped Hodge/native/discrete-group gains',
        'Kahler':'no-change sentinel','trajectory':'six grouped curated families; readiness evaluated',
        'training':'deferred: no independent temporal/whole-lineage holdout gain',
        'AC':'prospectively frozen complete bounded archives; certified paid-call savings, no new success gain'},
      'automatic_promotions':0,'history_rewritten':False,'mirror_mutations':False,
      'bulk_historical_review_percentage_changed':False,
      'successor':'projective native Hodge transport; nonscalar composition; addressed operator-valued spectra; new paid AC producers; multivariate pinching; supplied source mechanisms'}))
    print({'closure_artifacts':len(rows)})
