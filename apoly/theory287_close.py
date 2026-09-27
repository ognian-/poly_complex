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
    v=read('theory287-validation.json');p=read('theory287-publication.json')
    assert v['parent_prefixes_preserved'] and v['atlas_roundtrip']
    assert len(v['commands'])==10 and v['grammar_count']==44640 and v['coordinate_count']==695
    assert (v['native_rules'],v['native_interfaces'],v['literal_objects'])==(92,98,54)
    assert v['configuration_snapshot_matches'] and v['manual_snapshot_matches']
    assert (p['work_addresses'],p['coordinates_added'],p['grammar_added'])==(35,12,16)
    formal=read('theory287-formal.json');assert formal['exit_code']==0 and 'sorryAx' not in formal['stdout']
    assert read('theory287-conditioned-halo.json')['all_fifteen_hard_gates_remain_open']
    policy=read('theory287-policy.json');assert not policy['training_enabled']
    assert policy['native_service_grouped_with']=={'paired-gamma-contour-exact':'mellin','path-algebra-defect-exact':'search'}
    reviews=[r['path'] for r in v['independent_reviews']]+['theory287-publication-review.json']
    for r in reviews:check_pins(read(r))
    pub=read('theory287-publication-review.json')
    # Independent verdict is read and main-adjudicated; a vote is not a proof.
    assert 'accept' in str(pub.get('verdict','')).lower(),pub.get('verdict')
    install('theory287-final-review.json',json_data({'schema':'Theory287FinalReview-v1',
      'verdict':'accept completed scoped campaign with explicit polynomial-ideal placement clarification',
      'reviewer':'main proof adjudication and independent cross-reviews',
      'validation':pin('theory287-validation.json'),'reviews':[pin(r) for r in reviews],
      'polynomial_ideal_placement':pin('theory287-polynomial-ideal-clarification.md'),
      'corpus_scope':pin('theory287-corpus-scope.md'),
      'inherited_policy_correction':pin('theory286-policy-correction.json'),
      'synthesis':pin('theory287.md'),'open_scope_blockers':[],
      'new_source_record_bindings':0,'automatic_promotions':0,'global_benchmark_solution':False}))
    paths=set()
    for pattern in ['theory287*','apoly/*theory287*','tests/test_theory287*.py',
      'env-lean/EnvLean/Theory287*.lean','atlas-deltas/theory287/**/*','halo-deltas/theory287/**/*',
      'evidence/Theory287-*','search-examples/t287-*']:
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39361,39396))
    paths.update(ROOT/p for p in ['search-current.json','search-manual.md','global-relation-complex-roadmap.md'])
    paths.discard(ROOT/'theory287-closure.json')
    rows=[{**pin(str(p.relative_to(ROOT))),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory287-closure.json',json_data({'schema':'Theory287Closure-v1',
      'baseline':'4a719a077e991d952d7a7a534bce4a0eb481b29b','works':[39361,39395],
      'scope_complete':True,'authorization':'one requested successor campaign',
      'artifacts':rows,'artifact_count':len(rows),'synthesis':'theory287.md',
      'validation':'theory287-validation.json','final_review':'theory287-final-review.json',
      'recurring_lanes':{'blind_halo':'fresh4clients beforeliterature;15gates unchanged',
        'conditioned_halo':'Hodge nearby survival,condensed regularity,spectral budgets;Kahler nochange',
        'corpus':'4 freshly read mirrored sources,2 inherited provenance pins;readonly',
        'orthogonal_reopening':'actual weighted path corners and monomial relation receiver',
        'trajectory':'7 dependent curated families;50 first-round probes+3 feedback;2 repairs+1 noop',
        'training':'no-op due unmet temporal/lineage holdout gate; no weights orRL',
        'AC':'24freshsources;binding16/64/256reserves;oneaddedsolution at64and256',
        'formal':'4kernelchecked algebraic lemmas; deeper proofs remain written'},
      'automatic_promotions':0,'mirror_mutations':False,'history_rewritten':False,
      'bulk_historical_review_percentage_changed':False,
      'successor':'filtered-period persistence and native conormal structure;frame invariants;unequal Gamma contours;relation-bearing path actions;paid AC escape composition'}))
    check_pins(read('theory287-closure.json'))
    print({'closed_artifacts':len(rows),'works':35,'automatic_promotions':0})
if __name__=='__main__':close()
