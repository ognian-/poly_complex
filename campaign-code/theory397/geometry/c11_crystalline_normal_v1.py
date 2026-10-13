from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;Q=Qp(3,35);s=Q(-11).sqrt();s=s if (s+4).valuation()>0 else -s
roots=[-12+3*s,-12-3*s];hi=next(x for x in roots if x.valuation()==4);lo=next(x for x in roots if x.valuation()==1)
assert (hi*lo-243).valuation()>=30
weights=list(range(1,11));J=matrix(ZZ,10,lambda i,j:(-2 if i<5 else 2)if i+j==9 else 0)
a={6:Q(1),7:Q(1),8:Q(-1),9:Q(-1),10:Q(-1)}
for w in range(1,6):
 mw=3*w%11;mmw=3*(11-w)%11
 a[w]=3*Q(J[w-1,10-w])/Q(J[mw-1,mmw-1])/a[11-w]
cyc=[1,3,9,5,4];raw=prod(a[w]for w in cyc);c=hi/raw
assert (c-1).valuation()>=1
# Correct a single unit edge, preserving every mod3 Cech coefficient and the cup.
a[9]*=c;a[2]/=c
F=matrix(Q,10,lambda i,j:a[j+1]if i+1==3*(j+1)%11 else 0)
V=3*F.inverse();assert min(x.valuation()for x in V.list()if x)>=0
assert min([x.valuation()for x in (F.transpose()*J*F-3*J).list()if x],default=100)>=30
poly=F.charpoly();expect=poly.parent().gen()**10+24*poly.parent().gen()**5+243
assert min([x.valuation()for x in (poly-expect).list()if x],default=100)>=28
old=json.load(open('campaign-code/theory396/geometry/c11-derham-v1.json'));oldF=matrix(GF(3),old['Frobenius_mod3']);order=list(range(5))+list(reversed(range(5,10)));FF=F.matrix_from_rows_and_columns(order,order)
assert matrix(GF(3),10,lambda i,j:GF(3)(FF[i,j].residue()))==oldF
out={'schema':'Theory397C11PolarizedCrystallineNormalForm-v1','automatic_promotions':0,'actual_receiver':'C11:y²=x11−1 overF3; completed10 Cechclasses and cup areinputs.','new_construction':'Exact algebraic3-adic monomial polarized F,V normal form compatible with the actual mod3 marking and complete Weil polynomial.','coefficient_extension':'W(F243) splits theorder11eigenlines; displayedcoefficientslieinQ3 andsemilinearityisWittFrobenius.','character_basis':'e_w weightw, w1..5=omega_(w−1), w6..10=eta_(11−w).','cycles':[[1,3,9,5,4],[2,6,7,10,8]],'cycle_F5_roots':['−12+3sqrt(−11)','−12−3sqrt(−11)'],'root_valuations':[4,1],'slopes':['4/5 multiplicity5','1/5 multiplicity5'],'unit_normalization':'Choosehi thevaluation4root, initialnonholomorphiccoefficientsa6=a7=1,a8=a9=a10=−1; setholomorphicpartnercoefficientsfroma_w*a_-w*J_(3w,-3w)=3J_(w,-w). Setc=hi/product_(w inorbit1)a_w, replacea9byc*a9anda2bya2/c. c≡1 mod3.','coefficients_mod3pow20':{str(w):int(a[w].lift())%(3**20)for w in weights},'cup_matrix_character_basis':[list(map(int,r))for r in J.rows()],'computed_precision':35,'comparison_precision_lower_bound':28,'FV_equals_3':True,'F_transpose_J_F_equals_3J':True,'same_actual_mod3_Cech_F':True,'actual_Weil_polynomial':'T10+24T5+243','honest_authority':'A polarized integral candidate normal form matching necessary invariants, not yet an actual Cech-to-Witt crystalline comparison. Equal characteristicpolynomial/mod3/cup doesnotaloneidentify a marked integralFcrystal.','missing_actual_operand':'Construct theintegral CM-eigenline basis and its Frobenius unit-cocycle comparison to theactualCech lift (includingTeichmullercharacters andWittsemilinearity), or computeF by crystalline/MonskyWashnitzer reduction inthatbasis.','hostiles':['Naive±1/±3 lift haswrongactualWeil polynomial, even thoughitpassesmod3 andFV=3.','ReplacingsemilinearF by aQ3matrix over arbitraryWitt coefficients loses theunramifiedbaseaction.','The suppliednormalform isnot aBetti/CM15 or original85markcomparison.'],'remaining':'Admit a genuinegeometricbasis comparison; theabstractnormalform doesnot close thecrystalline liftingpredicate.'}
P.joinpath('c11-crystalline-normal-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS changed polarized Witt normal candidate; actual Weil polynomial and mod3 F; geometric basis map pending')
