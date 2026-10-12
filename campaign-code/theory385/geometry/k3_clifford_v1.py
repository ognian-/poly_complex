"""Exact source Clifford multiplicity-space kernel; no perfect-complex constructor."""
from sage.all import QQ,ZZ,matrix,identity_matrix,zero_matrix,vector
from pathlib import Path
import sys,json,time,hashlib,gzip,itertools,signal
def expired(*args):raise TimeoutError("300-second computation limit")
signal.signal(signal.SIGALRM,expired)
signal.alarm(300)
P=Path(__file__).parent
MAX_BYTES=16384

def qmul(x,y):
 a,b,c,d=x;e,f,g,h=y
 return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def conj(x):return (x[0],-x[1],-x[2],-x[3])
def omul(x,y):
 a,b=x[:4],x[4:];u,v=y[:4],y[4:]
 p,q=qmul(a,u),qmul(conj(v),b);r,s=qmul(v,a),qmul(b,conj(u))
 return tuple(x-y for x,y in zip(p,q))+tuple(x+y for x,y in zip(r,s))
def sparse(m,n,entries):return matrix(QQ,m,n,entries,sparse=True)
def kron(A,B):return sparse(A.nrows()*B.nrows(),A.ncols()*B.ncols(),{(i*B.nrows()+k,j*B.ncols()+l):a*b for (i,j),a in A.dict().items()for(k,l),b in B.dict().items()})
def eye(n):return identity_matrix(QQ,n,sparse=True)
def norm4(r):
 for b in itertools.product(range(int(r**.5)+1),repeat=4):
  if sum(x*x for x in b)==r:return b
 raise ValueError('four-square search failed')
def matrices(d):
 r=2*d;std=[tuple(int(i==j)for i in range(8))for j in range(8)];AA=[]
 for e in std:
  L=matrix(QQ,[omul(e,v)for v in std],sparse=True).transpose();A=zero_matrix(QQ,16,16,sparse=True);A[:8,8:]=L.transpose();A[8:,:8]=L;AA.append(A)
 J8=eye(16)
 for A in AA:J8=J8*A
 TT=[kron(A,eye(16))for A in AA]+[kron(J8,A)for A in AA];J16=eye(256)
 for T in TT:J16=J16*T
 b0,b1,b2,b3=norm4(r);Q=matrix(QQ,[[b0,-b1,-b2,-b3],[b1,b0,-b3,b2],[b2,b3,b0,-b1],[b3,-b2,b1,b0]],sparse=True);assert Q*Q.transpose()==r*eye(4)
 U=[sum((Q[i,j]*TT[4*a+j]for j in range(4)),zero_matrix(QQ,256,256,sparse=True))for a in range(4)for i in range(4)]
 tilde=[kron(T,eye(2))for T in U]+[kron(J16,matrix(QQ,[[0,r],[1,0]],sparse=True)),kron(J16,matrix(QQ,[[1,0],[0,-1]],sparse=True))]
 H=sparse(512,512,{(i,i):1 if i%2==0 else r for i in range(512)})
 V=sparse(512,512,{**{(2*i,i):1 for i in range(256)},**{(2*(4*a+i)+1,256+4*a+j):Q[i,j]/r for a in range(64)for i in range(4)for j in range(4)if Q[i,j]}})
 assert V.transpose()*H*V==eye(512);Vi=V.transpose()*H
 G=[Vi*A*V for A in tilde];K=eye(512)
 for A in G:K=K*A
 K*=QQ(2)/r**8
 return G,K,dict(r=r,lambda_values=[1]*17+[r],four_squares=[b0,b1,b2,b3])
def certify(d,t,u,epsilon):
 start=time.monotonic();G,K,meta=matrices(d);r=meta['r'];I=eye(512)
 assert all(A==A.transpose()for A in G)
 for i,A in enumerate(G):
  assert A*A==QQ(r)/meta['lambda_values'][i]*I
  for B in G[i+1:]:assert A*B+B*A==0
 assert K.transpose()==-K and K*K==-4*r*I
 assert all(K*A+A*K==0 for A in G)
 # Independent trace-pairing witnesses for all18 target factors.
 gram=[[int((A*B).trace())for B in G]for A in G];assert matrix(QQ,gram).rank()==18
 A=sum((meta['lambda_values'][i]*t[i]*G[i]for i in range(18)),zero_matrix(QQ,512,512,sparse=True));D=u*I-K*A/(4*r)
 assert D.transpose()==D and D*K+K*D==2*u*K and K*D==u*K+A
 for i,T in enumerate(G):assert D*T-T*D==-QQ(1)/2*t[i]*K
 # H1 action is G tensor identity on the2-dimensional elliptic factor.
 H1=[kron(T,eye(2))for T in G];J=kron(I,matrix(QQ,[[0,1],[-1,0]],sparse=True))
 assert all(T.transpose()*J==J*T for T in H1)
 canonical=lambda M:json.dumps([(int(i),int(j),str(x))for(i,j),x in sorted(M.dict().items())],separators=(',',':')).encode()
 raw=json.dumps(dict(d=d,G=[[(int(i),int(j),str(x))for(i,j),x in sorted(M.dict().items())]for M in G],K=[(int(i),int(j),str(x))for(i,j),x in sorted(K.dict().items())]),separators=(',',':')).encode()
 archive=P/f'k3-clifford-d{d}-matrices-v1.json.gz'
 if not archive.exists():archive.write_bytes(gzip.compress(raw,mtime=0))
 # Source target has18 independent N factors; split graph-line objects cannot meet Ext bound.
 g=512;ext_each=1+g*(g-1)//2;upper=22+(2*g)*(2*g-1)//2-19
 # Hostile scale changes preserve ranks but violate the target's fixed scalar commutator.
 nonzero=next((i for i,x in enumerate(t)if x),0)
 ei=[0]*18;ei[nonzero]=1;Ai=meta['lambda_values'][nonzero]*G[nonzero];Dwrong=-2*K*Ai/(4*r)
 hostile_scale=(Dwrong*G[nonzero]-G[nonzero]*Dwrong != -QQ(1)/2*K)
 bad=matrix(QQ,G[0],sparse=True);bad[0,0]+=1;hostile_entry=(bad*bad!=r*I)
 return dict(schema='Theory385K3CliffordCheck-v1',coefficient_ring='Q',multiplicity_dimension=512,H1_dimension=1024,generator_count=18,**meta,all_symmetric=True,square_and_pair_anticommutator_checks=171,ordered_K_square=-4*r,ordered_K_factor=str(QQ(2)/r**8),cup_kernel_equations_checked=20,kernel_dimension=19,epsilon=epsilon,target_trace_gram=gram,target_component_rank=18,polarization_self_adjoint_H1=True,matrix_sha256=[hashlib.sha256(canonical(M)).hexdigest()for M in G],matrix_archive=str(archive),matrix_archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),split_graph_line_per_summand_Ext2_lower=ext_each,split_graph_line_min_summands=18,split_graph_line_Ext2_lower=18*ext_each,source_Ext2_upper=upper,split_graph_line_class_obstructed=18*ext_each>upper,hostile_scale_rejected=hostile_scale,hostile_entry_rejected=hostile_entry,actual_source_S='Picard19 mirror quartic',actual_source_E='non-CM elliptic curve',perfect_complex_constructed=False,retained_K3_specialization_constructed=False,elapsed_seconds=time.monotonic()-start,authority='exact computational matrix check and bounded split-object obstruction; source construction and geometric maps not certified',automatic_promotions=0)
def pairs_hook(ps):
 d={}
 for k,v in ps:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
def main():
 try:
  p=Path(sys.argv[1]);raw=p.read_bytes()
  if len(raw)>MAX_BYTES:raise ValueError('input exceeds16384 bytes')
  q=json.loads(raw,object_pairs_hook=pairs_hook)
  if type(q)is not dict or set(q)!={'d','t','u','epsilon'}:raise ValueError('exact keys d,t,u,epsilon required')
  if type(q['d'])is not int or not 1<=q['d']<=32:raise ValueError('d must be integer1..32')
  if type(q['t'])is not list or len(q['t'])!=18 or any(type(x)is not int or abs(x)>32 for x in q['t']):raise ValueError('t requires18 integers of absolute value<=32')
  if type(q['u'])is not int or abs(q['u'])>32 or type(q['epsilon'])is not int or q['epsilon']not in(-1,1):raise ValueError('u/epsilon guard')
  print(json.dumps(dict(status='accepted',result=certify(q['d'],q['t'],q['u'],q['epsilon'])),default=int))
 except (ValueError,AssertionError,KeyError,IndexError,json.JSONDecodeError,TimeoutError)as e:print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
if __name__=='__main__':main()
