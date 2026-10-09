"""Root additive qualification of inherited prospect guards; no row rewrite."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
facets=read('theory361-commitment-adjudication-v3.json')['new_parent_attached_facets']
selected=[]
for f in facets:
    if f['facet_id'] not in {'t361-cm-elliptic-cube-map-resolution','t361-elliptic-cone-compact-cycle-correspondence'}:continue
    selected.append(dict(facet_id=f['facet_id'],historical_prospect_guards=f['guards'],
        current_interpretation='Characteristic zero is retained. The no-descent guard qualifies the chosen eta=-zeta3^2 map, K-marking and CM endomorphisms. The alternative eta=-1 map and ordered smooth resolution are Q-defined; ten root(-1) elliptic cones are Q-defined. No marked GL10 comparison, integral inverse, all-cone spanning or descent of CM endomorphisms is supplied.',
        current_guards=['actual compact Fermat cubic target; no standing Hodge/KS cast',
            'eta=-1 Q-defined alternative distinct from chosen K-marked map',
            'degree9 not integral H3 inverse',
            'compact complete-fibre cycles need separate affine boundary filling',
            'individual rank2 three-saturation does not imply total-cone-sum saturation',
            'no native GL10 marking, full span or descent of marked CM operators inferred']))
assert len(selected)==2
data=dict(schema='Theory361CurrentCompactGuardRefinement-v1',adjudicated_by='root',
    root_proof=pin('theory361-compact-adjudication.md'),
    affected_current_context=pin('theory361-commitment-adjudication-v3.json'),
    preserved_publication=pin('theory361-compact-publication.json'),
    interpretations=selected,mathematical_rows_rewritten=0,automatic_promotions=0,
    reason='Prospect guards copied into append-only actual-result rows left an ambiguous blanket reading. This additive current meaning distinguishes the chosen K-marked map from the proved Q-defined alternative. It promotes no missing native target map.',
    application='Current receiver interpretation accompanies the frozen atlas/grammar/facet rows; historical bytes and source-specific guards remain preserved.')
p=R/'theory361-compact-guard-refinement.json';assert not p.exists();p.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
print('PASS two compact prospect field guards qualified; original rows preserved')
