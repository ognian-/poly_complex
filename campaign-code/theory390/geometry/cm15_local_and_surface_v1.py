from sage.all import *
from pathlib import Path
import os,json,math
os.chdir('/home/ogi-agent/github/poly_complex');P=Path('campaign-code/theory390/geometry')
level=int(json.load(open('campaign-code/theory389/geometry/CM15-actual-changed-Schwartz-level-v1.json'))['sufficient_native_OE_matrix_level'])
def e(i,j,a):
 M=identity_matrix(QQ,3);M[i,j]=a;return M
def comm(A,B):return A*B*A.inverse()*B.inverse()
rows=[]
for p in sorted(ZZ(level).prime_divisors()):
 p=int(p);d=int(ZZ(level).valuation(p))
 if gcd(p,15)!=1:
  rows.append({'p':p,'matrix_depth':d,'local_E_over_F':'ramified','scalar_character_evaluated':False,'missing':'actual ramified SU3 scalar splitting/commutator filtration'});continue
 subgroup=[];a=p%15
 while a not in subgroup:subgroup.append(a);a=a*p%15
 split=14 not in subgroup
 if not split:
  rows.append({'p':p,'matrix_depth':d,'local_E_over_F':'nonsplit','scalar_character_evaluated':False,'missing':'actual nonsplit SU3 scalar splitting/commutator filtration'});continue
 a=QQ(p)**d;b=QQ(2)*p**d;u=1+a*b
 C=comm(e(0,2,a),e(2,1,b));assert C==e(0,1,a*b)
 diag=e(0,1,a)*e(1,0,b)*e(0,1,-a/u)*e(1,0,-b*u)
 assert diag==diagonal_matrix(QQ,[u,1/u,1])
 assert (a-a/u).valuation(p)>=3*d and (b-b*u).valuation(p)>=3*d
 rows.append({'p':p,'matrix_depth':d,'local_E_over_F':'split','residue_decomposition_subgroup':subgroup,'numeric_character_killing_depth':2*d,'elementary_commutator_parameter':str(a*b),'torus_unit':str(u),'torus_word_exact':True,'character_cancellation_difference_depths':[int((a-a/u).valuation(p)),int((b-b*u).valuation(p))],'scalar_character_trivial_on_K_2d':True,'source_normalization':'SU3 at split place is SL3; its entire normalized linear lift agrees with actual unitary lift by perfectness; comparison with deep theta lift is killed on K(2d)'} )
# Actual same complex surface supplies four rational Hodge injections but cup0.
m=3;g=16;norm=math.factorial(15)*m**14
cups=[]
for order in [(0,1,2,3),(0,2,1,3),(3,2,1,0)]:
 possible=[k for k in __import__('itertools').product(range(5),repeat=4)if sum(k)==14 and all(1+2*k[i]==8 for i in range(4))]
 assert not possible;cups.append({'order':list(order),'value':0,'reason':'each of four abelian factors has odd total degree'})
# A changed non-product finite cover cannot change Albanese H1 for ample branch.
cover=[{'degree':r,'branch':'smooth divisor in |rM|, M ample on actual CM19 E-sum surface T','pushforward_structure_sheaf':[f'M^-{j}'for j in range(r)],'new_H1_summands':[0]*(r-1),'H1_pullback_isomorphism':True,'all_six_mixed_cups':[0]*6,'proof':'Serre duality and Kodaira give H1(T,M^-j)=0 for j>0. Pullback multiplies degree4 integral by r.'}for r in [2,3]]
out={'schema':'Theory390CM15LocalAndActualSurface-v1','automatic_promotions':0,'common_matrix_level':level,'new_local_scalar_rows':rows,'all_places_scalar_splitting_completed':False,'actual_common_surface_H1':{'surface':'Smooth intersection of14 general divisors in |3H| on A=product_i B(v_i), H=sum theta_i; all four source CM factors complex and dimension4','existence':'3H very ample, successive Bertini and weak Lefschetz yield smooth connected projective surface and H1(S,Q)=H1(A,Q)','four_actual_Hodge_maps':'j*pr_i*:H1(B(v_i),Q)→H1(S,Q)','maps_on_one_surface':True,'all_four_injective':True,'norm_formula':'integral_S h_i(alpha) h_i(beta) j*H = 3^14 integral_A alpha beta H^15; positive nondegenerate induced polarization','principal_normalization_scalar':str(norm),'principal_polarization_assumed':False,'ordered_cup_probes':cups,'actual_divisor_kernels':'Poincare kernels pull back along the four proper maps S→B(v_i); source conjugate labels retain pure H1tensorH1 classes','same_as_arithmetic_ball_surface':False,'source_nonzero_period_predicate':False,'missing':'Four maps on the source arithmetic ball surface, tied to its actual theta classes, and nonzero ordered cup'} ,'CM19_changed_ample_branched_covers':cover,'hostiles':['Drop scalar at nonsplit29 based on splitSL3 perfectness: rejected','Call four nonzero H1 injections a nonzero exceptional four-cup: rejected by exact multidegrees','Call ample branch a new Albanese H1 source: rejected by coherent vanishing'],'native_composable':False,'separately_callable_exact_checker':True}
P.joinpath('CM15-local-and-actual-surface-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS split local character depths',[(r['p'],r.get('numeric_character_killing_depth'))for r in rows],'; genuine common surface fourH1, orderedcup0')
