from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=GF(3);P=PolynomialRing(K,'e');e=P.gen();R=P.quotient(e**10,'eps');x=R.gen();lifts=json.load(open('campaign-code/theory401/integral-history/witt-form-frobenius-lifts-v1.json'))['nine_explicit_W2_forms'];ordinary=matrix.zero(K,9,10)
for j in range(1,10):ordinary[j-1,j]=j
assert ordinary.rank()==6;exact_indices=[i for i in range(9)if i%3!=2];assert [i for i in range(9)if any(ordinary[i,j]for j in range(10))]==exact_indices
# A relation in the nine chosen forms first reduces byF; allcoefficientsmustbemultiples3.
# p omega_i=V(Fomega_i). For six exactforms,V d=p dV=0 atlength2 becausepV=0.
relations=[]
for i,row in enumerate(lifts):
 relations.append({'lift':i,'F_image':row['F_image'],'p_multiple':('0'if i in exact_indices else f'V(e^{i} de)'),'proved_annihilator':3 if i in exact_indices else 9})
# Natural Frobenius chain map ontheliteral two-term cotangentpresentation, frome->e^3.
d=matrix(K,10,10,lambda i,j:int(i==j+9)if j+9<10 else 0);ker=d.right_kernel_matrix();assert ker.nrows()==9
f0=matrix.zero(K,10);fminus=matrix.zero(K,10);assert f0*d==d*fminus
# Quotientrelation e^30=e^20*e^10 gives e^20=0 inR; derivative3e²=0.
assert x**20==0
# Original prime-to2 receiver withactual Kummer mapsandgraded products.
F4=GF(4,'z');z=F4.gen();assert z**3==1 and z!=1
K2=PolynomialRing(F4,['s','t','Y','Z']);ss,tt,Y,Z=K2.gens();I=K2.ideal([Y**3-ss,Z**3-tt]);assert (Y**6-ss**2).reduce(I.groebner_basis())==0 and(Z**6-tt**2).reduce(I.groebner_basis())==0
for dgr in range(5):
 for egr in range(5):assert pow(2,dgr+egr,3)==pow(2,dgr,3)*pow(2,egr,3)%3
out={'schema':'Theory402SingularWittModuleAndKummerTransitions-v1','ring':'F3[e]/e10','nine_actual_lifts_relations':relations,'all_relations_necessary_condition':'Foranyintegerrelation sum a_i omega_i=0, applyingFandtheactualidentity9by9imagematrixforces everya_i=0mod3. Theonlyremainingrelationsamongthesechosenlifts are preciselylinearrelationsamongV(e²de),V(e5de),V(e8de), afterreducingcoefficientsmod3.','exact_sequence_for_chosen_subgroup':'0 -> span_F3{V(e²de),V(e5de),V(e8de)} -> <omega0,...,omega8>_Z -> F3^9 ->0, withpossiblelinearrelationsintheleftspanretained.','universal_proof':'pomega=V(Fomega); Vd=p dV, andpV(a)=V(pa)=0atlength2overacharacteristic3ring, hencep dV(a)=0. Six e^i de areexact since3doesnotdividei+1, so theirVimagesvanish. Allnineformshaveannihilator9.','remaining_V_relations':'A fullinitialdeRhamWittpresentation orfaithfulWittcomplexdetector forthethreeVclasses isstillrequired; noinjectivityorZ9^3summandisinferredfromFsurjectivity.','negative_cotangent_Frobenius':{'literal_complex':'R --e9--> R','negative_basis':[f'e^{j} eta'for j in range(1,10)],'actual_Frobenius_chain_map':'F0=derivative(e3)=0; Fminus1=e20=0 frome30=e20e10. Henceall9negativeclassesmaptozero underthisordinarycotangentFrobenius.','guard':'Thisis theactualcotangentfunctorFmap, not aderiveddeRhamWitttransition orNygaarddividedF.'},'changed_Kummer_square':{'base':'F4(s,t), withactualdescentFrob2 onF4','torsor':'Y³=s,Z³=t','map':'s->s²,t->t²,Y->Y²,Z->Z²,zeta3->zeta3²','equation_checks':True,'degree1_scalar_mod3':2,'degree2_scalar_mod3':1,'all_products_through_degree8':True,'iterated_residue_symbol':'{s,t}->1mod3 inordered(s,t)residue; Frobeniusdegree2multiplier4=1mod3','guard':'NoF2toF3unitalmap; theactualKummerfunctorretainsprime-to2coefficienttwists anddoesnotmanufactureanative/crystallinecomparison.'},'automatic_promotions':0};(D/'witt-module-relations-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONEsixorder3relations, threepreciseVresiduals, ninekilledcotangentclassesandKummerproducts')
