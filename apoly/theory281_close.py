"""Close only after all publication/endpoint checks and independent integration."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

if __name__=='__main__':
    v=json.loads((ROOT/'theory281-validation.json').read_text())
    assert v['atlas_roundtrip'] and v['parent_prefixes_preserved'] and len(v['commands'])==9
    assert (ROOT/'theory281-integration-review.json').is_file()
    paths=set()
    for pattern in ['theory281*','test_theory281*','apoly/*theory281*.py','env-lean/EnvLean/Theory281*.lean',
       'atlas-deltas/theory281/**/*','halo-deltas/theory281/**/*','evidence/Theory281-*',
       'evidence/theory281/**/*','search-examples/t281-*']:
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39155,39186))
    paths.update(ROOT/p for p in ['search-manual.md','search-current.json','global-relation-complex-roadmap.md'])
    paths.discard(ROOT/'theory281-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory281-closure.json',json_data({'schema':'Theory281Closure-v1','baseline':'72ab2b6ac',
      'works':[39155,39185],'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,
      'authorization':'one requested successor campaign','synthesis':'theory281.md','validation':'theory281-validation.json',
      'recurring_lanes':{'blind_halo':'fresh four-client before frontier/source','corpus':'read-only exact-source, adapter and historical-surprise roles',
        'conditioned_halo':'15 hard ASTs unchanged/open; scoped Hodge/condensed/discrete-Lie gains',
        'Kahler':'no-change sentinel','trajectory':'six grouped curated families; readiness evaluated',
        'training':'deferred: no independent temporal/whole-lineage holdout gain',
        'AC':'fully paid Pareto cap recovery with null generic-panel success gain'},
      'automatic_promotions':0,'history_rewritten':False,'mirror_mutations':False,
      'bulk_historical_review_percentage_changed':False,
      'successor':'oriented Hodge corner intersections; native nonscalar End; matrix/group spectral Mellin; certified AC pruning; contour pinching; actual source producer'}))
    print({'closure_artifacts':len(rows)})
