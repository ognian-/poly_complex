"""ActualCayley-Menger metric fromnonlocalboundarykernel, retainingkernel/receiver."""
from sage.all import *
from pathlib import Path
from collections import Counter
import json,gzip
D=Path(__file__).parent;p=json.load(gzip.open(D/'building-boundary-kernel-v1.json.gz','rt'));rows=p['incidence_rows'];counts=Counter(tuple(r)for r in rows);patterns=sorted(counts);n=len(p['source_state']);M=matrix(QQ,len(patterns),n,{(i,j):QQ(1)/len(r)for i,r in enumerate(patterns)for j in r});w=vector(QQ,[QQ(counts[r])/len(rows)for r in patterns]);Gram=M.T*diagonal_matrix(w)*M;assert Gram.rank()==196;rho=vector(QQ,p['source_state']);adj=diagonal_matrix([1/x for x in rho])*Gram;assert adj*vector(QQ,[1]*n)==vector(QQ,[1]*n) and rho*adj==rho and all(a>=0 for a in adj.list())
q=json.load(open('campaign-code/theory422/integral-history/building-rank1-v1.json'));actions=[r['permutation']for r in q['actions']]
for perm in actions:
 assert all(Gram[perm[i],perm[j]]==Gram[i,j]for i in range(n)for j in range(n))
# Selectactualthreecolumnswithdistinctaffinecoordinatesand computeanexacttrianglemetric.
a=0;b=next(j for j in range(n)if M.column(j)!=M.column(a));c=next(j for j in range(n)if matrix(QQ,[M.column(b)-M.column(a),M.column(j)-M.column(a)]).rank()==2);ix=[a,b,c];dist=matrix(QQ,3,3,lambda i,j:Gram[ix[i],ix[i]]+Gram[ix[j],ix[j]]-2*Gram[ix[i],ix[j]])
CM=block_matrix([[zero_matrix(QQ,1),matrix(QQ,1,3,[1]*3)],[matrix(QQ,3,1,[1]*3),dist]]);area2=-CM.det()/16;assert area2>0
X=matrix(QQ,[M.column(b)-M.column(a),M.column(c)-M.column(a)]).T;assert area2==(X.T*diagonal_matrix(w)*X).det()/4
# Exactfullrankonevector changesdimension; theGramkernel doesnotcollapseoriginalvertexlabels automatically.
kers=Gram.right_kernel_matrix();assert kers.nrows()==177
k=kers.row(0);assert M*k==0 and k!=0
out=dict(schema='Theory423ActualBuildingBoundaryCayleyMenger-v1',status='PASS-EXACT-BOUNDARY-INDUCED-METRIC',automatic_promotions=0,root_adjudicated=False,receiver='Actual373vertexquotient columns inL2(P²Q2,mu), kernelPfrom423.',Gram_rank=196,Gram_nullity=177,metric='d(i,j)²=integral(Pdelta_i−Pdelta_j)²dmu',all_four_actions_are_isometries=True,Markov_return='P*P=diag(rho)^−1Gram, positiveunitalrho-reversible andcommuteswithfouractions',triangle_vertex_indices=ix,triangle_squared_distances=[[str(a)for a in r]for r in dist],Cayley_Menger_determinant=str(CM.det()),triangle_area_squared=str(area2),changed_kernel_vector=list(map(str,k)),same_metric_on_original_Work2=False,guards=['This isboundary-inducedfeaturemetriconactualfinitebuildingvertices, notphysicalcablemetric ororiginalWork2G/polarH.','Rank196andnullity177 referlinearcolumnspace; nosimplicialembeddingdimensionorfaithfulmarking inferred.','Cayley-Menger equality usesactualpositiveGram, not determinantlabelmatching.'],remaining='Maporiginalpoly/objectcellsandWork2marksintoactualbuildingvertices orboundaryoperators; establishcup/energy/state/clockcompatibilitybeforecrosslineinvarianttransfer.')
(D/'building-metric-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualGram196 kernel177 triangle',ix,'area2',area2,flush=True)
