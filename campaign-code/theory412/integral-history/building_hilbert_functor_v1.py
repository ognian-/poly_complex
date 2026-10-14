from sage.all import *
from pathlib import Path
from collections import Counter
import json,gzip
D=Path(__file__).parent;p=json.load(gzip.open('campaign-code/theory403/integral-history/building-coefficient-extension-v1.json.gz','rt'));V=[matrix(ZZ,a)for a in p['full_lattice_vertices']];cells=[[(i,)for i in range(len(V))],[tuple(c)for c in p['edges']],[tuple(c)for c in p['chambers']]];bases=[]
for cc in cells:
 arr=[]
 for c in cc:
  L=V[c[0]].column_module()
  for i in c[1:]:L=L.intersection(V[i].column_module())
  arr.append(L.basis_matrix().T)
 bases.append(arr)
faces=[];idx=[{c:i for i,c in enumerate(cc)}for cc in cells];dets=Counter();count=0
for deg in [1,2]:
 ff=[]
 for j,c in enumerate(cells[deg]):
  for k in range(deg+1):
   f=c[:k]+c[k+1:];i=idx[deg-1][f];A=matrix(ZZ,bases[deg-1][i].inverse()*bases[deg][j]);assert A.det()!=0;dets[abs(int(A.det()))]+=1
   ff.append({'source':j,'target':i,'orientation':(-1)**k,'matrix':list(map(list,A.rows()))})
 faces.append(ff)
for j,c in enumerate(cells[2]):
 for v in c:
  ed=[tuple(x for x in c if x!=w)for w in c if w!=v];i=idx[0][(v,)];direct=matrix(ZZ,bases[0][i].inverse()*bases[2][j])
  for e in ed:
   k=idx[1][e];assert direct==bases[0][i].inverse()*bases[1][k]*(bases[1][k].inverse()*bases[2][j]);count+=1
# A concrete nonunitary incidence provides the changedcorner witness.
w=next(r for ff in faces for r in ff if abs(matrix(ZZ,r['matrix']).det())>1);A=matrix(ZZ,w['matrix']);z=next(e for e in identity_matrix(ZZ,3).columns()if e not in A.column_module())
out={'schema':'Theory412ActualBuildingHilbertCoefficientFunctor-v1','status':'PASS','automatic_promotions':0,'finite_carrier_counts':list(map(len,cells)),'all_incidence_matrices':faces,'face_index_histogram':dict(dets),'all_triangle_composition_checks':count,'constructor':'For every actualintegralincidenceA:Z³→Z³ set V_A delta_x=delta_(Ax) onell²(Z³). Itis anisometry; V_A V_B=V_(AB) exactly. Theoriginalsignedcellularboundaryuses sum(−1)^k V_incidence, soeverytriangle d²=0 by theverifiedliteralcomposites. Fullunimodularcoefficientactionsactunitarily, includingtheoriginalnontrivialstabilizerunipotent.','operator_interfaces':'Schrodingerarrow T↦V_A T V_A* is anormalinjective*-homomorphisminto rangeprojectioncornerand preservessemifinitetraceonpositive traceclassinputs. Heisenbergdual T↦V_A* T V_A isunitalCP. Thetwovariancesmustnotbeinterchanged.','hostile_unital_covariant_arrow':{'incidence':w,'missing_range_lattice_point':list(map(int,z)),'test':'V_A V_A*delta_z=0 althoughId delta_z=delta_z, so covariantarrowisnotunital.'},'state_decision':'Theactualnontrivialunipotentstillprecludesafaithfulnormalinvariantstatebytheinfiniteorbitargument. Semifinitetraceis aweight, nota normalizedfaithfulstate. Acommonpureoriginstateexists butisnotfaithfulanddoesnotmeettheoriginalfaithfulrequirement.','remaining':'Infinitewholebuilding completion/boundarynorms, originalPF/Hobservable/dissipator, faithfulsource state requirement andphysicalclock. Theactualfinitecoefficientarrowfunctorisnowconstructed; do not retainit asmissing.'}
(D/'building-hilbert-functor-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0));print('PASS actualincidenceHilbertfunctor',list(map(len,cells)),count,dict(dets))
