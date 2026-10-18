from sage.all import *
from itertools import product,combinations_with_replacement
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
# All fifteen coordinate pairings, not just the fixed binary pairing.
def pairings(xs):
 if not xs:yield [];return
 a=xs[0]
 for b in xs[1:]:
  for tail in pairings([x for x in xs[1:]if x!=b]):yield [(a,b)]+tail
pp=list(pairings(list(range(6))));assert len(pp)==15
old=json.load(open('campaign-code/theory431/geometry/octic-central-output-v1.json'));chars=old['Hodge22_characters_allowed_by_subgroup'];rows=[]
for a in chars:
 matches=[p for p in pp if all((a[i]+a[j])%8==0 for i,j in p)]
 fixed_swaps=[p for p in [(0,1),(3,4)]if a[p[0]]==a[p[1]]]
 rows.append(dict(alpha=a,coordinate_pairings=matches,plane_supported=bool(matches),forced_zero_by_surface_swap=bool(fixed_swaps),fixing_odd_swaps=fixed_swaps))
assert sum(r['plane_supported']for r in rows)==6
assert all(r['plane_supported']==r['forced_zero_by_surface_swap']for r in rows)
remaining=[tuple(r['alpha'])for r in rows if not r['forced_zero_by_surface_swap']]
# Exact automorphism check uses the actual unsaturated equations; commuting with torus saturation preserves the final scheme.
R=PolynomialRing(QQ,['x0','x1','x2','x3','x4','x5','k']);x0,x1,x2,x3,x4,x5,k=R.gens();A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4;C=x2**4;K=k*k*A*A;L=k*k*B*B;qs=[k*A*x5*x5-k*B*x2*x2,K*U-C*V,K*K-V*V+L*L]
for i,j in [(0,1),(3,4)]:
 vals=list(R.gens());vals[i],vals[j]=vals[j],vals[i];ev=R.hom(vals,R);assert [ev(q)for q in qs]==qs
# Signed orbit relation uses residue form with its determinant factor.
orbits=[];todo=set(remaining)
while todo:
 a=min(todo);orb={}
 for b,c in product([0,1],repeat=2):
  x=list(a)
  if b:x[0],x[1]=x[1],x[0]
  if c:x[3],x[4]=x[4],x[3]
  orb[tuple(x)]=(-1)**(b+c)
 assert set(orb)<=set(remaining);todo-=set(orb);orbits.append(dict(base=list(a),signed_coefficients=[dict(alpha=list(v),relative_coefficient=s)for v,s in sorted(orb.items())]))
# Galois conjugation on residue coordinates includes the declared cyclotomic field, so do not identify coefficients numerically.
out=dict(schema='Theory432OcticAllPairingsAndSwapSupport-v1',status='PASS',pairings=pp,character_rows=rows,remaining_characters=[list(a)for a in remaining],remaining_character_count=len(remaining),signed_orbits=orbits,ambient_class='16 h^2',primitive_support_upper_bound=8,coefficient_parameter_upper_bound_complex=2,actual_surface='central e=f=1,k=l=2^(1/4), Splus or Sminus',proof='Each coordinate transposition fixes all three ideal generators and the torus saturation. Pullback sends Res(x^(alpha-1)Omega/F^3) to minus the swapped character residue. Invariant cycle coefficients therefore change sign under either swap. Fixed characters vanish.',hostile='Ignoring determinant sign of Omega would retain all six plane-supported characters. This is only an upper support bound: zero primitive class is not excluded.',individual_coefficients_computed=False,root_adjudicated=False,automatic_promotions=0)
(D/'octic-pairings-support-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# The current fixed K3 degree-two root theorem is a necessary input to this new class, not replayed.
data=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));cat=data['generators'];G=matrix(ZZ,data['primitive_NS_Gram']);vv=[vector(ZZ,list(map(ZZ,r['NS_coordinates'])))for r in cat];N=matrix(QQ,data['primitive_NS_original22']);h=N.solve_left(vector(QQ,[0]*20+[1,1]));F=vv[49]+vv[65];C=vv[116];partner=F-C
assert F*G*F==0 and C*G*C==-2 and F*G*C==0
assert partner*G*partner==-2 and partner*G*h==2 and F*G*h==4
lines=[i for i,v in enumerate(vv)if v*G*h==1];assert len(lines)==12
bad=[(i,j)for i,j in combinations_with_replacement(lines,2)if vv[i]+vv[j]==partner];assert not bad
matches=[i for i,v in enumerate(vv)if v==partner];assert not matches
oldroots=json.load(open('campaign-code/theory408/root/marking/short-divisor-output-v1.json'))['rows'];match=[i for i,r in enumerate(oldroots)if vector(QQ,r['NScoords'])==partner];assert len(match)==1
for i in lines:assert F*G*vv[i]>=0
out=dict(schema='Theory432Conic116ActualGeometricPartner-v1',status='PASS-PROVED-EXISTENCE-AND-MARKING',fiber_NS=list(map(str,F)),catalog116_NS=list(map(str,C)),partner_NS=list(map(str,partner)),partner_original22=list(map(str,partner*N)),hyperplane_degree=2,square=-2,intersection_with_C116=int(C*G*partner),intersection_with_fiber=int(F*G*partner),all_degree1_classes=lines,line_pair_decompositions=bad,catalog_matches=matches,inherited_short_root_index=match[0],fiber='C116 plus unique irreducible smooth rational conic Cnew; each multiplicity1, both class sum F',geometric_completed_fibers=5,root_rank_lower_bound=5,proof='K3 RR and ample degree2 make partner effective. All degree1 roots are the twelve completed branch lines, and no pair (including repeats) sums to partner. Thus every effective representative is irreducible. Adjunction gives smooth rational; two distinct representatives would have intersection-2, impossible, so it is unique. Pic=NS upgrades C116+Cnew=F to linear equivalence. Nef F makes each vertical; their sum is the whole fiber.',explicit_equations_constructed=False,missing_support_equations_count=120,scope='One actual marked geometric fiber is completed; no new printed old132 support equation or I2-versusIII contact classification',hostiles={'double_line_square':-8,'numerical_class_alone_without_degree1_classification':'insufficient'},remaining='Construct Cnew explicit equations and local contacts, full relative pencil/Jacobian and remaining support equations/field/original marking.',automatic_promotions=0,root_adjudicated=False)
(D/'conic116-partner-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all15pairings,8supportupperbound,conic116partner',list(partner))
