"""Close the requested single campaign after reviewed publication and CLI checks."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def close():
    validation=read('theory285-validation.json')
    assert validation['atlas_roundtrip'] and validation['parent_prefixes_preserved']
    assert len(validation['commands'])==9 and validation['grammar_count']==44609
    assert validation['coordinate_count']==672 and validation['automatic_promotions']==0
    assert validation['configuration_snapshot_matches'] and validation['manual_snapshot_matches']
    review=read('theory285-publication-review.json')
    assert review['verdict']=='accept within pinned receiver guards and append-only clarification'
    assert all(file_sha(ROOT/p)==h for p,h in review['pins'].items())
    assert review['counts']['work_addresses']==38 and review['counts']['grammar_added']==15
    assert not any(row['blocking'] for row in review['clarifications'])
    search=read('theory285-search-review.json')
    assert all(file_sha(ROOT/p)==h for p,h in search['artifact_pins'].items())
    assert search['successful_original_runtime_reconstruction']['receipt_exact_reconstruction']
    endpoint=read('theory285-endpoint-review.json')
    assert endpoint['accepted'] is True
    assert all(file_sha(ROOT/p)==h for p,h in endpoint['pins'].items())
    install('theory285-final-review.json',json_data({'schema':'Theory285FinalReview-v1',
      'reviewer':'main, integrating independent reviews and live validation',
      'verdict':'accept completed scoped campaign','scope_complete':True,
      'publication_review':pin('theory285-publication-review.json'),
      'search_review':pin('theory285-search-review.json'),
      'endpoint_repair_review':pin('theory285-endpoint-review.json'),
      'mathematical_reviews':validation['independent_reviews'],
      'validation':pin('theory285-validation.json'),
      'clarifications':pin('theory285-guard-clarifications.md'),
      'synthesis':pin('theory285.md'),'automatic_promotions':0,
      'global_benchmark_solution':False,'new_source_record_bindings':0,
      'open_scope_blockers':[]}))
    paths=set()
    for pattern in ['theory285*','apoly/*theory285*.py','env-lean/EnvLean/Theory285*.lean',
        'atlas-deltas/theory285/**/*','halo-deltas/theory285/**/*',
        'evidence/Theory285-*','search-examples/t285-*']:
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(39285,39323))
    paths.update(ROOT/p for p in ['search-manual.md','search-current.json','global-relation-complex-roadmap.md'])
    paths.discard(ROOT/'theory285-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory285-closure.json',json_data({'schema':'Theory285Closure-v1',
       'baseline':'4363af2c3b90c30877ca7ac03c3569b37d6d3961',
       'works':[39285,39322],'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,
       'authorization':'one requested extended successor campaign',
       'synthesis':'theory285.md','validation':'theory285-validation.json',
       'final_review':'theory285-final-review.json',
       'recurring_lanes':{
         'blind_halo':'fresh bounded four-client sentinel before frontier/literature exposure',
         'conditioned_halo':'three scoped advances,15 unchanged open hard gates',
         'Kahler':'no-change sentinel',
         'corpus':'read-only exact-source and orthogonal coefficient-detection roles',
         'trajectory':'seven grouped outcome-curated families; readiness evaluated',
         'training':'deferred: no temporal/whole-lineage independent holdout evidence',
         'AC':'16 prospectively frozen sources; fully paid descent;5 to6 successes at338 to504 calls',
         'compression':'paid typed AST implementation; negative calibration and modest single-family serialization, no ranking gain'},
       'automatic_promotions':0,'history_rewritten':False,'mirror_mutations':False,
       'bulk_historical_review_percentage_changed':False,
       'successor':'original-octic transport and admissible family; supplied-linear higher ideals; finite-query spectral tails; residue jets and guarded contours; broader paid AC terminal comparison; actual completed-algebra mechanism workload'}))
    assert all(file_sha(ROOT/r['path'])==r['sha256'] for r in rows)
    print({'closure_artifacts':len(rows),'works':38,'automatic_promotions':0})

if __name__=='__main__':close()
