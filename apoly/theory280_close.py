"""Close the single authorized successor after independent review and validation."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

if __name__=='__main__':
    v=json.loads((ROOT/'theory280-validation.json').read_text())
    assert v['atlas_roundtrip'] and v['parent_prefixes_preserved']
    assert len(v['all_seven_CLI_surfaces_nine_recipes'])==9
    assert v['global_benchmark_discharge']==0
    paths=set()
    for pattern in ('theory280*.md','theory280*.json','theory280*.jsonl',
                    'apoly/*theory280*.py','env-lean/EnvLean/Theory280*.lean',
                    'atlas-deltas/theory280/**/*','halo-deltas/theory280/**/*',
                    'evidence/Theory280-*.json','evidence/theory280/**/*','search-examples/t280-*.json'):
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39121,39155))
    paths.update(ROOT/p for p in ('search-manual.md','search-current.json',
      'apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory280-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size}
      for p in sorted(paths)]
    install('theory280-closure.json',json_data({'schema':'Theory280Closure-v1',
      'baseline':'e46e760af8b05f00c936f682456d6a20d09f3776','works':[39121,39154],
      'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,'automatic_promotions':0,
      'authorization':'one requested successor with corrected Wave37 opportunities; no new autonomous sequence',
      'recurring_lanes':{
        'blind_halo':'fresh four-client sentinel before current frontier/literature',
        'conditioned_halo':'all15 hard obligation cards and standing residual ASTs unchanged',
        'corpus':'two selected primary-source packets from read-only mirror; DLMF normalization browsed separately',
        'orthogonal_reopening':'relative mixed-cone weight guard; controlled split-Gamma confluence',
        'independent_review':'Hodge/corpus,solid,spectral,Mellin,native,AC,source-search,finalintegration',
        'trajectory_policy':'six grouped mathematical families, readiness evaluated, training off',
        'ML_training':'deferred: no measured independent temporal/whole-lineage gain',
        'categorical_kahler':'compact no-change receipt',
        'discrete_lie':'abelian finite-cover client advances; no building/rigidity discharge',
        'AC':'paid Nielsen-coordinate transport, infinite guarded family and cost-aware structural panel'},
      'validation':'theory280-validation.json','synthesis':'theory280.md',
      'bulk_historical_review_percentage_changed':False,'history_rewritten':False,
      'sibling_mutations':False,'archives_split':False,
      'successor':'actual compact trace evaluation; native scalar centralizers; multi-component spectral families; Pareto paid AC; two-parameter Gamma collision; producer-aware reading roles'}))
    print({'closure_artifacts':len(rows)})
