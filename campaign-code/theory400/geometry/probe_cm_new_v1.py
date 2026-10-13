from sage.all import *
from itertools import product
from pathlib import Path
import json
P=Path(__file__).parent
old=json.load(open('campaign-code/theory371/geometry/CM15-complete-exceptional-lattice-v1.json'));supports=[s for o in old['exceptional_support_orbits']for s in o['supports']]
rows=[]
for s in supports:
 unmatched=[k for k in s if (-k)%15 not in set(s)|{5,10}]
 assert unmatched
 rows.append({'support':s,'unmatchable_weights':unmatched,'four_curve_two_elliptic_constraint_wedges':0,'all_n_general_argument':'Each nonzero top-degree product on C15^n must pair weights k and15-k on each curve. Added E3 constraint forms have weights5,10 only. A listed unmatched weight cannot pair.'})
# A changed entire CM57 Prym portfolio: y^57=X(X-1)^(3a), a!=6.
units=[k for k in range(1,57)if gcd(k,57)==1];target={1,2,4,5,7,8,9,13,16};prs=[]
for a in range(1,19):
 ex=[1,3*a,(-1-3*a)%57]
 if gcd(ex[2],57)!=1:continue
 hol={k for k in units if sum((-k*x)%57 for x in ex)//57-1==1}
 assert len(hol)==18
 dims={j:sum(k in hol for k in units if k%19==j)for j in range(1,19)}
 matches=[g for g in range(1,19)if all(dims[j]>=int((g*j)%19 in target)for j in range(1,19))]
 induced=all(x in[0,2]for x in dims.values())
 prs.append({'a':a,'exponents57':ex,'primitive_CM_type57':sorted(hol),'restricted_Hodge_multiplicities19':dims,'target_type_inclusions_by_signature':matches,'induced_from19_type':induced,'warning':'A signature inclusion is only a candidate, not a Hom map; CM-type Galois orbit must be checked.'})
 # Full CM simple factors: stabilizer of hol type, induced field degree and exact Hom test via embeddings.
# Hom from A_target toPrym exists only if primitive57 type is pullback of target along19 (rank2 module over19).
for row in prs:
 row['actual_target_factor_matches']=[g for g in range(1,19)if all((k in row['primitive_CM_type57'])==((g*(k%19))%19 in target)for k in units)]
 assert not row['actual_target_factor_matches']
out={'schema':'Theory400ChangedCMFamilies-v1','CM15':{'changed_surface':'Smooth general total fibre of C15^4→E3² with coefficient matrix[[1,1,1,1],[1,2,3,4]], using actual degree5 quotient maps. Total fibre class; individual connected components not automatically identified.','rows':rows,'scope':'All product-curve fibre totalclasses cut by constraints through E3; not all nondivisorial surfaces or arbitrary correspondence maps.'},'CM19_CM57_Prym':{'curve':'y^57=X(X−1)^(3a); genus27, order3 quotient genus9, primitive57 Prym dimension18','count':len(prs),'rows':prs,'exact_exclusion':'All17 primitive57 CM factors lack the prescribed CM19 factor under every Galois relabeling. The order19 quotient is a three-branch CM19 curve, whose original exact type exclusion is inherited; not counted again.','residual':'New donor without this three-branchCM57 symmetry, or direct CH2 cycle with original sixsupports.'},'automatic_promotions':0}
(P/'changed-cm-families-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS CM15 arbitrarynE3constraint matching; changedCM57 Prym',len(prs),'; signature candidates',[(r['a'],r['target_type_inclusions_by_signature'])for r in prs if r['target_type_inclusions_by_signature']])
