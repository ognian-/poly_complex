from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip,sys
P=Path('campaign-code/theory414/integral-history');D=Path(__file__).parent
checks=[]
def done(name,detail):checks.append({'name':name,'status':'PASS','detail':detail});print(name,flush=True)
# Reconstruct the original receiver matrix, then inspect certificates rather
# than invoking the producer optimizer or trusting its status fields.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(D/'exact_matrix_review_v1.py')};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
z=json.loads((P/'work2-next-dual-v1.json').read_text());R=PolynomialRing(QQ,'s');s=R.gen();u=vector(R,z['scaled324']);rad=R(z['radius']);period=vector(R,z['full85_periods']);n=vector(ZZ,z['integer_periods']);lm=vector(R,z['multipliers']);lo,hi=map(QQ,z['KKT_interval']);grad=2*u+B.T*lm;act=dict(z['active_bounds'])
assert A*diagonal_matrix(w)*u==period-n and R(z['energy'])==u*u
for x in [lo,hi]:
 assert all(abs(f(x))<=rad(x)for f in u)
 assert all((grad[i](x)==0 if i not in act else act[i]*grad[i](x)<=0)for i in range(324))
assert [[i,sg]for i,sg in act.items()if grad[i](hi)==0]==[[8,1]]
assert u[111]==rad
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*rad)(lo),(period[i]-norms[i]*rad)(hi))),floor(max((period[i]+norms[i]*rad)(lo),(period[i]+norms[i]*rad)(hi)))+1)for i in range(85)]
sectors={tuple(v)for v in product(*boxes)if sum(v[:81])==0}
assert len(sectors)==81==len(z['all_sector_duals']) and sectors=={tuple(v['integer_periods'])for v in z['all_sector_duals']}
for c in z['all_sector_duals']:
 y=vector(QQ,c['dual']);gap=y*(period-vector(ZZ,c['integer_periods']))-rad
 assert sum(abs(t)*w[i]for i,t in enumerate(A.T*y))<=1 and gap==R(c['gap']) and min(gap(lo),gap(hi))>=0
for c in z['all80_secondary_gaps']:
 f=R(c['gap']);assert f.degree()<=2 and f[2]<=0 and min(f(lo),f(hi))>0
done('Work2 exact branch certificates',{'sectors':len(sectors),'secondary_gaps':80,'next_dual_release':8,'coordinate111_identically_saturated':True})
z=json.loads((P/'work2-multiparameter-v1.json').read_text());R=PolynomialRing(QQ,names=('t','s'));t,s=R.gens();u=vector(R,z['scaled324']);rad=R(z['radius']);period=vector(R,z['periods85']);n=vector(ZZ,z['integer_periods']);corners=[tuple(map(QQ,c))for c in z['corners']];act=dict(z['active_bounds'])
assert A*diagonal_matrix(w)*u==period-n
for corner,l in zip(corners,z['corner_KKT_duals']):
 uv=vector(QQ,[f(*corner)for f in u]);lm=vector(QQ,l);grad=2*uv+B.T*lm
 assert all(abs(f)<=rad(*corner)for f in uv)
 assert all((grad[i]==0 if i not in act else act[i]*grad[i]<=0)for i in range(324))
for c in z['all80_secondary_gaps']:
 f=R(c['gap']);H=matrix(QQ,[[f.derivative(x).derivative(y)for y in [t,s]]for x in [t,s]])
 assert H[0,0]<=0 and H[1,1]<=0 and H.det()>=0 and all(f(*v)>0 for v in corners)
for c in z['all_sector_duals']:
 y=vector(QQ,c['dual']);gap=y*(period-vector(ZZ,c['sector']))-rad
 assert sum(abs(t)*w[i]for i,t in enumerate(A.T*y))<=1 and all(gap(*v)>=0 for v in corners)
done('Work2 larger rectangle',{'corners':4,'secondary_gaps_concave':80,'halfwidth':z['halfwidth']})
# Independently reconstruct current/coboundary equality on literal cubical cells.
sys.path.insert(0,'apoly');import theory345_overlap as C
bd=matrix(ZZ,81,324);phi=matrix(QQ,4,81);J=matrix(QQ,4,324);I=matrix(QQ,4,324)
for k in range(81):
 v,_=C.decode_cell(0,k)
 for a in range(4):phi[a,k]=-QQ(v[a])/3
for k in range(324):
 v,axes=C.decode_cell(1,k);a=axes[0];I[a,k]=QQ(1)/3;J[a,k]=int(v[a]==2)
 for j,c in C.boundary(1,{k:1}).items():bd[j,k]=c
assert J-I==phi*bd
z=json.loads((P/'compact-currents-v1.json').read_text());old=json.loads(Path('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json').read_text());PD=matrix(ZZ,324)
for i,j,c in old['PD_signed_permutation']:PD[i,j]=c
T=matrix(ZZ,old['compact_period_to_dual_seam_matrix']);assert abs(T.det())==1
for row in z['actual_integral_compact_cycles']:
 cyc=vector(ZZ,324);orig=vector(ZZ,324)
 for i,c in row['dual_current_edges']:cyc[i]=c
 for i,c in row['original3cochain_sparse']:orig[i]=c
 assert bd*cyc==0 and PD*orig==cyc and I*cyc==vector(ZZ,row['integral_current_periods'])
G=matrix(QQ,old['actual_Work2_compact_variational_metric']);Gd=T.inverse().T*G*T.inverse();assert Gd==diagonal_matrix(QQ,[QQ(5)/66,QQ(5)/66,QQ(5)/66,QQ(3889)/47628])
done('324 original current integrals and metric',{'coboundary_entries':1296,'integral_basis':4,'unequal_ratios':[str(Gd[1,1]/Gd[0,0]),str(Gd[3,3]/Gd[2,2])]})
# Original matrices, not the stored zero pair-homotopies.
old=json.load(gzip.open('campaign-code/theory413/integral-history/q8-lower-row-v1.json.gz','rt'));act=json.load(gzip.open('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz','rt'));q=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));mul=q['quotient_multiplication'];group=sorted({r['left']for r in q['actual_Q8_pair_words']});e=next(g for g in group if all(mul[g][h]==h for h in group));inv={g:next(h for h in group if mul[g][h]==e)for g in group};d=matrix(QQ,json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'))['relation_matrix']).T;K=d.T.change_ring(ZZ).right_kernel_matrix().T;L=matrix(QQ,old['integral31_cochain_lift']);Bs={int(g):matrix(QQ,b)for g,b in old['lower22_correction_matrices'].items()};As={g:matrix(QQ,act['all120actions'][inv[g]]['C2']).T for g in group};Cs={g:matrix(QQ,act['all120actions'][inv[g]]['C1']).T for g in group};Ts={g:K.T*As[g]*L for g in group}
assert d.rank()==d.ncols()==22
for g in group:
 assert As[g]*L-L*Ts[g]==d*Bs[g]
 for h in group:
  gh=mul[g][h];assert As[g]*As[h]==As[gh] and Cs[g]*Cs[h]==Cs[gh] and Cs[g]*Bs[h]-Bs[gh]+Bs[g]*Ts[h]==0
done('Q8 strictness and B cocycle',{'pairs':64,'injective_d_rank':22,'two_row_only':True})
# A different integral criterion: im(D_{k+1}) primitive in the ambient lattice
# plus rational exactness implies it is the full integral kernel of D_k.
z=json.load(gzip.open(P/'signed-higher-strands-v1.json.gz','rt'));sr=[]
for row in z['rows']:
 mats=[]
 for obj in row['maps']:
  M=matrix(ZZ,*obj['shape'])
  for i,j,c in obj['entries']:M[i,j]=c
  mats.append(M)
 for k in range(2):assert mats[k]*mats[k+1]==0
 ranks=[M.rank()for M in mats]
 assert ranks[0]+ranks[1]==mats[0].ncols() and ranks[1]+ranks[2]==mats[1].ncols() and ranks[2]==mats[2].ncols()
 invariants=[]
 for M in mats[1:]:
  ds=[abs(x)for x in M.elementary_divisors()if x];assert all(x==1 for x in ds);invariants.append(len(ds))
 sr.append({'internal_degree':row['internal_degree'],'ranks':ranks,'primitive_image_ranks':invariants,'H4_H5_H6_zero':True})
 done('signed integral strand '+str(row['internal_degree']),sr[-1])
out={'schema':'Theory414IntegralExactMatrixReview-v1','status':'PASS','checks':checks,'automatic_promotions':0}
(D/'exact-matrix-review-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
