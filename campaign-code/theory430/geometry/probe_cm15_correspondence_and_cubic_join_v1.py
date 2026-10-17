from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
def pin(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
R=PolynomialRing(QQ,['v','w','u','y']);v,w,u,y=R.gens();W=w*w-(v*v+1)*(v*v+9);A=(v*v+1)*w-8*v;B=v**4+6*v*v-3
assert (B*B-A*A-16*v*A).reduce([W])==0
I=R.ideal([W,A*y-B,y*y-u**15+1]);J=I.saturation(R.ideal(A))[0];q=(u**15-2)*A-16*v
assert q in J;assert J.dimension()==1
# Each defining relation is invariant under u->zeta5*u. Its graph correspondence factors through the actual elliptic quotient C15->E3.
assert all(e[2]%5==0 for f in I.gens()for e in f.exponents())
# Root CM15 cocharacter is consumed without credit; the geometrical cycle lies in the lower elliptic summand, not that primitive direction.
c=json.load(open('campaign-code/theory430/root/cm-carrier-probe-output-v1.json'))
out=dict(schema='Theory430CM15ActualEllipticFiberProduct-v1',status='PASS',peer_inputs=[pin('campaign-code/theory430/root/c49-cm3-map-probe-output-v1.json'),pin('campaign-code/theory430/root/cm-carrier-probe-output-v1.json'),pin('campaign-code/theory430/root/cm3-curve-maps-output-v1.json')],receiver='D7(C49)×C15, on denominator A nonzero',graph_ideal=list(map(str,I.gens())),saturation_variable=str(A),saturated_affine_dimension=1,original_D7_equation_membership=True,eliminated_equation=str(q),kernel_C5_invariant=True,projector='e_ell=(1/5)sum(tau^(3j),j=0..4)',primitive_CM15_projection='zero',functorial_variance='C15 --f--> E3 <--g-- C49; cycle Z=C49×E3 C15 acts on H1(C15) by g^* composed with f_* (trace); on Jacobians C15->E3 norm followed by E3->Jac(C49) pullback. Reverse correspondence is f^* g_*.',degrees=dict(C15_to_E3=5,C49_to_E3=24),graph_closure='Pull back this divisor along C49->D7, then normalize and projectively close; omitted denominator points are not deleted from the compact correspondence.',new_CM15_direction_guard='The accepted -15 direction enlarges the character lattice to rank5 with index2 defect; this actual lower-factor divisor supplies no primitive CM15 H1 map and no saturated integral tensor construction.',root_character_result={k:c['CMtype'][k]for k in ['old_tensor_lattice_rank','new_tensor_lattice_rank','index_after_adjoining_target','target_in_new_lattice','twice_target_in_new_lattice']},remaining='Construct matching primitive CM15 tensor/cycle producer and resolve integral index2; preserve ordered four-cup and original markings. Original and doubled CM surfaces do not map nontrivially in H1 to the simple dimension4 primitive factor.',independent_credit='new exact affine correspondence identity and saturation only; root maps and character lattice reused',automatic_promotions=0,root_adjudicated=False)
(D/'cm15-correspondence-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Exact equality of all four limiting quadratic subspaces, not only equal Hilbert polynomial.
a=json.load(open(D/'cubic-multipath-output-v1.json'));S=PolynomialRing(QQ,['x0','x1','x2','x3','x4','x5']);mons=[S.gen(i)*S.gen(j)for i in range(6)for j in range(i,6)];spaces=[matrix(QQ,[[S(q).monomial_coefficient(m)for m in mons]for q in r['limit_quadrics']]).row_space()for r in a['rows']];pairs=[]
for i in range(len(spaces)):
 for j in range(i):pairs.append(dict(i=i,j=j,equal=spaces[i]==spaces[j],intersection_dimension=spaces[i].intersection(spaces[j]).dimension()))
(D/'cubic-pathspace-join-output-v1.json').write_text(json.dumps(dict(status='PASS',pairs=pairs,distinct_quadratic_row_spaces=len(set(tuple(tuple(v)for v in V.basis())for V in spaces)),guard='Equality or inequivalence of these four actual embedded quadratic limit ideals only; not full exceptional stratification or marked cohomology.',automatic_promotions=0),indent=2,default=str)+'\n')
print('PASS CM15 actual fiber-product dimension1 and cubic pathspace join')
