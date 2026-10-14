from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent;rows=[]
for n in [5,11]:
 g=(n-1)//2;chars=list(range(1,n));hod=list(range(1,g+1));perm={j:3*j%n for j in chars};d=Mod(3,n).multiplicative_order()
 assert sorted(perm.values())==chars
 F=zero_matrix(ZZ,n-1)
 for j in chars:F[perm[j]-1,j-1]=3 if j in hod else 1
 assert F.det()!=0;V=3*F.inverse();assert all(x in ZZ for x in V.list())
 assert F.change_ring(GF(3)).right_kernel().basis_matrix().row_space()==matrix(GF(3),[[int(i==j)for i in chars]for j in hod]).row_space()
 rr=[]
 for k in [1,2,3]:
  inds=list(combinations(chars,k));es=[sum(j in hod for j in I)for I in inds]
  A=matrix(ZZ,[[F.matrix_from_rows_and_columns([i-1 for i in I],[j-1 for j in J]).det()for J in inds]for I in inds])
  assert sorted(ZZ(x).valuation(3)for x in A.smith_form()[0].diagonal())==sorted(es)
  for r in [1,2,3]:
   exps=[max(r-e,0)for e in es];N=diagonal_matrix(ZZ,[3**a for a in exps]);assert all(x%(3**r)==0 for x in (A*N).list())
   rr.append({'exterior_degree':k,'Nygaard_level':r,'F_elementary_exponents':{str(e):es.count(e)for e in sorted(set(es))},'Nygaard_inclusion_exponents':{str(e):exps.count(e)for e in sorted(set(exps))}})
 rows.append({'curve_exponent':n,'actual_abelian_dimension':g,'splitting_unramified_degree':int(d),'holomorphic_characters':hod,'F_character_permutation':perm,'lattice_rows':rr})
out={'schema':'Theory412ActualCMIntegralNygaardEigenlattices-v1','rows':rows,'actual_identification':'At3 the cyclotomic action order5 or11 is invertible. Over the unramified splitting Witt ring, integral character idempotents decompose actual crystalline H1 into rank-one free lines M_j. F(M_j)=3^e_j u_j M_(3j), with units u_j; FV=3 and ker(F mod3)=H0(Omega1) force e_j=1 precisely forj=1,...,g in the displayed convention.','basis_free_formula':'N^r(wedge^k M)=direct_sum_(|I|=k) 3^max(r-#(I intersect{1,...,g}),0) M_I. This gives actual integral elementary divisors and eigenlattices; it does not choose generators of the lines or identify their units.','H2_summary':'A5 F exponents(0:1,1:4,2:1), J11 exponents(0:10,1:25,2:10). Forr1, N1 inclusion has respectively1 or10 factors3; forr2 it has1 or10 factors9 and4 or25 factors3.','model_check_scope':'The integer permutation matrices in the checker remove the unspecified units ONLY to verify lattice valuations and exterior Smith factors. They are not asserted to be actual original-marked Frobenius matrices or rational companion integral lifts.','hostile':'The rational companion cannot supply these lattices. Arbitrarily moving the Hodge characters changes which literal CM lines receive factors3; rank counts alone lose that information. The formula does not extend the untwisted1-F Neumann inverse to divided F.','remaining':'Original-basis integral transition, actual unit multipliers, integral divided-F total filtered complex and singular Witt tower; rank10/full95, AS3 and physical/solid interfaces remain.','automatic_promotions':0}
(D/'CM-integral-Nygaard-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual CM eigenlattice Nygaard exponents; A5 and J11 wedge1,2,3 r1,2,3')
