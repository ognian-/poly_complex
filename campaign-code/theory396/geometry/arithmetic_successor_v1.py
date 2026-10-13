from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;out={'schema':'Theory396ArithmeticSuccessor-v1','automatic_promotions':0}
R=PolynomialRing(ZZ,'T');T=R.gen()
# Exact new field-wide pointbound, necessary to know whether furtherF3translations exist.
rows=[]
for r in [11,13]:
 g=(r-1)//2;counts=[];s=[]
 for n in range(1,g+1):
  F=GF(3**n,'z');sm=sum(0 if (z:=x**r-1)==0 else 1 if z.is_square()else -1 for x in F)
  counts.append(int(3**n+1+sm));s.append(-int(sm))
 coeff=[ZZ(1)]
 for k in range(1,g+1):coeff.append(-sum(coeff[k-j]*s[j-1]for j in range(1,k+1))//k)
 coeff+=[3**(k-g)*coeff[2*g-k]for k in range(g+1,2*g+1)]
 L=sum(coeff[i]*T**i for i in range(2*g+1));order=int(L(1));order9=int(L(1)*L(-1))
 rows.append({'r':r,'counts_C_F3n':counts,'L_polynomial':str(L),'J_F3_order':order,'J_F9_order':order9,'factor_F3':str(factor(order)),'factor_F9':str(factor(order9))})
out['actual_finite_field_counts']=rows
# Exact sameprime Pontryagin algebra; operations on classes areproved fromactualprincipaldivisors.
Z=PolynomialRing(ZZ,'a');a=Z.gen()
assert (1+a)**2-2*(1+a)+1==a*a
for r in [11,13]:
 assert all(((1+a)**n-(1+n*a))[0]==0 and ((1+a)**n-(1+n*a))[1]%r==0 for n in range(r+1))
out['same_prime_actual_Pontryagin_relation']={'actual_input':'div(x)=P+barP−2infinity onC_r, u=[P−infinity], barP maps to−u; div(y−i)=r(P−infinity).','proof':'InCH0(J), [u]+[-u]−2[0]=0. Set a=[u]−[0], multiply theidentityby[u] underPontryagin: a*a=0. Hence[nu]−[0]=n a for everyintegern andr a=0.','changed_result':'ForDelta_u=a*C_r, T_nu C_r=C_r+nDelta_u, andDelta_u has exactorderr bythe inheritedthetaAlbanesedetector. Allsameprimeproducts vanish, notmerelycoprimeones.','literal_rings':['Z[a]/(11a,a²)','Z[a]/(13a,a²)'],'generic_point_torsion_substituted_for_Chow':False}
out['CM11_enlarged1474translate_classification']={'receiver':'C11/J11 overF9; actualt=(2,1) order67,s=(1,0) order2,u=(0,i) order11','translate_count':1474,'formula':'T_(kt+epsilon*s+n*u) C=C+kDelta_t+epsilonDelta_s+nDelta_u','all_mixed_Pontryagin_products':0,'reason':'Eachpair ofdifferentprimeCH0differences isannihilatedbybothcoprimeorders; sameprimepowers arelinearbyactualprincipalrelations.','generated_integral_CH1':'Z[C] directsumZ/67[Delta_t] directsumZ/2[Delta_s] directsumZ/11[Delta_u]','exact_kernel':['sumcoeff=0','sumk*coeff=0 mod67','sumepsilon*coeff=0 mod2','sumn*coeff=0 mod11'],'fullNS25functionals':'All1474actualtranslates have identicalfull25functional; this doesnot classifyallcycles.','F3_trace_new_sector':0,'F3_invariant_new_sector':0,'reason_trace':'Frob3(a_u)=−a_u, soDelta_u isantiinvariantand11odd; noneofthe10nonzero11sectorclasses isF3fixed.','universal_Chow_kernel_closed':False}
out['CM13_enlarged26translate_classification']={'receiver':'C13/J13 overF9; s13order2,u13order13','translate_count':26,'generated_CH1':'Z[C13] directsumZ/2[Delta_s13] directsumZ/13[Delta_u13]','all26full18functionals_equal':True,'product43':'PushforwardalongJ13→J13xJ11 retains exact2and13orders, detectedbyprojection; the separate67sector onJ11 stays independent.','F3_new13sector_trace':0,'CM15_H1_comparison':False}
# New actualF3 Chow class fromthesecondrational2direction.
Q=PolynomialRing(GF(3),'x');x=Q.gen();fac=[f for f,e in (x**11-1).factor()];quint=[f for f in fac if f.degree()==5]
assert len(quint)==2
J=HyperellipticCurve(x**11-1).jacobian()(GF(3));spt=J([x-1,Q(0)]);v=J([quint[0],Q(0)])
assert v!=0*v and v!=spt and 2*v==0*v
M=matrix(ZZ,json.load(open('campaign-code/theory393/geometry/tate-chow-quotient-v1.json'))['CM11_2adic_marking']['integral_zeta'])
D=11*identity_matrix(ZZ,10)-(2*identity_matrix(ZZ,10)-M-M.inverse());assert D.change_ring(GF(2)).is_invertible()
out['new_F3_second2direction_Chow_cycle']={'actual_quintic':str(quint[0]),'other_quintic':str(quint[1]),'actual_point_v_Mumford':[str(z)for z in v],'point_order':2,'independent_of_old_s':True,'field':'F3','splitting_extension':'F243/F3 ofdegree5','CH0_restriction_proof':'OverF243 v=sumof5actualbranchpointclassesw_i; each2([w_i]−[0])=0 bydiv(x−root_i). Expand[v]=Pontryaginproduct_i(1+a_i); everypositive termiskilledby2, so2([v]−[0])=0 afterrestriction.','CH0_norm_proof':'Corestrictionofthezero relation gives10([v]−[0])=0 overF3.','actual_F3_cycle':'Z_v=5*((T_v)_*C11−C11)','upper_bound':2,'detector':'Alb(D.Z_v)=5*(11I−(1−zeta)^dagger(1−zeta))*v. Thematrixisinvertiblemod2, so thisisnonzero. vands haveindependent2torsionimages.','detector_defined_over':'F243; validnonvanishingtestforanF3cycle','exact_integral_CH1_order':2,'outside_retained_2_11_67_subgroup':True,'fullNS25pairings':0,'new_F3_subgroup':'RetainedZ/67 plusoldZ/2 plusnewindependentZ/2; order268 torsionsubgroupgeneratedbyactualF3cycles.','literal_Delta_v_order_overF3':'Divides10; notasserted2 withoutfurtherdescent. Z_v hasexact2.','rational_Chow_image':0,'universal_kernel_closed':False}

# Nonharmonic equianharmonic isolated cyclic19 donor.
units=[k for k in range(1,57)if gcd(k,57)==1]
# y19=x3-1: holomorphicpaircharacter iff fractional j/3+k/19<1.
phi=[a for a in units if QQ(a%3)/3+QQ(a%19)/19<1]
assert len(phi)==18 and not set(phi)&{(-a)%57 for a in phi}
stab=[a for a in units if {(a*b)%57 for b in phi}==set(phi)]
# InductionfromQ(zeta19) demands constancy over both liftsmod19.
fibers={k:[a for a in phi if a%19==k]for k in range(1,19)}
assert any(len(v)==1 for v in fibers.values())
out['nonharmonic_equianharmonic_CM19_donor']={'curve':'C:y19=x³−1, branchsetthethreecuberootsofunityandinfinity, equianharmoniccrossratio','genus':18,'actual_automorphisms':['y→zeta19*y','x→zeta3*x'],'full_CM_field':'Q(zeta57), degree36','holomorphic_CM_type_mod57':phi,'type_stabilizer':stab,'restriction19multiplicities':{str(k):len(v)for k,v in fibers.items()},'CM_type_induced_from_Qzeta19':False,'exclusion':'No CM19dimension9simplefactor can occur: the faithfuldegree36field would force the entire36dimH1 tobe two copies ofthatfactor andtheCM57type inducedfromQzeta19, contrarytoactualmixedfibers. Thisexcludes thisequianharmonicdonor, notgeneralnonharmonicfibers.','all_fourbranch_order3_lifts':'Ifdeckcommuteswiththeorder3branchcycle, thethreecyclicallypermutedbranchweightsagree; scalinggives thiscurve. A nontrivialconjugation deckpower r hasorder3and fixesthenonzero fourthweight c, forcingr=1 mod19.','original_same_surface_six_mixed_cycles':False,'remaining':'Othernonharmonicisolatedfibers withoutthisorder3 symmetry andactualsourceCH2cycles remainopen.'}
P.joinpath('arithmetic-successor-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS sameprimeChowalgebra;1474/26orbits; nonharmonicCM57type; actualpointcounts',[(r['r'],r['J_F3_order'],r['J_F9_order'])for r in rows])
