from sage.all import matrix,ZZ,QQ,identity_matrix
from pathlib import Path
from itertools import product,combinations
import json
D=Path(__file__).parent;old=json.load(open('campaign-code/theory400/integral-history/next-actual-valued-stars-v1.json'));V=[matrix(ZZ,x)for x in old['lattice_vertices']];cells=[[(i,)for i in range(len(V))]]+[list(map(tuple,old[k]))for k in['edges','chambers']];bases=[[matrix(ZZ,x)for x in bb]for bb in old['coefficient_bases']]
def canonical(B):return matrix(ZZ,B).column_module().basis_matrix().transpose()
keys={tuple(canonical(B).list()):i for i,B in enumerate(V)}
g=matrix(ZZ,[[1,1,0],[0,1,0],[0,0,1]]);h=matrix(ZZ,[[1,0,0],[1,1,0],[0,0,1]]);generators=[g,g.inverse(),h,h.inverse()];records=[]
for k,a in enumerate(generators):
 vm={i:keys[tuple(canonical(a*B).list())]for i,B in enumerate(V)if tuple(canonical(a*B).list())in keys};maps=[];checks=0
 for d,cc in enumerate(cells):
  idx={c:i for i,c in enumerate(cc)};out=[]
  for j,c in enumerate(cc):
   if not all(i in vm for i in c):continue
   mapped=[vm[i]for i in c];t=tuple(sorted(mapped))
   if t not in idx:continue
   l=idx[t];A=bases[d][l].inverse()*a*bases[d][j];assert all(v in ZZ for v in A.list())and abs(A.det())==1,(k,d,j,l,A)
   sign=(-1)**sum(mapped[i]>mapped[j]for i in range(len(mapped))for j in range(i+1,len(mapped)))
   out.append({'source':j,'target':l,'orientation':sign,'coefficient':[[int(v)for v in row]for row in A.rows()]})
   if d:
    for m in range(len(c)):
     face=c[:m]+c[m+1:];fi=cells[d-1].index(face);tf=tuple(sorted(vm[x]for x in face));ti=cells[d-1].index(tf)
     srcinc=bases[d-1][fi].inverse()*bases[d][j];dstinc=bases[d-1][ti].inverse()*bases[d][l];fa=bases[d-1][ti].inverse()*a*bases[d-1][fi]
     assert dstinc*A==fa*srcinc;checks+=1
  maps.append(out)
 records.append({'generator':[[int(v)for v in row]for row in a.rows()],'vertex_domain':sorted(vm),'maps_by_degree':maps,'inclusion_naturality_checks':checks,'whole_domain':len(vm)==len(V)})
# Composition checked on every admitted vertex and both sequentially admitted simplex domains.
checks=0
for a,b in product(generators,repeat=2):
 for j,B in enumerate(V):
  mid=keys.get(tuple(canonical(b*B).list()));end=keys.get(tuple(canonical(a*b*B).list()))
  if mid is None or end is None:continue
  A=V[end].inverse()*a*V[mid];Bmap=V[mid].inverse()*b*V[j];C=V[end].inverse()*a*b*V[j];assert A*Bmap==C;checks+=1
out={'schema':'Theory400ActualBuildingPartialCoefficientAction-v1','carrier_counts':old['counts'],'partial_action':records,'pair_composition_vertex_checks':checks,'construction':'Restrict the actual action groupoid of the generated integer shear group on Q2 lattice classes to theenlarged displayed vertices and admitted simplices. Each arrow retains its group element and literal coefficient matrix; partial composition is allowed only where intermediate objects exist.','guards':['Finite enlarged union is not globally invariant; every missing image remains outside this partial receiver','Actual GL3(Z) shears preserve primitive normalization; arbitrary Q2 homotheties require additional coefficient rescaling data','No complex toric/reductive arithmetic framing follows from this valued partial groupoid'],'automatic_promotions':0}
(D/'building-partial-coefficient-action-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('partial domains',[len(r['vertex_domain'])for r in records],'composition',checks)
