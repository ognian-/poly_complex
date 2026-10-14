from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
rd=lambda p:json.loads(Path(p).read_text());M=lambda x:matrix(QQ,x)
old=rd('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json')
glue=rd(D/'integral-gluing-output-v1.json')
G=M(old['original22_Gram']);N=M(glue['primitive_NS_original22']);U=M(glue['integral_basis_original22'])
H=matrix(QQ,[[0,1],[1,0]]);W=matrix(QQ,[[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]])
h=vector(QQ,[0]*20+[1,1]);hc=N.solve_left(h);GN=N*G*N.transpose();p=GN*hc
JN=hc.column()*p.row()-identity_matrix(QQ,18)
MN=GN*JN
assert h*G*h==2 and JN*JN==1 and JN.transpose()*GN==GN*JN
assert all(x in ZZ for x in JN.list()) and MN.is_positive_definite()
# Convert the full rational Hodge basis to the actual integral Kunneth basis.
U134=block_diagonal_matrix(identity_matrix(QQ,2),U.tensor_product(identity_matrix(QQ,2)),U.tensor_product(identity_matrix(QQ,4)))
Bold=M(old['full134_Hodge40_basis']);BT=Bold[-2:]*U134.inverse()
assert all(x in ZZ for x in BT.list())
Tsat=matrix(ZZ,BT).row_module().saturation().basis_matrix()
index=abs(BT.solve_left(Tsat).det())**(-1)
BI=block_diagonal_matrix(identity_matrix(QQ,2),M(glue['primitive_NS_integral_coordinates']).tensor_product(identity_matrix(QQ,2)))
Bint=BI.augment(zero_matrix(QQ,38,88)).stack(Tsat)
assert Bint.rank()==40 and all(x in ZZ for x in Bint.list())
GI=U134*block_diagonal_matrix(H,G.tensor_product(H),G.tensor_product(W))*U134.transpose()
G40=Bint*GI*Bint.transpose();GT=Tsat*GI*Tsat.transpose()
assert GT.is_positive_definite()
J40=block_diagonal_matrix(H,JN.tensor_product(H),identity_matrix(QQ,2))
M40=G40*J40
assert J40*J40==1 and J40.transpose()*G40==G40*J40 and M40.is_positive_definite()
assert all(x in ZZ for x in J40.list())
oldc=Bold*U134.inverse()
assert abs(oldc.solve_left(Bint).det())**(-1)==720**2*index
# Actual known geometric divisor lattice lacks16-fold gluing; its square product
# loses index16^2, independently of any transcendental generator deficit.
enc=lambda m:[[str(v)for v in row]for row in m.rows()]
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
out=dict(schema='Theory408IntegralHodgeProductPolarization-v1',status='PASS',automatic_promotions=0,
    actual_integral134_to_old_rational134=enc(U134),primitive_integral_Hodge40_basis=enc(Bint),
    primitive_integral_Hodge40_Gram=enc(G40),primitive_integral_Hodge40_determinant=str(G40.det()),
    old_centered_two_transverse_index_in_integral_Hodge2=str(index),primitive_transverse_basis=enc(Tsat),primitive_transverse_Gram=enc(GT),
    old40_basis_index_in_integral_Hodge40=str(720**2*index),
    NS_polarization=h.list().__repr__(),NS_integral_Hodge_star=enc(JN),NS_positive_metric=enc(MN),
    full40_integral_Hodge_star=enc(J40),full40_positive_metric=enc(M40),full40_signature=[21,19],
    formula='For h^2=2, J_NS(x)=(x.h)h-x and M_NS(x,y)=(x.h)(y.h)-x.y. Tensor with the elliptic product Hodge star; swap end classes and retain the transverse Hodge(2,2) block.',
    known_divisor_product_index=16**2,
    limits=['Hodge-star positivity is on the fixed geometric marked receiver with its specified product polarization, not an isometry from the current Work2 energy.','Primitive integral Hodge columns are not automatically integral combinations of the currently known polynomial cycles.','No chain-level comparison, family transport, native rule or formal Lean proof.'],
    inputs=[pin(D/'integral-gluing-output-v1.json'),pin('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json')])
(D/'polarized-product-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS primitive integral Hodge40 det',G40.det(),'transverse index',index,'positive geometric metric')
