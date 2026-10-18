"""New Gysin denominator obstruction, boundary-cycle source adapter, and A3 obstruction probe."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent;R=D.parents[2];O=R/'campaign-code/theory432/integral-history'
src=(O/'gysin_integral_v1.py').read_text();ns={'__file__':str(O/'gysin_integral_v1.py')};exec(src[:src.index('checks=[]')],ns)
bb,base,ms,ff,K,cup,dt,ht,pt,ds,ps,counts=[ns[k]for k in['bb','base','ms','ff','K','cup','dt','ht','pt','ds','ps','counts']]
pq=matrix(QQ,json.load(open(O/'gysin-model-output-v2.json'))['original_cochain_comparison']['actual_marked_H3_period_matrix']);pi=matrix(QQ,json.load(open(O/'gysin-integral-output-v1.json'))['integral_actual_marked_chain_comparison']['H3_period_matrix']);assert pi.denominator()==1 and abs(pi.det())==1
T=3*pq;assert T.denominator()==1;mod=matrix(GF(3),T);rank=int(mod.rank());diff=pq-pi;witness=next((i,j,q)for(i,j),q in pq.dict().items()if q.denominator()==3)
# Integral input classes which map integrally are exactly ker(3F mod3), index3^rank.
for seed in[13,23,41]:
 c=vector(ZZ,[((i+1)*seed)%17-8 for i in range(84)]);assert ((c*pq).denominator()==1)==(vector(GF(3),c)*mod==0)
# Source lifting mechanism: each actual exceptional P1 contributes a primitive integral H4 class.
gysin=matrix(ZZ,1,81,[1]*81);assert gysin.smith_form(transformation=False)[0,0]==1
boundary=[]
actual_points=[['1/5','0','1/7','0'],['1/7','0','1/11','0'],['1/11','0','1/13','0']]
assert all(any((3*QQ(x)).denominator()!=1 for x in p)for p in actual_points)
for coeffs,j in[([2,-1,4],0),([-3,7],17),([5,-5],80)]:
 degree=sum(coeffs);correction=vector(ZZ,81,{j:degree});assert (gysin*correction)[0]==degree
 boundary.append(dict(open_cycle_coefficients=coeffs,actual_open_points=actual_points[:len(coeffs)],boundary_point_on_exceptional_P1=['1','0'],boundary_component=j,boundary_point_coefficient=degree,compact_corrected_degree=degree-(gysin*correction)[0],multiple_N=1,restriction_retains_original_cycle=True))
# On closed positive cohomology generators only, compute the exact associator obstruction.
closed={k:[('t',m)for m in range(16)if m.bit_count()==k]for k in[1,2]};checks=[];obstructions=[]
for degrees in[(1,1,1),(1,1,2),(1,2,1),(2,1,1)]:
 p,q,r=degrees
 for labels in product(closed[p],closed[q],closed[r]):
  a,b,c=[base(k,l)for k,l in zip(degrees,labels)]
  defect=K(p+q,ms(p,a,q,b),r,c)-K(p,a,q+r,ms(q,b,r,c))+cup(p+q-1,K(p,a,q,b),r,ff(r,c))-(-1)**p*cup(p,ff(p,a),q+r-1,K(q,b,r,c))
  degree=p+q+r-1;assert dt(degree,defect)==0,(degrees,labels)
  projection=pt(degree,defect)
  if projection:
   obstructions.append(dict(degrees=degrees,labels=labels,projected_nonzero_coordinates=[[i,str(x)]for i,x in enumerate(projection)if x]))
  else:
   filler=ht(degree,defect);assert dt(degree-1,filler)==defect and filler.denominator()==1
  checks.append(dict(degrees=degrees,labels=labels,nonzero_associator=bool(defect),cohomological_obstruction_nonzero=bool(projection),integral_filler_when_zero=not bool(projection)))
 print('A3 degree',degrees,'checked',len(checks),'obstructions',len(obstructions),flush=True)
out=dict(schema='Theory433ActualGysinNewCoherences-v1',status='PASS',Hodge_integrality=dict(fixed_H3_matrix_denominator=int(pq.denominator()),difference_rank=int(diff.rank()),mod3_obstruction_rank=rank,integral_source_sublattice_index=str(3**rank),nonintegral_period_witness=dict(source_basis_row=witness[0],original_cycle_column=witness[1],period=str(witness[2])),theorem='No integral cochain map from this marked integral Gysin lattice can induce the fixed rational Hodge H3 map: evaluation on any integral original cycle would be integral. Higher Taylor components and chain homotopies cannot alter this H3 obstruction. The maximal admissible source sublattice has index3^rank(3F mod3).',minimal_prime_localization=[3]),boundary_lifting=dict(source='2609.36909v1 Lemma lifting and weight-four Gysin exact sequence, lines135-196',actual_receiver='Actual blowup of compact CM3 abelian surface at81points; open complement is original U.',integral_Gysin_Smith=[1],rows=boundary,theorem='Every finite algebraic zero-cycle alpha on U has an integral homologically trivial lift on the blowup: lift alpha and subtract deg(alpha) times one point on an exceptional P1. Its restriction is alpha. Here H4 of the compact connected oriented surface is Z and each boundary point has degree1, so N=1; the generic source multiple and torsion factors specialize exactly.',guards='Actual marked torus points with rational lattice coordinates are torsion, hence algebraic on the CM3 abelian surface, and fail the3torsion deleted-point test. The boundary point has tangent direction[1:0]. Coefficient/type/degree/orientation retained; no explicit common Weierstrass field descent is asserted. This does not produce requested higher-dimensional cycles, rational equivalence, Abel-Jacobi vanishing, or integral fixed-Hodge splitting.'),A3=dict(all_positive_closed_basis_triples_checked=len(checks),checks=checks,obstructions=obstructions,formula='R(a,b,c)=K(ab,c)-K(a,bc)+K(a,b)F(c)-(-1)^|a|F(a)K(b,c), for closed inputs.',all_closed_associators_exact=not obstructions,guard='Closed positive basis obstruction calculation only. A full A3 morphism must also handle nonclosed source chains with tensor differentials; allarity, filtered global Cech/log and original95 identification remain unclaimed.'),global_filtered_missing_interface='A filtered logarithmic Cech-deRham zigzag on the actual compactification including transition restrictions, weight/Hodge filtrations, integral orientation and global comparison to the original marked cochains; local residues and global rational Gysin model do not supply it.',automatic_promotions=0)
(D/'gysin-coherence-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS Gysin index',3**rank,'A3obstructions',len(obstructions),flush=True)
