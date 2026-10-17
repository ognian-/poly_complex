from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).resolve().parent;R=D.parents[2];src=json.load(open(R/'campaign-code/theory430/root/cm3-curve-maps-output-v1.json'));Ms=[matrix(ZZ,z['original_H1_to_C15_Jacobian'])for z in src['maps']]
def ext(M,k):
 rr=list(combinations(range(M.nrows()),k));cc=list(combinations(range(M.ncols()),k))
 return matrix(ZZ,len(rr),len(cc),lambda i,j:M.matrix_from_rows_and_columns(rr[i],cc[j]).det())
rows=[]
for M,z in zip(Ms,src['maps']):
 assert M.rank()==2
 E2=ext(M,2);E3=ext(M,3);assert E2.rank()==1 and E3==0
 assert matrix(ZZ,z['cohomology_pullback'])==M.T
 rows.append(dict(projection=z['projection'],multiple=z['multiple'],H1_rank=M.rank(),exterior2_rank=E2.rank(),exterior3_all_zero=True,exterior3_shape=list(E3.dimensions()),variance='homology exterior map; cohomology pullback is transpose'))
M=Ms[0].stack(Ms[1]);E3=ext(M,3);assert M.rank()==E3.rank()==4
s1=[abs(x)for x in M.elementary_divisors()if x];s3=[abs(x)for x in E3.elementary_divisors()if x];assert s1==[1,1,2,2]and s3==[2,2,4,4]
assert all(x%2==0 for x in Ms[1].list());primitive=Ms[0].stack(matrix(ZZ,Ms[1]/2));primitive3=ext(primitive,3);p1=[abs(x)for x in primitive.elementary_divisors()if x];p3=[abs(x)for x in primitive3.elementary_divisors()if x];assert p1==p3==[1,1,1,1]
out=dict(schema='Theory430CM3CurveExteriorVariance-v1',status='PASS',input_path='campaign-code/theory430/root/cm3-curve-maps-output-v1.json',rows=rows,product_target='Jac(C15)xJac(C15), one actual root map in each factor',stacked_H1_matrix=[list(r)for r in M],stacked_H1_rank=4,stacked_H1_Smith=s1,stacked_exterior3_rank=4,stacked_exterior3_Smith=s3,stacked_exterior3_shape=list(E3.dimensions()),integral_compact_H3_image_index_in_saturation=prod(s3),compact_H3_basis_guard='Exterior3coordinate basis converts to retainedH_i by the existing(-1)^i missing-axis sign. Rank/index are invariant under that unimodular sign/permutation.',residue80_image_zero=True,residue_reason='Each actual map extends across all punctures to the compact abelian source, so a small puncture3sphere bounds its image4ball. Thus H3(U)->H3(target) factors through compactH3(A).',guard='Root maps are candidate inputs with their analytic period-mark guard. Each single-target map has zero degree3pullback. Product target recovers compactH3 rationally; its actual second multiple2 has index64 in the exterior image. No residue80 recovery, integral mixed-Hodge splitting, primitiveCM15-factor map or originalV/cylinder comparison follows.',automatic_promotions=0)
out['changed_primitive_case']=dict(projection_multiples=[1,1],H1_matrix=[list(r)for r in primitive],H1_Smith=p1,exterior3_Smith=p3,compact_H3_primitive=True,saturation_index=1)
out['guard']='Root maps are candidate inputs with their analytic period-mark guard. Each single-target map has zero degree3pullback. Product target recovers compactH3 primitively when both projection multiples are1. Index64 belongs only to the displayed root changed test with second multiple2; it is not a structural saturation obstruction. No residue80 recovery, integral mixed-Hodge splitting, primitiveCM15-factor map or originalV/cylinder comparison follows.'
(D/'cm3-cup-variance-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS single H3zero; product compact rank4 primitiveSmith1,1,1,1; doubledtestSmith2,2,4,4; residue80zero',flush=True)
