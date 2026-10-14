from sage.all import ZZ, QQ, matrix, identity_matrix
from pathlib import Path
from hashlib import sha256
import json

D = Path(__file__).parent
S = D/'original-second-symmetry-v1.json'
o = json.loads(S.read_bytes())
old = json.loads(Path('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json').read_bytes())
K = matrix(ZZ, old['actual_complement_basis_in_Pham_cycles'])
L = matrix(ZZ, o['original16_algebraic_kernel_basis'])
T = matrix(ZZ, o['original16_transcendental_integral_basis'])
P = matrix(QQ, o['original16_transcendental_projector'])
G = matrix(ZZ, o['transcendental_Gram'])
J = L.stack(T)
assert abs(J.det()) == 256
assert G.elementary_divisors() == [4, 4, 12, 12]
assert 12*G.inverse() in matrix(QQ,4).parent()
assert all(x in ZZ for x in (12*G.inverse()).list())
assert 12**4 // G.det() == 9
coord = J.transpose().inverse()
assert coord*J.transpose() == identity_matrix(QQ,16)
assert T.transpose()*coord[12:16,:] == P
enc = lambda M: [[str(v) for v in row] for row in M.rows()]
pin = lambda p: dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
out = dict(schema='Theory405OriginalMarkedLatticeConsequences-v1',automatic_promotions=0,
           mathematical_input=pin(S),verifier=pin(__file__),
           T_Smith=[4,4,12,12],T_discriminant=2304,T_discriminant_exponent=12,
           C_transpose_image_index=3,C_transpose_index_geometric_premise='C C^t=12 and T(A) unimodular; full primitiveT identified by the accompanying proof.',
           K_algebraic_transcendental_direct_sum_index=256,
           K_sum_Smith=list(map(str,J.elementary_divisors())),
           K_three_local_direct_sum=True,original_compact_NS_gluing_matrix=False,
           full_NS_invariant_plus_kernel_index=9,
           full_NS_index_premise='Primitive sigma-invariant6 determinant81, NS determinant=detT=2304; orthogonal kernel12 determinant2304. Index sqrt81=9, no orderedgluing supplied.')
data = dict(schema='Theory405OriginalMarkedDecompositionData-v1',automatic_promotions=0,
            provenance=pin(S), original_Pham_basis=enc(K),transcendental_projector=enc(P),
            algebraic_basis=enc(L),transcendental_basis=enc(T),decomposition_coordinates=enc(coord),
            authority='Exact matrix decomposition and rational Hodge(1,1) criterion on fixed originalK; accompanying actualsymmetry/correspondence proof required.')
for name,content in [('lattice-consequences-v1.json',out),('decomposition-data-v1.json',data)]:
    target=D/name
    assert not target.exists()
    target.write_text(json.dumps(content,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',T_Smith=[4,4,12,12],C_transpose_index=3,K_sum_index=256,NS_sum_index=9)))
