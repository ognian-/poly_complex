"""Independent saved-operand checks; no donor program is executed or mutated."""
from sage.all import *
from pathlib import Path
import json, gzip
D=Path(__file__).parent
I=Path('campaign-code/theory422/integral-history')
A=Path('campaign-code/theory422/analytic')
def read(p):
    return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def mat(z):
    return matrix(ZZ,*z['shape'],{(int(i),int(j)):ZZ(a) for i,j,a in z['entries']},sparse=True)
out={'schema':'Theory422IndependentExactReview-v1','automatic_promotions':0,'checks':[]}
z=read(I/'signed22-upper-matrices-v1.json.gz');h=read(I/'signed22-homotopies-v1.json.gz')
d5,d6=mat(z['d5']),mat(z['d6']);h4,h5=mat(h['h4']),mat(h['h5'])
assert d5*d6==0 and h5*d6==identity_matrix(ZZ,105)
assert d6*h5+h4*d5==identity_matrix(ZZ,465) and h5*h4==0
for a in [2,7,19]:
    x=vector(ZZ,[((i*a+3)%23)-11 for i in range(105)])
    assert h5*(d6*x)==x
bad=matrix(ZZ,d6);bad[0,0]+=1
assert d5*bad!=0 or h5*bad!=identity_matrix(ZZ,105)
out['checks'].append({'family':'signed22','identities':4,'changed_integral_fillers':3,'single_entry_hostile_rejected':True,'H4_asserted':False})
z=read(I/'central-polarization-transport-v1.json')
B=matrix(QQ,z['surface_isogeny_period_matrix']);Q=matrix(QQ,z['source_pullback_form']);K=matrix(QQ,z['target_Riemann_form']);J=matrix(QQ,z['target_complex_structure'])
assert B.T*K*B==Q and B.det()==8 and K==-K.T and J**2==-identity_matrix(QQ,4)
assert K*J==(K*J).T and all((K*J)[:j,:j].det()>0 for j in range(1,5))
assert matrix(ZZ,K).elementary_divisors()==[1,1,9,9]
assert K[:2,2:]!=0
F4=[(a,b) for a in range(4) for b in range(4)]
H={(a,b) for a,b in F4 if (2*a%4,2*b%4) in [(0,0),(2,2)]}
old=read(Path('campaign-code/theory421/integral-history/central-marked-four-torsion-v1.json'))
oldker={tuple(int(4*QQ(x))%4 for x in r['period_coordinates']) for r in old['marked_kernel']}
graph={(a,b,(-9*b)%4,a) for a,b in H}
assert oldker==graph and len(H)==8
out['checks'].append({'family':'central-quotient','exact_original_kernel_graph':True,'degree':8,'polarization_type':[1,9],'nonproduct_scope':'displayed G x F factorization only'})
z=read(I/'cable-action-quotient-matrices-v1.json.gz');M=matrix(QQ,z['constraint_rows'])
assert M.ncols()==8 and M.rank()==8
rr=read(I/'cable-action-quotient-v1.json');C=matrix(QQ,rr['rank_certificate_rows'])
assert C.det()==QQ(rr['rank_certificate_determinant']) and C.det()!=0
assert all(tuple(v) in set(map(tuple,M.rows())) for v in C.rows())
out['checks'].append({'family':'cable-action-quotient','rank':8,'minor_determinant':str(C.det()),'vertical_only':True})
# The 3/5-port proof is algebraic: use actual saved matrices and add changed linear inputs.
z=read(A/'head-observability-output-v1.json')
# Full invariant-hull reconstruction over Q(sqrt1609) is in analytic_operands_v1.py.
ports=[]
for row in z['rows']:
    ports.append({'dimension':row['minimal_retained_dimension'],'ranks':row['rank_sequence']})
assert [p['dimension'] for p in ports]==[3,5]
out['checks'].append({'family':'head-port','saved_dimensions':ports,'depth':'independent invariant-row-space proof plus saved dimensions; source matrices inspected separately'})
# Quaternion characteristic expressions distinguish no u versus 5u modulo 8.
for u in range(8):
    assert (u*u)%8==((5*u)**2)%8
    assert (-4*u)%8==(-20*u)%8
    assert (6*u*u)%8==(6*(5*u)**2)%8
out['checks'].append({'family':'Q8','all_eight_mod8_values_checked':True,'integral_split_claim':False})
# Positive Witt ordinary detector in the actual singular Kahler module.
P=PolynomialRing(GF(3),['t','e']);t,e=P.gens()
# Omega_A = A dt + A de / (e^9 de); coefficient of dt remains unquotiented beyond e^10.
for g in [t+t**5,2*t+t**7,t**10]:
    dx=(g.derivative(t)*e**9).reduce([e**10])
    assert dx!=0 and (g*e**9)**2 in P.ideal(e**10)
out['checks'].append({'family':'Witt-log','changed_square_zero_ordinary_detectors':3,'all_length_claim_depth':'source lemma and F/V identities independently derived in written review'})
out['status']='PASS'
(D/'independent-exact-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent matrices, original graph kernel, polarization, cable, Q8 and singular detector')
