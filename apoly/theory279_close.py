"""Close the single authorized successor after independent review and validation."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

if __name__=='__main__':
    v=json.loads((ROOT/'theory279-validation.json').read_text())
    assert v['atlas_roundtrip'] and v['parent_prefixes_preserved']
    assert len(v['all_seven_CLI_surfaces_nine_recipes'])==9
    assert v['global_benchmark_discharge']==0
    paths=set()
    for pattern in ('theory279*.md','theory279*.json','theory279*.jsonl',
                    'apoly/*theory279*.py','env-lean/EnvLean/Theory279*.lean',
                    'atlas-deltas/theory279/**/*','halo-deltas/theory279/**/*',
                    'evidence/Theory279-*.json','search-examples/t279-*.json'):
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39095,39121))
    paths.update(ROOT/p for p in ('search-manual.md','search-current.json',
      'apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory279-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size}
      for p in sorted(paths)]
    install('theory279-closure.json',json_data({'schema':'Theory279Closure-v1',
      'baseline':'bc224f56132d652ea8eb3d18b9de4e9fd31a8e06','works':[39095,39120],
      'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,'automatic_promotions':0,
      'authorization':'one successor campaign with AC reactivation; no new autonomous sequence',
      'recurring_lanes':{
        'blind_halo':'fresh four-client sentinel before current frontier/literature',
        'conditioned_halo':'all15 hard obligation cards and standing residual ASTs unchanged',
        'corpus':'three bounded primary-source readings from read-only mirror',
        'orthogonal_reopening':'historical regular-sequence guard plus guarded projective-period route',
        'independent_review':'Hodge/corpus,solid,spectral,native,AC,source-search,finalintegration',
        'trajectory_policy':'five grouped mathematical families, readiness evaluated, training off',
        'ML_training':'deferred: no measured independent temporal/whole-lineage gain',
        'categorical_kahler':'compact no-change receipt',
        'discrete_lie':'abelian finite-cover client advances; no building/rigidity discharge',
        'AC':'new cyclic-streaming native compiler, infinite cost theorem, prospective structural panel'},
      'validation':'theory279-validation.json','synthesis':'theory279.md',
      'bulk_historical_review_percentage_changed':False,'history_rewritten':False,
      'sibling_mutations':False,'archives_split':False,
      'successor':'actual compact-support trace; native coefficient dg algebra; persistent Fourier finite-image limits; cost-aware AC primitive-core proposals; fresh source-to-supplied-mechanism questions'}))
    print({'closure_artifacts':len(rows)})
