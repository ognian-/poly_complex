"""Changed positive coarse dynamics and exact retained filtering on actual Work2.

The chain carrier and all85 marks are retained. The permutation-averaged
generator uses a changed nonlocal face metric; original law/clock equality
and a native graded-cup map are not asserted.
"""
from pathlib import Path
from hashlib import sha256
import json,gzip
from sage.all import QQ,ZZ,matrix,vector

R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def enc(A):return [[str(x)for x in row]for row in A.rows()]
def partition(merged,n=81):
 seen={i for g in merged for i in g}
 return merged+[[i]for i in range(n)if i not in seen]
def checked_partition(gs,n):
 if not gs or any(not g for g in gs)or sorted(i for g in gs for i in g)!=list(range(n)):
  raise ValueError('A disjoint exhaustive partition is required')
def coarse_matrices(gs,n):
 checked_partition(gs,n)
 J=matrix(QQ,n,len(gs))
 for k,g in enumerate(gs):
  for i in g:J[i,k]=1
 C=J.T;lift=J*matrix.diagonal(QQ,[QQ(1)/len(g)for g in gs])
 assert C*lift==matrix.identity(QQ,len(gs))
 return C,lift,lift*C
def group_average(L,gs):
 n=L.nrows();checked_partition(gs,n);A=matrix(QQ,n)
 for g in gs:
  diagonal=sum(L[i,i]for i in g)/len(g)
  off=sum(L[i,j]for i in g for j in g if i!=j)/(len(g)*(len(g)-1))if len(g)>1 else 0
  for i in g:
   for j in g:A[i,j]=diagonal if i==j else off
  for h in gs:
   if h is g:continue
   mean=sum(L[i,j]for i in g for j in h)/(len(g)*len(h))
   for i in g:
    for j in h:A[i,j]=mean
 return A
def kernel(L):
 if L!=L.T or L*vector(QQ,[1]*L.nrows())!=0 or any(L[i,j]>0 for i in range(L.nrows())for j in range(L.ncols())if i!=j):
  raise ValueError('Symmetric positive graph Laplacian required')
 h=QQ(1)/(2*max(L.diagonal()))
 P=matrix.identity(QQ,L.nrows())-h*L
 assert min(P.list())>=0 and all(sum(P.column(i))==1 for i in range(P.ncols()))
 return h,P
def posterior(P,rho,gs,history):
 checked_partition(gs,P.nrows());q=vector(QQ,rho);prob=QQ(1)
 if any(x<0 for x in q)or sum(q)!=1:raise ValueError('Probability input required')
 for t,k in enumerate(history):
  if type(k)is not int or not 0<=k<len(gs):raise ValueError('Observation outside partition')
  if t:q=P*q
  q=vector(QQ,[q[i]if i in gs[k]else 0 for i in range(len(q))]);mass=sum(q)
  if mass==0:raise ValueError('Zero-probability observed history')
  prob*=mass;q/=mass
 return prob,q
def main():
 marks='campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
 M=matrix(QQ,json.loads((R/marks).read_bytes())['full_marked_comparison']['columns']);B=M[:,:81]
 W=matrix.diagonal(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)]);L=B.T*W*B
 assert L==matrix(QQ,json.loads((R/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_bytes())['boundary_capacitance'])
 old=json.loads((R/'campaign-code/theory401/root/integral-retained-memory-output-v2.json').read_bytes())
 rows=[];first=None
 for r in old['DPP_Krylov']:
  gs=partition(r['merged']);selected=set(r['selected']);split=[]
  for g in gs:
   a=[i for i in g if i in selected];b=[i for i in g if i not in selected]
   split.extend([a,b]if a and b else[g])
  C,H,E=coarse_matrices(split,81);A=group_average(L,split)
  h,P=kernel(A);Q=C*A*H
  assert A*E==E*A and C*A==Q*C and Q*vector(QQ,[len(g)for g in split])==0
  assert all(sum(Q.column(i))==0 for i in range(Q.ncols()))
  assert all(Q[i,j]<=0 for i in range(Q.nrows())for j in range(Q.ncols())if i!=j)
  assert (matrix.diagonal(QQ,[QQ(1)/len(g)for g in split])*Q).is_symmetric()
  nonedges=[(i,j)for i in range(81)for j in range(i+1,81)if L[i,j]==0 and A[i,j]!=0]
  assert nonedges
  rows.append(dict(partition=split,coarse_dimension=len(split),old_Krylov_dimension=r['final_dimension'],minimal_linear_realization_dimension_for_all_initial_inputs=81,
   unchanged_generator_commutes=False,changed_generator_commutes=True,exact_mass_generator=enc(Q),changed_generator=enc(A),step=str(h),
   positive_kernel=True,new_nonedge_count=len(nonedges),diagonal_face_metric_hostile=dict(pair=list(nonedges[0]),old_entry='0',new_entry=str(A[nonedges[0]]))))
  if first is None:first=(split,C,H,E,A)
 gs,C,H,E,A=first
 # Explicit positive definite face metric realizing this changed Laplacian.
 J=matrix(QQ,81,81,lambda i,j:QQ(1)/81);G=B.T*B
 Gplus=(G+J).inverse()-J;Bp=Gplus*B.T;N=matrix.identity(QQ,324)-B*Bp
 assert Bp*B==matrix.identity(QQ,81)-J and N*N==N and N.T==N and N*B==0
 Wnew=Bp.T*A*Bp+N*W*N
 assert Wnew.T==Wnew and B.T*Wnew*B==A
 assert (M.T*Wnew*M).rank()==84
 metric=dict(schema='Theory402NonlocalWork2FaceMetric-v1',metric=enc(Wnew),all85_mark_columns=enc(M),marked_Gram=enc(M.T*Wnew*M),
  positive_definite_proof='Orthogonal sum im(B) plus ker(B^T). A is a connected positive graph Laplacian, Bplus is an isomorphism im(B)->1perp; W is positive definite on the orthogonal complement.',
  same_integral_chain_carrier=True,original_diagonal_metric_preserved=False)
 raw=(json.dumps(metric,sort_keys=True,separators=(',',':'))+'\n').encode();mp=D/'nonlocal-face-metric-v1.json.gz';mp.write_bytes(gzip.compress(raw,mtime=0))
 # Actual original process: condition on observed coarse histories, retaining
 # the exact conditional fine distribution. Static fibre averaging is hostile.
 gs=partition([[0,1,2],[4,5]]);C,H,E=coarse_matrices(gs,81);h,P=kernel(L)
 rho=vector(QQ,range(1,82));rho/=sum(rho)
 candidates=[]
 for a in range(len(gs)):
  try:mass,q=posterior(P,rho,gs,[a,0])
  except ValueError:continue
  candidates.append((a,mass,q,C*P*q))
 witness=None
 for a,pa,qa,ya in candidates:
  for b,pb,qb,yb in candidates:
   if a<b and ya!=yb:witness=dict(histories=[[a,0],[b,0]],probabilities=[str(pa),str(pb)],posterior_vectors=[list(map(str,qa)),list(map(str,qb))],next_coarse_laws=[list(map(str,ya)),list(map(str,yb))]);break
  if witness:break
 assert witness
 marginal=C*P*rho;reconstructed=vector(QQ,[0]*len(gs))
 for k in range(len(gs)):
  mass,q=posterior(P,rho,gs,[k]);reconstructed+=mass*(C*P*q)
 assert reconstructed==marginal
 # Newly lumpable changed process has history-independent next coarse laws.
 A=group_average(L,gs);ha,Pa=kernel(A);post=[]
 for a in range(len(gs)):
  try:mass,q=posterior(Pa,rho,gs,[a,0]);post.append(C*Pa*q)
  except ValueError:pass
 assert len(post)>1 and all(z==post[0]for z in post)
 hostiles=[]
 for name,fn in [('overlap',lambda:coarse_matrices([[0,1],[1]],2)),('signed-initial-state',lambda:posterior(P,[-1,2]+[0]*79,gs,[0])),('impossible-history',lambda:posterior(P,vector(QQ,[0]*80+[1]),gs,[0]))]:
  try:fn()
  except ValueError as e:hostiles.append(dict(name=name,reason=str(e)))
  else:raise AssertionError(name)
 out=dict(schema='Theory402PositiveRetainedWork2-v1',automatic_promotions=0,
  inputs=[pin(marks),pin('campaign-code/theory398/root/marked-flux-metric-v1.json'),pin('campaign-code/theory401/root/integral-retained-memory-output-v2.json')],
  source=pin('../poly-assist/sources/arxiv/2609.14957v1/source/main.tex'),
  changed_metrics=rows,nonlocal_face_metric=pin(str(mp.relative_to(R))),
  original_filter=dict(partition=gs,step=str(h),exact_total_probability_square=True,nonmarkov_observation_witness=witness,
   changed_lumpable_process_history_independent=True,retained_state='coarse label and exact81-coordinate posterior; update by block mask, original transition and normalization'),
  hostiles=hostiles,guards=['The positive density simplex and signed integral chain coefficients are distinct receivers.',
   'Changed nonlocal metric changes the physical generator; it does not preserve original Work2 metric phase law.',
   'Minimal81 linear-state bound quantifies linear time-invariant realizations for every initial fine input; it does not bound arbitrary nonlinear encodings.',
   'The random-graph theorem is not imported into Work2. Its fibre-conditioning mechanism is reconstructed using the explicit actual chain.',
   'Original native instruction, full graded cup, geometric thickening and original clock comparison remain.'],native_composable=False,whole_parent_closed=False)
 q=D/'positive-retained-work2-output-v1.json';assert not q.exists();q.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print('PASS4 changed positive lumpings, actual nonlocal324 metric, exact nonlinear filter and same-current-block history witness',flush=True)
if __name__=='__main__':main()
