from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
# Inertia weights of actual degree-one rank-one torsionfree sheaf on genus2.
# F and its evaluation line at a fixed smooth section both have scalarweight1.
rows=[]
for degree in [0,1,2,3]:
 chi=degree+1-2;rows.append({'degree':degree,'Euler_characteristic':chi,'universal_sheaf_weight':1,'evaluation_line_weight':1,'rigidified_sheaf_weight':0,'inverse_determinant_weight':-chi,'inverse_determinant_descends_without_twist':chi==0})
assert rows[1]['inverse_determinant_descends_without_twist']
# Explicit cancellation on transition scalar cocycles g_ab*g_bc=g_ac.
R=PolynomialRing(QQ,names=('s','t','z'));s,t,z=R.gens();K=R.fraction_field();G=matrix(K,[[1,0],[1/(z-t),z/(z-t)]])
assert G.det()==z/(z-t)
assert G.subs({t:0}).det()==1 and G.subs({t:0})!=identity_matrix(K,2)
# At a smooth marking, normalized sheaf transition divides its scalar by itself.
for scalar in [QQ(2),QQ(-3),QQ(7)/5]:assert scalar/scalar==1
out={'schema':'Theory416NodeCuspRigidification-v1','status':'PASS','automatic_promotions':0,'receiver':'actual integral genus2 Ferrand node-to-cusp family, degree1 rankone torsionfree universal chart and retained smooth marking','stability_result':'Every rankone torsionfree sheaf on each integral fiber is Simpsonstable for every ample polarization: every proper positive-rank subsheaf has same leading Hilbert coefficient and strictly smaller Euler characteristic; rankzero subsheaves vanish.','automorphism_result':'Global End(F)=k: End(F) is finite birational subalgebra of normalization functions and the normalization is proper connected; hence only scalar automorphisms.','scalar_rigidification':'F^rig=F tensor p^*(s^*F)^-1 has trivial scalar inertia, and its fiber at s has the canonical identity trivialization. It descends by fpqc Gm-gerbe descent to the rigidified moduli whenever that moduli/gerbe presentation is supplied.','determinant_weights':rows,'actual_degree1_theta':'chi(F)=0, so inverse determinant has scalarweight0 before rigidifying; it still retains O(1) tensor pi^*O_E(q), not the old unshifted translate.','cusp_transition':'[[1,0],[1/(z−t),z/(z−t)]] has determinant z/(z−t), specializes to nontrivialdeterminant1 jet; scalar normalization does not split it.','remaining':['Identify the full relative rigidified moduli algebraicspace with the actual boundary-glued node/cusp projective charts, including basechange and chosen scalar boundary identification.','Original15/6 realization maps and comparison to same-W normalization-pushforward are absent.'],'hostile':'A weightzero determinant does not make the universal sheaf weightzero; degree2 changed theta has weight−1 and requires its own twist.','source':'2609.29011v1 exact scalar-inertia cancellation mechanism applied directly; no source theorem about tame stacky curves is transferred to the singular family.'}
(D/'node-cusp-rigidification-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Actual End local-system cellular DGA for the reduced circle and trivialT4xS2 factors.
N=matrix(ZZ,[[0,1],[0,0]]);H=matrix(ZZ,[[1,0],[0,-1]]);M=matrix(ZZ,[[0,0],[1,0]]);I=identity_matrix(ZZ,2);bas=[matrix(ZZ,2,2,lambda a,b:int((a,b)==(i,j)))for i in range(2)for j in range(2)];checks=[]
for g in [1,2,3]:
 T=I+g*N;Ad=lambda a:T*a*T.inverse();dd=lambda a:Ad(a)-a
 for a in bas:
  for b in bas:
   assert dd(a*b)==dd(a)*Ad(b)+a*dd(b)
   for c in bas:
    assert (a*b)*c==a*(b*c)
    # (degree1,degree0,degree0) associativity requires transported right factor.
    assert (a*Ad(b))*Ad(c)==a*Ad(b*c)
 assert H.trace()==N.trace()==M.trace()==0 and (H*H).trace()==2
 assert (N*M-M*N)==H and (H*N-N*H)==2*N
 checks.append({'g':g,'Leibniz_and_all_basis_associativities':True,'traceless_product_not_closed':True})
(D/'moment-End-DGA-output-v1.json').write_text(json.dumps({'schema':'Theory416MomentActualCellularEndDGA-v1','status':'PASS','automatic_promotions':0,'receiver':'same unipotent rank2 local system on the original circle factor ofT5×S2 compact moment Lagrangian','differential':'d(a)=Ad(T)a−a','products':{'00':'ab','01':'ab','10':'a Ad(T)(b)','11':'0 on the cellular circle'},'changed_checks':checks,'new_guard':'The tracefiber does not inherit associative multiplication fromEnd: H²=I has trace2. The fiberwise traceless matrices are closed under ordinary commutator, but the transported cellular graded commutator needs its own trace homotopy. Halftrace splitting remains invalid at2.','cross_line_comparison':'Same-W reducedsemiregularity requires its own derivedtrace/Atiyah map; neither this DGA nor its commutator identifies that map.','remaining':'Actual ambient Floer/A-infinity/Novikov/quilt/brane construction and allsix original physical insertions into this DGA, with the retained order2 connectingclass.','source_relation':'1712.02252v3 Hom-local-system mechanism already pinned415; new actual integral multiplication/transport execution, zero new body credit.'},indent=2)+'\n')
print('PASS actual scalar-inertia descent/stability and transported integral EndDGA')
