"""Final digest inventory, without rewriting historical evidence."""
import json
from theory257_adjudication import ROOT, file_sha, install, json_data

def build():
    v=json.loads((ROOT/'theory272-validation.json').read_text())
    assert v['atlas_roundtrip'] and len(v['current_seven_surfaces_eight_recipes'])==8
    assert v['global_benchmark_discharge']==0
    paths=set()
    for pattern in ('theory272*.md','theory272*.json','theory272*.jsonl','theory272*.b64','apoly/*theory272*.py',
        'env-lean/EnvLean/Theory272*.lean','atlas-deltas/theory272/**/*','halo-deltas/theory272/**/*',
        'evidence/Theory272-*.json'):
        paths.update(p for p in ROOT.glob(pattern) if p.is_file())
    paths.update(ROOT/f'work-{n}.md' for n in range(38888,38920))
    paths.update(ROOT/p for p in ('search-manual.md','search-current.json','apoly/atlas_search.py','global-relation-complex-roadmap.md'))
    paths.discard(ROOT/'theory272-closure.json')
    rows=[{'path':str(p.relative_to(ROOT)),'sha256':file_sha(p),'bytes':p.stat().st_size} for p in sorted(paths)]
    install('theory272-closure.json',json_data({
        'schema':'Theory272Closure-v1','baseline':'a436032b688980c514780ae6f0e5e21968ab7c75',
        'works':[38888,38919],'artifacts':rows,'artifact_count':len(rows),'scope_complete':True,
        'mathematical_frontiers_still_open':True,'automatic_promotions':0,
        'recurring_lanes':{'blind_four_client_halo':'fresh before campaign and corpus',
            'corpus':'read-only mirrored elevator/solid foundations and2026 perfect-twist reconstruction',
            'orthogonal_surprise':'two-probe P1 reconstruction; no solid adapter',
            'independent_reviews':'rotated mathematical, source, exact word, finite algebra, retrieval and wrapper review',
            'trajectory_policy':'four canonical families and equal-budget symbolic evidence; readiness evaluated',
            'ML_training':'deferred: missing temporal and whole-lineage holdouts',
            'kahler':'no-change sentinel','discrete_lie':'no-change sentinel'},
        'validation':'theory272-validation.json','synthesis':'theory272.md',
        'bulk_historical_adjudication_percentage_changed':False,'history_rewritten':False,
        'sibling_mutations':False,'archives_split':False}))
    print({'closure_artifacts':len(rows)},flush=True)

if __name__=='__main__':build()
