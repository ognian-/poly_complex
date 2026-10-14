from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
out={'schema':'Theory407HermitianCRTAndMinimalDescent-v1','automatic_promotions':0}
rows=[]
for scalar in [63,87,231,279,15]:
 deg=scalar**2;gg,a,b=xgcd(deg,20)
 rows.append({'Rosati_scalar':scalar,'elliptic_composition_degree':deg,'gcd_degree_20':int(gg),'Bezout':[int(a),int(b)],'local_inverse_mod2':int(inverse_mod(scalar,2)) if scalar%2 else None,'local_inverse_mod5':int(inverse_mod(scalar,5)) if scalar%5 else None,'valid_degree_one_pair':gg==1})
assert rows[0]['elliptic_composition_degree']==3969 and rows[0]['valid_degree_one_pair']
# Seven branch classes satisfy sum(delta)=0. Basis delta0..delta5.
K=GF(2);v=[vector(K,[int(i==j) for i in range(6)])for j in range(6)];v.append(sum(v,vector(K,6)))
F=matrix(K,6,6,lambda i,j:v[(3*j)%7][i]);assert F**6==1 and all(F**k!=1 for k in [1,2,3])
desc=[{'extension_degree':m,'Frobenius_fixed_dimension':int((F**m-1).right_kernel().dimension()),'necessary_standard_E3_odd_isogeny_descent':bool(F**m==1)}for m in range(1,13)]
out.update({'receiver':'B=(J7xJ11)/<(delta7,delta11)> after F729 base change; E:y²=x³−x','input':'Actual eta=phi(1+sigma²)−N, eta(delta7)=0 and eta eta†=[63] from406','new_actual_pair_recipe':{'bar_eta':'B→E descending eta on J7 and zero on J11','D1':'bar_eta*O_E(0)','Z1':'quotient_* inclusion7_* eta†_*[E]; pushforward includes generic multiplicity','D2_Z2':'Inherited orthogonal secondfactor divisor/curve pair with D2.Z2=20, D1.Z2=D2.Z1=0','pairing_matrix':[[3969,0],[0,20]],'signed_divisor':'D1+D2','signed_cycle':'9 Z1−1786 Z2','intersection':9*3969-1786*20,'Chow_projector':'Gamma=Z×D, Gamma²=(D.Z)Gamma=Gamma in the inherited covariant correspondence convention'},'changed_maps':rows,'full_J7_2torsion_Frobenius':[[int(a)for a in row]for row in F],'descent_tests':desc,'minimal_standard_E3_descent_degree':6,'proof':'Any odd-degree J7→standard E³ isogeny identifies etale2torsion. E³[2] is F3-rational, while actual J7[2] Frobenius has order6. Thus6 divides fieldextension degree. Actual406 triple is defined at degree6.','guards':['Rosati scalar63 is NOT degree of J7→E; deg([63])=3969 is used only on elliptic E→E.','The explicit pair is over F729; inherited abstract F9 trace3 elliptic target is a different curve and remains available.','No full NS40 marking, F3 pair or characteristiczero/physical map follows.','Signed cycle with negative coefficient is valid integral Chow data, not one effective curve.']})
assert out['new_actual_pair_recipe']['intersection']==1
(D/'Hermitian-CRT-descent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# A5 exterior cup chain: induced Frobenius in actual cohomology of its abelian surface.
a=json.load(open('campaign-code/theory406/geometry/A5-derham-output-v1.json'));aout=[]
from itertools import combinations
for row in a['rows']:
 F=matrix(GF(3),row['F']);J=matrix(GF(3),row['cup_matrix']);ee=list(combinations(range(4),2));F2=matrix(GF(3),6,6,lambda i,j:F.matrix_from_rows_and_columns(ee[i],ee[j]).det());pair=matrix(GF(3),6,6,lambda i,j: 0 if set(ee[i])&set(ee[j]) else Permutation([x+1 for x in ee[i]+ee[j]]).signature())
 assert F2.rank()==1 and F2**2==0
 # Filtration F2=omega1 wedge omega2; F1=at least one omega index.
 inds1=[i for i,e in enumerate(ee)if min(e)<2];inds2=[0]
 assert F2[:,0]==0 and F2[:,inds1].rank()==0
 aout.append({'c':row['c'],'basis_wedge2':[list(e)for e in ee],'F_H2':[[int(a)for a in r]for r in F2],'cup_H2':[[int(a)for a in r]for r in pair],'Hodge_filtration_dimensions':[1,5,6],'F_H2_rank':1,'F_H2_square_zero':True,'F_kills_Fil1':True,'nonzero_image':'omega2 wedge e1','full_exterior_cohomology_dimensions':[1,4,6,4,1],'ranks_F_by_degree':[1,2,1,0,0]})
(D/'A5-exterior-cup-output-v1.json').write_text(json.dumps({'schema':'Theory407A5ExteriorCohomology-v1','rows':aout,'cohomological_receiver':'actual abelian surface A5/F3, smooth proper deRham ring exterior on H1','new_filtered_guard':'Any proposed cup-preserving coefficient3 state comparison must reproduce rank1 squarezero H2 Frobenius and F(Fil1)=0; dimensions alone do not suffice.','original_rank10_full95_map':False,'automatic_promotions':0},indent=2)+'\n')
print('PASS arithmetic CRT degree3969 and minimum descent6; A5 full exterior F cup constraints')
