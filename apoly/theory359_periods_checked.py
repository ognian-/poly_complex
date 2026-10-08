"""Bounded exact root-circuit ingress for the reviewed actual elliptic tubes.

The original packet and producer stay frozen. A cube-factor check avoids
expanding a high-degree product into a QQbar compositum. Analytic branch,
marking and period arguments retain separate written authority.
"""
from fractions import Fraction as F
from math import lcm
import theory359_periods as old

def rational(v):
    if type(v)is not str or len(v)>64:raise ValueError('bounded rational string required')
    try:r=F(v)
    except (ValueError,ZeroDivisionError):raise ValueError('canonical rational required')
    if str(r)!=v or max(abs(r.numerator),r.denominator)>10**6:raise ValueError('bounded canonical rational required')
    return r

def receive_packet(p):
    fields={'schema','pair','sheets','radius','branch','commutator','sample','automatic_promotions','source_card_cast','original_C4_added'}
    if type(p)is not dict or set(p)!=fields or p['schema']!=old.SCHEMA:raise ValueError('actual elliptic operand fields required')
    if type(p['automatic_promotions'])is not int or p['automatic_promotions']!=0 or p['source_card_cast']is not False or type(p['original_C4_added'])is not int or p['original_C4_added']!=0:raise ValueError('strict source, promotion and completion guards')
    if p['branch']!='positive-sector-cube-root'or p['commutator']!='positive-A-B-A-inverse-B-inverse':raise ValueError('retained actual branch and orientation required')
    if type(p['pair'])is not list or len(p['pair'])!=2 or any(type(i)is not int for i in p['pair'])or type(p['sheets'])is not list or len(p['sheets'])!=2:raise ValueError('strict pair and sheet operands required')
    pair=tuple(p['pair']);sx,sy=p['sheets'];complement=old.pair_guard(pair,sx,sy)
    r=rational(p['radius']);sample=p['sample']
    if not 0<4*r**3<1:raise ValueError('0<4radius^3<1 required')
    if type(sample)is not dict or set(sample)!={'segment','parameter','normal_turns'}or type(sample['segment'])is not int or not 0<=sample['segment']<4 or type(sample['normal_turns'])is not list or len(sample['normal_turns'])!=2:raise ValueError('actual four-meridian sample required')
    t=rational(sample['parameter']);turns=tuple(rational(x)for x in sample['normal_turns'])
    if not 0<=t<=1 or any(not 0<=x<1 for x in turns):raise ValueError('canonical parameter/turn domains required')
    N=lcm(6,3*t.denominator,*(x.denominator for x in turns))
    if N>360:raise ValueError('joint cyclotomic conductor budget360 exceeded')
    from sage.all import CyclotomicField,euler_phi
    if euler_phi(N)>96:raise ValueError('joint cyclotomic degree budget96 exceeded')
    K=CyclotomicField(N);z=K.gen();seg=sample['segment'];tau=t if seg<2 else 1-t
    e=z**int(N*tau);a_exponent=int(N*tau/3)
    w=-e/2 if seg in (0,2)else -1+e/2
    kr=K(r.numerator)/r.denominator
    qr,qs=(kr*z**int(N*x)for x in turns);normal_sum=qr**3+qs**3
    Hcube=1+normal_sum/(1+w);y0cube=-1-w;ycube=y0cube*Hcube
    assert w+y0cube+1==0 and ycube==-1-w-normal_sum
    canonical_cubes=[K(1),w,ycube,qr**3,qs**3]
    projective=[K(0)]*5
    for index,cube in zip(complement+pair,canonical_cubes):projective[index]=cube
    assert all(projective)and sum(projective)==0
    affine_cubes=[cube/projective[0]for cube in projective[1:]]
    assert 1+sum(affine_cubes)==0
    chain=old.elliptic_tube_chain(pair,sx,sy);coords=old.native.top_coordinates(chain)
    eta_coeff=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1));periods=[]
    for f in (1,2):
        exponent=(1+2*(sx+sy))%6 if f==1 else (-1+4*(sx+sy))%6
        periods.append(dict(form='dx/y^2 wedge dlog(nr) wedge dlog(ns)'if f==1 else'x dx/y wedge dlog(nr) wedge dlog(ns)',normalized_by='(2*pi*i)^2',eta_basis_coefficients=list(eta_coeff[exponent]),eta_branch='exp(pi*i/3)',Gamma_scalar='Gamma(1/3)^2/Gamma(2/3)'if f==1 else'Gamma(2/3)^2/Gamma(4/3)',algebraic_deRham_on_actual_X=True,compact_elliptic_residue_type='holomorphic'if f==1 else'second kind; infinity pole outside X'))
    circuit=dict(cyclotomic_conductor=N,cyclotomic_degree=int(K.degree()),embedding='zeta_N=exp(2*pi*i/N)',radius=str(r),tau=str(tau),e=str(e),positive_c_cube='1/2',a='zeta_N^'+str(a_exponent),positive_sector_h_cube=str(2-e),x_eta_exponent=(1+2*sx+(2 if seg==1 else 0))%6,y0_eta_exponent=(1+2*sy+(2 if seg==2 else 0))%6,x_factor='a'if seg in(0,2)else'h',y0_factor='h'if seg in(0,2)else'a',positive_sector_H_cube=str(Hcube),q_r=str(qr),q_s=str(qs),canonical_coordinates=['1','eta^x_exponent*c*x_factor','eta^y0_exponent*c*y0_factor*H','q_r','q_s'],projective_placement=list(complement+pair),affine_cubes=[str(c)for c in affine_cubes],expanded_coordinate_minimal_polynomials_computed=False)
    return dict(accepted=True,input_sort=old.INPUT_SORT,output_sort=old.OUTPUT_SORT,automatic_promotions=0,source_card_cast=False,analysis=dict(pair=list(pair),sheets=[sx,sy],radius=str(r),branch=p['branch'],commutator=p['commutator'],sample_exact_algebraic_root_circuit=circuit,actual_equation_exact_zero=True,all_coordinates_nonzero=True,cube_factor_identity_checked=True,native_chain={str(k):v for k,v in chain.items()},native_chain_boundary={},native_top_coordinates=[dict(label=[kind,list(i)if type(i)is tuple else i],coefficient=c)for(kind,i),c in coords.items()],periods=periods,normal_cube_sum=str(normal_sum),fixed_weierstrass_residual_zero_at_sample=normal_sum==0,fixed_weierstrass_map_on_entire_tube=False,original_C4_added=0,all84_period_basis=False,full_integral_MHS_split=False,marking_authority='written phase/linking proof; exact finite chain separate',period_authority='written Beta/normal Cauchy and all44form arguments',sample_authority='exact bounded cyclotomic cube factors and explicit branched root circuit; written analytic branch theorem separate'),authority='root integrated actual elliptic circuit and native cycle; guarded written geometry and periods')
