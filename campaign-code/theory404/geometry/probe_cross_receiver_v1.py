from sage.all import *
import json,pathlib,itertools
P=pathlib.Path(__file__).parent
# Original CM11 order11 invariant intermediate-Jacobian character block.
rows=[]
for k in [1,3,5,7,9]:
 supports=[list(s)for s in itertools.combinations(range(1,11),k)if sum(s)%11==0]
 rows.append({'exterior_degree':k,'invariant_rank':len(supports),'supports':supports})
assert rows[0]['invariant_rank']==0 and rows[3]['invariant_rank']>0
# Actual C11 Weilpolynomial against originalcompactWork2 multiplication3 onH1.
R=PolynomialRing(QQ,'T');T=R.gen();f=T**10+24*T**5+243
res=int(f(3));assert res!=0
# C11 formalPicard displayhigheriterates retain actual slope-orderinformation.
weights=list(range(1,11));F=matrix(ZZ,10,10,0)
for j,k in enumerate(weights):F[weights.index(3*k%11),j]=3**int(k<=5)
profiles=[]
for n in [2,3,5]:
 S=(F**n).smith_form()[0];vals=[valuation(abs(x),3)for x in S.diagonal()];profiles.append({'F_power':n,'elementary_divisor_3_valuations':list(map(int,vals))})
assert profiles[-1]['elementary_divisor_3_valuations']==[1]*5+[4]*5
# New W3 source is torsion, whileC11crystal isfree: no nonzero Z3linear mapW3Omega1->M_C11.
witt=json.load(open('campaign-code/theory404/integral-history/witt-length3-v1.json'))
# CM15 degeneracyconstruction on actualJ: anybundleobtainedfromolddivisorlinebundles hasSchurclassesindivisoralgebra.
cm=json.load(open('campaign-code/theory371/geometry/CM15-complete-exceptional-lattice-v1.json'));supports=[s for o in cm['exceptional_support_orbits']for s in o['supports']]
assert len(supports)==12
cmrows=[{'support':s,'opposite_pairs':[[a,15-a]for a in s if 15-a in s],'divisor_Schur_cup':0}for s in supports];assert all(not r['opposite_pairs']for r in cmrows)
# Hermitian2-map generated lattice: all possible denominator2 cosets andintegralquadraticforms.
G=matrix(ZZ,[[36,-6],[-6,60]]);half=[]
for v in itertools.product([0,1],repeat=2):
 if not any(v):continue
 x=vector(QQ,v)/2;pair=G*x;q=x*G*x
 half.append({'coset':list(v),'dual_pair_integral':all(z in ZZ for z in pair),'norm':str(q),'norm_integral':q in ZZ,'norm_odd':q in ZZ and int(q)%2==1})
# Allthreehalves pairingintegral,norm9,15,21: lattice alone permits odd norms, soactualmorphismsaturationisessential.
assert all(r['norm_integral']and r['norm_odd']for r in half)
out={'schema':'Theory404GeometryChangedCrossReceiverProbes-v1','status':'PASS','CM11_torsion_detector':{'new_test':'Applytheta-Albanesetoactual4torsionnormD,thencomputefirstnontrivialorder11invariantoddtarget','theta_Albanese_result':0,'proof':'D iszeta-invariantand4torsion; choosezeta-invariantcanonicalTheta. ItsAlbimageiskilledby4andzeta-1,whosecyclotomicnormis11,sozero. ThisdoesnotproveDzero.','odd_exterior_invariants':rows,'remaining':'Anactual integral2primaryhigherAbel-JacobiorChowtorsiondetector,notnumericalorordinaryAlbanese.'},'physical_C11_Work2':{'receiver':'DeclaredoriginalcompactT4 power3actiononH1 is3I4; actualC11F haspolynomialT10+24T5+243','resultant_f_at3':res,'F_equivariant_H1_map':0,'qualification':'Exactobstructiontothisdeclaredpower-mapFadapter; topologicalmultiplication3isnotautomaticallyarithmeticFrobenius. Unrestrictedcochainmapremainspossiblebutdoesnotprovidecrystallinecompatibility.'},'C11_higher_fibre':{'unit_equivalent_power_profiles':profiles,'unit_equivalent_not_exact_gauge':True,'new_W3_receiver':'ordinaryW3Omega1(F3[e]/e10) nineformsZ27+Z9²+Z3⁶','map_to_free_C11_crystal':'EveryZ3-linearmapfromthisfinite3torsionmoduletofreeM_C11iszero. Reverse/reduced/derivedmapsrequireexplicitchoice; matchingfiniteorderdoesnotgiveaWittbridge.'},'CM15_Schur_surface_guard':{'source':'Thom-Porteous/SchurpolynomialmechanismonactualJ(C15)','receiver':'Expectedcodimension5degeneracylocibuiltfromsums/extensionsofactualdivisorlinebundles; classisdivisoralgebra','support_checks':cmrows,'exceptional_nonzero_producer':False,'new_missing_producer':'BundlewithanactualnondivisorialChernclassorcorrespondenceoutsideoldtautologicalK-subcategory; codimension2Hodgewitnessaloneisnotthatbundle.'},'Hermitian_possible_2_saturation':{'Gram':[[int(x)for x in r]for r in G.rows()],'half_cosets':half,'geometry_claim':False,'new_test':'ForactualmapM, decideM|J_source[2]=0toconstructM/2through[2]; similarlyNandM+N. Oddnormpossibilityislattice-admissiblebutneedsactualtorsionmap.'},'automatic_promotions':0}
(P/'cross-receiver-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS newCM11detector,target,CM15Schurguard,Hermitianhalfcosets')
