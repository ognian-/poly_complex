"""Selective aggregate audit, not a producer replay or authority promotion.

Run with Sage's -c runpy.run_path using this file's absolute path, because this
installation's direct-file CLI does not set __file__ to the executed file.
Only writes within this review directory. No producer module is imported.
"""
from pathlib import Path
import hashlib
import itertools
import json
from sage.all import QQ, ZZ, GF, PolynomialRing, matrix, identity_matrix

D = Path(__file__).resolve().parent
ROOT = D.parents[1]
checks = []

def add(name, conclusion, **details):
    checks.append(dict(name=name, status="PASS", conclusion=conclusion, **details))

# Rebuild the literal source polynomial relation directly, without computing
# producer normal forms or relying on sampled ranks.
R = PolynomialRing(QQ, names=("q", "Q", "p", "P"))
q, Q, p, P = R.gens()
H = (p*p-P*P/3)/2+q**3-3*q*Q**2/2+Q**3/2
G = ((p-P/2)*P**3/9-3*Q**3*p*p/2-3*q*Q**2*p*P/2
     -3*Q**3*p*P/2+(-q*q*Q-q*Q**2+Q**3/2)*P**2
     -3*q**3*Q**3/2+9*q*q*Q**4/8+9*q*Q**5/4-15*Q**6/8)
f2 = Q*p+2*q*P/3+Q*P/3
f3 = 9*q*Q**2/2-9*Q**3/2+P**2
f4 = q*q*Q**2-q*Q**3/2-Q**4/2-2*Q*p*P/3-2*q*P**2/9-Q*P**2/9
f5 = 3*q*Q**2*p/2+2*q*q*Q*P+q*Q**2*P/2-Q**3*P-p*P**2/3+P**3/9
relation = G*(Q-2*q)-2*H*Q*f3/3-f2*f5+f3*f4/6
assert relation == 0
assert G*(Q-2*q)-2*H*Q*f3/3-f2*f5-f3*f4/6 != 0
add("DGR printed section dependence", "The displayed source q section lies in the quadratic span on every g!=0 fibre.",
    universal_polynomial_identity=True, wrong_sign_hostile_rejected=True,
    not_claimed="The full rank24 replacement and Wronskian ranks were not replayed.")

# Reconstruct the 3-division relation and quartic discriminant from independent
# formulas for a short Weierstrass cubic, not a saved torsion-field output.
S = PolynomialRing(QQ, names=("t", "z", "v"))
t, z, v = S.gens()
quartic = v**4+6*v*v-16*t*z*v-3
a = 3*t*t
b = -4*t**4*z
x = t*v
psi3 = 3*x**4+6*a*x*x+12*b*x-a*a
assert psi3 == 3*t**4*quartic
point_residual = 3*t**3*(v*v+1)**2-4*v*(x**3+a*x+b)
assert point_residual == -t**3*quartic
disc = quartic.discriminant(v)
assert disc == -110592*(1+4*t*t*z*z)**2
assert S.ideal(t*z*z-t-1).reduce(1+4*t*t*z*z-(2*t+1)**2) == 0
add("C49 level3 equations", "The actual quartic is the x-coordinate 3-torsion polynomial and the displayed point satisfies the elliptic equation.",
    discriminant=str(disc), inherited_inputs="Actual extension degrees4/24 and genus49; not independently rederived here.")

# Direct finite group closure, then topology: the normal subgroup of eight
# elements is quaternionic and the genus calculation gives zero defect.
F = GF(3)
SL = {tuple(int(z) for z in M.list()) for vals in itertools.product(range(3), repeat=4)
      if (M := matrix(F,2,2,vals)).det() == 1}
one = identity_matrix(F,2)
minus_one = -one
quat = set()
for vals in SL:
    M = matrix(F,2,2,vals)
    if M == one or M == minus_one or M*M == minus_one:
        quat.add(vals)
assert len(SL)==24 and len(quat)==8
for aa in quat:
    A=matrix(F,2,2,aa)
    for bb in quat:
        B=matrix(F,2,2,bb)
        assert tuple(int(z) for z in (A*B).list()) in quat
    for gg in SL:
        C=matrix(F,2,2,gg)
        assert tuple(int(z) for z in (C*A*C.inverse()).list()) in quat
assert sum(matrix(F,2,2,a)**2 == one for a in quat)==2
genus_base = 1+(6*(3-1))//2
defect = 2*49-2-8*(2*genus_base-2)
assert genus_base==7 and defect==0
add("C49 group and genus", "SL2(F3) has the normal Q8 subgroup required by the field proof; genus49 to genus7 has zero degree8 ramification defect.",
    group_order=24, normal_quaternion_order=8, genus_base=7, defect=0,
    rational_H1_dimension=2+12*8, quaternionic_isotypical_dimension=12*4)

# A distinct way to check the MHS denominator: directly average only the
# scalar compact-to-residue entries, and solve the graph integrality condition.
points = list(itertools.product(range(3),repeat=4))
for j in points:
    for i in range(4):
        average = sum(QQ(int(j[i]<a[i])-int(0<a[i])) for a in points)/81
        assert average == -QQ(j[i])/3
integral_classes=[]
for compact in points:
    if all(sum(QQ(j[i])*compact[i]/3 for i in range(4)).denominator()==1 for j in points):
        integral_classes.append(compact)
assert integral_classes == [(0,0,0,0)]
add("Original punctured carrier denominator", "The averaged graph has exact denominator3 and integral projection3Z^4 of index81.",
    graph_index=81, section_denominator=3,
    mathematical_dependency="Algebraic torsion translations plus weight strictness give uniqueness and exact integral MHS extension order3; not obtained from finite matrices alone.")

# Source non-CM obstruction: branch cross ratio4 gives a nonintegral j.
lam = QQ(4)
j = 256*(1-lam+lam*lam)**3/(lam*lam*(1-lam)**2)
assert j == QQ(35152)/9
add("Old C49 elliptic non-CM obstruction", "Cross ratio4 gives j=35152/9, nonintegral; CM j-integrality rules out a CM elliptic source isogeny.",
    j=str(j), scope="Chosen projective Q8-compatible abelian carriers to this particular E0 only.")

# Recover the new integral matrix from its declared old lattice V and geometric
# arc convention. Check both determinant and polarization, not type alone.
source=json.loads((ROOT/'campaign-code/theory430/root/cm-carrier-probe-output-v1.json').read_text())['CM3']
V=matrix(ZZ,source['V'])
E=matrix(ZZ,source['polarization'])
N=matrix(ZZ,[[0,1],[-1,0]])
NN=matrix(ZZ,4,4,lambda i,j:N[i%2,j%2] if i//2==j//2 else 0)
U=NN*V.inverse()
B=matrix(ZZ,[[0,3,2,-1],[-3,0,-1,2],[-2,1,0,3],[1,-2,-3,0]])
assert U.det()==-1 and B.det()==36
assert NN.transpose()*B*NN == E
assert U.transpose()*B*U == V.inverse().transpose()*E*V.inverse()
add("Original CM3 to Prym transfer basis", "The unimodular transfer matrix recovers the original alternating form, not merely its Smith type.",
    U=[[int(z) for z in row]for row in U.rows()], determinant=-1,
    geometric_dependency="The written branched-cover embedding and orthogonal-complement proof is required to establish that transfers span the integral Prym lattice.")

# Spectral reconstruction avoids a redundant512x512 rank or Smith computation.
J=matrix(QQ,8,8,lambda i,j:1); E8=J/8
assert E8*E8==E8 and E8.rank()==1 and (identity_matrix(QQ,8)-E8).rank()==7
rank=1+7**3
assert rank==344
add("Plane inverse rational spectral module", "G/64 is the sum of the constant tensor projector and the triple-detail projector; rank344 and primitive rank343 follow.",
    total_rank=rank, primitive_rank=343, coefficient_denominator_bound="64 times input denominator",
    not_claimed="No ambient H4 torsion, integral saturation or RDIC infinite-operator comparison follows.")

pins=[]
for rel in [
    'campaign-code/theory429/root/original-carrier-hodge-derivation-v1.md',
    'campaign-code/theory430/root/dgr-source/semmel-van-straten-1211.6200v2.pdf',
    'campaign-code/theory430/root/dgr-section-basis-correction-v1.md',
    'campaign-code/theory430/root/cm-carrier-probe-output-v1.json',
    'campaign-code/theory430/root/plane-pairing-inverse-derivation-v1.md',
    'campaign-code/theory431/root/c49-level3-derivation-v1.md',
    'campaign-code/theory431/analytic/derivations-v1.md',
    'campaign-code/theory431/analytic/original-prym-derivation-v1.md',
]:
    content=(ROOT/rel).read_bytes()
    pins.append(dict(path=rel,bytes=len(content),sha256=hashlib.sha256(content).hexdigest()))
out=dict(schema="Theory428433AggregateIndependentReconstruction-v1",status="PASS-SCOPED",
         automatic_promotions=0, canonical_mutations=False, batch_complete=False,
         checks=checks, inputs=pins, limitations="Purposeful selective review, not a revalidation of all campaigns, all sources, or external novelty.")
(D/'independent-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],checks=len(checks),batch_complete=False)))
