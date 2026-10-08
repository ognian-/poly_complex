"""Strict ingress hostile checks and retained-basis covariance."""
from pathlib import Path
from copy import deepcopy
import json
import hashlib
from sage.all import matrix, ZZ
from theory359_hermitian_descent import hermitian_galois_norm

D=Path(__file__).resolve().parent
x=json.loads((D.parent/'corpus/hermitian-fourfold.json').read_text())
receipt=json.loads((D/'exact-receipt.json').read_text())
planes=[x['literal_planes'][i]for i in x['chosen_gram_indices']]
p=dict(schema='ActualHermitianGaloisNormInput359',automatic_promotions=0,
       field='F2[a]/(a^2+a+1)',receiver='sum Z_i^3=0 in P5 over F4',
       coefficient_galois='coefficient a->a^2',planes=planes,
       class_coordinates=[0,1]+[0]*21)
out=hermitian_galois_norm(p)
assert out['coefficient_galois_operator']==receipt['integral_operator_columns_are_conjugate_chosen_classes']
assert out['norm_class_coordinates']==[0,1,1]+[0]*20
assert out['difference_class_coordinates']==[0,1,-1]+[0]*20
assert out['hostile_half_split']['nonintegral_pairing']==[1,2]
assert out['hostile_half_split']['excluded_from_every_integral_overlattice_containing_basis']
assert out['retained_basis_planes']==p['planes']
assert out['actual_cycle_trace_terms'][0]['plane']==planes[1]
assert out['actual_cycle_trace_terms'][0]['conjugate_plane']==planes[2]

fixed=deepcopy(p);fixed['class_coordinates']=[1]+[0]*22
fixedout=hermitian_galois_norm(fixed)
assert fixedout['norm_class_coordinates']==[2]+[0]*22
assert fixedout['difference_class_coordinates']==[0]*23

signed=deepcopy(p);signed['class_coordinates']=[2,-3,4]+[0]*20
signedout=hermitian_galois_norm(signed)
assert signedout['norm_class_coordinates']==[4,1,1]+[0]*20
assert signedout['input_class_degree']==3 and signedout['norm_class_degree']==6

# A supplied reordered marking is retained, rather than silently canonicalized.
perm=[2,1,0]+list(range(3,23))
reordered=deepcopy(p)
reordered['planes']=[planes[i]for i in perm]
reordered['class_coordinates']=[p['class_coordinates'][i]for i in perm]
ro=hermitian_galois_norm(reordered)
A=matrix(ZZ,out['coefficient_galois_operator'])
assert ro['coefficient_galois_operator']==[[int(A[i,j])for j in perm]for i in perm]
assert ro['retained_basis_planes']==reordered['planes']
assert ro['norm_class_coordinates']==[out['norm_class_coordinates'][i]for i in perm]

mutations={
 'boolean_zero_promotion':lambda q:q.update(automatic_promotions=False),
 'nonzero_promotion':lambda q:q.update(automatic_promotions=1),
 'boolean_coordinate':lambda q:q['class_coordinates'].__setitem__(0,True),
 'rational_half_coordinate':lambda q:q['class_coordinates'].__setitem__(1,'1/2'),
 'silent_extra_cast':lambda q:q.update(output_sort='HodgeNativeDischarge'),
 'absolute_Frobenius_conflation':lambda q:q.update(coefficient_galois='absolute Frobenius'),
 'wrong_field':lambda q:q.update(field='Q'),
 'duplicate_dependent_plane':lambda q:q['planes'].__setitem__(1,deepcopy(q['planes'][0])),
 'boolean_field_entry':lambda q:q['planes'][0][0].__setitem__(0,True),
 'coordinate_budget':lambda q:q['class_coordinates'].__setitem__(0,10**6+1),
}
rejects={}
for name,change in mutations.items():
 q=deepcopy(p);change(q)
 try:hermitian_galois_norm(q)
 except ValueError as e:rejects[name]=str(e)
 else:raise AssertionError(name+' accepted')
(D/'native-input.json').write_text(json.dumps(p,indent=2,sort_keys=True)+'\n')
(D/'native-output.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
(D/'native-check-receipt.json').write_text(json.dumps(dict(
 schema='Theory359ActualHermitianGaloisNormNativeCheck-v1',automatic_promotions=0,
 exact_operator_matches_complete_census=True,retained_basis_reorder_covariance=True,
 fixed_plane_trace_multiplicity_two=True,signed_cycle_trace_checked=True,
 nonintegral_half_norm_excluded_from_every_integral_overlattice=True,
 hostile_rejections=rejects,
 module_sha256=hashlib.sha256((D.parents[2]/'apoly/theory359_hermitian_descent.py').read_bytes()).hexdigest(),
 mathematical_authority='standalone exact construction; root registry integration is separate'),indent=2,sort_keys=True)+'\n')
print('Matched exact census operator; retained basis covariance; fixed/signed cycle traces; ten hostile rejections.')
