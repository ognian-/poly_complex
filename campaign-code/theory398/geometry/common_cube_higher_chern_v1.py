from pathlib import Path
from itertools import combinations
import json
P=Path(__file__).parent
def add(a,b):
 out=a.copy()
 for k,v in b.items():out[k]=out.get(k,0)+v
 return{k:v for k,v in out.items()if v}
def wedge(a,b):
 out={}
 for x,u in a.items():
  for y,v in b.items():
   if set(x)&set(y):continue
   s=(-1)**sum(i>j for i in x for j in y);k=tuple(sorted(x+y));out[k]=out.get(k,0)+s*u*v
 return{k:v for k,v in out.items()if v}
def pulled_theta(I):
 q={}
 for a,b in [(0,1),(2,3)]:
  for i in I:
   for j in I:q=add(q,wedge({(4*i+a,):1},{(4*j+b,):1}))
 return q
first={};second={}
for mask in range(8):
 I=[i for i in range(3)if mask>>i&1];sgn=(-1)**(3-len(I));q=pulled_theta(I);first=add(first,{k:sgn*v for k,v in q.items()});q2=wedge(q,q);assert all(v%2==0 for v in q2.values());second=add(second,{k:sgn*v//2 for k,v in q2.items()})
assert first=={} and second[(0,1,6,11)]==1
out=dict(schema='Theory398ActualCommonCubeHigherChern-v1',automatic_promotions=0,receiver='Actual A5^3 with principal polarization theta and the common open W5 from Theory397.',actual_maps='m_I=sum alpha_i x_i, alpha=(id,zeta5,2+zeta5); all alpha_i are isogenies. Compute for alpha=id in integral symplectic cohomology, then apply the finite isogeny product pullback to obtain the actual mixed cube. Pullback is injective overQ.',theta='a0 wedge b0+a1 wedge b1 in an integral principal symplectic basis of H1(A5,Z).',picard_cube_first_Chern_zero=not first,higher_cycle='Alternating sum_I (-1)^(3-|I|) ch2(m_I*L)',nonzero_compact_coefficient={'ordered_coordinates':[0,1,6,11],'value':second[(0,1,6,11)]},nonzero_terms=[{'wedge':list(k),'coefficient':v}for k,v in sorted(second.items())],meaning='The integral tensor-product Picard cube identity does not force the alternating degree4 cycle/Chern-character cube to vanish. An actual nonzero compact higher class exists; the literal original A3 monic-ideal comparison must specify whether it receives tensor products or additive higher cycles.',restriction_guard='The nonzero compact class may change or vanish after restricting to W5: removed codimension2 loci contribute to H4 with supports. No injectivity of H4(A5^3)->H4(W5) is asserted. Compute that localization cone before using this class on the original common open.',characteristic3={'actual_J5_p_rank':0,'A5_3_geometric_support_count':1,'flat_group_scheme_length':81,'punctured_surface_H3_ell_neq3_rank_if_single_removed_point':4,'characteristic0_81_point_H3_rank':84,'guard':'Torsion sections require a finite base extension and integral model; all3primary point differences specialize to zero, so retaining scheme length81 does not retain81 distinct puncture residue classes.'},successor='Compute the restriction of this explicit degree4 class through the actual codimension2 localization sequence and its original monic-ideal/higher-product comparison; retain integral and characteristic3 missing support data.',native_composable=False,formally_verified=False)
(P/'common-cube-higher-chern-v1.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('PASS actual cube c1 cancellation and nonzero compact higher ch2 coefficient; common-open localization guard retained')
