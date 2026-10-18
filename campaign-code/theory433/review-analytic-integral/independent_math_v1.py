from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib,time
ROOT=Path.cwd();D=ROOT/'campaign-code/theory433/review-analytic-integral';out={'schema':'Theory433IndependentAnalyticIntegralMath-v1','automatic_promotions':0};start=time.time()
# Reconstruct Appell-Humbert lattice without importing the proposed implementation.
F=QuadraticField(-3,'v');v=F.gen();tau=(1+v)/2
E=matrix(ZZ,[[0,3,-2,1],[-3,0,1,-2],[2,-1,0,3],[-1,2,-3,0]])
T=block_diagonal_matrix(*[matrix(ZZ,[[1,-1],[1,0]])]*2)
S=matrix(ZZ,[[1,2,0,-3],[0,1,0,0],[0,0,0,1],[0,-3,1,2]])
period=matrix(F,[[tau,-1,0,0],[0,0,tau,-1]])
assert period*T==tau*period
ES=S.T*E*S;DD=diagonal_matrix(ZZ,[1,6]);assert ES==block_matrix([[zero_matrix(2),DD],[-DD,zero_matrix(2)]])
P=period*S;A=P[:,:2];B=P[:,2:];Om=A.inverse()*B;K=Om*DD.inverse();assert K==K.T
assert T.T*E*T==E and (T-identity_matrix(4)).det()==1
refinements=[]
for ell in product(range(2),repeat=4):
 def q(x):return(sum(E[i,j]*x[i]*x[j]for i in range(4)for j in range(i+1,4))+sum(ell[i]*x[i]for i in range(4)))%2
 if all(q(T*vector(ZZ,x))==q(x)for x in product(range(2),repeat=4)):refinements.append(ell)
assert refinements==[(1,1,1,1)]
def q(x):return(sum(E[i,j]*x[i]*x[j]for i in range(4)for j in range(i+1,4))+sum(x))%2
assert [q(S.column(i))for i in range(4)]==[1,0,1,0]
# Independent high precision finite sums with much larger cutoffs: check four lattice factors.
CC=ComplexField(200);ii=CC.gen();emb=lambda x:CC(x[0])+CC(x[1])*ii*CC(3).sqrt();OO=matrix(CC,[[emb(x)for x in row]for row in Om]);KK=OO*DD.inverse();alpha=vector(CC,[QQ(1)/2,0]);beta=alpha;w=vector(CC,[QQ(1)/7,QQ(1)/11]);N=13

def theta(k,z):
 return sum((ii*CC.pi()*(r*(KK*r))+2*ii*CC.pi()*(r*(z+DD.inverse()*beta))).exp()for n1,n2 in product(range(-N,N+1),repeat=2)for r in[vector(CC,[n1+QQ(1)/2,6*n2+k])])
errs=[]
for k in range(6):
 f=theta(k,w)
 for j in range(2):
  e=vector(CC,[int(i==j)for i in range(2)])
  errs.append(abs(theta(k,w+e)-(2*ii*CC.pi()*alpha[j]).exp()*f))
  factor=(-ii*CC.pi()*(e*(DD*OO*e))-2*ii*CC.pi()*(e*(DD*w))-2*ii*CC.pi()*(e*beta)).exp()
  errs.append(abs(theta(k,w+OO*e)-factor*f))
assert max(errs)<RealField(200)(10)**-43
out['theta']={'exact_scalar_action':True,'exact_symplectic_lattice':True,'unique_invariant_refinement':list(refinements[0]),'quasiperiodicity_checks':len(errs),'maximum_numerical_defect':str(max(errs)),'numerical_check_authority':'Diagnostic only; universal automorphy and tail proofs reviewed separately.','actual_Dprime_invariance':'Literal X_i scales by tau^-2 and Y_i by tau^-3 under xi -> tau xi; -X_i/Y_i scales by tau. The product image is invariant.','Pic0_guard':'Uses actual Dprime, positive chosen CM embedding, and completed divisor comparison, not polarization type alone.'}
print('PASS theta',flush=True)
# Verify all new secondary certificates against the actual original period matrix.
src=(ROOT/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(D/'independent_math_v1.py')};exec(src[:src.index('out=[]')],ns)
AA,Ar,rows=[ns[k]for k in ['A','Ar','rows']];weights=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B0=AA*diagonal_matrix(weights);Br=Ar*diagonal_matrix(weights)
base=json.load(open(ROOT/'campaign-code/theory433/integral-history/work2-secondary-fan-output-v1.json'));later=json.load(open(ROOT/'campaign-code/theory433/integral-history/work2-later-wall-output-v1.json'));reg=base['regions'][0];R=PolynomialRing(QQ,'s');s=R.gen();per=vector(R,json.load(open(ROOT/'campaign-code/theory432/integral-history/work2-wall-output-v2.json'))['full85_periods']);u=vector(R,reg['scaled324']);win=vector(ZZ,base['integer_periods']);radius=QQ(base['radius']);energy=R(reg['energy']);lo,hi=map(QQ,reg['interval']);assert B0*u==per-win and energy==u*u
act={i:sg for i,sg in reg['active_bounds']};free=[i for i in range(324)if i not in act]
for ep,mul in zip([lo,hi],reg['endpoint_multipliers']):
 uv=vector(QQ,[p(ep)for p in u]);grad=2*uv+Br.T*vector(QQ,mul);assert max(map(abs,uv))<=radius
 assert all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in act.items())
# A midpoint is enough to detect an unintended endpoint-only primal branch; the affine proof is separate.
assert all(abs(p((lo+hi)/2))<=radius for p in u)
laterlo,laterhi=map(QQ,later['interval']);norms=[sum(abs(x)for x in B0.row(i))for i in range(85)]
boxes=[range(ceil(min((per[i]-norms[i]*radius)(laterlo),(per[i]-norms[i]*radius)(laterhi))),floor(max((per[i]+norms[i]*radius)(laterlo),(per[i]+norms[i]*radius)(laterhi)))+1)for i in range(85)]
sectors={tuple(n)for n in product(*boxes)if sum(n[:81])==0};assert len(sectors)==192
certs=later['complete_primary_and_secondary_certificates'];assert {tuple(x['integer_periods'])for x in certs}|{tuple(win)}==sectors
G=(Br*Br.T).inverse();duals={}
for c in certs:
 raw=tuple(c.get('dual',c.get('primary_dual')))
 if raw not in duals:
  duals[raw]=vector(QQ,raw);assert sum(abs(x)for x in duals[raw]*B0)<=1
 y=duals[raw];n=vector(ZZ,c['integer_periods']);gap=y*(per-n)-radius
 assert min(gap(laterlo),gap(laterhi))>=0
 if c['kind']=='primary':assert min(gap(laterlo),gap(laterhi))>0
 else:
  rhs=vector(R,[per[i]-n[i]for i in rows]);g=rhs*G*rhs-energy;pts=[laterlo,laterhi]
  if g.degree()==2 and g[2]>0 and laterlo<-g[1]/(2*g[2])<laterhi:pts.append(-g[1]/(2*g[2]))
  assert str(g)==c['energy_gap'] and min(g(x)for x in pts)>0
out['work2']={'all85_affine_equations':True,'endpoint_KKT_and_affine_extension':True,'fresh_complete_sector_count':192,'independently_checked_competitors':len(certs),'distinct_dual_norms_checked':len(duals),'upper_wall':str(laterhi),'upper_wall_float':float(laterhi),'guard':'No fan past this endpoint or change of original weights/receiver.'}
print('PASS work2',flush=True)
# Independently check the displayed integral homology projection and deck matrices.
d=json.load(open(ROOT/'campaign-code/theory433/integral-history/nielsen-integral-model-output-v1.json'));H=matrix(ZZ,d['homology_projection_from_graph_cycles']);rep=matrix(ZZ,d['homology_representatives_in_edges']);assert H*rep.matrix_from_rows(d['non_tree_edges'])==identity_matrix(ZZ,98)
acts=[matrix(ZZ,d['deck_generator_matrices'][str(i)])for i in range(4)];I=identity_matrix(ZZ,98);assert prod(acts)==I
for x,e in zip(acts,d['tuple_orders']):assert x**e==I and abs(x.det())==1
Z=matrix(ZZ,d['central_involution_matrix']);assert Z*Z==I and all(Z*x==x*Z for x in acts)
plus=(Z-I).right_kernel().basis_matrix().T;minus=(Z+I).right_kernel().basis_matrix().T;index=abs(plus.augment(minus).det());assert (plus.ncols(),minus.ncols(),index)==(50,48,2**48)
out['nielsen']={'projection_section_identity':True,'four_integral_deck_matrices':True,'central_eigenlattice_ranks':[50,48],'central_index':str(index),'actual_based_monodromy':False,'original98_marking':False,'guard':'Tuple-specific cellular model; no actual geometric/ribbon marking from numerical invariants.'}
print('PASS nielsen',flush=True)
out['elapsed_seconds']=time.time()-start;out['status']='PASS';(D/'independent-math-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
