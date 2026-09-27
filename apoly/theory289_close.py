"""Final append-only correction and closure after current endpoint validation."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def check_pins(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
            p=ROOT/v['path']
            if p.is_file():assert file_sha(p)==v['sha256'],str(p)
        for x in v.values():check_pins(x)
    elif isinstance(v,list):
        for x in v:check_pins(x)
def close():
    original=read('theory289-validation.json');v=deepcopy(original);p=read('theory289-publication.json')
    # The validator began before the independently caught self-pin erratum.
    # Keep its complete CLI/math execution record and append the corrected review link.
    v['independent_reviews']=[pin('theory289-review-hodge-v2.json') if r['path']=='theory289-review-hodge.json' else r for r in v['independent_reviews']]
    v['review_pin_addendum']={'parent':pin('theory289-validation.json'),'erratum':pin('theory289-review-pin-erratum.md'),
      'execution_results_changed':False,'mathematical_claims_changed':False}
    install('theory289-validation-v2.json',json_data(v))
    assert v['parent_prefixes_preserved'] and v['atlas_roundtrip']
    assert len(v['commands'])==10 and v['grammar_count']==44670 and v['coordinate_count']==710
    assert (v['native_rules'],v['native_interfaces'],v['literal_objects'])==(96,102,54)
    assert v['configuration_snapshot_matches'] and v['manual_snapshot_matches']
    assert (p['work_addresses'],p['coordinates_added'],p['grammar_added'])==(32,8,16)
    assert 'Ran 53 tests' in v['new_tests']['stderr'] and 'OK' in v['new_tests']['stderr']
    assert 'Ran 11 tests' in v['operator_tests']['stderr'] and 'OK' in v['operator_tests']['stderr']
    formal=read('theory289-formal.json');assert formal['exit_code']==0 and 'sorryAx' not in formal['stdout']
    assert read('theory289-conditioned-halo.json')['all_fifteen_hard_gates_remain_open']
    policy=read('theory289-policy.json');assert not policy['training_enabled'] and policy['frozen_workload_calls']==36
    assert policy['native_service_grouped_with']=={'unequal-gamma-contour-exact':'mellin','square-zero-extension-exact':'search'}
    reviews=[r['path'] for r in v['independent_reviews']]+['theory289-publication-review.json']
    for r in reviews:
        if r.endswith('.json'):check_pins(read(r))
    pub=read('theory289-publication-review.json');assert pub['all_assertions_passed'] is True
    assert 'accepts the final generated artifacts' in (ROOT/'theory289-publication-review.md').read_text()
    check_pins(v)
    install('theory289-final-review.json',json_data({'schema':'Theory289FinalReview-v1',
      'verdict':'accept extension-sensitive reconstruction with all scoped guards and AC cost correction',
      'validation':pin('theory289-validation-v2.json'),'reviews':[pin(r) for r in reviews],
      'synthesis':pin('theory289.md'),'successor':pin('theory289-successor-seed.md'),
      'late_advisory_not_atlas_admitted':pin('theory289-finite-Q-separator.json'),
      'open_scope_blockers':[],'new_source_record_bindings':0,'automatic_promotions':0,'global_benchmark_solution':False}))
    paths=set()
    for pattern in ['theory289*','apoly/*theory289*','env-lean/EnvLean/Theory289*.lean',
       'atlas-deltas/theory289/**/*','halo-deltas/theory289/**/*','evidence/Theory289-*','search-examples/t289-*']:
        paths.update(q for q in ROOT.glob(pattern) if q.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39428,39460))
    paths.update(ROOT/q for q in ['search-current.json','search-manual.md','global-relation-complex-roadmap.md'])
    paths.discard(ROOT/'theory289-closure.json')
    rows=[{**pin(str(q.relative_to(ROOT))),'bytes':q.stat().st_size} for q in sorted(paths)]
    install('theory289-closure.json',json_data({'schema':'Theory289Closure-v1',
      'baseline':'a67a2ee947b8f68c9070259f4c5ca86d0bc01d62','works':[39428,39459],
      'scope_complete':True,'authorization':'one requested successor campaign','artifacts':rows,'artifact_count':len(rows),
      'synthesis':'theory289.md','validation':'theory289-validation-v2.json','final_review':'theory289-final-review.json',
      'recurring_lanes':{'blind_halo':'fresh4 clients beforeliterature;15 gates unchanged',
        'conditioned_halo':'actual complex Hodge exclusion; native conormal classification; unknown-scale allword recovery; Kahler unchanged',
        'corpus':'post-blind readonly residue, nearby-cycle, regular-projective and cyclic-matrix sources; primary DLMF',
        'orthogonal_reopening':'cyclic noncommuting module is not regular; late finite-Q obstruction advisory',
        'trajectory':'6 grouped curated families;36 frozen probes+3feedback;2repairs1noop',
        'training':'not ready: no temporal/lineage holdouts; no weights/RL',
        'AC':'12 fresh10 inherited; online budget gains fail strict prefix charging at64; no inherited hard solve',
        'formal':'4 actual Lean algebraic kernels; deep proofs remain written'},
      'automatic_promotions':0,'mirror_mutations':False,'history_rewritten':False,
      'bulk_historical_review_percentage_changed':False,
      'successor':'coefficient-aware noncentral higher extensions; actual Hodge period kernels; economical spectral support; unequal Mellin families; fully charged AC'}))
    check_pins(read('theory289-closure.json'));print({'closed_artifacts':len(rows),'works':32,'automatic_promotions':0})
if __name__=='__main__':close()
