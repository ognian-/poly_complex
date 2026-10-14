from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=QuadraticField(6,'a');aa=K.gen();E=EllipticCurve(K,[-1,0]);q=E(2,aa);q2=2*q;assert not q2.is_zero();assert q2[0]==QQ(25)/24 and q2[1]==-QQ(35)/288*aa
R=PolynomialRing(K,names=('x','y'));x,y=R.gens();C=y*y-x**3+x;rows=[]
for Q in [q,-q,2*q]:
 xq,yq=Q[0],Q[1];s=(3*xq*xq-1)/(2*yq);QQ2=2*Q;ell=y-yq-s*(x-xq)
 # Restrict tangent line to E: doublezero atq and thirdpoint−2q.
 elim=C(y=yq+s*(x-xq));assert elim==-(x-xq)**2*(x-QQ2[0])
 assert E(QQ2[0],-QQ2[1]) in E
 f=ell/(x-QQ2[0]);assert f!=0
 rows.append({'q':list(map(str,Q)),'two_q':list(map(str,QQ2)),'tangent_slope':str(s),'principal_witness':str(f),'divisor':'2[q]-[2q]-[O]','correct_boundary_translation':'tau_(-q)','wrong_translation_residual':'[-2q]-[O] inPic0','wrong_translation_rejected':not(2*Q).is_zero()})
out={'schema':'Theory411GeneralNodalThetaDescent-v1','actual_family':'Same Ferrand nodal curve from E by identifying p=O withq, now q=(2,sqrt6) and changed−q,2q','normalization':'P(O_E direct_sum P_q), P_q=O_E(q−O), parameterizesLINES','boundary_kernel_identifications':{'S0_at_L':'nu_*(L(-q))','Sq_at_Lprime':'nu_*(Lprime(-O))'},'actual_gluing':'S0(L) identified with Sq(L tensorP_q^-1); therefore Lprime=L−q','theta':'O_P(1) tensor pi^*O_E(O)','boundary_restrictions':{'S0':'O_E(O)','Sq':'O_E(2O−q)','tau_minus_q_pull_Sq':'O_E(2[q]−[2q])'},'explicit_descent':'The tangent/vertical rational function has divisor2[q]−[2q]−[O], giving the boundary line identification. Retain its nonzero scalar rigidification.','rows':rows,'completed_order_two_case':'Theory410 q=(0,0) is unchanged becauseq=−q; that example cannot select the general orientation.','source_mechanism':'Ferrand conductor descent plus rigidified parabolic sheaf source2610.01829, applied toactual nodal receiver; source nodal hypotheses retained','hostile':'Usingtau_q instead oftau_−q leaves Pic0class−2q, nonzero for displayedq. Replacing lines byquotient convention withoutdual also fails.','remaining':'Cusp first-neighborhood compatibility, simultaneousnode-to-cusp theta descent, completefinemodulistack andoriginaluniversal15/6 maps; noidentificationwithW','automatic_promotions':0}
(D/'nodal-general-theta-descent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS generalq same nodaltheta descent; actual3rationalfunctionwitnesses; +qhostile rejected')
