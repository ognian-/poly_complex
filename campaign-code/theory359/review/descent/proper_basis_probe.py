"""Bounded native-ingress attack with changed, proper actual-plane sublattices."""
from pathlib import Path
from copy import deepcopy
import json
from sage.all import matrix, ZZ, QQ, identity_matrix
from theory359_hermitian_descent import hermitian_galois_norm
D=Path(__file__).resolve().parent
C=D.parent.parent/'corpus'
x=json.loads((C/'hermitian-fourfold.json').read_text())
c=json.loads((C/'hermitian-all-plane-coordinates.json').read_text())
review=json.loads((D/'independent-receipt.json').read_text())
A=matrix(ZZ,review['independent_operator'])
I=identity_matrix(QQ,23)
tested=0;stable=None;unstable=None
for j,row in enumerate(c['coordinates']):
    v=[QQ(a)/b for a,b in row]
    for i in range(23):
        if abs(v[i])<2:
            continue
        R=matrix(QQ,I)
        R.set_column(i,v)
        B=R.inverse()*A*R
        integral=all(z.denominator()==1 for z in B.list())
        tested+=1
        p={'schema':'ActualHermitianGaloisNormInput359','automatic_promotions':0,
           'field':'F2[a]/(a^2+a+1)','receiver':'sum Z_i^3=0 in P5 over F4',
           'coefficient_galois':'coefficient a->a^2',
           'planes':[deepcopy(x['literal_planes'][k]) for k in x['chosen_gram_indices']],
           'class_coordinates':[1]+[0]*22}
        p['planes'][i]=deepcopy(x['literal_planes'][j])
        if integral and stable is None:
            out=hermitian_galois_norm(p)
            assert matrix(ZZ,out['coefficient_galois_operator'])==matrix(ZZ,B)
            assert out['basis_gram_determinant']==4*int(R.det())**2
            assert out['full_numerical_saturation_claimed'] is False
            assert out['all_invariant_classes_F2_realization_claimed'] is False
            stable={'replaced_basis_position':i,'new_plane_census_index':j,
                    'index_in_full_plane_lattice':abs(int(R.det())),
                    'native_accepted_proper_stable_basis':True,
                    'new_gram_determinant':out['basis_gram_determinant'],
                    'norm_relative_order':out['fixed_mod_norm_order'],
                    'norm_relative_smith':out['fixed_mod_norm_smith'],
                    'difference_relative_order':out['anti_mod_difference_order'],
                    'difference_relative_smith':out['anti_mod_difference_smith'],
                    'fixed_anti_direct_glue_index':out['fixed_anti_direct_sum_index'],
                    'full_lattice_realization_and_saturation_flags_false':True}
        elif not integral and unstable is None:
            try:hermitian_galois_norm(p)
            except ValueError as exc:
                assert 'integrally Galois stable' in str(exc)
                unstable={'replaced_basis_position':i,'new_plane_census_index':j,
                          'index_in_full_plane_lattice':abs(int(R.det())),
                          'native_rejected_nonstable_actual_basis':True}
            else:raise AssertionError('Nonstable actual basis accepted')
        if (stable is not None and unstable is not None) or tested==256:
            break
    if (stable is not None and unstable is not None) or tested==256:
        break
out={'schema':'Theory359BoundedActualProperBasisReview-v1','automatic_promotions':0,
     'candidate_limit':256,'tested_one_plane_replacements':tested,
     'proper_stable_basis_control':stable,'proper_nonstable_basis_control':unstable,
     'search_order':'census index then retained basis position; abs replacement coordinate>=2',
     'nonclaims':['No classification of proper Galois stable plane sublattices',
                  'No automatic promotion from candidate search'],
     'reopening_condition':'Change visible actual-plane generator family or allow multi-plane replacement'}
(D/'proper-basis-receipt.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out))
