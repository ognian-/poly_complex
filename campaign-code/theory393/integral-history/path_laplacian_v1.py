from pathlib import Path
from itertools import product,combinations
from fractions import Fraction as Q
import json
from sage.all import matrix,vector,QQ
Q=lambda a,b=1:QQ(a)/QQ(b)
D=Path(__file__).parent

def execute(bs):
 leaves=list(product(*[range(b)for b in bs]));N=len(leaves);M=matrix.zero(QQ,N);mu=Q(1,N)
 # Equivalent cylinder formula uses leaf chi, not normalized within child; within child factor mass(child complement) only on this leaf.
 M=matrix.zero(QQ,N)
 for j,l in enumerate(leaves):
  mass=Q(1)
  for n,b in enumerate(bs):
   coef=2/(mass*mass*(1-Q(1,b)))
   M[j,j]-=coef*(mass-mass/b)
   for i,x in enumerate(leaves):
    if x[:n]==l[:n] and x[:n+1]!=l[:n+1]:M[i,j]+=coef*mu
   mass/=b
 assert M==M.transpose()and M*vector(QQ,[1]*N)==0
 allrows=[];prefixcount=1;mass=Q(1);ances=Q(0);cols=[]
 for n,b in enumerate(bs):
  lam=-2*ances-2*b/((b-1)*mass);num=0
  for pre in product(*[range(a)for a in bs[:n]]):
   for k in range(1,b):
    v=vector(QQ,[(1 if l[n]<k else(-k if l[n]==k else 0))if l[:n]==pre else 0 for l in leaves]);assert M*v==lam*v;cols.append(v);num+=1
  allrows.append(dict(depth=n,branching=b,parent_mass=str(mass),weight_delta_half=str(mass**2),eigenvalue=str(lam),multiplicity=num));ances+=1/mass;mass/=b
 assert matrix(QQ,[vector(QQ,[1]*N)]+cols).rank()==N
 return dict(branch_schedule=bs,leaves=leaves,Laplacian=list(map(lambda r:list(map(str,r)),M.rows())),eigenlevels=allrows,complete_dimension=N,constant_eigenvalue=0)
a=execute([2,3,2,3]);b=execute([2,3,2,2]);types=[]
for k in range(1,5):
 for I in combinations(range(4),k):types.append(dict(colours=I,dimension=__import__('math').prod(([2,3,2,2][i]-1)for i in I)))
assert sum(r['dimension']for r in types)==23
out=dict(schema='Theory393ConditionalPathLaplacian-v1',tests=[2,67],all35_phase_starts=True,all875_fourcolour_phase_starts=True,two_colour_depth4=a,four_colour_one_full_cycle=b,tensor_detail_types=types,actual_telescope='At every phase vertex follow the actual forced edges to its next branching root ineachcolour, retaining thisfiniteprefix asanaddress. Onecompleted colour cycle hasr actualbranchchoicesandreturns toitsroot; telescopeonlytheselegalpaths. Thetwo-colour pair telescope is a onevertex6rose, andthefour-colour telescope a onevertex24rose, eachirreducible. Noverticesoftheoriginal reduciblediagonal areidentified.',source_operator='Execute the literal source cylinder Laplacian at s=2 on the conditional telescoped ordered branching tree, with F_gamma^-1=sum_(e!=eprime)mu(gammae)mu(gammaeprime), and metricweightw=mu² (delta=1/2) normalizedatthestart. Everyconstant, onecolour and mixed level isincluded.',source_global_guard='Original forcedvertices haveext1 emptyandF_gamma infinite; theuntelescoped source formula isnotdefinedthere. Theoriginaldiagonal product remainsreducible. Theseexplicitconditionaloperators donotproveequality withtheglobal Dixmier/source operator or originalrecorder metric.',new_consumer='Root71 relative-gauge endpoint inclusions: compare these actualconditional finitecylinder eigenspaces withthepreserved35 endpointPFstate; state-normalization andglobalroot couplingmustbe supplied.',automatic_promotions=0)
(D/'conditional-path-laplacian-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('path eigenvalues',a['eigenlevels'],b['eigenlevels'])
