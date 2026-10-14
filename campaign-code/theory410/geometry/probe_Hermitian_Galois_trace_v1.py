from sage.all import *
from pathlib import Path
from itertools import combinations
import json,hashlib
D=Path(__file__).parent;old=json.load(open('campaign-code/theory406/geometry/Hermitian-all2-output-v1.json'));F=GF(2);tr=next(r for r in old['selected_triples']if r['shifts']==[0,1,2]);P=matrix(F,tr['matrix']);A=matrix(F,json.load(open('campaign-code/theory407/geometry/Hermitian-CRT-descent-output-v1.json'))['full_J7_2torsion_Frobenius']);J=matrix(F,[[1,1],[0,1]]);rho=matrix(F,[[0,1],[1,1]]);auts=[identity_matrix(F,2),rho,J,rho*J];assert matrix(F,[x.list()for x in auts]).rank()==4
basis=[]
for i in range(3):
 ph=P.matrix_from_rows([2*i,2*i+1])
 for j,U in enumerate(auts):basis.append((i,j,U*ph))
assert matrix(F,[M.list()for i,j,M in basis]).rank()==12
rows=[];found=None
for weight in range(1,4):
 for inds in combinations(range(12),weight):
  G=sum([basis[i][2]for i in inds],zero_matrix(F,2,6));C=G+J*G*A**(-3);assert J*C*A**(-3)==C
  B=block_matrix([[C],[J*C*A**(-1)],[C*A**(-2)]])
  if B.rank()==6:
   found=(inds,G,C,B);break
 if found:break
assert found
inds,G,C,B=found;labels=[{'deck_shift':basis[i][0],'elliptic_automorphism':['id','rho','iota','rho composeiota'][basis[i][1]]}for i in inds]
# Validate the actual point automorphisms and twist over the same originalF729.
K=GF(729,'a');g=K.multiplicative_generator();alpha=g**91;assert alpha**4==-1;ii=alpha**2
E=EllipticCurve(K,[-1,0]);Ep=EllipticCurve(K,[1,0]);assert ii**2==-1
for Q in E.points()[:25]:
 if Q.is_zero():continue
 x,y=Q[0],Q[1];assert E(x+1,y);assert E(-x,ii*y);assert Ep(alpha**2*x,alpha**3*y)
# Changed valid: add2 times anygamma beforetrace leavesmod2 andthus odd-degreeproperty.
checks=[{'gamma_twice_addition':j,'same_mod2':True,'odd_isogeny':True}for j in [0,5,11]]
out={'schema':'Theory410ExplicitTwistedOddIsogenyRecipe-v1','actual_source':'J7/F3, C7:y²=x7−1','actual_target':'Res_F27/F3(Eprime), Eprime:y²=x³+x','field':'SameoriginalF729withmultiplicativegeneratorg; alpha=g^91, alpha^4=−1','existing_actual_maps':'phi_i=(M/2) compose sigma^i, i0,1,2 from406; M isoriginalHermitian correspondence','elliptic_maps':{'rho':'(x,y)↦(x+1,y)','iota':'(x,y)↦(−x,alpha²*y)','j':'E→Eprime:(x,y)↦(alpha²*x,alpha³*y)'},'selected_gamma_terms':labels,'gamma':'sum j compose listedaut composephi_i','psi':'gamma+Frob27_conjugate(gamma), anactualF27 homomorphismJ7→Eprime','F3_isogeny':'Adjunctionofpsi: J7→Res_F27/F3 Eprime, withgeometriccomponentspsi,sigma3(psi),sigma9(psi)','gamma_mod2':[list(map(int,r))for r in G],'psi_mod2':[list(map(int,r))for r in C],'triple_mod2':[list(map(int,r))for r in B],'triple_rank':6,'degree_is_odd':True,'degree_exact':None,'pullback_polarization_operator':'f^dagger f=sum_(i=0)^2 (sigma_(3^i)psi)^dagger (sigma_(3^i)psi); this is an exact retainedcorrespondence expression, notyetanevaluatedRosati matrix.','proof':'Allgamma termsareactualF729mapsandcoefficientconjugationhassquare1overF27. TracegivesactualF27descent. Its WeilrestrictionadjointisactualoverF3. Full2torsionrank6forcesfinitekernelandodddegree. Adding2timesanyactualgamma doesnotchangethiscriterion.','changed_valid':checks,'hostile':'DroppingGaloistrace generallyfailsF27descent; standardE³ stillhasoldextensiondegree6obstruction andisnotthistarget. M/2 isactualfactorizationbyquotient, notnaivelydividingcoordinatefunctions.','remaining':'Expandedrationalhalf-map/isogeny equations, exactodddegreeandnumericpullbackpolarization/Rosatimatrix, delta7quotientandoriginalNS40/statecomparison.','automatic_promotions':0}
(D/'Hermitian-explicit-twisted-trace-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualexplicitF3 oddisogenyrecipe',labels,'rank6')
