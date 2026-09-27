"""Close only after publication, current-endpoint validation and final review."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

if __name__=='__main__':
    v=json.loads((ROOT/'theory284-validation.json').read_text())
    assert v['atlas_roundtrip'] and v['parent_prefixes_preserved'] and len(v['commands'])==9
    review=json.loads((ROOT/'theory284-final-review.json').read_text())
    assert review['verdict']=='accept scoped proof-to-schema integration for publication'
    assert all(file_sha(ROOT/p)==h for p,h in review['pins'].items())
    assert review['reviewed_schema_count']==10 and review['coordinate_count']==9
    assert not review['unresolved_scope_blockers']
    assert all(row['status'] in ('resolved','resolved-by-separate-cross-review-and-v2') for row in review['findings'])
    assert v['configuration_snapshot_matches'] and v['manual_snapshot_matches']
    paths=set()
    for pattern in ['theory284*','test_theory284*','apoly/*theory284*.py','env-lean/EnvLean/Theory284*.lean',
       'atlas-deltas/theory284/**/*','halo-deltas/theory284/**/*','evidence/Theory284-*',
       'evidence/theory284/**/*','search-examples/t284-*']:
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39249,39285))
    paths.update(ROOT/p for p in ['search-manual.md','search-current.json','global-relation-complex-roadmap.md'])
    paths.discard(ROOT/'theory284-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory284-closure.json',json_data({'schema':'Theory284Closure-v1',
      'baseline':'98e56028ecf097520d1746e9d0a3da106a7d81a4',
      'works':[39249,39284],'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,
      'authorization':'one requested successor campaign','synthesis':'theory284.md','validation':'theory284-validation.json',
      'recurring_lanes':{'blind_halo':'reused-thread pre-frontier four-client sentinel; prior exposure disclosed, fresh allocation refused',
        'corpus':'read-only exact-source, adapter and historical-surprise roles; main source supplement',
        'conditioned_halo':'15 hard ASTs unchanged/open; scoped Hodge/native/discrete-group gains',
        'Kahler':'no-change sentinel','trajectory':'seven grouped curated families; readiness evaluated',
        'training':'deferred: no independent temporal/whole-lineage holdout gain',
        'AC':'24 prospectively frozen sources; paid row-prefix acquisition; no success gain, one resource tradeoff, higher costs'},
      'automatic_promotions':0,'history_rewritten':False,'mirror_mutations':False,
      'bulk_historical_review_percentage_changed':False,
      'successor':'explicit boundary Picard/Gysin block and original endpoint; native ideal products and quadratic-linear units; admissible Bloch primitive; general word response; terminal AC grammar; occurrence-preserving Gamma normalization and unseen source roles'}))
    print({'closure_artifacts':len(rows)})
