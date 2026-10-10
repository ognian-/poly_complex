"""New unramified quadratic residue digits; no exhaustive extension claim."""
import pathlib,json,gzip,itertools,hashlib
from sage.all import *
P=pathlib.Path(__file__).parent;old=pathlib.Path('campaign-code/theory372/geometry/ramification_continue_v1.py');ns={'__file__':str(old)};s=old.read_text();exec(s[:s.index('pure=json.loads')],ns);F=ns['F'];idx=ns['idx'];seeds=ns['seeds'];seed=seeds[2];K=GF(4,'w');w=K.gen();J=matrix(K,seed['firstorder_jacobian']);ker=J.right_kernel().basis();digits=list(K);checks=0
# w^2+w+1=0 in the unramified coefficient ring; pair is Z2 basis(1,w).
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def scale(a,c):return(a[0]*c,a[1]*c)
def mulpair(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
def mul(a,b,N):
 r=[(0,0)]*N
 for i,x in enumerate(a):
  for j,y in enumerate(b[:N-i]):r[i+j]=add(r[i+j],mulpair(x,y))
 return r

def normalize(raw,e,N):
 global checks
 row=raw[:]
 for k in range(N):
  q0,r0=divmod(row[k][0],2);q1,r1=divmod(row[k][1],2);row[k]=(r0,r1)
  if k+e<N:row[k+e]=add(row[k+e],(q0,q1))
 T=matrix(ZZ,e,e)
 for i in range(e-1):T[i+1,i]=1
 T[0,e-1]=2;inv=(T**N).inverse();powers=[];v=vector(ZZ,[1]+[0]*(e-1))
 for k in range(N):powers.append(v);v=T*v
 for c in [0,1]:
  val=sum((raw[k][c]*powers[k]for k in range(N)),vector(ZZ,e));haszero=all(z.denominator()%2 for z in inv*val);assert haszero==all(z[c]==0 for z in row);checks+=1
 return row

def ev(R,e,N):
 out=[[(0,0)]*N for _ in range(10)];cache={}
 for exp,c in F.items():
  inds=[i for i,n in enumerate(exp)for _ in range(n)]
  for a,b,d in itertools.product(range(3),repeat=3):
   key=tuple(sorted(((a,inds[0]),(b,inds[1]),(d,inds[2]))))
   if key not in cache:cache[key]=mul(mul(R[key[0][0]][key[0][1]][:N],R[key[1][0]][key[1][1]][:N],N),R[key[2][0]][key[2][1]][:N],N)
   ix=idx[tuple(sorted((a,b,d)))];out[ix]=[add(x,scale(y,c))for x,y in zip(out[ix],cache[key])]
 return[normalize(r,e,N)for r in out]
rows=[]
for e,cap in [(3,7),(4,9)]:
 states=[[[[(int(v),0)]+[(0,0)]*(cap-1)for v in row]for row in seed['reduction_RREF']]];levels=[];budget=False
 for k in range(1,cap):
  new=[];failed=[]
  for R in states:
   residual=ev(R,e,k+1);assert all(all(z==(0,0)for z in r[:k])for r in residual);rhs=vector(K,[-(K(r[k][0])+K(r[k][1])*w)for r in residual])
   try:base=J.solve_right(rhs)
   except ValueError:failed.append(dict(parent=R,digit=[str(z)for z in rhs]));continue
   for params in itertools.product(digits,repeat=len(ker)):
    delta=base+sum((c*v for c,v in zip(params,ker)),vector(K,9));T=[[a[:]for a in row]for row in R]
    for (i,j),z in zip(seed['all_nine_positions'],delta):co=list(z.polynomial());T[i][j][k]=(int(co[0])if co else 0,int(co[1])if len(co)>1 else 0)
    assert all(all(z==(0,0)for z in r)for r in ev(T,e,k+1));new.append(T)
  levels.append(dict(exponent=k+1,input_states=len(states),compatible_states=len(new),all_series=new,failures=failed));states=new;print('F4',e,k+1,len(states),flush=True)
  if not states:break
  if len(states)>1024:budget=True;break
 rows.append(dict(e=e,residue_degree=2,ring=f'Z2[w,pi]/(w2+w+1,pi{e}-2)',depth_cap=cap,state_cap=1024,levels=levels,budget_stopped=budget,all_branches_dead=not states))
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
out=dict(schema='Theory373NewUnramifiedQuadraticResidueProbe-v1',before_constructor=pin(P/'before-constructor-seal-v1.json'),actual_nonmonomial_terminal_result=pin(P/'ramification-summary-v1.json'),rows=rows,independent_power_basis_coordinate_checks=checks,coefficient_guard='Actual unramifiedWitt coefficient basis, not naive characteristic4 field arithmetic.',unrestricted_residue_and_general_Eisenstein_routes_pending=True,automatic_promotions=0);(P/'unramified-quadratic-residue-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0));print('DONE',flush=True)
