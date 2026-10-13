from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
# Actual elliptic quotient cut along an arc joining the two branchpoints.
# Two fixed vertices p,q; three free edgeorbits a,b,c; one free faceorbit.
d1=matrix(ZZ,2,6,lambda i,j:((-1 if i==0 else 1)if j>=4 else 0))
d2=matrix(ZZ,6,2,lambda i,j:(1 if (i,j)in[(4,0),(5,1)]else -1 if(i,j)in[(5,0),(4,1)]else 0))
S0=identity_matrix(ZZ,2);S1=matrix(ZZ,6,lambda i,j:int(i==(j^1)));S2=matrix(ZZ,[[0,1],[1,0]])
assert d1*d2==0 and S0*d1==d1*S1 and S1*d2==d2*S2
# Full cochain complex, with all fixed cells retained.
c=[2,6,2];dc=[d1.transpose(),d2.transpose()];ss=[S0.transpose(),S1.transpose(),S2.transpose()]
def blocks(n):return [(n-q,q,c[q])for q in range(3)if n-q>=0]
def tot(n):
 A=blocks(n);B=blocks(n+1);startsA={};startsB={};pos=0
 for p,q,l in A:startsA[p,q]=pos;pos+=l
 M=zero_matrix(ZZ,sum(l for p,q,l in B),pos);pos=0
 for p,q,l in B:startsB[p,q]=pos;pos+=l
 for p,q,l in A:
  H=ss[q]-1 if p%2==0 else ss[q]+1
  i=startsB[p+1,q];j=startsA[p,q];M[i:i+l,j:j+l]=H
  if q<2:
   i=startsB[p,q+1];M[i:i+c[q+1],j:j+l]=(-1)**p*dc[q]
 return M
D=[tot(n)for n in range(9)];assert all(D[n+1]*D[n]==0 for n in range(8))
def coh(A,B):
 K=B.right_kernel().basis_matrix().transpose();Q=K.solve_right(A)
 assert Q.denominator()==1
 diag=[abs(int(t))for t in Q.change_ring(ZZ).smith_form()[0].diagonal()if t]
 return {'rank':K.ncols()-len(diag),'torsion':[d for d in diag if d!=1]}
co=[]
for n in range(8):co.append(coh(D[n-1]if n else zero_matrix(ZZ,D[0].ncols(),0),D[n]))
assert co[:5]==[{'rank':1,'torsion':[]},{'rank':2,'torsion':[]},{'rank':1,'torsion':[2]},{'rank':0,'torsion':[]},{'rank':0,'torsion':[2,2]}]
assert all(co[n]=={'rank':0,'torsion':([2,2]if n%2==0 else [])}for n in range(3,8))
# Ordinary globalnearby cohomology is genus2, nofake2torsion.
ordinary=[coh(zero_matrix(ZZ,2,0),dc[0]),coh(dc[0],dc[1]),coh(dc[1],zero_matrix(ZZ,0,2))]
assert ordinary==[{'rank':1,'torsion':[]},{'rank':4,'torsion':[]},{'rank':1,'torsion':[]}]
# Semistablecentral normalization C plus two rationaltails; nodeTateboundary.
B=matrix(ZZ,[[-1,-1],[1,0],[0,1]]); mult=vector(ZZ,[2,1,1]);assert B.rank()==2 and [d for d in B.elementary_divisors()if d]==[1,1]
enc=lambda M:[list(map(int,r))for r in M.rows()]
out={'schema':'Theory396ReesFullComplex-v1','automatic_promotions':0,'receiver':'Actual genus2 C doublecover of ellipticE withtwo simplebranchpoints, retained originalw²=tf Reesfamily; aftert=s² normalizationv=w/s givesC','actual_cellular_model':{'vertices':['p','q'],'edges':['a+','a-','b+','b-','c+','c-'],'faces':['f+','f-'],'boundary1':enc(d1),'boundary2':enc(d2),'deck':[enc(S0),enc(S1),enc(S2)],'construction':'Cut E alongoneembeddedarc fromp toq and lift its usual handlecellulation. All openedges/faces have two sheets; endpoints are fixed. Boundaryofeachliftedface is c+−c- or itsnegative; a,b commutators cancel in cellularboundary.'},'global_integral_nearby_complex':'The displayed complete equivariant cellularC*(C,Z), degrees0,1,2, computes RΓ(RψZ) for this potentiallygoodfamily. It retainsactualdeckaction andcuporientation; it isnot justthe H1module.','ordinary_cohomology':ordinary,'derived_C2_invariants_degrees0through7':co,'total_differentials_degrees0through7':[enc(M)for M in D[:8]],'high_degree_fixed_point_support':'Twofixedbranchpoints produce (Z/2)^2 in everyeven degree≥4; odddegrees≥3 vanish. Thisis Borel/derivedinvariants, not ordinarycoarsequotientE cohomology.','coarse_quotient_cohomology_ranks':[1,2,1],'hostile':'Discardingfixedvertexsupport and retainingonlyZ[C2]^2 H1 would miss the highdegreebranch2torsion. ReplacingH1 bysplittrivial/sign manufactureswrongH1rowtorsion.','supported_original_central_multiplicities':[2,1,1],'normalized_semistable_components':['C','P1tail_p','P1tail_q'],'local_normalized_node_chart':'t=x²*y; t=s² normalizesbyy=z²,s=x*z. The reduced semistablenodeis x*z=s; baseinvolutionz→−z fixes thetail andactsonC asdeck.','nearby_local_stalks':{'smooth_mult2_E':{'R0':'Z², deckswap','R1':0},'smooth_mult1_tail':{'R0':'Z','R1':0},'each_mult2_mult1_node':{'R0':'Z','R1':'Z(-1)','monodromy':'1 onlocalannulusH1; gcd(2,1)=1'}},'normalized_node_Tate_boundary':enc(B),'cycle_specialization_component_weights':list(map(int,mult)),'full_sheaf_chain_map_with_all_stratum_attachment_data':False,'remaining':'Globalnearbycomplex andlocalstalks arenowactual. Serialize the constructiblesheaf attachingchainmaps onthe original nonreducedcentralmodel and its full filteredMHScomparison to original95marks; preserve2,1,1 weights.','original95sameopen':False,'native_composition':False}
P.joinpath('rees-full-complex-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fullgenus2equivariantcellcomplex; derivedC2degrees0..7; branch2torsion andmultiplicitiesretained')
