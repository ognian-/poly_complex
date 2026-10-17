from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;r=json.load(open('campaign-code/theory430/root/cm-carrier-probe-output-v1.json'));J=matrix(QQ,r['doubled']['complex_numerator']);E=matrix(QQ,r['doubled']['polarization']);I=identity_matrix(QQ,4);Z=zero_matrix(QQ,4)
B=block_matrix([[I,I/2],[Z,I/2]]);omega=(identity_matrix(QQ,8)+J)/2;Om=B.inverse()*omega*B;Ep=B.T*E*B;A=B.inverse()
assert Om in MatrixSpace(ZZ,8);assert Om*Om-Om+4*identity_matrix(QQ,8)==0;assert Ep in MatrixSpace(ZZ,8);assert Ep.T==-Ep;assert A.T*Ep*A==E
# A is the same complex-linear identity map, expressed in the two period bases.
Jp=B.inverse()*J*B;assert Jp*A==A*J;assert abs(A.det())==16
old=matrix(ZZ,r['CMtype']['new_lattice_basis']);target=vector(ZZ,[(1+s)//2 for s in r['CMtype']['sign_vector']]);L=old.row_module();assert target not in L and 2*target in L
coords=old.change_ring(QQ).solve_left(target);den=lcm(c.denominator() for c in coords);assert den==2
out=dict(schema='Theory431DoubledCM15MaximalOrderIsogeny-v1',status='PASS',actual_receiver='Root chosen doubled rank8 torus, with complex numerator J²=-15 and retained polarization E; not the original open arrangement',overlattice_basis=[list(map(str,x))for x in B],isogeny_matrix=[list(map(str,x))for x in A],degree=16,kernel='(Z/2)^4',maximal_order_generator='omega=(1+sqrt(-15))/2',omega_matrix=[list(map(str,x))for x in Om],minimal_polynomial='x²-x+4',old_order_discriminant=-60,new_order_discriminant=-15,descended_polarization=[list(map(str,x))for x in Ep],new_polarization_smith=list(map(int,Ep.change_ring(ZZ).smith_form()[0].diagonal())),exact_pullback_polarization_identity=True,character_target_coordinates=list(map(str,coords)),character_index2_unchanged=True,remaining='This geometric 2-primary isogeny changes the CM order of the chosen doubled torus. It supplies no half-character tensor in the old character lattice, no primitive CM15 cycle or ordered four-cup, and no original arrangement marking.',hostile='Using maximal-order j values on the old order−60 lattice or treating the degree16 isogeny as the index2 character repair is rejected.',automatic_promotions=0,root_adjudicated=False)
(D/'cm15-maximal-order-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS maximalorder degree16 and independent character index2')
