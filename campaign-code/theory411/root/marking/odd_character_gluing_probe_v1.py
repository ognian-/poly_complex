from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;t0=time.time();a=json.load(open('campaign-code/theory409/analytic/period-transport-output-v1.json'));T=matrix(ZZ,a['deck_matrix']);I=identity_matrix(ZZ,20);assert T**6==I
odd=(T**3+I).right_kernel();two=(T+I).right_kernel();six=(T*T-T+I).right_kernel();assert [V.rank()for V in [odd,two,six]]==[12,4,8]
join=two+six;coords=matrix(ZZ,[odd.coordinate_vector(v)for v in join.basis()]);diag=list(coords.smith_form()[0].diagonal());assert len(diag)==12
Eodd=(I-T**3)/2;E2=(T*T-T+I)*Eodd/3;E6=Eodd-E2
assert E2*E2==E2 and E6*E6==E6 and E2*E6==0 and E2.rank()==4 and E6.rank()==8
# Restriction coefficients in the actual saturated odd lattice.
Q2=matrix(QQ,[odd.coordinate_vector(E2*v)for v in odd.basis()]);Q6=matrix(QQ,[odd.coordinate_vector(E6*v)for v in odd.basis()])
assert lcm(c.denominator()for c in Q2.list())==3 and lcm(c.denominator()for c in Q6.list())==3
out=dict(schema='Theory411OddCharacterGluingProbe-v1',status='PASS',automatic_promotions=0,odd_rank=12,phi2_rank=4,phi6_rank=8,sum_lattice_smith=list(map(int,diag)),sum_lattice_index=int(abs(coords.det())),projector_denominators_on_saturated_odd_lattice=[3,3],phi2_projector='(T^2-T+I)/3 on ker(T^3+I)',phi6_projector='(2I+T-T^2)/3 on ker(T^3+I)',geometric_candidates=['Degree3 C6→G:y=v^3 has genus2target; its Prym dimension8.','Degree2 C6→C3:w=v^2 has genus4target; its antiPrym dimension6.','Primitive6factor hasdimension4 and its integral comparison is a distinct intermediate question.'],limits=['This is an exactmarkedlattice probe, not yet a proof of a canonicalPrym realization of the order9Betti cokernel.','Fullodd-character gluing index must not be conflated with the4ellipticmap imageindex9.'],elapsed_seconds=time.time()-t0)
(D/'odd-character-gluing-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',diag,abs(coords.det()),flush=True)
