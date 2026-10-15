"""Character-level nonvanishing of the actual graph and Fermat-line cycles."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file());D=Path(__file__).parent
ap='campaign-code/theory419/analytic/octic-fermat-pullback-output-v1.json'
ep='campaign-code/theory419/root/octic/exceptional-characters-output-v1.json'
a=json.loads((ROOT/ap).read_text());e=json.loads((ROOT/ep).read_text())
hol=[tuple(t['character']) for t in a['holomorphic_terms']]
anti=[tuple((-v)%8 for v in x) for x in hol]
surface=[(2,2,6,6),(6,6,2,2)]
selected={(tuple(r['source'][0]),tuple(r['source'][1]),tuple(r['source'][2])) for r in e['selected_main_characters']}
rows=[]
for direction,left,right in [('holomorphic-antiholomorphic',hol,anti),('antiholomorphic-holomorphic',anti,hol)]:
 for s in left:
  for t in right:
   for f in surface:
    if (s,t,f) in selected:
     target=[s[0],s[1],f[2],t[0],t[1],f[3]]
     rows.append(dict(source=[s,t,f],target=target,direction=direction,
                      coefficient_nonzero_reason='Product of nonzero actual quotient differential coefficients, nonzero degree6 isogeny eigenvalue, nondegenerate elliptic cup normalization, and nonzero D-plus/minus component.'))
assert len(rows)==4
native=json.loads((ROOT/'theory293-hodge.json').read_text())['characters']
indices=[native.index(r['target']) for r in rows]
assert set(indices)=={6,9,14,17}
assert all(sum(tuple(r['source'][2])==f for r in rows)==2 for f in surface)
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory419ActualOcticSelectedSurfaceNonzero-v1',status='EXACT-CHARACTER-COMBINER-WITH-WRITTEN-GRAPH-PROOF',automatic_promotions=0,
         inputs=[pin(p) for p in [ap,ep,'theory293-hodge.json','theory294-hodge.md','theory296-relative.md']],
         surviving_graph_surface_characters=rows,original_residue_rows_zero_based=indices,
         complex_surface_eigen_combinations='D0+iD1 and D0-iD1 have disjoint nonzero surface-character support.',
         rational_selected_cycle_rank=2,initial_marked_plane='span_Q(A+C-D, B+C+D)',
         authority='Requires the actual graph-class formula, selected transfer proof, flat cycle family, and Theory293/294 rational Hodge exhaustion; this enumeration alone proves none of them.',
         residuals=['Exact2x2 rational change-of-basis to the ordered V1 basis is still uncomputed.',
                    'Original24 integral/Pham normalization, coefficient bounds and special-fiber extensions remain.',
                    'No Chow equality or general reconstruction algorithm is asserted.'])
(D/'selected-surface-nonzero-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status=out['status'],rows=indices,rank=2)))
