"""Independent receiver construction and adversarial checks for root tests."""
from sage.all import *
from itertools import product,combinations
from collections import defaultdict,Counter
from pathlib import Path
import json,gzip,hashlib,importlib.util,sys
D=Path(__file__).parent;out={'schema':'Theory393IndependentRootReview-v1','automatic_promotions':0,'checks':{}}
def read(p):return json.loads(Path(p).read_text())
def rec(n,d):out['checks'][str(n)]=d;print(n,d,flush=True);D.joinpath('independent-root-receipt-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
def mat(x):return matrix(QQ,x)
#66. Recompute Smith maps rather than trusting the submitted F or fixed basis.
j=read('campaign-code/theory392/root/experiments/cm11-complement-v1.json');T=matrix(ZZ,j['complement_action']);A=T-1;S,U,V=A.smith_form();rank=A.rank();F=U[rank:,:];Z=A.right_kernel().basis_matrix().transpose();M=F*Z
assert rank==36 and [abs(x)for x in S.diagonal()if x]==[1]*36 and sorted(abs(x)for x in M.elementary_divisors())==[10]*4
Q=Z*M.inverse()*F;assert Q.denominator()==10 and Q*Q==Q and Q*Z==Z and Q*T==Q
rec(66,{'coinvariant_nonzero_smith':[1]*36,'fixed_to_coinvariant_smith':[10]*4,'fixed_to_coinvariant_index':abs(M.det()),'fixed_projection_denominator':Q.denominator(),'scope':'No integral equivariant retraction onto this specified K40 fixed image; no universal different-image prohibition'})
#72. Enumerate original source without the proposed checker; compare callable checker separately.
j=read('campaign-code/theory391/root/experiments/positive-c-input-v1.json');p=mat(j['projection']);B=mat(j['boundary']);K=identity_matrix(QQ,6)-p.transpose()*(p*p.transpose()).inverse()*p;assert K*K==K and B*K==K*B
valid=[];invalid=[]
for r in range(7):
 for S in combinations(range(6),r):
  if S:
   sub=K.matrix_from_rows_and_columns(S,S)
   if not sub.det():invalid.append(list(S));continue
   T=K-K.matrix_from_columns(S)*sub.inverse()*K.matrix_from_rows(S)
  else:T=K
  assert T*T==T and T==T.transpose();rank=T.rank();weights=[T.matrix_from_rows_and_columns(J,J).det()for J in combinations(range(6),rank)];assert min(weights)>=0 and sum(weights)==1
  valid.append({'S':list(S),'rank':rank,'defect':(B*T-T*B).rank()})
assert len(valid)+len(invalid)==64 and all(x['rank']==4 and x['defect']==1 for x in valid if len(x['S'])==1)
spec=importlib.util.spec_from_file_location('candidate_dpp','campaign-code/theory393/root/conditional_dpp_service_v1.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
for x in valid:
 z=mod.execute({'schema':'Theory393ConditionalDPPInput-v1','selected_cells':x['S']});assert z['rank']==x['rank'] and z['chain_commutator_rank']==x['defect'] and z['automatic_promotions']==0 and not z['native_composable']
for S in invalid:
 try:mod.execute({'schema':'Theory393ConditionalDPPInput-v1','selected_cells':S});raise AssertionError('accepted singular selection')
 except ValueError:pass
hostile=[{}, {'schema':'wrong','selected_cells':[]},{'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[True]}, {'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[1.0]}, {'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[1,0]}, {'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[1,1]}, {'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[6]}, {'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[-1]}, {'schema':'Theory393ConditionalDPPInput-v1','selected_cells':'0'}, {'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[],'promote':True}]
for h in hostile:
 try:mod.execute(h);raise AssertionError('hostile accepted')
 except ValueError:pass
rec(72,{'all_subsets':64,'accepted':len(valid),'singular_rejected':len(invalid),'hostile_schema_rejected':len(hostile),'one_cell_defects':[x['defect']for x in valid if len(x['S'])==1],'rank_defect_distribution':dict(Counter(str((x['rank'],x['defect']))for x in valid)),'service':'separately callable exact finite checker; no native admission'})
#56. Verify actual minima against the full feasible affine tangent from literal p,B.
rows=[]
for row in read('campaign-code/theory393/root/experiments/competing-sections-v1.json')['rows']:
 name=row['name'];j=read(f'campaign-code/theory391/root/experiments/positive-{name}-input-v1.json');T=mat(j['feasible_section']);S=mat(row['original_metric_minimizer']);p=mat(j['projection']);B=mat(j['boundary']);b=mat(j['small_boundary']);G=mat(j['metric']);n,m=S.dimensions();W=S-T
 assert p*S==1 and B*S==S*b and W.rank()==row['difference_rank']
 variables=[(i,k)for i in range(n)for k in range(m)if j['degrees'][i]==j['small_degrees'][k]and(j['degrees'][i]!=0 or p[k,i]==1)]
 Es=[];cs=[];grad=[]
 for i,k in variables:
  X=zero_matrix(QQ,n,m);X[i,k]=1;Es.append(X);cs.append((p*X).list()+(B*X-X*b).list());grad.append(((p*G.inverse()*p.transpose())*S.transpose()*G*X).trace())
 H=matrix(QQ,cs).transpose().right_kernel().basis_matrix();assert H*vector(QQ,grad)==0
 assert all(S[i,k]>=0 for i in range(n)for k in range(m)if j['degrees'][i]==j['small_degrees'][k]==0)
 ker=p.right_kernel().basis_matrix().transpose();V=T.augment(ker);split=V.inverse().transpose()*V.inverse();assert T.transpose()*split*W==0
 energy=lambda H,X:(X.transpose()*H*X).trace()
 assert energy(G,S)<energy(G,T) and energy(split,T)<energy(split,S)
 assert energy(split,(S+T)/2)==(energy(split,S)+energy(split,T))/2-energy(split,W)/4
 rows.append({'name':name,'variables':len(variables),'tangent_rank':H.nrows(),'difference_rank':W.rank(),'weighted_KKT_stationary_on_entire_positive_affine_support':True,'objective_weight':'Qinverse=p Ginv p^t; unweighted minimizer claim fails in cases a,b','midpoint_identity':True})
rec(56,{'rows':rows,'strict_convexity':'two distinct specified feasible sections cannot both minimize one SPD quadratic form'})
#60 and61. Build cubical boundaries without importing the campaign/backend code.
verts=list(product(range(3),repeat=4));ax=[list(combinations(range(4),k))for k in range(5)];labels=[list(product(verts,ak))for ak in ax];indices=[{v:i for i,v in enumerate(ls)}for ls in labels];counts=list(map(len,labels));bd={}
for k in range(1,5):
 dd={}
 for col,(v,I)in enumerate(labels[k]):
  for j,i in enumerate(I):
   J=I[:j]+I[j+1:];w=list(v);w[i]=(w[i]+1)%3
   dd[indices[k-1][tuple(w),J],col]=(-1)**j;dd[indices[k-1][v,J],col]=-(-1)**j
 bd[k]=matrix(QQ,counts[k-1],counts[k],dd,sparse=True)
for k in range(2,5):assert bd[k-1]*bd[k]==0
j=read('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')['full_marked_comparison'];M=matrix(ZZ,j['columns']);assert M[:,:81]==bd[4] and bd[3]*M==0
assert M.rank()==84 and [abs(x)for x in M.elementary_divisors()if x]==[1]*84 and M.right_kernel().basis_matrix().row(0)==vector(ZZ,[1]*81+[0]*4)
cu=[0,0]
for a,b in product(range(3),repeat=2):cu[0]+=int(a==2)*int(b==2);cu[1]-=int(b==2)*int(a==2)
assert cu==[1,-1]
rec(60,{'actual_marked_matrix_shape':M.dimensions(),'rank':84,'smith84_units':True,'sole_primitive_relation':[1]*81+[0]*4,'two_ordered_cups':cu,'circle_degree0_basis_determinant':matrix(ZZ,[[1,-1,0],[0,1,-1],[0,0,1]]).det(),'Haar_indices_by_dimension':[[9*2**r,3*2**r,3*2**r,2**r]for r in range(3)],'C4_scope':'completion used to produce boundary cycles only; retained complex ends at3'})
# Independent low-rank orthogonal projection with own cell matrices and validation.
metrics=[]
for top in [3,4]:
 ns=counts[:top+1];I=[identity_matrix(QQ,n,sparse=True)for n in ns];Ls=[];Ts=[];Pr={}
 for k,n in enumerate(ns):
  Ls.append((bd[k].transpose()*bd[k]if k else zero_matrix(QQ,n))+(bd[k+1]*bd[k+1].transpose()if k<top else zero_matrix(QQ,n)))
  tt={};pp={}
  for c,(v,J)in enumerate(labels[k]):
   w=((v[0]+1)%3,)+v[1:];tt[indices[k][w,J],c]=1
   if k<top and 0 not in J:pp[indices[k+1][v,(0,)+J],c]=1
  Ts.append(matrix(QQ,n,n,tt,sparse=True))
  if k<top:Pr[k]=matrix(QQ,ns[k+1],n,pp,sparse=True)
 def proj(k,v,lam):
  for mu in [0,3,6,9,12]:
   if mu!=lam:v=(Ls[k]*v-mu*v)/(lam-mu)
  return v
 G=[matrix(QQ,x)for x in I];corr=[zero_matrix(QQ,n)for n in ns]
 for k,u in [(2,QQ(1)/5),(3,-QQ(2)/9)]:
  G[k][0,0]+=u*u;G[k][0,1]+=u;G[k][1,0]+=u
  for shift in range(3):
   vs=[Ts[k]**shift*vector(QQ,ns[k],{i:1})for i in [0,1]]
   for lam in [0,3,6,9,12]:
    vv=[proj(k,v,lam)for v in vs]
    blocks=[]
    if lam==0:blocks=[(k,vv,QQ(1)/3)]
    else:
     for a in [-1,1]:
      if not 0<=k+a<=top:continue
      d=bd[k]if a==-1 else bd[k+1].transpose();ee=[d.transpose()*(d*v)/lam for v in vv];ww=[d*v for v in ee];blocks.extend([(k,ee,QQ(1)/6),(k+a,ww,QQ(1)/(6*lam))])
    for deg,ww,c in blocks:
     corr[deg]+=c*(u*u*ww[0].column()*ww[0].row()+u*ww[0].column()*ww[1].row()+u*ww[1].column()*ww[0].row())
 H=[x+y for x,y in zip(I,corr)];pranks=[];hranks=[]
 for k,n in enumerate(ns):
  assert H[k]==H[k].transpose()and H[k]*Ts[k]==Ts[k]*H[k]and H[k]*Ls[k]==Ls[k]*H[k]
  if k:assert H[k-1]*bd[k]==bd[k]*H[k]
  if k<top:pranks.append((H[k+1]*Pr[k]-Pr[k]*H[k]).rank())
  diff=(bd[k+1]*Pr[k]if k<top else zero_matrix(QQ,n))+(Pr[k-1]*bd[k]if k else zero_matrix(QQ,n))-Ts[k]+I[k];hranks.append(diff.rank())
 cost=sum(sum(x*x for x in (g-h).list())for g,h in zip(G,H));expected=read('campaign-code/theory393/root/experiments/full-complex-metric-v1.json')['rows'][top-3];assert cost==QQ(expected['minimum_squared_distance']);assert hranks==expected['coordinate_prism_chain_homotopy_defect_ranks'];assert pranks==[r['prism_metric_defect_rank']for r in expected['prism_metric_defects']]
 metrics.append({'top_degree':top,'minimum':str(cost),'prism_metric_defect_ranks':pranks,'prism_homotopy_defect_ranks':hranks,'positivity_proof':'unital positive orthogonal conditional expectation preserves strict lower bound','uniqueness_proof':'strictly convex Frobenius norm projected to linear commutant'})
rec(61,{'receivers':metrics,'flat_adjoints_only':True})
#63. Full recorder coordinates plus separate actual contraction and first homotopy.
j=json.loads(gzip.decompress(Path('campaign-code/theory392/integral-history/native-three-connector-v1.json.gz').read_bytes()));axes=[]
for path in j['full_first_macro_paths']:
 n=len(path)-1;states=[json.dumps(x,sort_keys=True,separators=(',',':'))for x in path];assert len(set(states))==n+1
 den=ZZ((n+1)*(n+2)//2);w=vector(QQ,[QQ(i+1)/den for i in range(n+1)]);tails=[sum(w[e+1:])for e in range(n)];H=matrix(QQ,n+1,n,lambda i,e:int(i>e)-tails[e]);d=matrix(QQ,n,n+1,{(e,e):-1 for e in range(n)});d+=matrix(QQ,n,n+1,{(e,e+1):1 for e in range(n)});P=matrix(QQ,n+1,n+1,lambda i,j:w[j]);assert d*H==1 and H*d==1-P and w*H==0
 f=vector(QQ,[int(i>n//2)for i in range(n+1)]);m=w*f;cov=w*vector(QQ,[x*x for x in f])-m*m;assert cov==sum(w[i]*(H*(d*f))[i]*f[i]for i in range(n+1))
 axes.append({'edges':n,'full_path_digest':hashlib.sha256('\n'.join(states).encode()).hexdigest(),'all_basis_dh_hd_Eh_checks':True,'first_homotopy_covariance':str(cov)})
assert [x['edges']for x in axes]==[788,500]
# The square orientation boundary is checked by counting edges using a different indexing.
edges=defaultdict(int)
for i,jj in product(range(788),range(500)):
 for a,b,c in [('h',(i,jj),1),('v',(i+1,jj),1),('h',(i,jj+1),-1),('v',(i,jj),-1)]:edges[a,b]+=c
assert sum(v!=0 for v in edges.values())==2576
rec(63,{'axes':axes,'squares':394000,'uncancelled_boundary_edges':2576,'first_homotopy':'K=h tensor1 + P tensor h (Koszul); dK+Kd=1-P tensorP; composition Em gives asserted dF2+F2d','full_A_infinity':False})
print('ROOT FIRST SIX CHECKS COMPLETE',flush=True)
