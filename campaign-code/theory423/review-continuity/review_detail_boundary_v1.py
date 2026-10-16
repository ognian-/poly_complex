"""Independent variance reconstruction and exact inherited refinement boundary."""
from common_v1 import *
from fractions import Fraction as F
import re
I,IN,S,B,T,ctx,V,ctxby,op=opening();sp=D+'analytic/period-haar-output-v1.json';raw=read(sp)['cell_means'];boxes=[]
for z in raw:
 parts=re.findall(r'\[([^\]]+)\]',z);assert len(parts)==2
 boxes.append([(F(t.split('+/-')[0].strip()or'0')-F(t.split('+/-')[1].strip()),F(t.split('+/-')[0].strip()or'0')+F(t.split('+/-')[1].strip()))for t in parts])
# Direct child-minus-parent residuals, squared and weighted by each child's mass1/8.
lo=hi=F(0)
for j in range(4):
 for k in range(2):
  a,b=boxes[2*j][k],boxes[2*j+1][k]
  lower=(a[0]-b[1])/2;upper=(a[1]-b[0])/2
  qlo=F(0)if lower<=0<=upper else min(lower**2,upper**2);qhi=max(lower**2,upper**2)
  lo+=qlo/4;hi+=qhi/4
assert lo>F('0.005597')and hi<F('0.005769')
root=read(D+'root/haar-detail-usefulness-output-v1.json');assert [lo,hi]==list(map(F,root['exact_energy_enclosure']))
vi=next(i for i,v in enumerate(V)if v['facet_id']=='t403-discussion-haar-geometric-period-adapter');v=V[vi];assert 'literal K3/octic'in v['exact_remaining_literal_clauses'][0]
bindings=[i for i,b in enumerate(B)if b['facet_id']==v['facet_id']];assert bindings==[142,1422,1865]
save('haar-detail-boundary-review-v1',dict(schema='Theory423IndependentHaarLiteralBoundaryReview-v1',status='PASS-SCOPED-RESULT-NO-WHOLE-BINDING-CLOSURE',independent_of_primary=True,actual_input=pin(sp),primary_proof=pin(D+'root/haar-detail-usefulness-v1.md'),independently_reconstructed_energy=[str(lo),str(hi)],strict_lower='5597/1000000',strict_upper='5769/1000000',mathematical_argument='On normalized arc measure, the eight certified values are actual cell means of the bounded geometric integrand. The orthogonal projection identity gives precisely this positive L2 improvement. Binary digits identify probability filtrations only, not the quarter-Cantor metric or any geometric generator. The integral itself sees only the constant component.',literal_variant=ref(IN['complete_literal_variants'],'/rows/'+str(vi)),exact_remaining_literal_clauses=v['exact_remaining_literal_clauses'],candidate_bindings=[dict(commitment_id=B[i]['commitment_id'],facet_id=B[i]['facet_id'],original_predicate=ref(IN['complete_binding_handoff'],'/rows/'+str(i)),all_context_indices=ctxby[pair(B[i])])for i in bindings],decision='Completed local C49 detail-approximation input; all3 original bindings remain pending because the retained refinement names a literal K3/octic integral, equal-precision/cost comparison, singular endpoints and continuation.',successor='Construct an actual marked K3/octic integration-chain/branch/measure comparison, then compare retained-detail and average schemes with certified cost/precision including the stipulated singular/continuation cases. Compute the actual transport commutator if introduced.',automatic_promotions=0,whole_binding_closures=0,full_parent_closed=False))
print('PASS independent detail energy; all3 exact refined predicates remain pending')
