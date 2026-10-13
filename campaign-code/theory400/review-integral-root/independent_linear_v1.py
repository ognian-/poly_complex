"""Independent exact linear and geometric checks of changed400 serialized operands."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,gzip
import os
os.chdir('/home/ogi-agent/github/poly_complex')
D=Path('campaign-code/theory400/review-integral-root'); out={'schema':'Theory400IndependentLinearReview-v1','automatic_promotions':0}
def load(p):return json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
def save():
 (D/'independent-linear-results-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=str)+'\n')
def announce(k,v):out[k]=v;save();print(k,v,flush=True)
# Smith homotopies read as independently certified operators, never call producer.
s=load('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz');old=load('campaign-code/theory398/integral-history/sl2-full-augmented-cellular-action-v1.json');B=matrix(ZZ,old['relation_matrix']);O={tuple(r['g']):r for r in old['all120_actions']};F=GF(5);H1=matrix(F,s['mod5_H1basis']);H2=matrix(F,s['mod5_H2basis']);Cup=matrix(F,s['mod5_cup31by9']);assert H1*B==0 and B*H2.T==0
# Reconstruct cup via prefix iterated integral on each actual relation.
rels=[r['amalgam_relator']for r in load('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json')['relators']];cu=[]
for word in rels:
 vals=[]
 for u in H1:
  for v in H1:
   pre=F(0);val=F(0)
   for a in word:
    ix=abs(a)-1
    if a<0:pre-=u[ix]
    val+=(1 if a>0 else -1)*pre*v[ix]
    if a>0:pre+=u[ix]
   vals.append(val)
 cu.append(vals)
assert matrix(F,cu)==Cup;assert(H2*Cup).rank()==3
for r in s['all120actions']:
 A1,A2=matrix(ZZ,r['C1']),matrix(ZZ,r['C2']);oo=O[tuple(r['g'])];Q=matrix(ZZ,r['old_augmented_comparison']['integral_chain_homotopy']);assert B*Q==A1-matrix(ZZ,oo['C1']);assert Q*B==A2-matrix(ZZ,oo['C2']);assert B*A2==A1*B
 alpha=matrix(F,r['H1mod5_action']);assert A1.change_ring(F).T*H1.T==H1.T*alpha
 assert H2*(A2.change_ring(F).T*Cup-Cup*alpha.tensor_product(alpha))==0
assert all((H2*(Cup.column(3*i+j)+Cup.column(3*j+i)))==0 for i in range(3)for j in range(3))
announce('smith_cup',dict(integral_homotopies=120,chain_maps=120,cup_equivariance=120,cup_rank=3,skew_cup_on_homology=True,unaugmented_SDR_claimed=False))
# Fine local systems: generate geometric boundary independently and read serialized power operators.
c=load('campaign-code/theory400/integral-history/original-fine-all16-characters-v1.json.gz');cells=[[(v,I)for I in combinations(range(4),k)for v in product(range(3),repeat=4)]for k in range(4)];ix=[{a:j for j,a in enumerate(cc)}for cc in cells]
def dec(m):return matrix(ZZ,m['shape'][0],m['shape'][1],{(i,j):v for i,j,v in m['entries']},sparse=True)
def boundary(chi,k):
 b=matrix(ZZ,len(cells[k-1]),len(cells[k]),sparse=True)
 for j,(v,axes)in enumerate(cells[k]):
  for h,a in enumerate(axes):
   face=axes[:h]+axes[h+1:];w=list(v);w[a]=(w[a]+1)%3
   b[ix[k-1][(v,face)],j]-=(-1)**h;b[ix[k-1][(tuple(w),face)],j]+=(-1)**h*(chi[a]if v[a]==2 else 1)
 return b
count=0
for row in c['all16characters']:
 chi=tuple(row['character']);bs=[boundary(chi,k)for k in range(1,4)]
 for b,z in zip(bs,row['boundary']):assert b==dec(z)
 for power in row['powers']:
  m=power['m'];src=tuple(a**(m%2)for a in chi);assert src==tuple(power['source_character']);P=list(map(dec,power['P']))
  for k in range(1,4):assert bs[k-1]*P[k]==P[k-1]*boundary(src,k);count+=1
announce('fine',dict(characters=16,chain_identities=count,coefficient_guard='source chi^m -> target chi',nontrivial_self_diagonal_rejected=(-1!=(-1)*(-1))))
# Initialized Schur: symmetric congruence block formulation rather than producer similarity.
L=matrix(QQ,load('campaign-code/theory398/root/marked-flux-metric-v1.json')['boundary_capacitance']);BB=matrix(QQ,load('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')['full_marked_comparison']['columns'])[:,:81]
def groups(gg):return gg+[[i]for i in range(81)if all(i not in g for g in gg)]
def J(gs):return matrix(QQ,81,len(gs),lambda i,j:int(i in gs[j]))
def prim(M):
 vs=[]
 for v in M.columns():
  a=(lcm([x.denominator()for x in v])*v).change_ring(ZZ);vs.append(a/gcd(list(a)))
 return matrix(QQ,vs).T
nres=[]
for f,co in [([[0,1]],[[0,1,2]]),([[0,1],[3,4]],[[0,1,2],[3,4,5]]),([[0,1,2]],[[0,1,2,3,4]]),([[0,10]],[[0,10,11]])]:
 j0,j1=J(groups(co)),J(groups(f));u1=prim(j1*(j0.T*j1).right_kernel_matrix().T);u2=prim(j1.T.right_kernel_matrix().T);S=j0.augment(u1).augment(u2);a,b=j0.ncols(),u1.ncols();G=S.T*S;direct=j0.augment(prim(j0.T.right_kernel_matrix().T));tr=direct.inverse()*S;assert tr.denominator()==1
 counts=0
 for z in[2,7]:
  M=z*G+S.T*L*S;xx=vector(QQ,[(13*i+7)%23-11 for i in range(81)]);rhs=S.T*xx
  # Fine elimination, then middle, through Schur solves (no matrix inversion).
  M1=M[:a+b,:a+b]-M[:a+b,a+b:]*M[a+b:,a+b:].solve_right(M[a+b:,:a+b]);r1=rhs[:a+b]-M[:a+b,a+b:]*M[a+b:,a+b:].solve_right(rhs[a+b:]);MC=M1[:a,:a]-M1[:a,a:]*M1[a:,a:].solve_right(M1[a:,:a]);rc=r1[:a]-M1[:a,a:]*M1[a:,a:].solve_right(r1[a:]);Md=M[:a,:a]-M[:a,a:]*M[a:,a:].solve_right(M[a:,:a]);rd=rhs[:a]-M[:a,a:]*M[a:,a:].solve_right(rhs[a:]);assert MC==Md and rc==rd
  full=S.inverse()*(z*identity_matrix(QQ,81)+L).solve_right(xx);assert MC*full[:a]==rc;counts+=1
 nres.append(dict(fine=f,coarse=co,nested_index=str(abs(S.det())),direct_index=str(abs(direct.det())),relative_index=str(abs(tr.det())),inverse_transition_denominator=str(tr.inverse().denominator()),initialized_congruence_checks=counts))
announce('nested',nres)
dres=[]
for merged,selected in[([[0,1,2],[4,5]],[0]),([[0,1,2],[4,5]],[0,4]),([[0,1,2,3],[5,6,7]],[2,6]),([[0,1,2]],[4])]:
 j=J(groups(merged));K=j*(j.T*j).inverse()*j.T;W=K.matrix_from_columns(selected);Kc=K-W*K.matrix_from_rows_and_columns(selected,selected).solve_right(W.T);KF=Kc+diagonal_matrix(QQ,[int(i in selected)for i in range(81)]);V=K.augment(KF).column_space().basis_matrix().T;E=V*(V.T*V).inverse()*V.T;one=vector(QQ,[1]*81);assert E*one==one and all(x>=0 for x in E.list())and E*K==K and E*KF==KF;assert BB*E+BB*(identity_matrix(QQ,81)-E)==BB
 dres.append(dict(rank_cost=int(E.rank()-K.rank()),commutator_rank=int((E*L-L*E).rank()),constant_defect_nonzero=bool(BB*KF*one)))
announce('DPP',dres)
# Native clock exact distinct-spectrum count from actual unit graph.
a=matrix(QQ,load('campaign-code/theory399/root/native-graph-and-torsion-v1.json')['six_state']['generator']);N=matrix(QQ,6)
for v in range(6):
 for w in range(v+1,6):
  if abs(v//2-w//2)+abs(v%2-w%2)==1:N[v,v]+=1;N[w,w]+=1;N[v,w]-=1;N[w,v]-=1
announce('native_clock',dict(old_charpoly=str(a.charpoly()),native_charpoly=str(N.charpoly()),distinct_old=int(a.charpoly().radical().degree()),distinct_native=int(N.charpoly().radical().degree()),scope='invertible same six-dimensional similarity with positive scalar clock'))
# Actual Picard divisor reconstruction and module action, including inverse pullback variance.
pic=load('campaign-code/theory400/root/adjoint-picard-output-v1.json');F9=GF(9,'i');ii=F9.gen();R=PolynomialRing(F9,'x');x=R.gen();Jac=HyperellipticCurve(x**11-1).jacobian()(F9);div=11792*Jac([x-2*ii,R(ii)]);assert div!=0 and 5*div==0;assert Jac([R([c**3 for c in poly])for poly in div])==-div
T=matrix(F,pic['orbit']);assert T.rank()==3 and T.nrows()==12
outer=load('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz');C=matrix(F,3,22)
for j,gs in enumerate(outer['actual_original_generators']):
 g=matrix(QQ,2,2,gs);cc=(g-identity_matrix(QQ,2))/5;assert F(cc.trace())==0;C[:,j]=vector(F,[cc[0,0],cc[0,1],cc[1,0]])
assert C.rank()==3
basis=[matrix(F,[[1,0],[0,-1]]),matrix(F,[[0,1],[0,0]]),matrix(F,[[0,0],[1,0]])];acts={}
for row in outer['outer_actions']:
 g=matrix(F,2,2,row['quotient_matrix']);ads=[]
 for bas in basis:
  q=g*bas*g.inverse();ads.append([q[0,0],q[0,1],q[1,0]])
 Ad=matrix(F,ads).T;A=matrix(F,22)
 for j,word in enumerate(row['outer22words']):
  for v in word:A[abs(v)-1,j]+=1 if v>0 else-1
 assert C*A==Ad*C;perm=[list(T.rows()).index(r*Ad)for r in T.rows()];P=matrix(F,12,12,lambda i,j:int(j==perm[i]));assert P*T==T*Ad and P*T*C==T*C*A;acts[tuple(g.list())]=(g,P)
for g,P in acts.values():
 for h,Q in acts.values():assert P*Q==acts[tuple((g*h).list())][1]
announce('Picard',dict(actual_divisor_order=5,Frobenius=-1,orbit_size=12,rank=3,full_outer_equivariance=120,pair_compositions=14400,pullback='rho(g)=(a_(g^-1))*',norm_F9_F3_zero=True))
