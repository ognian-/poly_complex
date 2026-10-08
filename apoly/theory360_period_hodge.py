"""Literal triple-commutator cycles on the marked Fermat open threefold.

Finite exact checks and root circuits accompany a separate analytic/linking
proof. No original C4, integral saturation, MHS split or Hodge target cast.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial,lcm
import theory348_integral as native
import theory359_periods as prior
from theory359_periods_checked import rational
SCHEMA='Theory360ActualTriplePochhammerInput-v1'
INPUT_SORT='ActualTriplePochhammerInput360'
OUTPUT_SORT='ActualTriplePochhammerConstruction360'
BASE_COEFFICIENTS=(((0,0,0,0),1),((0,0,1,1),-1),((0,1,1,1),-1),((0,1,2,2),1))

def operand_guard(permutation,sheets):
    prior.permutation_guard(permutation)
    if type(sheets)is not tuple or len(sheets)!=4 or any(type(x)is not int or not 0<=x<3 for x in sheets):
        raise ValueError('four literal deck sheets0..2')

def attachment_coefficients(permutation=(0,1,2,3,4),sheets=(0,0,0,0)):
    operand_guard(permutation,sheets);d={}
    for v,c in BASE_COEFFICIENTS:
        k=prior.transform_origin(tuple((v[j]+sheets[j])%3 for j in range(4)),permutation)
        d[k]=d.get(k,0)+c*prior.permutation_sign(permutation)
    return {v:c for v,c in d.items()if c}

def native_chain(permutation=(0,1,2,3,4),sheets=(0,0,0,0)):
    c=native.add(*[(prior.formal_attachment(v),k)for v,k in attachment_coefficients(permutation,sheets).items()])
    if native.boundary(3,c):raise AssertionError('actual retained native chain must close')
    return c

@lru_cache(None)
def field():
    from sage.all import CyclotomicField
    return CyclotomicField(3)

def monomial_multiply(x,y):return(x[0]*y[0],x[1]+y[1],x[2]+y[2])
def gamma_third(n):
    """Gamma(n/3) as a monomial; None denotes a nonpositive integer pole."""
    K=field();q,r=divmod(n,3)
    if not r:return None if q<=0 else(K(factorial(q-1)),0,0)
    c=K(1)
    if q>=0:
        for j in range(q):c*=K(r)/3+j
    else:
        for j in range(q,0):c/=K(r)/3+j
    return(c,int(r==1),int(r==2))
def monodromy_gamma(n):
    """Entire J(n/3), retaining logarithmic/higher-pole residue limits."""
    K=field();z=K.gen()
    if n%3:return monomial_multiply((z**n-1,0,0),gamma_third(n))
    q=n//3
    if q>0:return(K(0),0,0)
    return((z-z**2)*K((-1)**(-q))/factorial(-q),1,1)
def pochhammer_beta(a,b):
    den=gamma_third(a+b);K=field()
    if den is None:return(K(0),0,0)
    out=monomial_multiply((-K(1),0,0),monomial_multiply(monodromy_gamma(a),monodromy_gamma(b)))
    return monomial_multiply(out,(1/den[0],-den[1],-den[2]))
def residue_period(exponents,permutation=(0,1,2,3,4),sheets=(0,0,0,0)):
    operand_guard(permutation,sheets)
    if type(exponents)is not tuple or len(exponents)!=5 or any(type(x)is not int or abs(x)>24 for x in exponents)or sum(exponents)!=3:
        raise ValueError('five bounded literal homogeneous residue exponents summing3')
    a=tuple(exponents[i]for i in permutation);K=field();z=K.gen();eta=-z**2
    m=monomial_multiply(pochhammer_beta(a[1],sum(a[2:])),pochhammer_beta(a[2],sum(a[3:])))
    m=monomial_multiply(m,pochhammer_beta(a[3],a[4]))
    return monomial_multiply((-K(prior.permutation_sign(permutation))*eta**sum(a[1:])*z**sum(a[i+1]*sheets[i]for i in range(4))/81,0,0),m)
def period_json(m):
    return dict(coefficient_basis_Q_zeta3=[str(m[0][i])for i in range(2)],Gamma_one_third_power=m[1]if m[0]else 0,Gamma_two_thirds_power=m[2]if m[0]else 0,zero=m[0]==0)
def all_residue_periods(permutation,sheets):
    return [dict(affine_character=list(a),homogeneous_exponents=list((3-sum(a),)+a),period=period_json(residue_period((3-sum(a),)+a,permutation,sheets)))for a in product(range(3),repeat=4)if any(a)]

def receive_packet(p):
    fields={'schema','permutation','sheets','branch','orientation','sample','automatic_promotions','source_card_cast','original_C4_added'}
    if type(p)is not dict or set(p)!=fields or p['schema']!=SCHEMA:raise ValueError('literal triple-commutator operand fields required')
    if type(p['automatic_promotions'])is not int or p['automatic_promotions']!=0 or p['source_card_cast']is not False or type(p['original_C4_added'])is not int or p['original_C4_added']!=0:raise ValueError('strict source, promotion and completion guards')
    if p['branch']!='positive-sector-cube-root'or p['orientation']!='three-positive-A-B-A-inverse-B-inverse-loops':raise ValueError('actual retained branch/orientation required')
    if type(p['permutation'])is not list or type(p['sheets'])is not list:raise ValueError('literal permutation and sheet arrays')
    permutation,sheets=tuple(p['permutation']),tuple(p['sheets']);operand_guard(permutation,sheets)
    s=p['sample']
    if type(s)is not dict or set(s)!={'segments','parameters'}or type(s['segments'])is not list or len(s['segments'])!=3 or any(type(i)is not int or not 0<=i<4 for i in s['segments'])or type(s['parameters'])is not list or len(s['parameters'])!=3:raise ValueError('three literal meridian samples required')
    ts=tuple(rational(t)for t in s['parameters'])
    if any(not 0<=t<=1 for t in ts):raise ValueError('three parameters in[0,1]')
    N=lcm(6,*(3*t.denominator for t in ts))
    from sage.all import CyclotomicField,euler_phi
    if N>360 or euler_phi(N)>96:raise ValueError('cyclotomic conductor360 and degree96 budgets')
    K=CyclotomicField(N);z=K.gen();ac=[];bc=[];pairs=[]
    for seg,t in zip(s['segments'],ts):
        tau=t if seg<2 else 1-t;e=z**int(N*tau)
        a3=e/2 if seg in(0,2)else 1-e/2;b3=1-a3
        assert a3 and b3 and a3+b3==1
        ac.append(a3);bc.append(b3)
        pairs.append(dict(segment=seg,tau=str(tau),a_cube=str(a3),b_cube=str(b3),positive_c_cube='1/2',positive_sector_h_cube=str(2-e),running_root='zeta_N^'+str(int(N*tau/3)),a_factor='running'if seg in(0,2)else'positive_h',b_factor='positive_h'if seg in(0,2)else'running',a_zeta3_exponent=1 if seg==1 else 0,b_zeta3_exponent=1 if seg==2 else 0))
    cubes=[K(1),-ac[0],-bc[0]*ac[1],-bc[0]*bc[1]*ac[2],-bc[0]*bc[1]*bc[2]]
    assert sum(cubes)==0 and all(cubes)
    projective=[K(0)]*5
    for i,c in enumerate(cubes):projective[permutation[i]]=c
    affine=[c/projective[0]for c in projective[1:]]
    assert 1+sum(affine)==0 and all(affine)
    chain=native_chain(permutation,sheets);coords=native.top_coordinates(chain)
    return dict(accepted=True,input_sort=INPUT_SORT,output_sort=OUTPUT_SORT,automatic_promotions=0,source_card_cast=False,analysis=dict(permutation=list(permutation),sheets=list(sheets),branch=p['branch'],orientation=p['orientation'],sample_exact_cube_root_circuit=dict(cyclotomic_conductor=N,cyclotomic_degree=int(K.degree()),root_pairs=pairs,canonical_coordinates=['1','eta*a1','eta*b1*a2','eta*b1*b2*a3','eta*b1*b2*b3'],canonical_deck_exponents=list(sheets),projective_placement=list(permutation),affine_cubes=[str(c)for c in affine],expanded_minimal_polynomials_computed=False),actual_equation_exact_zero=True,all_coordinates_nonzero=True,all_loop_seams_closed_by_written_formula=True,native_chain={str(i):c for i,c in chain.items()},native_chain_boundary={},native_top_coordinates=[dict(label=[kind,list(i)if type(i)is tuple else i],coefficient=c)for(kind,i),c in coords.items()],regular_residue_form_periods=all_residue_periods(permutation,sheets),global_family_rational_rank=84,global_family_integral_index_with_inherited_cycles=729,original_C4_added=0,full_integral_basis=False,full_integral_MHS_split=False,marked_KS_target_map=False),authority='advisory actual64piece closed contour, exact cube circuit and native marking with separate written phase/Beta derivation; root adjudication required')
