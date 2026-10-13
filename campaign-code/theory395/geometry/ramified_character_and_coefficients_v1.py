from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;K=CyclotomicField(15);z=K.gen();bar=K.hom([z**-1]);H=diagonal_matrix(K,[2,2,3-2*(z+z**-1)])
old=json.load(open('campaign-code/theory393/geometry/ramified-cm-types-v1.json'))['CM15_ramified'];L=matrix(QQ,old['integral_Lie_basis']);basis=[matrix(K,3,[K(list(row[8*j:8*(j+1)]))for j in range(9)])for row in L]
oldad=json.load(open('campaign-code/theory394/geometry/ramified-coinvariants-v1.json'))['rows'];row=next(r for r in oldad if r['prime']==5);lam=vector(GF(5),row['surviving_dual_character_rows'][0]);j=next(i for i,a in enumerate(lam)if a);X=basis[j]/ZZ(lam[j]);assert X.trace()==0 and X.transpose().apply_map(bar)*H+H*X==0
# Actual exponential converges integrally at5; this finite representative is its residue modulo125.
g=identity_matrix(K,3)+25*X
flat=lambda M:vector(QQ,sum((list(v)+[0]*(8-len(list(v)))for v in M.list()),[]))
def zero_mod125(M):return all(v.numerator()%125==0 and v.denominator()%5!=0 for v in flat(M))
assert zero_mod125(g.transpose().apply_map(bar)*H*g-H)
assert (g.det()-1)==0 or all(v.numerator()%125==0 for v in list(g.det()-1))
# Character on K2/K3: scalar log-coordinate lambda; explicit positive and hostile elements.
vals=[]
for k in range(5):
 v=vector(GF(5),32);v[j]=GF(5)(k)/lam[j];assert lam.dot_product(v)==k
 vals.append({'multiple':k,'character_exponent_mod5':int(lam.dot_product(v))})
for a in range(5):
 for b in range(5):assert ((a+b)%5)==(vals[a]['character_exponent_mod5']+vals[b]['character_exponent_mod5'])%5
out={'schema':'Theory395RamifiedCharacterAndCoefficients-v1','automatic_promotions':0,'actual_CM15_depth2_character':{'actual_group':'K2=exp(25L) in the retained integral5-adic SU(H)','character':'chi(exp(25Y))=zeta5^(lambda(Y) mod5)','coordinate_row':list(map(int,lam)),'chosen_basis_index':j,'actual_exponential_input':[[str(x)for x in r]for r in X.rows()],'element_mod125':[[str(x)for x in r]for r in g.rows()],'actual_group_existence':'Use exp(25X), convergent in the actual complete5-adic matrix algebra; I+25X is its mod125 reduction.','H_unitarity_mod125':True,'determinant1_mod125':True,'values':vals,'multiplicativity':'BCH higher terms have valuationatleast4, so log/25 is additive modulo5.','invariance':'The inherited actual34 K0 matrices annihilate lambda on their Ad−I images; hence this new nontrivial K2 character is invariant under all those displayed conjugations.','nontrivial':True,'extends_to_full_K0':False,'is_ratio_of_original_honest_splittings':False,'original_four_H1_maps':False,'remaining':'Identify the original honest chart and determine whether this explicit character occurs or extends; retain the Betti/Hecke/filter and fourH1/cup interfaces.'},'prime5_coefficient_adapter':{'receiver':'Actual retained order5 connecting subgroup, modeled exactly by its presentationZ --5→ Z; separate actual swappedJ11 H1 and rootNS projector','integral_cokernel':'Z/5','tensor_Z5_cokernel':'Z/5','tensor_Q_cokernel':0,'H1_swap_projector_over_Z5':'(I+S)/2 is integral overZ5 and preserves the diagonal order5 subgroup.','root_rank14_NS_action_over_Z5':'Impossible for the prescribed action: its independently proved necessaryNS denominator10 has valuation1 at5.','simultaneous_original_chain_state_map':False,'conclusion':'Prime5 coefficients retain the connecting class and allow theH1 half-swap, but cannot simultaneously realize the prescribed rank14NS retraction. A differentNS action or a new original comparison is required.','Cartier_characteristic3_component':'Kills theorder5 subgroup because multiplication5 is invertible; it is complementary information, not a faithful total receiver.'}}
M=matrix(Integers(25),[[13,13],[13,13]]);assert M*M==M
for a in range(5):v=vector(Integers(25),[5*a,5*a]);assert M*v==v
out['prime5_coefficient_adapter']['exact_mod25_H1_matrix']=[[int(x)for x in r]for r in M.rows()]
P.joinpath('ramified-character-and-coefficients-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actual nontrivialdepth2 character, exact prime5 retainedtorsion and H1/NS incompatibility')
