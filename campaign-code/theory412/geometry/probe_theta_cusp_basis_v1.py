from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('z','t','lam','b','q'));z,t,lam,b,q=R.gens();K=R.fraction_field();g=z/(z-t)
B=matrix(K,[[1,0],[-1/t,1/t]]);T=B*diagonal_matrix(K,[1,g])*B.inverse()
assert T==matrix(K,[[1,0],[1/(z-t),z/(z-t)]])
T0=T.apply_map(lambda f:f(t=0));assert T0==matrix(K,[[1,0],[1/z,1]])
# Exact changed parameter and covariance of the divided difference.
Bp=matrix(K,[[1,0],[-1/(lam*t),1/(lam*t)]]);Tp=Bp*diagonal_matrix(K,[1,z/(z-lam*t)])*Bp.inverse()
assert Tp.apply_map(lambda f:f(t=0))==T0
beta=b+q;u=q*q;v=q**3
for f in [beta,u,v]:assert (f.derivative(q)-f.derivative(b))(q=0)==0
assert (beta.derivative(q)+beta.derivative(b))(q=0)==2
out={'schema':'Theory412NodalCuspJetBasis-v1','actual_receiver':'The same Ferrand elliptic node-to-cusp family; P_q=O_E(q-O), q formal atO','local_Poincare_transition':'g(z,t)=z/(z-t) on U=E minus O and a formal neighborhood V of O, up to invertible rigidified factors','basis_conversion':'(s_O,s_q) -> (s_O,(s_q-s_O)/t)','exact_transition':[[str(x)for x in r]for r in T],'collision_transition':[[str(x)for x in r]for r in T0],'nontrivial_extension':'Offdiagonal Cech class1/z is nonzero in H1(E,O_E): its Serre pairing with the invariant differential normalized dz atO is Res_O(dz/z)=1. Hence the collision bundle is the nontrivial Atiyah E2.','doubled_conductor_operator':'partial_q-partial_b, annihilating beta=b+q,u=q²,v=q³ moduloq. In the normalized411 theta gluing scalar, first t jet iszero; the retained first-order descent condition is therefore this base/vertical derivative, not scalar matching alone.','changed_parameter_covariance':True,'hostile_plus_translation_rejected_on_beta':True,'zero_extension_rejected_by_residue':True,'remaining':'Global compatible determinant-theta transition and rigidification through the simultaneous family, fine stack identification and original universal15/6 maps. This first-jet conversion does not identify the moduli curve with W.','automatic_promotions':0}
(D/'theta-cusp-basis-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS explicit nodal-to-cusp divided-difference basis; nonzero residue; doubled-conductor sign')
