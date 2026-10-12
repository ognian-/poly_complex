"""Adaptive source-pairing probe: every retained Bezout recipe lies in L."""
from sage.all import ZZ, PolynomialRing, matrix, identity_matrix, vector
from pathlib import Path
import json

S=PolynomialRing(ZZ,'t');t=S.gen()
I=identity_matrix(S,5);J=matrix(S,5,5,[1]*25)
M=(1+5*t)*I-t*J
assert M.det()==(1+5*t)**4
assert list(vector(S,[1]*5)*M)==[1]*5
assert list(M*vector(S,[1]*5))==[1]*5
cases=[]
for a in [-3,-1,0,1,4]:
    N=M.subs(t=a).change_ring(ZZ)
    ca,cb=2+9*a,-1-5*a
    assert 5*ca+9*cb==1
    assert N.det()==(1+5*a)**4 and N.rank()==5
    # Changed classes remain independent; the cyclic invariant coefficient
    # vectors are constant and the norm is the same retained original curve.
    T=matrix(ZZ,5,5,lambda i,j:int(i==(j+1)%5))
    assert T*N==N*T
    cases.append(dict(parameter=a,curve_coefficients=[ca,cb],matrix=[list(map(int,row)) for row in N.rows()],
                      index_in_canonical_lattice=abs(int(N.det())),invariant_degree_ideal='5Z'))
out=dict(schema='Theory386SurpriseAllBezoutClassFamilyProbe-v1',status='PASS',automatic_promotions=0,
         changed_class_formula='Z_(k,2+9t,-1-5t)=(1+5t) Z_k-t sum_i Z_i, at cohomology/functionals only',
         transition_matrix='(1+5t)I-tJ',symbolic_determinant=str(M.det()),
         all_integer_parameters_nonzero_determinant=True,cases=cases,
         full_family_generated_lattice='The canonical L, because t=0 occurs and all other recipes are integral combinations.',
         no_all_Chow_claim=True,native_ports=0)
p=Path(__file__).with_name('surprise-all-bezout-family-v1.json');assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','symbolic_family':True,'changed_cases':len(cases)}))
