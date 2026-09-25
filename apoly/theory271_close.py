"""Inventory the completed campaign without changing prior evidence."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
def build():
    v=json.loads((ROOT/'theory271-validation.json').read_text())
    assert v['atlas_roundtrip'] and len(v['current_seven_surfaces_eight_recipes'])==8
    assert v['scoped_native_exchange_discharge']==1 and v['global_benchmark_discharge']==0
    paths=set()
    for pattern in('theory271*.md','theory271*.json','theory271*.jsonl','apoly/*theory271*.py',
      'env-lean/EnvLean/Theory271*.lean','atlas-deltas/theory271/**/*','halo-deltas/theory271/**/*',
      'evidence/Theory271-*.json','evidence/theory271-*'):
        paths.update(p for p in ROOT.glob(pattern)if p.is_file())
    paths.update(ROOT/f'work-{n}.md'for n in range(38860,38888))
    paths.update(ROOT/p for p in('search-manual.md','search-current.json','apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory271-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size}for p in sorted(paths)]
    install('theory271-closure.json',json_data({'schema':'Theory271Closure-v1',
      'baseline':'5ae54e5242d25db93bb6edf98750a9483f1044e6','works':[38860,38887],
      'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,'mathematical_frontiers_still_open':True,
      'automatic_promotions':0,'recurring_lanes':{'blind_four_client_halo':'fresh before literature',
      'read_only_corpus':'exact solid/elevator sources and bounded2026 square-complex sentinel',
      'independent_reviews':'rotated proof, native AC reconstruction, analytic, source-card and code reviews',
      'orthogonal_surprise':'AB6 opens all-solid exchange; combinatorial intersection complex is not Chow receiver',
      'trajectory_policy':'four canonical mathematical families and alternate proofs exported',
      'ML_training':'readiness evaluated; deferred for missing independent holdouts',
      'kahler':'no-change sentinel','discrete_lie':'no-change sentinel'},
      'validation':'theory271-validation.json','synthesis':'theory271.md',
      'scoped_exchange_discharge':True,'perfectoid_receiver_transport_open':True,
      'bulk_historical_adjudication_percentage_changed':False,
      'history_rewritten':False,'sibling_mutations':False,'archives_split':False}))
    print({'closure_artifacts':len(rows)})
if __name__=='__main__':build()
