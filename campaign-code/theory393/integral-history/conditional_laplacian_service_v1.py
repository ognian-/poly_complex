"""Separately callable exact conditional path Laplacian; no global-source cast."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,argparse,sys

def execute(request):
 if type(request)is not dict or set(request)!={'schema','branching','cycle_length','operator','conditioning'}:raise ValueError('Exact request fields required')
 if request['schema']!='Theory393ConditionalLaplacianInput-v1' or request['cycle_length']!=3 or type(request['cycle_length'])is not int:raise ValueError('Literal period-three path receiver required')
 if request['operator']!='source-cylinder-s2' or request['conditioning']!='retained-start-return-prefix':raise ValueError('Conditional telescoped operator required; global or physical casts rejected')
 bs=request['branching']
 if type(bs)is not list or len(bs)!=4 or any(type(b)is not int or not 2<=b<=4 for b in bs):raise ValueError('Four integer branchings2..4 required')
 N=1
 for b in bs:N*=b
 if N>96:raise ValueError('Leaf budget96 exceeded')
 leaves=list(product(*[range(b)for b in bs]));mu=Q(1,N);M=[[Q(0)for _ in leaves]for _ in leaves]
 for j,l in enumerate(leaves):
  mass=Q(1)
  for n,b in enumerate(bs):
   coef=2/(mass*mass*(1-Q(1,b)));M[j][j]-=coef*(mass-mass/b)
   for i,x in enumerate(leaves):
    if x[:n]==l[:n] and x[:n+1]!=l[:n+1]:M[i][j]+=coef*mu
   mass/=b
 assert all(sum(row)==0 for row in M)and all(M[i][j]==M[j][i]for i in range(N)for j in range(N))
 mass=Q(1);ances=Q(0);levels=[];contrasts=[]
 for n,b in enumerate(bs):
  lam=-2*ances-2*b/((b-1)*mass);ct=0
  for pre in product(*[range(a)for a in bs[:n]]):
   for k in range(1,b):
    h=[(1 if l[n]<k else(-k if l[n]==k else 0))if l[:n]==pre else 0 for l in leaves]
    assert all(sum(M[i][j]*h[j]for j in range(N))==lam*h[i]for i in range(N));assert sum(h)==0;ct+=1;contrasts.append(h)
  levels.append(dict(depth=n,eigenvalue=str(lam),multiplicity=ct,parent_mass=str(mass)));ances+=1/mass;mass/=b
 assert len(contrasts)==N-1 and all(sum(a*b for a,b in zip(u,v))==0 for i,u in enumerate(contrasts)for v in contrasts[:i])
 return dict(schema='Theory393ConditionalLaplacianOutput-v1',status='checked',branching=bs,leaf_count=N,period=3,complete_conditional_dimension=N,Laplacian=[[str(x)for x in r]for r in M],levels=levels,constants_included=True,all_contrast_eigen_equations_checked=True,metric='Conditional return-prefix ultrametric weightmu²; forcedphaseedgesretainplateaus',native_composable=False,authority='separately-callable exact constructor on declared actual return-path tree; no global Dixmier, originalG, physicalevent or PF-root-coupling identification',automatic_promotions=0)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:out=execute(json.loads(Path(a.input).read_text()))
 except(ValueError,KeyError,TypeError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
 print(json.dumps(out,sort_keys=True))
