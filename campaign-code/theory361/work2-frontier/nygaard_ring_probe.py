"""Limited actual filtered ring comparison; not a prism or higher-chain map."""
from pathlib import Path
from itertools import product
import json
from heisenberg_probe import mul,basis
OUT=Path(__file__).resolve().parent
def main():
    groups=list(product(range(-2,3),repeat=3));checks=0
    for m in range(1,9):
        modulus=2**m
        def chi(g):return pow(3,g[0],modulus)*pow(5,g[1],modulus)%modulus
        for g,h in product(groups,repeat=2):
            if chi(mul(g,h))!=chi(g)*chi(h)%modulus:raise ArithmeticError('actual integral2adic unitcharacter')
            checks+=1
    grades=[]
    for n in range(9):
        rows=[]
        for i,j,k in basis(n):
            if i+j+2*k!=n:continue
            value=0 if k else 2**i*4**j
            if value%2**n:raise ArithmeticError('PBWaugmentation mapsintoactualNygaardstage')
            divided=value//2**n
            rows.append(dict(PBW=[i,j,k],ring_image=value,divided_Frobenius_mod2=divided%2))
        nonzero=[r['PBW'] for r in rows if r['divided_Frobenius_mod2']]
        if nonzero!=[[n,0,0]]:raise ArithmeticError('oneandonlysurvivingNygaardgradedproducer')
        grades.append(dict(degree=n,actual_target_stage='2^'+str(n)+'Z_2',graded_target='F2',PBW_images=rows,surviving_PBW_direction=nonzero))
    r=dict(schema='Theory361HeisenbergActualNygaardRingComparison-v1',automatic_promotions=0,target_input='root-adjudicated actualcrystallinepoint(A,I)=(Z2,(2)), Frobeniusidentity, N>=n=2^nA',source='actual integralHeis group ring with originallowercentralHseries andA=Delta',ordinary_filtered_ring_map='x->3,y->5,z->1; (a,b,c)->3^a*5^b inZ2^units',coefficient_map='naturalZ->Z2',all_degree_filtered_proof='augmentationgenerators allmapinto2A, henceDelta^n mapsinto2^nA; PBW Y^j X^i Z^k maps4^j2^i for k=0, and0 for k>0',grades=grades,exact_finite_unit_character_checks=checks,finite_moduli=list(range(1,9)),phi1_image='X->generatorF2,Y->0',phi2_image='primitiveZcommutator mapszero',whole_grade_image='X^n supplies everytargetgradedF2; this isdistinctfromimageofphi_n',derived_point_cofiber='cancompose degreezero ringmapwithA->A/(2^(sr)); inherited derivedreduction keepsH^-1 andH0',delta_or_prism_morphism=False,higher_bar_or_prismatic_complex_map=False,filtered_equivalence=False,missing_native_comparison='ordinaryfilteredring map doesnotprovide Frobenius-semilinearbar/derivedNygaarddiagram; old originalWork2commutatordisk stillfailsinHeis beforeabelianization')
    (OUT/'heisenberg-actual-nygaard-ring-comparison.json').write_text(json.dumps(r,indent=2)+'\n');print('actualNygaardfilteredringcheck',checks,'unitproducts; PBWgrades0..8')
if __name__=='__main__':main()
