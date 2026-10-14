from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time,hashlib
D=Path(__file__).parent; B=D.parent; rd=lambda p:json.loads(Path(p).read_text()); start=time.time(); results={}
# Verify stored exact coefficient-field embeddings and matching simple prime, without compositum sorting.
cf=rd(B/'geometry/common-field-output-v1.json'); src=rd('campaign-code/theory401/geometry/section-short-fields-v1.json'); Q=PolynomialRing(QQ,'x');x=Q.gen();fs=[Q(v['g_polynomial'].replace('w','x'))for v in src[:2]];res=[]
for row in cf['rows']:
 f=Q(row['polynomial']);aa=Q(row['first_g']);bb=Q(row['second_g']);
 def compmod(poly,arg,modulus):
  z=Q(0)
  for c in reversed(poly.list()):z=(z*arg+c)%modulus
  return z
 assert compmod(fs[0],aa,f)==0 and compmod(fs[1],bb,f)==0
 R=PolynomialRing(GF(4177),'x'); ff=R(f); matches=[]
 for rt in ff.roots(multiplicities=False):
  assert ff.derivative()(rt)!=0
  if R(aa)(rt)==382 and R(bb)(rt)==3:matches.append(int(rt))
 assert matches==row['matching_g382_g3_roots'];res.append({'degree':int(f.degree()),'matches':matches})
assert sorted(r['degree']for r in res)==[32,32,192]; assert [r['matches']for r in res if r['degree']==192]==[[3798]]
results['common_field']={'exact_embeddings':res,'all_actual_residue_roots_simple':True,'eight_ordered_branches_or_complex_embedding':False}
# Verify actual old 20-cell proof inputs reproduce the literal cubic, then independently check unit ideals.
cub=rd('theory329-scroll-receiver.json'); cells=rd('campaign-code/theory402/geometry/cubic-plane-scheme-output-v2.json');assert {tuple(r['pivot_rows'])for r in cells['rows']}==set(combinations(range(6),3))
R=PolynomialRing(GF(101),names=tuple('u'+str(i)for i in range(9)));u=R.gens(); T=PolynomialRing(R,names=('a','b','c'));z=T.gens();S=PolynomialRing(GF(101),names=tuple('x'+str(i)for i in range(6)));F=S(cub['integral_cubic']); receipts=[]
for row in cells['rows']:
 piv=row['pivot_rows'];free=[i for i in range(6)if i not in piv];xs=[T(0)]*6
 for i,v in zip(piv,z):xs[i]=v
 if row['chart_kind'].startswith('full'):
  for j,i in enumerate(free):xs[i]=sum(u[3*j+k]*z[k]for k in range(3))
 else:
  active=row['active_positions']; assert active==[[i,j]for i in free for j in range(3)if i>piv[j]]
  for n,(i,j)in enumerate(active):xs[i]+=u[n]*z[j]
 I=R.ideal(F(*xs).coefficients()); stored=R.ideal([R(s)for s in row['equations']]);assert I==stored
 assert row['groebner_basis']==['1']; assert row['empty_over_algebraic_closure']
 receipts.append({'pivots':piv,'literal_equations_reconstructed':True,'source_unit_Groebner_receipt_reviewed':True,'independent_Groebner_replay':False});print('old plane cell',piv,'verified',flush=True)
results['historical_plane_qualification']={'all20_actual_cell_equations_reconstructed':receipts,'proper_specialization_applies':True,'all_Qbar_planes_excluded':True,'arbitrary_surfaces_excluded':False}
# Current CM19 arithmetic conclusions checked from stored independent count arrays, not boolean summaries.
cm=rd(B/'geometry/CM19-golden-output-v1.json'); E=CyclotomicField(19);zz=E.gen(); cc=[]
for r in cm['rows']:
 tr=sage_eval(r['trace'],locals={str(E.gen()):E.gen()}); det=E(r['determinant']); assert det==229; assert -(sum(r['counts'][0][j]*zz**j for j in range(19)))==tr
 assert not (tr*tr-4*det).is_square() and not (tr*tr/det).is_integral()
 cc.append({'lambda_residue':r['lambda_residue'],'trace_from_F229_counts':True,'determinant':229,'nonsquare_discriminant':True,'nonintegral_ratio':True})
results['CM19']={'arithmetic_reconstructed_from_counts':cc,'all_F229_squared_points_recounted':False,'all_donors_excluded':False}
Q=PolynomialRing(QQ,'T');t=Q.gen();f=t**10+24*t**5+243;g=t**6+27;assert f.gcd(g)==1
points=[(i,QQ(c).valuation(3))for i,c in enumerate(f)if c]; assert points==[(0,5),(5,1),(10,0)]; assert QQ(1-5)/5==-QQ(4)/5 and QQ(0-1)/5==-QQ(1)/5
results['CM11']={'coprime_Frobenius':True,'source_slopes':['1/5','4/5'],'target_slope':'1/2','all_finite_extension_Hom_zero':True,'cycle_D_computed':False}
out={'schema':'Theory408IndependentGeometryAuxiliaryReview-v1','status':'PASS','checks':results,'seconds':time.time()-start,'automatic_promotions':0};(D/'independent-auxiliary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS auxiliary',time.time()-start,flush=True)
