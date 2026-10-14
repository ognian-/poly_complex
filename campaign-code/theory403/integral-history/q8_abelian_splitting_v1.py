from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
old=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));cyc=json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'));outer=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'))['outer_actions'];R=matrix(ZZ,cyc['relation_matrix']);RM=R.column_module();exp=lambda w:vector(ZZ,[w.count(i)-w.count(-i)for i in range(1,23)]);acts={i:matrix(ZZ,[exp(w)for w in a['outer22words']]).T for i,a in enumerate(outer)}
pairs=old['actual_Q8_pair_words'];qs=sorted({r['left']for r in pairs});mul=old['quotient_multiplication'];c={(r['left'],r['right']):exp(r['actual_N_word'])for r in pairs};assert R.rank()==22 and R.elementary_divisors()[-3:]==[5,5,15];assert all(15*e in RM for e in identity_matrix(ZZ,22).columns())
assert all(col in RM for g in qs for col in (acts[g]*R).columns())
# Since8*2=1mod15, multiplication by2 is the actual inverse group-order onH1N.
b={g:2*sum((c[g,h]for h in qs),vector(ZZ,22))for g in qs};defects=[]
for g in qs:
 for h in qs:
  d=b[g]+acts[g]*b[h]-b[mul[g][h]]-c[g,h];assert d in RM;sol=R.solve_right(d);assert all(z in ZZ for z in sol)or d in RM
  # Store an integral relation certificate using Hermite basis rather than rational solve choices.
  basis=RM.basis_matrix().T;v=basis.solve_right(d);assert all(z in ZZ for z in v)
  defects.append({'g':g,'h':h,'delta_b_minus_c':list(map(int,d)),'integral_Hermite_coordinates':list(map(int,v))})
checks=0
for g in qs:
 for h in qs:
  for k in qs:
   assert c[g,h]+c[mul[g][h],k]-acts[g]*c[h,k]-c[g,mul[h][k]] in RM;checks+=1
out={'schema':'Theory403ActualQ8AbelianizedSectionSplit-v1','actual_coefficient_module':'H1(N,Z)=Z/5⊕Z/5⊕Z/15, withliteral22generator31relatormarking','Q8_indices':qs,'group_order_inverse_mod_module_exponent':2,'all512_twisted_cocycle_checks':checks,'actual_splitting_cochain':{str(g):list(map(int,b[g]))for g in qs},'all64_integral_coboundary_certificates':defects,'Hermite_relation_basis':[[int(x)for x in row]for row in RM.basis_matrix().rows()],'theorem':'TheactualQ8extensionfactor setbecomesacoboundary inH1N. More generallyH^r(Q8,H1N)=H_r(Q8,H1N)=0forr>0because8isinvertibleonthismodule.','hostile':'The actualnonabelianQ8extension remainsnonsplit, so itsnonsplittingisnotdetectedbytheabelianfactor cocycle. AbelianSmithdatacannotstandinforthecoefficient-onehigherQ8transgression.','next_required':'UseH2(N,Z)withactualQ8action andtheperiodic→bar→originalcellularcomparison; coefficient-onegeneratornormalization andLHSfiltrationliftstillrequired.','automatic_promotions':0}
(D/'q8-abelian-splitting-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASSactualQ8H1factorcoboundary64; twist512; oddSmithmodule')
