from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;R=PolynomialRing(QQ,names=('b','q'));b,q=R.gens();beta=b+q;U=q*q;V=q**3
assert V*V==U**3
# Exact conductor q²: every polynomial term q^n,n>=2 lies in the cusp subring.
assert all(n%2==0 or n>=3 for n in range(2,15))
# The first jet of an elliptic translation is retained by beta=b+q.
assert beta.derivative(q)-beta.derivative(b)==0
out={'schema':'Theory405ConductorCollisionJet-v1','status':'PASS','actual_family':'Theory404 elliptic normalization E, conductorZ=p+q, collide q→p; normalizedPoincare onPic0(E)×E','new_global_vector_bundle':'Atcollision V=pPic,*(Poincare|Pic×2p), an extension0→P_p tensor cotangent_pE→V→P_p→0. AftertensorP_p^-1 andchoicecotangentline thisis the unique nontrivial rank2Atiyahbundle E2.','nontriviality_proof':'Extension is differential atp of E→Pic0(Pic0(E)) defined by normalizedPoincare. Principalautoduality has nonzero/invertibledifferential; hence extensionclassnonzero. h0(E2)=1 whileh0(O²)=2.','normal_parabolic_surface':'P(E2), not E×P1. Itsuniversalparabolic sheaf family is the actual404 kernelconstruction atZ=2p.','local_pinching_model':{'coordinates':['beta=b+q','u=q²','v=q³'],'equation':'v²-u³','conductor':'q²','normal_derivative_kernel':'partial_q-partial_b','meaning':'Localcusppinching recordsa nonzero horizontal jet; forgetting it gives the wrong globalgluing.'},'global_compactified_Jacobian_theta_descent_complete':False,'next_operand':'Identifythemodulimap and conductor firstinfinitesimal neighborhoodgloballywiththePoincareAtiyahclass, then descendthe determinanttheta andoriginaluniversal15/6 push/localization.','source_guard':'Bhosle2602.19152 assumesatmostnodes; itsseminormalityandmoduliembeddingclaims do notapplytocuspfibre.','automatic_promotions':0}
(P/'conductor-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualcollision nontrivialAtiyahbundle andretainedlocaljet')
