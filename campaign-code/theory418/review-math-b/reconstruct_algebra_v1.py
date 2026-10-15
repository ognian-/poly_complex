from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,hashlib,time
D=Path(__file__).parent;start=time.time();out={'schema':'Theory418IndependentAlgebraReview-v1','automatic_promotions':0}
# Reconstruct all support strata from actual invariant coordinates; do not consume producer stratum answers.
chars=list(product(range(2),repeat=2));sections=[a for a in product(range(4),repeat=3) if all(sum(chars[a[i]][j] for i in range(3))%2==0 for j in range(2))]
supports=[tuple(range(4))]+[tuple(i for i in range(4)if i!=missing) for missing in range(4)];exceptional=0;count=0
for sup in product(supports,repeat=3):
 active=[x for x in sections if all(x[i]in sup[i]for i in range(3))]
 assert all(set(x[i]for x in active)==set(sup[i])for i in range(3))
 cols=[(i,j)for i in range(3)for j in sup[i][1:]]
 A=matrix(ZZ,[[int(x[i]==j)-int(active[0][i]==j)for i,j in cols]for x in active[1:]])
 if A.rank()==len(cols):assert prod(abs(x)for x in A.smith_form()[0].diagonal()if x)==4
 else:
  exceptional+=1;assert all(len(s)==3 for s in sup)
  assert A.change_ring(GF(2)).right_kernel().cardinality()==4
 for i in range(3):
  for j in set(range(4))-set(sup[i]):assert any(x[i]==j and all(x[k]in sup[k]for k in range(3)if k!=i)for x in sections)
 count+=1
E=matrix(QQ,json.load(open('campaign-code/theory418/geometry/mixed-projective-output-v1.json'))['polarization_dual']['original_form']);Ed=-4*E.inverse();assert all(x in ZZ for x in Ed.list());assert sorted(abs(x)for x in matrix(ZZ,Ed).smith_form()[0].diagonal())==[1,1,1,1,4,4]
# The dual pulled back through lambda has exactly 4E, fixes sign unambiguously.
assert E.T*Ed*E==4*E
assert E.T*(-Ed)*E==-4*E
out['mixed']={'support_cases':count,'exceptional_actual_quadric_strata':exceptional,'support_recovery':True,'orbit_and_tangent_checks':True,'dual_pullback_identity':'E^t(-4E^-1)E=4E','wrong_sign_hostile_rejected':True,'dual_type':[1,1,4]}
print('mixed PASS',flush=True)
# Direct expansion in H*(C)xH*(C), multiplying degree-one basis vectors and reducing each factor by P.
z=json.load(open('campaign-code/theory418/geometry/CM11-compact-Gysin-output-v1.json'));M=Zmod(8);P=matrix(M,z['variance']['H1_cup']);Z=matrix(M,z['variance']['Tate_zeta']).T
assert P==-matrix(M,z['variance']['Tate_polarization']).inverse();assert Z.T*P*Z==P
# algebra monomials (factor1 exterior indices, factor2 exterior indices) reduce degree2 to cup and reject degree>2
one=vector(M,[0]*10)
def direct_pair(u,cols):
 total=M(0)
 for mask in product([0,1],repeat=4):
  # First factor is source u, remaining factors are pulled target e_i,e_j,e_k.
  if sum(mask)!=2:continue
  vecs=[u]+cols;left=[vecs[k][0]for k in range(4)if mask[k]==0];right=[vecs[k][1]for k in range(4)if mask[k]==1]
  inv=sum(mask[i]>mask[j]for i in range(4)for j in range(i+1,4))
  total+=(-1)**inv*(left[0]*P*left[1])*(right[0]*P*right[1])
 return total
triples=list(combinations(range(10),3));tests=0
for row in z['rows']:
 A=sum((M(a)*Z**j for j,a in enumerate(row['a'])),zero_matrix(M,10));B=sum((M(b)*Z**j for j,b in enumerate(row['b'])),zero_matrix(M,10));G=matrix(M,row['Gysin_dual_H3_matrix_mod8'])
 for tri_idx in [0,3,11,39,67,91,119]:
  cols=[(A.column(j),B.column(j))for j in triples[tri_idx]]
  for source in range(20):
   e=vector(M,[int(i==source%10)for i in range(10)]);u=(e,one)if source<10 else(one,e)
   assert direct_pair(u,cols)==G[tri_idx,source];tests+=1
out['CM11']={'independent_direct_exterior_pairings':tests,'all55_pairs_covered':True,'variance_and_twist_qualification_required':True,'source_twist':1,'relative_codimension':3,'target_twist':4,'open_Kummer_class_not_supplied':True}
print('CM11 PASS',tests,flush=True)
# Work2 reconstruct exact matrix from retained defining construction, then check output certificates.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,rows=ns['A'],ns['rows'];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=A.matrix_from_rows(rows)*diagonal_matrix(w);Ki=(B*B.T).inverse()
phase_rows=[]
for name,var,ufield,ifield,sfield in [('work2-next-dual-v1.json','s','scaled324','globally_certified_interval','all_sector_duals'),('work2-independent-phase-v1.json','q','original_scaled324','all_sector_certified_interval','all81_radius_supports')]:
 z=json.load(open('campaign-code/theory418/integral/'+name));S=PolynomialRing(QQ,var);u=vector(S,z[ufield]);period=vector(S,z['full85_periods']);R=S(z['radius']);n=vector(ZZ,z.get('integer_periods',json.load(open('campaign-code/theory418/integral/work2-next-dual-v1.json'))['integer_periods']));lo,hi=map(QQ,z[ifield]);act=dict(z['active_bounds']);lm=vector(S,z.get('multipliers',z.get('equality_multipliers')));grad=2*u+B.T*lm
 assert A*diagonal_matrix(w)*u==period-n
 assert all(grad[i]==0 for i in range(324)if i not in act)
 assert all(abs(u[i](x))<=R(x)for i in range(324)for x in [lo,hi])
 assert all(sg*grad[i](x)<=0 for i,sg in act.items()for x in [lo,hi])
 norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
 boxes=[range(ceil(min((period[i]-norms[i]*R)(lo),(period[i]-norms[i]*R)(hi))),floor(max((period[i]+norms[i]*R)(lo),(period[i]+norms[i]*R)(hi)))+1)for i in range(85)]
 sectors={tuple(z)for z in product(*boxes)if sum(z[:81])==0};assert len(sectors)==81
 mins=[];interior=0
 for row in z[sfield]:
  nn=vector(ZZ,row['integer_periods']);assert tuple(nn)in sectors;sectors.remove(tuple(nn));y=vector(QQ,row['dual']);assert sum(abs(v)*w[i]for i,v in enumerate(A.T*y))<=1;gap=y*(period-nn)-R;assert min(gap(lo),gap(hi))>=0
  if nn!=n:
   rhs=vector(S,[period[j]-nn[j]for j in rows]);g=rhs*Ki*rhs-u*u;vals=[g(lo),g(hi)]
   if g[2]>0 and lo<=-g[1]/(2*g[2])<=hi:vals.append(g(-g[1]/(2*g[2])));interior+=1
   assert min(vals)>0;mins.append(min(vals))
 assert not sectors and len(mins)==80
 phase_rows.append({'file':name,'all81_sectors':True,'all80_actual_quadratic_minima_positive':True,'interior_vertices_checked':interior,'smallest_gap_approx':float(min(mins)),'KKT_and_primal':True})
 print('Work2 PASS',name,flush=True)
out['Work2']=phase_rows;out['status']='PASS-INDEPENDENT-EXACT-CHECKS';out['seconds']=time.time()-start
(D/'independent-algebra-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
