"""Final digest inventory, without rewriting historical evidence."""
import json
from theory257_adjudication import ROOT, file_sha, install, json_data

def build():
    v=json.loads((ROOT/'theory273-validation.json').read_text())
    assert v['atlas_roundtrip'] and len(v['current_seven_surfaces_eight_recipes'])==8
    assert v['global_benchmark_discharge']==0
    paths=set()
    for pattern in ('theory273*.md','theory273*.json','theory273*.jsonl','theory273*.b64','theory273*.txt','apoly/*theory273*.py',
        'env-lean/EnvLean/Theory273*.lean','atlas-deltas/theory273/**/*','halo-deltas/theory273/**/*',
        'evidence/Theory273-*.json','search-examples/t273-*.json'):
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(38920,38954))
    paths.update(ROOT/p for p in ('search-manual.md','search-current.json','apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory273-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory273-closure.json',json_data({
        'schema':'Theory273Closure-v1','baseline':'9818c18f346d2bcf818899c29c0610f5afb654ae',
        'works':[38920,38953],'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,
        'mathematical_frontiers_still_open':True,'automatic_promotions':0,
        'recurring_lanes':{'blind_four_client_halo':'fresh before campaign and corpus',
            'corpus':'read-only mirrored solid foundations and2026 perfect-generator/projective-diagonal source',
            'orthogonal_surprise':'P2 designated-probe hostiles and equal-value skyscrapers; no solid adapter',
            'independent_reviews':'rotated mathematical, source, exact word, finite algebra, retrieval and wrapper review',
            'trajectory_policy':'five canonical families and equal-budget symbolic evidence; readiness evaluated',
            'ML_training':'deferred: missing temporal and whole-lineage holdouts',
            'kahler':'no-change sentinel','discrete_lie':'no-change sentinel'},
        'validation':'theory273-validation.json','synthesis':'theory273.md',
        'bulk_historical_adjudication_percentage_changed':False,'history_rewritten':False,
        'sibling_mutations':False,'archives_split':False}))
    print({'closure_artifacts':len(rows)},flush=True)

if __name__=='__main__':build()
