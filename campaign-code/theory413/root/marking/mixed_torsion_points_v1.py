"""Exact mixed two-primary kernel, with actual elliptic point labels.

The Abel--Jacobi identification of labels is proved in the accompanying
derivation; this computation verifies its polynomial and lattice operands.
"""
from sage.all import *
from pathlib import Path
import json, hashlib

D = Path(__file__).parent
def load(p): return json.loads(Path(p).read_text())
def pin(p):
    b = Path(p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def rows(A): return [list(map(int, r)) for r in A.rows()]

ep = 'campaign-code/theory412/analytic/eplus-betti-output-v1.json'
ip = 'campaign-code/theory410/analytic/curve-ribbon-output-v1.json'
kp = 'campaign-code/theory412/root/marking/geometric-dual-kernel-output-v1.json'
F = matrix(ZZ, load(ep)['combined_Betti_matrix'])
I = matrix(ZZ, load(ip)['intersection_matrix'])
J = block_diagonal_matrix([matrix(ZZ, [[0, 1], [-1, 0]])] * 5)
A = I.inverse() * F.T * J
assert all(v in ZZ for v in A.list())
A = matrix(ZZ, A)
assert A.T * I == J * F
K2 = A.change_ring(GF(2)).right_kernel()
assert K2.dimension() == 2
points = sorted(tuple(map(int, v)) for v in K2)
assert len({v[:2] for v in points}) == 4
assert [abs(int(x)) for x in F.smith_form()[0].diagonal()] == [1]*8 + [6, 6]

# The positive real cube root and upper-half-plane cube root of unity fix
# exactly the complex place used to identify the branch points.
c = AA(3).nth_root(3)
zeta = (-QQbar(1) + QQbar(-3).sqrt()) / 2
if zeta.imag() < 0: zeta = zeta.conjugate()
assert zeta**2 + zeta + 1 == 0
U = [1 / (2 - c*zeta**j - (1/c)*zeta**(-j)) for j in range(3)]
assert all(QQ(4)/3*u**3 + 9*u**2 - 6*u + 1 == 0 for u in U)
assert U[0].imag() == 0 and U[1].imag() > 0 and U[2].imag() < 0
assert len(set(U)) == 3
# Sage's model y^2=x^3+(27/4)x^2-(9/2)x+3/4 is obtained by
# scaling the V coordinate; its zero V two-torsion points are unchanged.
Eplus = EllipticCurve(QQbar, [0, QQ(27)/4, 0, -QQ(9)/2, QQ(3)/4])
T = [Eplus(u, 0) for u in U]
assert all(2*t == Eplus(0) and t != Eplus(0) for t in T)
assert T[0] + T[1] + T[2] == Eplus(0)
Eomega = EllipticCurve(QQbar, [0, 0, 0, 0, -1])
W = [Eomega(zeta**j, 0) for j in range(3)]
assert all(2*w == Eomega(0) for w in W)
assert W[0] + W[1] + W[2] == Eomega(0)
plabel = {(0,0): 'O_plus', (1,0): 'T_2', (0,1): 'T_1', (1,1): 'T_0'}
wlabel = {(0,0): 'O_omega', (1,0): '(1,0)', (0,1): '(zeta3^2,0)', (1,1): '(zeta3,0)'}
actual = []
for v in points:
    av = A*vector(ZZ, v)
    assert all(x % 2 == 0 for x in av)
    actual.append(dict(half_period_coefficients=list(v),
        elliptic_points=[plabel[v[:2]]] + [wlabel[v[j:j+2]] for j in range(2,10,2)],
        integral_transfer_half=list(map(int, av/2))))
e = vector(ZZ, [1]+[0]*9)
assert any(x % 2 for x in A*e)
old = load(kp)
assert old['kernel_order'] == 9
K3 = [tuple(v) for v in old['kernel_points_in_e_coordinates']]
assert len(set(K3)) == 9
# Coprime primary parts give all 36 kernel points; no scalar relabelling
# of the older three-torsion points by half-period labels is performed.
out = dict(schema='Theory413MixedTorsionPoints-v1', status='PASS',
    automatic_promotions=0, source_pins=[pin(p) for p in [ep, ip, kp]],
    receiver='C:v^6=x(x^2-1)(x^2-4), Eplus x Eomega^4, retained branch cycles and complex place',
    ordered_maps=['Eplus', 24, 27, 48, 51], transfer_matrix=rows(A),
    two_primary_kernel_basis=rows(K2.basis_matrix()), two_primary_kernel=actual,
    two_primary_kernel_order=4,
    Eplus_points={'formula':'T_j=(1/(2-c*zeta3^j-c^(-1)*zeta3^(-j)),0)',
        'c':'positive real cube root of 3', 'zeta3':'upper half-plane primitive cube root',
        'origin':'point at infinity on V^2=(4/3)U^3+9U^2-6U+1',
        'half_period_labels':{str(k):v for k,v in plabel.items()}},
    Eomega_points={'equation':'Y^2=X^3-1', 'origin':'point at infinity',
        'period_basis':['Omega','zeta6*Omega'],
        'half_period_labels':{str(k):v for k,v in wlabel.items()}},
    inherited_three_primary_kernel=K3, full_kernel_order=36,
    full_kernel_description='All sums of one listed K2 point and (O_plus,n1*e,n2*e,n3*e,n4*e) from inherited K3; e=(0,i).',
    actual_intersection='Eplus[2] maps isomorphically to the four displayed opposite points in F6=Eomega^4/K3 under the dual summation map.',
    hostile_single_Eplus_half_period_not_in_kernel=True,
    authority='Exact operands and written Abel-Jacobi/isogeny proof; subject to independent review; no formal verification.',
    limits=['No projective equations for the quotient fivefold.',
        'No global original-a family marking or integral de Rham comparison follows.',
        'Actual point labels depend on the retained origins, period bases, and complex place.'],
    native_composable=False)
(D/'mixed-torsion-points-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',kernel2=actual,kernel_order=36),indent=2))
