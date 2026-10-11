"""Finite exact paper-to-execution receivers; no atlas or native port mutation."""
import argparse,json,sys
from fractions import Fraction as Q
from pathlib import Path

class GuardError(ValueError):pass

def integer(x):
 if type(x)is not int or abs(x).bit_length()>256:raise GuardError('literal integer, at most256bits required')
 return x

def rat(x):
 if type(x)is int:return Q(integer(x))
 if type(x)is not str or len(x)>160:raise GuardError('rational integer or a/b string required')
 try:q=Q(x)
 except (ValueError,ZeroDivisionError):raise GuardError('invalid rational')
 if max(abs(q.numerator).bit_length(),q.denominator.bit_length())>256:raise GuardError('rational exceeds256bits')
 return q

def exactkeys(d,keys):
 if type(d)is not dict or set(d)!=set(keys):raise GuardError('missing or unknown fields')

def vec(v,n):
 if type(v)is not list or len(v)!=n:raise GuardError('vector dimension mismatch')
 return list(map(rat,v))

def matrix(d):
 exactkeys(d,['rows','cols','entries']);m=integer(d['rows']);n=integer(d['cols'])
 if not 0<=m<=2048 or not 0<=n<=2048 or type(d['entries'])is not list or len(d['entries'])>40000:raise GuardError('matrix bound')
 a={}
 for row in d['entries']:
  if type(row)is not list or len(row)!=3:raise GuardError('sparse entry')
  i,j,v=map(integer,row)
  if not 0<=i<m or not 0<=j<n or (i,j)in a:raise GuardError('index or duplicate')
  if v:a[i,j]=v
 return m,n,a

def mul(a,x):
 m,n,d=a;y=[Q(0)]*m
 for (i,j),v in d.items():y[i]+=v*x[j]
 return y

def correction(d):
 exactkeys(d,['schema','delta_previous','delta_next','f','integral_filling','g','h','g_norm_bound'])
 if d['schema']!='FiniteCochainCorrectionInput-v1':raise GuardError('schema')
 a=matrix(d['delta_previous']);b=matrix(d['delta_next']);m,n=a[:2]
 if b[1]!=m:raise GuardError('differential dimensions')
 rows={}
 for(i,j),v in a[2].items():rows.setdefault(i,[]).append((j,v))
 product={}
 for(i,j),v in b[2].items():
  for k,w in rows.get(j,[]):product[i,k]=product.get((i,k),0)+v*w
 if any(product.values()):raise GuardError('delta squared is nonzero')
 f=vec(d['f'],m);g=vec(d['g'],m);h=vec(d['h'],n);z=vec(d['integral_filling'],m);B=rat(d['g_norm_bound'])
 if B<0 or any(x.denominator!=1 for x in z):raise GuardError('integral witness and nonnegative bound required')
 if mul(b,f)!=mul(b,z):raise GuardError('supplied integral coboundary witness fails')
 if any(mul(b,g)):raise GuardError('g is not a cocycle')
 if any(abs(x)>B for x in g):raise GuardError('g norm bound fails')
 hbar=[x-(x+Q(1,2)).numerator//(x+Q(1,2)).denominator for x in h]
 dh=mul(a,hbar);out=[x-y+t for x,y,t in zip(f,g,dh)]
 if any(x.denominator!=1 for x in out):raise GuardError('mod-Z lifting relation fails')
 if mul(b,out)!=mul(b,f):raise ArithmeticError('internal coboundary error')
 sums=[0]*m
 for(i,j),v in a[2].items():sums[i]+=abs(v)
 norm=max(sums,default=0);err=max([abs(x-y)for x,y in zip(out,f)],default=Q(0));bound=B+Q(norm,2)
 if err>bound:raise ArithmeticError('internal norm error')
 return dict(schema='FiniteCochainCorrectionResult-v1',integral_correction=[int(x)for x in out],centered_h=list(map(str,hbar)),same_coboundary=list(map(str,mul(b,out))),error_infinity=str(err),certified_instance_bound=str(bound),delta_previous_infinity_operator_norm=norm,uniform_lifting_volume_proved=False,native_port=False,automatic_promotions=0)

def wedge(a,b):
 if a&b:return 0,0
 inv=sum((b&((1<<i)-1)).bit_count()for i in range(a.bit_length())if a>>i&1)
 return a|b,(-1)**inv

def kernel(A):
 a=[r[:]for r in A];m=len(a);n=len(a[0])if m else 0;piv=[];i=0
 for j in range(n):
  k=next((k for k in range(i,m)if a[k][j]),None)
  if k is None:continue
  a[i],a[k]=a[k],a[i];v=a[i][j];a[i]=[x/v for x in a[i]]
  for k in range(m):
   if k!=i and a[k][j]:
    v=a[k][j];a[k]=[x-v*y for x,y in zip(a[k],a[i])]
  piv.append(j);i+=1
  if i==m:break
 out=[]
 for j in range(n):
  if j in piv:continue
  v=[Q(0)]*n;v[j]=1
  for i,k in enumerate(piv):v[k]=-a[i][j]
  out.append(v)
 return piv,out

def exterior(d):
 exactkeys(d,['schema','variables','target_rank','generators'])
 if d['schema']!='FiniteExteriorKernelInput-v1':raise GuardError('schema')
 n=integer(d['variables']);p=integer(d['target_rank']);gs=d['generators']
 if not 1<=n<=4 or not 1<=p<=4 or type(gs)is not list or not 1<=len(gs)<=4:raise GuardError('exterior dimension bound')
 N=1<<n;gens=[]
 for g in gs:
  if type(g)is not list or len(g)!=p:raise GuardError('generator rank')
  gens.append([vec(v,N)for v in g])
 A=[[Q(0)]*(N*len(gs))for _ in range(N*p)]
 for j,g in enumerate(gens):
  for a in range(N):
   for k,v in enumerate(g):
    for b,c in enumerate(v):
     ab,s=wedge(a,b)
     if s:A[k*N+ab][j*N+a]+=s*c
 piv,K=kernel(A)
 assert all(all(sum(x*y for x,y in zip(row,v))==0 for row in A)for v in K)
 return dict(schema='FiniteExteriorKernelResult-v1',coefficient_field='Q',module_convention='left; canonical increasing variable order; all squares zero',matrix=[[str(x)for x in row]for row in A],rank=len(piv),kernel_dimension=len(K),rational_kernel_basis=[[str(x)for x in v]for v in K],completeness='Full Q-linear kernel, hence its vectors generate the finite exterior-module kernel; no Groebner/minimal/integral-saturation claim.',native_port=False,automatic_promotions=0)

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['correct','exterior']);p.add_argument('--input',required=True);args=p.parse_args()
 try:
  b=Path(args.input).read_bytes()
  if len(b)>4000000:raise GuardError('input size limit')
  d=json.loads(b);out=correction(d)if args.command=='correct'else exterior(d);print(json.dumps(out,sort_keys=True))
 except (GuardError,json.JSONDecodeError)as e:print(json.dumps(dict(status='GUARD_REJECTED',reason=str(e),automatic_promotions=0)));return 2
 return 0
if __name__=='__main__':sys.exit(main())
