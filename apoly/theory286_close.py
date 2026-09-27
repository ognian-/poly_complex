"""Close exactly one reviewed campaign after current-backend validation."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def check_pins(value):
    if isinstance(value,dict):
        if isinstance(value.get('path'),str) and isinstance(value.get('sha256'),str):
            p=ROOT/value['path']
            if p.is_file():assert file_sha(p)==value['sha256'],str(p)
        for v in value.values():check_pins(v)
    elif isinstance(value,list):
        for v in value:check_pins(v)

def close():
    v=read('theory286-validation.json');p=read('theory286-publication.json')
    assert v['parent_prefixes_preserved'] and v['atlas_roundtrip']
    assert len(v['commands'])==10 and v['grammar_count']==44624 and v['coordinate_count']==683
    assert v['native_rules']==90 and v['native_interfaces']==96 and v['literal_objects']==54
    assert v['configuration_snapshot_matches'] and v['manual_snapshot_matches']
    assert p['work_addresses']==38 and p['coordinates_added']==11 and p['grammar_added']==15
    correction=read('theory286-policy-correction.json');check_pins(correction)
    assert correction['replacement']=={'gamma-collision-residue-exact':'mellin','regular-algebra-defect-exact':'search'}
    reviews=[r['path'] for r in v['independent_reviews']]+['theory286-publication-review.json']
    for r in reviews:check_pins(read(r))
    review=read('theory286-publication-review.json')
    # Main confirms the independent review below; no implicit truth-by-vote.
    assert review['verdict']=='accept with required append-only policy/crossedge clarification'
    assert read('theory286-formal.json')['exit_code']==0
    assert 'sorryAx' not in read('theory286-formal.json')['stdout']
    assert read('theory286-conditioned-halo.json')['all_fifteen_hard_gates_remain_open']
    assert not read('theory286-policy.json')['training_enabled']
    install('theory286-final-review.json',json_data({'schema':'Theory286FinalReview-v1',
      'reviewer':'main receiver-local integration and independent cross-reviews',
      'verdict':'accept scoped completed campaign with append-only policy clarification',
      'validation':pin('theory286-validation.json'),'publication_review':pin('theory286-publication-review.json'),
      'mathematical_reviews':[pin(r) for r in reviews],
      'policy_effective_override':pin('theory286-policy-correction.json'),
      'policy_explanation':pin('theory286-policy-clarification.md'),
      'baseline_work_address_erratum':pin('theory286-baseline-erratum.md'),
      'default_current_replay':'all10 documented CLI commands including both new services passed',
      'synthesis':pin('theory286.md'),'open_scope_blockers':[],
      'automatic_promotions':0,'new_source_record_bindings':0,'global_benchmark_solution':False}))
    paths=set()
    for pattern in ['theory286*','apoly/*theory286*.py','tests/test_theory286*.py',
      'env-lean/EnvLean/Theory286*.lean','atlas-deltas/theory286/**/*','halo-deltas/theory286/**/*',
      'evidence/Theory286-*','search-examples/t286-*']:
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39323,39361))
    paths.update(ROOT/p for p in ['search-current.json','search-manual.md','global-relation-complex-roadmap.md'])
    paths.discard(ROOT/'theory286-closure.json')
    rows=[{**pin(str(p.relative_to(ROOT))),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory286-closure.json',json_data({'schema':'Theory286Closure-v1',
      'baseline':'602b9d73479d75ce232e52a66a7928abd61b2dc7','works':[39323,39360],
      'scope_complete':True,'authorization':'one requested successor campaign','artifacts':rows,'artifact_count':len(rows),
      'synthesis':'theory286.md','validation':'theory286-validation.json','final_review':'theory286-final-review.json',
      'policy_effective_override':pin('theory286-policy-correction.json'),
      'policy_explanation':pin('theory286-policy-clarification.md'),
      'baseline_work_address_erratum':pin('theory286-baseline-erratum.md'),
      'recurring_lanes':{'blind_halo':'fresh4clients before literature;15 gates unchanged',
        'conditioned_halo':'three scoped client advances;Kahler no-change',
        'corpus':'readonly exact-source and orthogonal representation reopening',
        'trajectory':'7 grouped outcome-curated families;45 construction calls+2 feedback repairs',
        'training':'deferred by unmet temporal/lineage holdout readiness',
        'AC':'64 frozen sources;18 to29 certificates at higher work;not binding-budget result',
        'formal':'4 kernel-checked algebraic lemmas;deep analytic/geometric results remain written'},
      'automatic_promotions':0,'history_rewritten':False,'mirror_mutations':False,
      'bulk_historical_review_percentage_changed':False,
      'successor':'nearby-cycle transport and relative moving;all-power native tensor separators;finite observation budgets;Gamma contour tails;new independent regular-module clients;binding-budget AC acquisition'}))
    check_pins(read('theory286-closure.json'))
    print({'closed_artifacts':len(rows),'works':38,'automatic_promotions':0})

if __name__=='__main__':close()
