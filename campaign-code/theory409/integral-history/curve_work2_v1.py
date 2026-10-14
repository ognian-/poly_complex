from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent;peer=Path('campaign-code/theory409/analytic/period-transport-output-v1.json');p=json.load(open(peer));dg=matrix(ZZ,p['boundary_matrix']);Z=matrix(ZZ,p['cycle_columns']);T=matrix(ZZ,p['deck_matrix']);SN=(T-1).smith_form()[0];tors=[int(abs(x))for x in SN.diagonal()if abs(x)>1];assert tors==[6]*4
M2=matrix(ZZ,[[0,-1],[1,1]]);M=block_diagonal_matrix([M2,M2]);assert M**6==1 and (M-1).det()==1
P=matrix.zero(ZZ,4,20)
for interval in range(2):
 for k in range(5):
  v=M2**k*vector(ZZ,[1,0]);P[2*interval:2*interval+2,5*interval+k]=v.column()
assert P*T==M*P and P.rank()==4;assert P.smith_form()[0].diagonal()==[1]*4
# Actual sourceedges k=0..5 on eachinterval; targetpaths are concatenations of actualcubicalcoordinate loops.
A=matrix.zero(ZZ,4,24)
for i in range(4):
 for k in range(1,6):A[:,6*i+k]=A.column(6*i+k-1)-P.column(5*i+k-1)
assert A*Z==P
Qedge=matrix.zero(ZZ,24)
for i in range(4):
 for k in range(6):Qedge[6*i+(k+1)%6,6*i+k]=1
H=matrix.zero(ZZ,4,5)
for i in range(4):H[:,i+1]=H.column(i)-P.column(5*i)
assert A*Qedge-M*A==H*dg
sys.path.insert(0,'apoly');import theory345_overlap as C
loops=matrix.zero(ZZ,324,4)
for k in range(4):
 for i,a in C.inclusion(1,{(k,):1}).items():loops[i,k]=a
J1=loops*A;dtarget=matrix.zero(ZZ,81,324)
for i in range(324):
 for j,a in C._boundary(1,{i:1}).items():dtarget[j,i]=a
assert dtarget*J1==0
out={'schema':'Theory409ActualCurveCompactWork2ChainAdapter-v1','source':str(peer),'deck_coinvariants':tors,'trivial_target_deck_obstruction':'Anydeck-equivariantmapfromactualH1C tooriginalcompactH1T4 withtranslationdeckactingtriviallyiszero: sourcecoinvariants(C6)^4 aretorsion andtargetZ4torsionfree.','new_nontrivial_compact_adapter':{'target_deck_matrix':list(map(list,M.rows())),'cycle_map':list(map(list,P.rows())),'actual324edge_map':{'shape':list(J1.dimensions()),'entries':[[int(i),int(j),int(v)]for(i,j),v in sorted(J1.dict().items())]},'source_vertex_map':'Allfiveactualramificationvertices maptoorigin ofcompactT4. Eachsourceedge mapis thedisplayedword inactualthree-edge coordinate loops.','rank':4,'surjective_integrally':True,'explicit_deck_chain_homotopy':list(map(list,H.rows())),'identity':'A*deck_edges-M*A=H*boundary_source; sourcecyclemap intertwinesdeckexactly.'},'topological_realization':'All saved edge words lie in the actual original cubical3skeleton. Collapsing branch vertices to its surviving vertex0 and mapping every source edge by that word gives a continuous nonequivariant map from the actual affine curve spine to the original open Work2 carrier; compose with the actual deformation retraction. It is surjective on H1. Its compactification has the displayed deck intertwiner M and chain homotopy, while linear M need not preserve the puncture coset. This is a chosen marked topological map, not a holomorphic/algebraic Jacobian quotient or a natural map independent of markings.','original_punctured_receiver_obstruction':'Use unit-period coordinates. The actual cubical 3-skeleton retract model deletes the centers p+(1/3)Z^4/Z^4, p=(1/6,1/6,1/6,1/6). The affine conjugate M_p(x)=p+M(x-p) preserves this puncture set and has only fixed point p since det(M-I)=1. The full source curve has five deck-fixed branch points. Therefore no strictly deck-equivariant continuous map from that full curve into this punctured torus with the explicitly specified M_p action exists. The constructed compact adapter uses linear M and basepoint 0; translating it by p gives the same H1 matrix and the M_p action, but sends branch vertices to the deleted point p. This is an obstruction to this action and strict equivariance only, not to every original open-carrier map.','cup_guard':'TheaffinespinehasH2=0; highercupandcompactfundamentalclassmapsneedanexplicitextension. No actualHodge40P ororiginal134comparison follows.','remaining':'An equivariant or natural geometric comparison extending this actual nonequivariant open-carrier H1 map, higher cup and markmatrix; K3 descent and original historical rulings stay open.','automatic_promotions':0};(D/'curve-work2-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualspine compactchainmaprank4 andoriginalpuncturedfixedpoint obstruction')
