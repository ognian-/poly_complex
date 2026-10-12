"""Exact address probes on both separately pinned grammar scopes."""
import json
import sys
from dataclasses import asdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'apoly'))
from theory253_global_index import grammar_chain

targets=['CycleClassMap','AlgebraicCycleFamily','FilteredPeriodComparison',
    'OffDiagonalResponse','GeometricMorphism','SameObjectComparison','NonlinearMomentCorrespondence']
results=[]
for scope in ['theory368','theory388']:
    manifest=f'atlas-deltas/{scope}/grammar-manifest.json'
    rows,handles=grammar_chain(ROOT,manifest)
    results.append(dict(manifest=manifest,rows=len(rows),
        matches={t:[dict(declaration=r,source=asdict(handles[r['id']]))
            for r in rows if r.get('output_sort')==t] for t in targets},
        semantic_executable_flag_is_not_current_native_binding=True))
print(json.dumps(dict(schema='Theory389ExactTwoScopeGrammarSentinel-v1',
    results=results,automatic_promotions=0,native_execution=False,atlas_mutations=0),indent=2))
