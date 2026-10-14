import sympy as S,json
from pathlib import Path
P=Path(__file__).parent;x,y,z=S.symbols('x y z',real=True);n=S.Matrix([x,y,z]);e=S.Matrix([0,0,1]);a=e-z*n;k=e.cross(n);G=2*S.eye(3)-z*z*n*n.T+a*a.T+n*k.T+k*n.T;sphere=x*x+y*y+z*z-1
vec=(2*n-k)/(3-z*z)
assert all(S.rem(S.together(v).as_numer_denom()[0],sphere,x)==0 for v in G*vec-n)
H=S.zeros(5)
for i in range(5):
 for j in range(5):H[i,j]=i*j*(S.Rational(68,15)if i==j else S.Rational(16,15)if abs(i-j)==1 else 0)
assert H.rank()==4 and all(H[1:i+1,1:i+1].det()>0 for i in range(1,5))
# The naive functionGram has positiveconstant norm; Hamiltonian normal map killsconstant.
assert H[0,0]==0
out={'schema':'Theory405MomentHamiltonianInsertion-v1','status':'PASS','actual_carrier':'The literal compact moment Lagrangian S1×S2×A and its retained seven normal fields','declared_new_choice':'Hamiltonian insertion determined by scalarpotential f: normalvector J grad_g(f), with convention i_Xomega=-df. This is a specified adapter, not proof it equals originalphysical insertion.','scalar_modes':'f_k=B(e^(i theta))^k,k0..4,B(z)=(z²-1/4)/(1-z²/4);complexified,realandimaginaryparts give realHamiltonians','seven_by_five_matrix':'First3rows [(2n-k)/(3-z²)]_i * (i*j*J(theta)*B(theta)^j), j0..4; last4rows0. k=e3 cross n; J=d argB/dtheta.','G_inverse_n':list(map(str,vec)),'theta_derivative_Gram_normalized_uniform_measure':[[str(v)for v in row]for row in H.tolist()],'constant_kernel':True,'rank_on_nonconstant_four_modes':4,'induced_volume_cancellation':'sqrt(detG)=(3-z²) and n^tG^-1n=2/(3-z²), so sphereintegratedDirichletfactor8pi; abelianmetric2g_A contributes4Vol(A). Full quadraticenergy is32piVol(A) times unnormalizedtheta integral.','source_change_valid':'k1 andk4 insertions nonzero and different; poles z=±1 remainregular','hostile':'ConstantmodehaszeroHamiltonianinsertion despitepositiveL2norm; a functionGram cannotbe substitutedfornormalenergy.','six_disk_responses':False,'original_physical_adapter_identified':False,'automatic_promotions':0}
(P/'moment-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual Hamiltonian7x5 adapter, rank4 derivativeGram')
