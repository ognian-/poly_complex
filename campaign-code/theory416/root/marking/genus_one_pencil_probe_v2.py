"""Actual squarezero cofactor pencils, multisections and integral frames."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
cp=Path('campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json')
gp=Path('campaign-code/theory415/root/marking/ns-gluing-probe-v1.json')
sp=D/'pair-relation-span-v4.json'
cat=json.loads(cp.read_bytes());glue=json.loads(gp.read_bytes());sel=json.loads(sp.read_bytes())['selected']
C=matrix(ZZ,cat['NS_class_matrix']);G=matrix(ZZ,glue['NS_Gram']);rows=[]
for number,s in enumerate(sel):
 F=sum((C[i]for i in s['positive']),vector(ZZ,18));N=sum((C[i]for i in s['negative']),vector(ZZ,18));assert F==N
 square=F*G*F
 if square!=0:
  rows.append(dict(relation_number=number,status='NOT_GENUS_ONE_FIBER',square=int(square)));continue
 assert gcd(F)==1 and set(s['positive']).isdisjoint(s['negative'])
 cross=matrix(ZZ,[[C[i]*G*C[j]for j in s['negative']]for i in s['positive']]);assert cross.is_zero()
 degrees=[x*G*F for x in C];assert min(degrees)>=0
 div=gcd(F*G);bisections=[i for i,x in enumerate(degrees)if x==div];assert div==2 and bisections
 # Integral primitive quotient Fperp/ZF, without assuming a section or U split.
 K=matrix(ZZ,[list(G*F)]).right_kernel().basis_matrix();f=matrix(ZZ,1,list(K.coordinate_vector(F))) if hasattr(K,'coordinate_vector') else matrix(ZZ,1,list(K.row_module().coordinate_vector(F)))
 diag,U,V=f.smith_form();assert diag[0,0]==1
 assert abs(V.det())==1
 B=matrix(ZZ,V.inverse()*K);assert B[0]==U[0,0]*F
 if U[0,0]==-1:B[0]=-B[0]
 assert B[0]==F
 Q=B[1:]*G*B[1:].T;assert Q.rank()==16 and Q.det()==G.det()/(-div**2)
 vertical=[i for i,d in enumerate(degrees)if d==0];graph=Graph();graph.add_vertices(vertical)
 for i in vertical:
  for j in vertical:
   if i<j and C[i]*G*C[j]>0:graph.add_edge(i,j)
 comps=[]
 for component in sorted(graph.connected_components(sort=True)):
  M=C.matrix_from_rows(component);gram=M*G*M.T;kernel=gram.right_kernel().basis_matrix();entry=dict(indices=component,rank=int(gram.rank()),nullity=int(kernel.nrows()),Gram=[[int(a)for a in r]for r in gram])
  if kernel.nrows()==1:
   v=kernel[0]
   if all(x<0 for x in v):v=-v
   if all(x>0 for x in v):
    assert gcd(v)==1;cl=v*M;mult=cl[next(j for j,x in enumerate(F)if x)]/F[next(j for j,x in enumerate(F)if x)]
    assert cl==mult*F
    entry.update(positive_multiplicities=list(map(int,v)),fiber_class_multiple=str(mult),complete_fiber=mult==1)
  comps.append(entry)
 rows.append(dict(relation_number=number,status='ACTUAL_PRIMITIVE_GENUS_ONE_PENCIL',zero_fiber=s['positive'],pole_fiber=s['negative'],fiber_class=list(map(int,F)),square=0,primitive=True,divisibility=int(div),minimal_actual_multisection_degree=int(div),named_bisection=bisections[0],all_catalog_bisections=bisections,no_section_in_full_NS=True,frame_Gram=[[int(a)for a in r]for r in Q],frame_determinant=int(Q.det()),vertical_components=comps))
 print(number,div,'bisection',bisections[0],'vertical',[len(x['indices'])for x in comps],flush=True)
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory416ActualGenusOnePencils-v2',status='EXACT_FIBER_AND_FRAME_DATA',automatic_promotions=0,pins=[pin(p)for p in [cp,gp,sp,D/'cofactor-catalog24-v1.json',D/'genus-one-pencil-source-question-v1.json',Path(__file__)]],results=rows,successful_relations=sum(x['status']=='ACTUAL_PRIMITIVE_GENUS_ONE_PENCIL'for x in rows),distinct_positive_fiber_classes=len({tuple(x['fiber_class'])for x in rows if 'fiber_class'in x}),guards=['Actualcofactorfunction and geometricdivisorproof are essential inputs.','FullNS18 equality atfixeda2 is required for global nosection; primitive marking alone would exclude only sections in that sublattice.','Genericfiber genusone by smoothbasepointfreeK3 pencil; explicitWeierstrass/Jacobian equations are not supplied.','FrameFperp/F is computed without assuming a U summand or a section; no automaticMordellWeilformula.'])
(D/'genus-one-pencil-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out['successful_relations'],out['distinct_positive_fiber_classes'],flush=True)
