"""Exact finite-flat star-collision receiver; no metric inferred from dimensions."""
from fractions import Fraction as F
from copy import deepcopy
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory323_specialization import mm,trans,scale,plus,encode,rat

def fixture():
 return {'receiver':'finite-flat-star-collision','slopes':['1','2','3'],
 'parameter':'1/2','alpha':'1/4','coefficient':'Q-to-C','metric':'coefficient-Euclidean',
 'trace':'alpha-Tr','measure':'normalized-uniform-parameter',
 'metric_bounds':['1/2','2','1/3','3']}

def determinant(M):
 A=[list(map(F,r)) for r in M];ans=F(1)
 for i in range(len(A)):
  piv=next((j for j in range(i,len(A)) if A[j][i]),None)
  if piv is None:return F(0)
  if piv!=i:A[i],A[piv]=A[piv],A[i];ans=-ans
  p=A[i][i];ans*=p
  for j in range(i+1,len(A)):
   f=A[j][i]/p
   for k in range(i+1,len(A)):A[j][k]-=f*A[i][k]
 return ans

def rank(M):
 A=[list(map(F,r)) for r in M];r=0
 for i in range(len(A[0])):
  piv=next((j for j in range(r,len(A)) if A[j][i]),None)
  if piv is None:continue
  A[r],A[piv]=A[piv],A[r];p=A[r][i]
  for j in range(r+1,len(A)):
   f=A[j][i]/p
   A[j]=[x-f*y for x,y in zip(A[j],A[r])]
  r+=1
  if r==len(A):break
 return r

def receive_packet(p):
 f=fixture()
 if type(p)is not dict or set(p)!=set(f):raise ValueError('exact literal fields required')
 for k in ('receiver','coefficient','metric','trace','measure'):
  if p[k]!=f[k]:raise ValueError('named receiver and analytic choices required')
 if type(p['slopes'])is not list or not 1<=len(p['slopes'])<=12:raise ValueError('1..12 slopes')
 cs=list(map(rat,p['slopes']));d=len(cs);t=rat(p['parameter']);alpha=rat(p['alpha'])
 if not all(0<c<=32 for c in cs) or abs(t)>1 or not 0<alpha<=32:raise ValueError('bounded positive slopes/trace and |t|<=1')
 if type(p['metric_bounds'])is not list or len(p['metric_bounds'])!=4:raise ValueError('four metric comparison bounds')
 m0,M0,m1,M1=map(rat,p['metric_bounds'])
 if not(0<m0<=M0<=64 and 0<m1<=M1<=64):raise ValueError('positive metric bound intervals')
 C=[[F(0)]*(d+1) for _ in range(d+1)]
 V=[[F(0)]*(d+1) for _ in range(d+1)];V[0][0]=1
 D=[[F(0)]*(d+1) for _ in range(d+1)]
 matrices=[]
 for i,c in enumerate(cs,1):
  A=[[F(0)]*(d+1) for _ in range(d+1)];A[i][0]=1;A[i][i]=t*c
  matrices.append(A);C=plus(C,A);V[i][0]=1;V[i][i]=t*c;D[i][i]=t*c
 zero=[[F(0)]*(d+1) for _ in range(d+1)]
 for i,A in enumerate(matrices):
  for j,B in enumerate(matrices):assert mm(A,B)==(scale(t*cs[i],A) if i==j else zero)
 assert mm(V,C)==mm(D,V)
 L=mm(trans(C),C);H=[[F(1)+(t*cs[i])**2*(i==j) for j in range(d)] for i in range(d)]
 prod=F(1)
 for c in cs:prod*=c*c
 sigma=sum(1/(c*c) for c in cs)
 det=determinant(H);formula=t**(2*d-2)*prod*(t*t+sigma)
 assert det==formula
 G=scale(F(1,d+1),mm(trans(V),V));gdet=determinant(G)
 assert gdet==t**(2*d)*prod/F((d+1)**(d+1))
 r=rank(C);assert r==(d if t else 1)
 a,b=min(c*c for c in cs),max(c*c for c in cs)
 return {'input':deepcopy(p),'flat_degree':d+1,'central_hilbert_profile':[1,d],
  'central_Jordan_partition':[2]+[1]*(d-1),'multiplication':encode(C),'laplacian':encode(L),
  'positive_block':encode(H),'positive_block_determinant':str(det),
  'determinant_factor_packet':{'t_exponent':2*d-2,'slope_product':str(prod),'sigma':str(sigma)},
  'evaluation_Gram_determinant':str(gdet),'fibre_kernel_trace':str(alpha*(d+1-r)),
  'diffuse_kernel_trace':str(alpha),'special_kernel_trace':str(alpha*d),
  'trace_mass':str(alpha*(d+1)),
  'small_positive_intervals':[[str(a*t*t),str(b*t*t)] for _ in range(d-1)],
  'large_positive_interval':[str(d+a*t*t),str(d+b*t*t)],
  'positive_intervals_apply_at_zero':False,
  'uniform_metric_singular_square_factors':[str(m1/M0),str(M1/m0)],
  'metric_bounds_are_conditional_inputs_not_verified_metrics':True,
  'diffuse_reduced_log_limit':'-infinity' if d>1 else '0',
  'special_reduced_log':'alpha*log('+str(d)+')',
  'equal_length_identifies_algebra':False,'similarity_identifies_singular_spectrum':False,
  'evaluation_metric_uniformly_positive_near_zero':False,'arbitrary_von_Neumann_operator_claim':False,
  'authority':'exact matrices; all-rank geometry and spectral estimates in written proof',
  'automatic_promotions':0}

def build():
 cases=[receive_packet({**fixture(),'slopes':[str(i+1) for i in range(d)],'parameter':t})
        for d in range(1,8) for t in ('0','1/3','1/2','-1')]
 install('theory324-specialization-v2.json',json_data({'schema':'Theory324StarCollision-v2',
  'example':receive_packet(fixture()),'cases':cases,
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in ('theory324-specialization.md','apoly/theory324_specialization.py')],
  'automatic_promotions':0}))
if __name__=='__main__':build()
