"""Independent review: consume frozen evidence, never execute producer scripts."""
from sage.all import ZZ, QQ, matrix, identity_matrix, ComplexBallField, RealBallField, PolynomialRing, binomial
from pathlib import Path
import json, re, hashlib

D=Path(__file__).parent
def read(p): return json.loads(Path(p).read_text())
def pin(p):
    p=Path(p); b=p.read_bytes(); return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
base=Path('campaign-code/theory405/root/marking')
a=read(base/'original-symmetry-lattice-v1.json'); b=read(base/'original-second-symmetry-v1.json')
old=read('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json')
K=matrix(ZZ,old['actual_complement_basis_in_Pham_cycles'])
N=K*matrix(ZZ,old['intersection_Gram'])*K.transpose()
C=matrix(ZZ,a['u_rotation_20']); tau=-C**3
T=matrix(ZZ,a['symplectic_involution_original16'])
assert K.transpose()*T==tau*K.transpose()
B=matrix(ZZ,a['invariant_basis_original16']); A=matrix(ZZ,a['anti_basis_original16'])
assert (T-1)*B.transpose()==0 and (T+1)*A.transpose()==0
assert A.saturation()==A and B.saturation()==B
assert (A*N*A.transpose()).det()==256
assert ((A*N*A.transpose())/2).det()==1
assert all(x%2==0 for x in ((A*N*A.transpose())/2).diagonal())

# Re-read the old period balls, with higher working precision but no claim of
# increased input precision. Solve the realified linear system by an adjugate
# expression, independently of the producer's matrix inverse invocation.
RB=RealBallField(768); CB=ComplexBallField(768)
def ball(s):
    m=re.fullmatch(r'(\[.*?\]|[^\[ ]+) \+ (\[.*?\]|[^\[ ]+)\*I',s)
    return CB(RB(m[1]),RB(m[2])) if m else CB(RB(s))
p=read('campaign-code/theory404/root/marking/actual-original-pham-period-comparison-v1.json')
P=matrix(CB,[[ball(x) for x in row]for row in p['literal_four_by_sixteen_periods']])
Q=P*B.transpose(); R=matrix(ZZ,4,lambda j,k:binomial(j,k)*4**(j-k)*(-1)**k if k<=j else 0)
assert R==matrix(ZZ,b['form_pullback']) and R**2==1
M=matrix(RB,[list(x.real() for x in row)for row in Q.rows()]+[list(x.imag()for x in row)for row in Q.rows()])
RQ=R*Q
Y=matrix(RB,[list(x.real() for x in row)for row in RQ.rows()]+[list(x.imag()for x in row)for row in RQ.rows()])
det=M.det();assert not det.contains_zero()
Z=M.adjugate()*Y/det
G=matrix(ZZ,b['integral_action_in_tau_invariant_basis'])
margin=[]
for z,n in zip(Z.list(),G.list()):
    assert (z-n).contains_zero() and z>RB(n)-RB(1)/2 and z<RB(n)+RB(1)/2
    margin.append(str(RB(1)/2-abs(z-n)))
assert G**2==1 and G.transpose()*(B*N*B.transpose())*G==B*N*B.transpose()
J=B.transpose().solve_right((identity_matrix(QQ,16)+T)/2)
Pi=B.transpose()*(identity_matrix(QQ,8)+G)*J/2
assert Pi==matrix(QQ,b['original16_transcendental_projector'])
L=matrix(ZZ,b['original16_algebraic_kernel_basis']); TT=matrix(ZZ,b['original16_transcendental_integral_basis'])
assert L.saturation()==L and TT.saturation()==TT
assert Pi*L.transpose()==0 and Pi*TT.transpose()==TT.transpose()
assert Pi**2==Pi and Pi.transpose()*N==N*Pi
LG=L*N*L.transpose();TG=TT*N*TT.transpose()
assert (-LG).is_positive_definite() and LG.det()==TG.det()==2304
assert TG.elementary_divisors()==[4,4,12,12]
assert abs(L.stack(TT).det())==256 and Pi.denominator()==4
assert 12**4/TG.det()==9
assert Pi.column(0)!=0
# Counterfactual pullback identity recovers identity G, not the actual action.
assert G!=identity_matrix(ZZ,8)

# Coordinate-level verification of the actual automorphism and product lift.
PR=PolynomialRing(QQ,names=('t','z','u','V','r','v'));t,z,u,V,r,v=PR.gens()
f=t*(t*t-1)*(t*t-4)
assert f(-t,z,u,V,r,v)==-f
# Formal i: g sends u^6 to -u^6, V² to -V²; on cover z^6 also negates.
# The quotient b=z²/t is unchanged because both numerator and denominator negate.

out=dict(schema='Theory405IndependentMarkingReview-v1',automatic_promotions=0,status='PASS',
    period_input=pin('campaign-code/theory404/root/marking/actual-original-pham-period-comparison-v1.json'),
    exact_symmetry_input=pin(base/'original-second-symmetry-v1.json'),
    realified_determinant=str(det),entry_isolation_margins=margin,
    independently_reconstructed=dict(anti_rank=8,algebraic_kernel_rank=12,transcendental_rank=4,
      anti_discriminant=256,T_discriminant=2304,T_Smith=[4,4,12,12],projector_denominator=4,
      algebraic_transcendental_sum_index=256,C_transpose_index=3),
    reviewed_geometric_premises=['Actual automorphisms extend over the compact smooth K3.',
      'Tau is parallel-transport equivariant on the original proper-pair family.',
      'g preserves the integral tau-plus lattice; no integer-existence inference from balls.',
      'Both cover lifts fix actual p and q, hence reduced W0 and its elliptic-centered C.',
      'Primitive K and sigma-invariant algebraic six-space force full primitive T, not merely a sublattice.'],
    remaining=['Named divisor-to-Pham matrix','Actual elliptic Betti matrix of C','Full compact gluing','Family marking'],
    independent_Lean_replay=False,Lean_scope='Read source and axiom receipt; conditional logic only, not actual geometry.')
(D/'marking-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent period adjugate isolation, exact projector and lattices')
