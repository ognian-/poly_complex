"""Close one campaign only after actual validation and independent review."""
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
    v=read('theory288-validation.json');p=read('theory288-publication.json')
    assert v['parent_prefixes_preserved'] and v['atlas_roundtrip']
    assert len(v['commands'])==10 and v['grammar_count']==44654 and v['coordinate_count']==702
    assert (v['native_rules'],v['native_interfaces'],v['literal_objects'])==(94,100,54)
    assert v['configuration_snapshot_matches'] and v['manual_snapshot_matches']
    assert (p['work_addresses'],p['coordinates_added'],p['grammar_added'])==(32,7,14)
    formal=read('theory288-formal.json');assert formal['exit_code']==0 and 'sorryAx' not in formal['stdout']
    assert read('theory288-conditioned-halo.json')['all_fifteen_hard_gates_remain_open']
    policy=read('theory288-policy.json');assert not policy['training_enabled']
    assert policy['native_service_grouped_with']=={'shifted-gamma-contour-exact':'mellin','dual-path-defect-exact':'search'}
    reviews=[r['path'] for r in v['independent_reviews']]+['theory288-publication-review.json']
    for r in reviews:
        if r.endswith('.json'):check_pins(read(r))
    pub=read('theory288-publication-review.json')
    # Independent verdict is read and main-adjudicated; a vote is not a proof.
    assert pub['all_assertions_passed'] is True
    assert 'accepts the final generated artifacts' in (ROOT/'theory288-publication-review.md').read_text()
    install('theory288-final-review.json',json_data({'schema':'Theory288FinalReview-v1',
      'verdict':'accept scoped filtered obstruction and native conormal campaign; all explicit guards retained',
      'reviewer':'main proof adjudication and independent cross-reviews',
      'validation':pin('theory288-validation.json'),'reviews':[pin(r) for r in reviews],
      'publication_clarifications':pin('theory288-publication-clarifications.md'),
      'corpus_scope':pin('theory288-corpus.md'),
      'inherited_policy_correction':pin('theory286-policy-correction.json'),
      'synthesis':pin('theory288.md'),'open_scope_blockers':[],
      'new_source_record_bindings':0,'automatic_promotions':0,'global_benchmark_solution':False}))
    paths=set()
    for pattern in ['theory288*','apoly/*theory288*','tests/test_theory288*.py',
      'env-lean/EnvLean/Theory288*.lean','atlas-deltas/theory288/**/*','halo-deltas/theory288/**/*',
      'evidence/Theory288-*','search-examples/t288-*','theory288-solid-freeze/**/*']:
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39396,39428))
    paths.update(ROOT/p for p in ['search-current.json','search-manual.md','global-relation-complex-roadmap.md'])
    paths.discard(ROOT/'theory288-closure.json')
    rows=[{**pin(str(p.relative_to(ROOT))),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory288-closure.json',json_data({'schema':'Theory288Closure-v1',
      'baseline':'d1f3f9f7a3e9fc6a0ce5845c44e198d4af49c250','works':[39396,39427],
      'scope_complete':True,'authorization':'one requested successor campaign',
      'artifacts':rows,'artifact_count':len(rows),'synthesis':'theory288.md',
      'validation':'theory288-validation.json','final_review':'theory288-final-review.json',
      'recurring_lanes':{'blind_halo':'fresh4clients beforeliterature;15gates unchanged',
        'conditioned_halo':'actual Hodge plane obstructed; native conormal survives; unknown scalar frame; Kahler nochange',
        'corpus':'post-blind Markarian and residue sources; nearby-cycle crossreview; primary DLMF; readonly',
        'orthogonal_reopening':'certified zero-loop nonmonomial dual path receiver and extension-sensitive observers',
        'trajectory':'6 dependent curated families;55 first-round probes+3 feedback;3 observer repairs',
        'training':'no-op due unmet temporal/lineage holdout gate; no weights orRL',
        'AC':'16 fresh and10 inherited unresolved;64/256/512 reserves;no gain and no new completion executions',
        'formal':'4kernelchecked algebraic lemmas; deeper proofs remain written'},
      'automatic_promotions':0,'mirror_mutations':False,'history_rewritten':False,
      'bulk_historical_review_percentage_changed':False,
      'successor':'actual Hodge obstruction complement; conormal classification and twisted extension-sensitive search; short-word frame recovery; unequal Gamma powers; completion-reserved AC'}))
    check_pins(read('theory288-closure.json'))
    print({'closed_artifacts':len(rows),'works':32,'automatic_promotions':0})
if __name__=='__main__':close()
