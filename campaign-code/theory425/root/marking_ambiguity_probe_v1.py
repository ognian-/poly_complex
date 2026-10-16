"""Exact changed-donor guard probe; no original marking or Hodge morphism."""
from pathlib import Path
from hashlib import sha256
import json
from sympy import Matrix, eye, symbols, simplify
ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'campaign-code/theory425/root'
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':sha256(b).hexdigest()}
p=D/'ns-old-loop-coordinates-output-v1.json';q=D/'ns-old-loop-saturation-output-v1.json'
a=json.loads(p.read_text());b=json.loads(q.read_text())
C=Matrix(a['coordinates']);G=Matrix(a['gram']);O=Matrix(b['original_in_saturation']);U=Matrix(b['saturated_basis']);J=Matrix(b['saturated_pairing'])
assert C==O*U and C.rank()==6
n=symbols('n',integer=True)
d=Matrix([[1,-1,0,0,0,0]]);ell=Matrix([2,2,2,0,0,0]);M=eye(6)+n*ell*d
P=Matrix([[6,0]]*3+[[0,6]]*3)
assert d*ell==Matrix([[0]]) and d*G==Matrix.zeros(1,6) and d*P==Matrix.zeros(1,2)
assert simplify(M.det())==1 and (M*(eye(6)-n*ell*d)).applyfunc(simplify)==eye(6)
assert (M*G*M.T).applyfunc(simplify)==G and M*P==P
S=O.inv()*M*O
assert all(x.is_polynomial(n) and all(v.q==1 for v in x.as_poly(n).all_coeffs()) for x in S)
assert (S*J*S.T).applyfunc(simplify)==J
half=Matrix([[1,1,1,1,1,1]])/2
assert all(x.q==1 for x in half*C)
assert (half*M*C-half*C-3*n*d*C).applyfunc(simplify)==Matrix.zeros(1,98)
changed=M.subs(n,1)*C
assert changed!=C and (changed-C).rank()==1
out={'schema':'Theory425ActualC49MarkingAmbiguityProbe-v1','status':'PASS','inputs':[pin(p),pin(q)],'receiver':'actual integral98 old-six span and its integral saturation','coefficient_convention':'row vectors c transform by cM; rows of C are the six old loops','family':'M_n=I+n ell d; ell=(2,2,2,0,0,0)^T, d=(1,-1,0,0,0,0)','determinant':1,'inverse':'M_-n','preserves':['integral old-six lattice','integral saturation lattice','restricted geometric intersection pairing','elliptic pushforward','four-dimensional radical pointwise'],'changes':'A0 maps to A0+2n(A0-A1); half-sum maps to half-sum+3n(A0-A1)','saturation_matrix_polynomials':[[str(x) for x in row]for row in S.tolist()],'changed_n1_integral98':[[int(x) for x in row]for row in changed.tolist()],'nontrivial_donor_rank':6,'hypothesis_test':'Does actual integral marking plus restricted pairing and elliptic pushforward determine a unique Work2/poly/object-to-C49 comparison?','result':'No uniqueness follows from these invariants: infinitely many distinct automorphisms preserve all three on the actual new donor. This is an obstruction to inference from invariants, not to existence of a comparison.','registered_producer_obligation':'Retained original18/84/134, Work2/poly/object cochain/de Rham and marking comparisons in test83/88/89 and their inherited literal bindings','exact_missing_input':'An explicit original-to-C49 chain map with chosen cycle images and a period/Hodge/de Rham comparison, or an additional invariant that separates the exhibited radical shears.','next_test':'Pair the actual radical class A0-A1 with a retained nontrivial Prym-character form and test whether the period excludes M_1; then construct the original chain map rather than infer it from the pairing.','guards':['No extension to an automorphism of the whole98 lattice is asserted.','No holomorphic, algebraic, metric-preserving or Hodge realization of these shears is asserted.','No original receiver construction or original completion predicate closes.'],'source_execution_credit':0,'independent_proof_family_count':1,'automatic_promotions':0,'root_adjudicated':True}
(D/'marking-ambiguity-probe-v1.json').write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
print(json.dumps({'status':out['status'],'symbolic_all_integer_n':True,'changed_actual_receiver':True,'output':pin(D/'marking-ambiguity-probe-v1.json')}))
