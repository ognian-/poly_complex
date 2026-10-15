"""New exact NS18 embedding probe; no claim that a lattice extension is geometric."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D = Path(__file__).parent
CAT = 'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
MON = 'campaign-code/theory414/root/marking/tau-family-monodromy-output-v1.json'
cat = json.load(open(CAT))
mon = json.load(open(MON))
G = matrix(ZZ, cat['primitive_NS_Gram'])
B = matrix(ZZ, mon['NS_basis'])
L = B.row_module()
S = L.saturation()
Bs = S.basis_matrix()
C = matrix(ZZ, [S.coordinate_vector(v) for v in B.rows()])
assert C*Bs == B
K = (Bs*G).right_kernel().basis_matrix()
assert K.nrows() == 8 and Bs*G*K.transpose() == 0
H = Bs.stack(K)
assert H.rank() == 18
GS = Bs*G*Bs.transpose()
GK = K*G*K.transpose()
assert GS.det() != 0 and GK.det() != 0
assert GS.det()*GK.det() == H.det()**2*G.det()

def ints(M):
    return [[int(x) for x in row] for row in M.rows()]

def rats(M):
    return [[str(x) for x in row] for row in M.rows()]

def invs(M):
    return [int(abs(x)) for x in M.elementary_divisors() if abs(x)>1]

rows=[]
for key in ['positive_loop_plus1','positive_loop_minus1','positive_loop_zero','positive_loop_infinity']:
    A = matrix(ZZ,mon[key])
    As = C.inverse()*A*C
    assert As*GS*As.transpose() == GS
    T = H.inverse()*block_diagonal_matrix(As,identity_matrix(QQ,8))*H
    assert B*T == A*B and K*T == K
    assert T*G*T.transpose() == G and T**3 == 1
    bad=[dict(row=i,column=j,value=str(T[i,j])) for i in range(18) for j in range(18) if T[i,j] not in ZZ]
    rows.append(dict(loop=key,saturated_action_integral=all(x in ZZ for x in As.list()),
        saturated_action=rats(As),trivial_complement_extension=rats(T),
        integral_extension=not bad,nonintegral_entries=bad,
        characteristic_polynomial=str(T.charpoly()),
        authority='Exact lattice calculation only; actual complementary geometric transport remains required.'))

# Exact gluing is the image of ambient integral basis rows in the rational
# direct sum coordinates, modulo the integral direct sum lattice.
gluing=H.inverse()
assert gluing*H == identity_matrix(QQ,18)
def pin(p):
    b=Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory415ActualNS18GluingProbe-v1',status='PASS',automatic_promotions=0,
    first_origin='Internal prospective exact embedding probe before literature conditioning.',
    inputs=[pin(CAT),pin(MON)],NS_Gram=ints(G),NS_discriminant=int(G.det()),
    original_rank10_basis=ints(B),saturation_basis=ints(Bs),
    index_in_saturation=int(abs(C.det())),saturation_Gram=ints(GS),
    saturation_discriminant=int(GS.det()),saturation_discriminant_invariants=invs(GS),
    orthogonal_complement_basis=ints(K),orthogonal_complement_Gram=ints(GK),
    complement_discriminant=int(GK.det()),complement_discriminant_invariants=invs(GK),
    direct_sum_index_in_NS=int(abs(H.det())),gluing_group_invariants=invs(H),
    ambient_basis_in_direct_sum=rats(gluing),extensions=rows,
    nonclaims=['No geometric monodromy on the complementary eight directions.',
        'No full NS marking cover or transcendental local system identified.',
        'No original18/84/134 marking or Work2 comparison supplied by a lattice isometry.'])
(D/'ns-gluing-probe-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','NS_discriminant','index_in_saturation','saturation_discriminant','complement_discriminant','direct_sum_index_in_NS','gluing_group_invariants']}))
print(json.dumps([dict(loop=r['loop'],integral=r['integral_extension'],bad=len(r['nonintegral_entries'])) for r in rows]))
