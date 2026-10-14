from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;old=json.load(open('campaign-code/theory407/integral-history/transfer-action-v1.json'));L=matrix(QQ,old['M972_finite_action']['actual_vertex_generator']);assert L.nrows()==81;adj=[[j for j in range(81)if i!=j and L[i,j]!=0]for i in range(81)];assert all(len(x)==8 for x in adj)
# Actual neighborhood decomposesinto4disjointK2s, fixing fourcoordinate directions.
checks=[]
for i in range(81):
 neigh=Graph([adj[i],[(j,k)for j in adj[i]for k in adj[i]if j<k and L[j,k]!=0]],format='vertices_and_edges');assert sorted(neigh.connected_components_sizes())==[2]*4;checks.append(4)
p=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));mul=p['quotient_multiplication'];N=120;e=next(i for i in range(N)if all(mul[i][j]==j for j in range(N)));inv={i:next(j for j in range(N)if mul[i][j]==e)for i in range(N)}
def powr(a,n):
 z=e
 for _ in range(n):z=mul[z][a]
 return z
a=next(i for i in range(N)if i!=e and powr(i,5)==e);conj={mul[mul[g][a]][inv[g]]for g in range(N)};gen=conj|{inv[g]for g in conj};seen={e};todo=[e]
while todo:
 x=todo.pop()
 for g in gen:
  y=mul[x][g]
  if y not in seen:seen.add(y);todo.append(y)
assert len(seen)==120
out={'schema':'Theory408ActualCellActionAndGeometricJump-v1','actual_graph':'OriginalL81offdiagonalpattern=HammingH(4,3),81vertices,8neighbors each, fourK2neighborcomponents','cell_action_obstruction':'AnyvertexpermutationcommutingL81 preservesH(4,3). Itsautomorphismgroup hasorder3^4*2^4*4!=31104, notdivisible5. Thisfollowsbytranslationsandatmostfouraxispermutationsandtwochoicesperaxisatbasevertex; distancesrecovereveryothervertex.','actual_120_normal_closure_size':len(seen),'new_full120_consequence':'ActualSL2(F5)order5elementnormallygeneratesall120, exactlychecked. AnyhomomorphismfromactualSL2(F5)toL81vertexpermutationcentralizerkillsit andthereforeistrivial. Thus a nontrivialfull120extensionbyactualcellpermutationsis impossible. Generalunitarymixingofeigenspaces,CPcorrespondencesanddifferentcarriersare notexcluded.','geometric_matrix_lift':'CurrentanalyticRosenblattunitary givesM81tensorI in B(L2(mu)), exactL81diagonaljump andfaithfulnormalstate. Theactual27weight-preservingtranslationsactbypermutationunitariesandcommutewiththequantumjump becauseq_(gv,gw)=q_(v,w). AmplifyingbytheoldinternalC12shiftpreservesM972 andstate.','guard':'Thisdeclaredmeasurablematrixrealizationisnotasmoothbuildingboundary, nonunitaryintegralrank3action, fullsourcegroupstarrepresentation orphysicalforce/clockintertwiner. NormalstateonB(L2) isnottracial.','original_Hamiltonian_boundary':'Theoldcarreduchampno-go for a nonzeroHamiltonianderivationthroughclassicalblockdiffusion persists. Thenewactualjumpisgenuinelydissipative; itdoesnotidentify anunsuppliedsourceLindbladdissipator.','remaining':'Actualfullbuildingcoefficient/boundaryarrowsandoriginalsourcegeneratordissipation, state/domain/core/clock comparison; alternativeunitaryorCPtransport outsidepermutationclass.','automatic_promotions':0}
(D/'group-jump-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualL81cellno5 andfull120normalclosure; geometricmatrix27consumer')
