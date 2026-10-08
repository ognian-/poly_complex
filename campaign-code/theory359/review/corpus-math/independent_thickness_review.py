"""Receiver-local root API review from independently established Gram data."""
from pathlib import Path
from copy import deepcopy
from itertools import product
from fractions import Fraction as Q
from math import isqrt
import json, hashlib
from sage.all import matrix, vector, GF, ZZ, QQ, PolynomialRing
from theory359_field_measure import hermitian, milnor, cube_prior

D=Path(__file__).resolve().parent
C=D.parent.parent/'corpus'
root=Path(__file__).resolve().parents[4]
source=json.loads((C/'hermitian-fourfold.json').read_text())
G=matrix(ZZ,source['integral_intersection_gram'])
planes=[source['literal_planes'][i] for i in source['chosen_gram_indices']]
binary_kernel=matrix(GF(2),G).right_kernel().basis_matrix()
assert binary_kernel.nrows()==2
binary_vectors=[vector(ZZ,list(vector(GF(2),[a,b])*binary_kernel)) for a,b in product(range(2),repeat=2)]
base={'schema':'ActualHermitianFourfoldInput359','automatic_promotions':0,
      'field':'F2[a]/(a^2+a+1)','receiver':'sum Z_i^3=0 in P5 over F4',
      'planes':planes,'mode':'finite-thickness','thickness':1}
levels=[]
for m in range(1,9):
    p=deepcopy(base);p['thickness']=m
    out=hermitian(p)
    assert out['integral_intersection_gram']==source['integral_intersection_gram']
    U=matrix(ZZ,out['left_basis']);V=matrix(ZZ,out['right_basis'])
    diagonal=matrix.diagonal(ZZ,out['smith'])
    assert U*G*V==diagonal
    assert abs(U.det())==abs(V.det())==1
    expected={tuple(int(a)*2**(m-1) for a in v) for v in binary_vectors}
    actual={tuple(v) for v in out['kernel_vectors']}
    assert actual==expected and len(actual)==4
    assert all(all(a%(2**(m-1))==0 for a in v) for v in actual)
    assert all(all(z%(2**m)==0 for z in G*vector(ZZ,v)) for v in actual)
    assert out['cokernel_cardinality']==4 and out['declared_Z2_gram_kernel']==0
    assert out['infinite_prismatic_or_solid_bridge'] is False
    levels.append({'thickness':m,'modulus':2**m,'kernel_cardinality':4,
                   'matches_independent_scaled_binary_kernel':True,
                   'reduction_to_previous_kernel_is_zero':True,
                   'distinct_left_right_Smith_identity_verified':True})

milnor_base={'schema':'ActualInseparableMilnorInput359','automatic_promotions':0,
             'height':1,'coefficient_prime':5,'source_field':'F2(s,t)',
             'extension_field':'F2(s,u)','symbol':['s','t'],'residue_order':['t','s']}
primes=[ell for ell in range(3,98) if all(ell%d for d in range(2,isqrt(ell)+1))]
milnor_checks=[]
collision_cases=[]
for r,ell in product(range(1,9),primes):
    p=deepcopy(milnor_base);p.update(height=r,coefficient_prime=ell)
    out=milnor(p)
    q=2**r
    assert out['extension_degree']==q
    assert out['degree2_composite']==q*q%ell
    assert out['degree2_inverse']*q*q%ell==1
    assert out['wrong_reconstruction']==q%ell
    assert out['wrong_inverse_detected_on_this_symbol']==(q%ell!=1)
    assert out['iterated_tame_residue_mod_prime']==1
    assert out['source_algebraically_closed_reconstruction_theorem_imported'] is False
    if q%ell==1:
        collision_cases.append({'height':r,'prime':ell,'wrong_degree_one_inverse_is_undetected':True})
    milnor_checks.append({'height':r,'prime':ell,'correct':1,
                          'wrong':q%ell,'wrong_minus_identity_residue':(q-1)%ell})

# The rational pullback determinant can be proved before evaluating any point.
R=PolynomialRing(QQ,names=('x','y'));x,y=R.gens();K=R.fraction_field()
r2=K(x*x+y*y)/2
metric=matrix(K,[[QQ(1)/2+x*x/(4*(1-r2)),x*y/(4*(1-r2))],
                 [x*y/(4*(1-r2)),QQ(1)/2+y*y/(4*(1-r2))]])
assert metric.det()==1/(4*(1-r2))
cube_base={'schema':'ActualUpperSphereCubePriorInput359','automatic_promotions':0,
           'dimension':2,'scaled_chart_point':['0','0'],'level':0,
           'cell_indices':[0,0],'prior':'uniform direct upper graph chart cube'}
cube_points=[['0','0'],['1/4','-1/4'],['-1/2','-1/2'],['-1/2','0'],['1/3','-2/5']]
cube_checks=[]
for point,J in product(cube_points,[0,1,3,16]):
    cell=[int((Q(v)+Q(1,2))*2**J) for v in point]
    p=deepcopy(cube_base);p.update(scaled_chart_point=point,level=J,
                                  cell_indices=cell)
    out=cube_prior(p)
    a,b=map(Q,point);radius=(a*a+b*b)/2
    expected=[[Q(1,2)+a*a/(4*(1-radius)),a*b/(4*(1-radius))],
              [a*b/(4*(1-radius)),Q(1,2)+b*b/(4*(1-radius))]]
    assert out['full_chart_gram']==[[str(v) for v in row] for row in expected]
    assert Q(out['gram_determinant'])==Q(1,4)/(1-radius)
    assert Q(out['cell_mass'])==Q(1,2**(2*J))
    assert out['conditional_gaussian_kernel_supplied'] is False
    assert out['thorin_or_gamma_law_mass'] is False
    assert out['point_in_supplied_cell'] is True
    cube_checks.append({'point':point,'level':J,'exact_metric_det_mass_match':True})

rejections=[]
def reject(name,func,base,key,value):
    p=deepcopy(base);p[key]=value
    try:func(p)
    except (ValueError,TypeError):
        rejections.append(name)
    else:raise AssertionError('Expected guard rejection: '+name)
reject('nonliteral promotion bool',hermitian,base,'automatic_promotions',False)
reject('characteristic-zero Hermitian receiver',hermitian,base,'field','Q')
reject('thickness bool',hermitian,base,'thickness',True)
reject('out-of-bound thickness',hermitian,base,'thickness',9)
bad_planes=deepcopy(planes);bad_planes[0]=[[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,1,0,0,0]]
reject('actual nonisotropic plane',hermitian,base,'planes',bad_planes)
duplicate_planes=deepcopy(planes);duplicate_planes[1]=duplicate_planes[0]
reject('duplicate plane yields dependent Gram',hermitian,base,'planes',duplicate_planes)
reject('height bool',milnor,milnor_base,'height',True)
reject('characteristic-two coefficient prime',milnor,milnor_base,'coefficient_prime',2)
reject('composite coefficient',milnor,milnor_base,'coefficient_prime',9)
reject('wrong residue order',milnor,milnor_base,'residue_order',['s','t'])
reject('wrong constant-field receiver',milnor,milnor_base,'source_field','Q(s,t)')
reject('wrong cube dimension',cube_prior,cube_base,'dimension',3)
reject('noncanonical cube rational',cube_prior,cube_base,'scaled_chart_point',['0/1','0'])
reject('excluded upper cube boundary',cube_prior,cube_base,'scaled_chart_point',['1/2','0'])
reject('radial sphere projection prior',cube_prior,cube_base,'prior','radial projection')
reject('dyadic index bool',cube_prior,cube_base,'cell_indices',[False,0])
reject('out-of-bound dyadic level',cube_prior,cube_base,'level',17)
misplaced_cell_base=deepcopy(cube_base);misplaced_cell_base.update(level=2,cell_indices=[0,0])
reject('point outside requested half-open cell',cube_prior,misplaced_cell_base,'scaled_chart_point',['0','0'])

out={'schema':'Theory359IndependentRootThicknessFieldMeasureReview-v1',
     'automatic_promotions':0,
     'root_module_sha256':hashlib.sha256((root/'apoly/theory359_field_measure.py').read_bytes()).hexdigest(),
     'gram_source_sha256':hashlib.sha256((C/'hermitian-fourfold.json').read_bytes()).hexdigest(),
     'finite_Gram_kernel_levels':levels,
     'declared_Z2_Gram_kernel_zero_justification':'detG=4 is nonzero in Q2; Z2^23 embeds in Q2^23, so G is injective; equivalently every consecutive finite kernel transition is zero',
     'native_prismatic_map_produced':False,
     'milnor_height_prime_case_count':len(milnor_checks),
     'milnor_checks':milnor_checks,
     'wrong_degree_one_inverse_undetected_cases':collision_cases,
     'sphere_metric_determinant_symbolic_identity':True,
     'sphere_cube_checks':cube_checks,
     'sphere_prior_density_premise':'Uniform x-cube volume1; dS=(2sqrt(1-|x|^2/2))^-1 dx',
     'sphere_point_membership_in_requested_half_open_cell_verified':True,
     'strict_guard_rejections':rejections,
     'authority_fields_verified':'source-premised Betti; exact arithmetic; no integral saturation, characteristic-zero comparison, algebraically-closed reconstruction theorem, Gaussian conditional, or native benchmark output',
     'nonclaims':['No finite-to-prismatic bridge','No universal Milnor wrong-inverse detector for every height/prime','No law-cell or radial sphere projection cast']}
(D/'thickness-independent-receipt.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS eight thickness levels,',len(milnor_checks),'height/prime cases, 20 direct metric/cell cases,',len(rejections),'typed hostile guards')
