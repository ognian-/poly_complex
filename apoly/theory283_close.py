"""Close only after publication, current-endpoint validation and final review."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

if __name__=='__main__':
    v=json.loads((ROOT/'theory283-validation.json').read_text())
    assert v['atlas_roundtrip'] and v['parent_prefixes_preserved'] and len(v['commands'])==9
    review=json.loads((ROOT/'theory283-final-review.json').read_text())
    assert review['verdict']=='accept scoped proof-to-schema integration for publication'
    assert all(file_sha(ROOT/p)==h for p,h in review['pins'].items())
    assert review['reviewed_schema_count']==12 and review['reviewed_coordinate_count']==8
    assert all(row['status']=='resolved_before_publication' for row in review['findings'])
    assert v['configuration_snapshot_matches'] and v['manual_snapshot_matches']
    paths=set()
    for pattern in ['theory283*','test_theory283*','apoly/*theory283*.py','env-lean/EnvLean/Theory283*.lean',
       'atlas-deltas/theory283/**/*','halo-deltas/theory283/**/*','evidence/Theory283-*',
       'evidence/theory283/**/*','search-examples/t283-*']:
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39217,39249))
    paths.update(ROOT/p for p in ['search-manual.md','search-current.json','global-relation-complex-roadmap.md'])
    paths.discard(ROOT/'theory283-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory283-closure.json',json_data({'schema':'Theory283Closure-v1',
      'baseline':'1fd7628b9eb45ddcae11f29fe488acfa0f285779',
      'works':[39217,39248],'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,
      'authorization':'one requested successor campaign','synthesis':'theory283.md','validation':'theory283-validation.json',
      'recurring_lanes':{'blind_halo':'fresh four-client before frontier/source',
        'corpus':'read-only exact-source, adapter and historical-surprise roles; main source supplement',
        'conditioned_halo':'15 hard ASTs unchanged/open; scoped Hodge/native/discrete-group gains',
        'Kahler':'no-change sentinel','trajectory':'six grouped curated families; readiness evaluated',
        'training':'deferred: no independent temporal/whole-lineage holdout gain',
        'AC':'prospectively frozen complete bounded archives; expanded producer and all-n family; no prospective success gain, higher wide cost'},
      'automatic_promotions':0,'history_rewritten':False,'mirror_mutations':False,
      'bulk_historical_review_percentage_changed':False,
      'successor':'global infinity kernel; actual canonical-lift products; higher framed correlations; beyond-unique-occurrence paid AC; collision divisors; unseen supplied producer search'}))
    print({'closure_artifacts':len(rows)})
