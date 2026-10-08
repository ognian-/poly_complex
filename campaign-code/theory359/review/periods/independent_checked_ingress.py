"""Independent cube/phase/chain reconstruction around the repaired finite API."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import lcm
from pathlib import Path
import json
from sage.all import CyclotomicField, euler_phi
import theory359_periods_checked as receiver

ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
checks=defaultdict(int)
def check(name,ok):
    assert ok,name
    checks[name]+=1
freeze=json.loads((OUT/'checker-prospective-freeze.json').read_text())
for pin in freeze['pins']:
    check('checked_ingress_pinned_before_probes',sha256((ROOT/pin['path']).read_bytes()).hexdigest()==pin['sha256'])
base=json.loads((ROOT/'campaign-code/theory359/elliptic-native/elliptic-noncancelling-input.json').read_text())
V=list(product(range(3),repeat=4));VI={v:i for i,v in enumerate(V)}
axes=list(combinations(range(4),3))
def native_expected(pair,sx,sy):
    p=tuple(i for i in range(5) if i not in pair)+tuple(pair)
    inv={p[i]:i for i in range(5)}
    L=[[int(inv[r]==a)-int(inv[0]==a) for a in range(1,5)] for r in range(1,5)]
    sign=(-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
    lift=defaultdict(int);chain=defaultdict(int)
    for u,v in product(range(3),repeat=2):
        origin=(sx,sy,u,v)
        image=tuple((sum(L[r][a]*(origin[a]+1) for a in range(4))-1)%3 for r in range(4))
        lift[VI[image]]+=sign
        for i in range(4):
            face=tuple(j for j in range(4) if j!=i);w=list(image);w[i]=(w[i]+1)%3
            chain[4*VI[tuple(w)]+axes.index(face)]+=sign*(-1)**i
            chain[4*VI[image]+axes.index(face)]-=sign*(-1)**i
    chain={str(k):v for k,v in chain.items() if v}
    coords={('boundary',i):lift[i]-lift[79] for i in range(81) if i!=79 and lift[i]!=lift[79]}
    return chain,coords

def verify(p):
    result=receiver.receive_packet(p);A=result['analysis'];circuit=A['sample_exact_algebraic_root_circuit']
    t=F(p['sample']['parameter']);seg=p['sample']['segment'];tau=t if seg<2 else 1-t
    turns=list(map(F,p['sample']['normal_turns']));r=F(p['radius'])
    N=lcm(6,3*t.denominator,*(u.denominator for u in turns));K=CyclotomicField(N);z=K.gen();eta=z**(N//6)
    e=z**int(N*tau);a=z**int(N*tau/3);h3=2-e
    sx,sy=p['sheets'];xe=1+2*sx+(2 if seg==1 else 0);ye=1+2*sy+(2 if seg==2 else 0)
    x3=eta**(3*xe)/2*(a**3 if seg in (0,2) else h3)
    y03=eta**(3*ye)/2*(h3 if seg in (0,2) else a**3)
    q=[K(r.numerator)/r.denominator*z**int(N*u) for u in turns];qsum=q[0]**3+q[1]**3
    H3=1+qsum/(1+x3);y3=y03*H3
    def scalar(name):return K(circuit[name])
    check('independent_conductor_and_degree',circuit['cyclotomic_conductor']==N and circuit['cyclotomic_degree']==euler_phi(N))
    check('independent_circuit_phase_and_factor',circuit['x_eta_exponent']==xe%6 and circuit['y0_eta_exponent']==ye%6 and circuit['a']=='zeta_N^'+str(int(N*tau/3)) and circuit['x_factor']==('a' if seg in (0,2) else 'h') and circuit['y0_factor']==('h' if seg in (0,2) else 'a'))
    check('independent_circuit_cubic_scalars',scalar('e')==e and scalar('positive_sector_h_cube')==h3 and scalar('positive_sector_H_cube')==H3 and scalar('q_r')==q[0] and scalar('q_s')==q[1])
    check('independent_actual_equation',1+x3+y3+qsum==0 and x3+y03+1==0)
    check('independent_cancellation_flag',A['fixed_weierstrass_residual_zero_at_sample']==(qsum==0) and A['normal_cube_sum']==str(qsum))
    placement=tuple(i for i in range(5) if i not in p['pair'])+tuple(p['pair']);Z=[K(0)]*5
    for i,b in zip(placement,[K(1),x3,y3,q[0]**3,q[1]**3]):Z[i]=b
    check('independent_projective_placement',circuit['projective_placement']==list(placement))
    check('independent_affine_cubes',list(map(K,circuit['affine_cubes']))==[v/Z[0] for v in Z[1:]] and all(Z) and sum(Z)==0)
    chain,coords=native_expected(p['pair'],sx,sy)
    reported={(row['label'][0],row['label'][1]):row['coefficient'] for row in A['native_top_coordinates']}
    check('independent_native_return',A['native_chain']==chain and reported==coords and not A['native_chain_boundary'])
    for f,period in enumerate(A['periods'],1):
        coefficient=period['eta_basis_coefficients'][0]+eta*period['eta_basis_coefficients'][1]
        expected=eta*z**(N//3*(sx+sy)) if f==1 else eta**-1*z**(2*N//3*(sx+sy))
        check('independent_native_period_phase',coefficient==expected)
    check('honest_computational_authority',circuit['expanded_coordinate_minimal_polynomials_computed']is False and A['cube_factor_identity_checked']is True and A['fixed_weierstrass_map_on_entire_tube']is False and A['all84_period_basis']is False and A['full_integral_MHS_split']is False)
    return (K,eta,a,H3,xe,ye,seg)

# Novel parameter/radius/sheet/normal combinations: all ten projective pairs.
cases=0
for i,pair in enumerate(combinations(range(5),2)):
    for sx,sy in [(1,2),(2,1)]:
        for seg in range(4):
            for turns in [('0','0'),('1/4','1/3'),('1/3','1/6')]:
                p=deepcopy(base);p.update(pair=list(pair),sheets=[sx,sy],radius='1/5' if i%2 else '1/4')
                p['sample']={'segment':seg,'parameter':str(F(seg+1,5)),'normal_turns':list(turns)}
                verify(p);cases+=1
# All four actual seams using endpoint coefficients rather than product minpolys.
seams=0
for pair in [(0,4),(1,3),(3,4)]:
    for seg in range(4):
        states=[]
        for segment,t in [(seg,'1'),((seg+1)%4,'0')]:
            p=deepcopy(base);p.update(pair=list(pair),sheets=[2,1],radius='1/5')
            p['sample']={'segment':segment,'parameter':t,'normal_turns':['1/4','1/3']}
            K,eta,a,H3,xe,ye,s=verify(p)
            # h=1 at both endpoints. c is a shared positive root; H is the
            # common sector root of H3, so equal phases/factors give points.
            states.append((eta**xe*(a if s in (0,2) else 1),eta**ye*(1 if s in (0,2) else a),H3))
        check('repaired_native_four_seams',states[0]==states[1]);seams+=1
p=deepcopy(base);p['sample']['parameter']='1/120';p['sample']['normal_turns']=['1/8','1/9'];verify(p);cases+=1

hostiles=[]
def reject(name,mutation):
    p=deepcopy(base);mutation(p)
    try:receiver.receive_packet(p)
    except (ValueError,TypeError) as e:hostiles.append({'id':name,'rejected':True,'exception':type(e).__name__,'message':str(e)});return
    raise AssertionError('hostile accepted: '+name)
reject('boolean_pair',lambda p:p.update(pair=[False,4]))
reject('float_pair',lambda p:p.update(pair=[0.0,4]))
reject('boolean_sheet',lambda p:p.update(sheets=[False,1]))
reject('fractional_sheet',lambda p:p.update(sheets=[0.5,1]))
reject('tuple_pair',lambda p:p.update(pair=(0,4)))
reject('reversed_pair',lambda p:p.update(pair=[4,0]))
reject('lost_branch',lambda p:p.update(branch='another-cube-root'))
reject('reversed_loop',lambda p:p.update(commutator='negative-B-A-B-inverse-A-inverse'))
reject('C4_bool',lambda p:p.update(original_C4_added=False))
reject('C4_added',lambda p:p.update(original_C4_added=1))
reject('promotion_bool',lambda p:p.update(automatic_promotions=False))
reject('promotion_nonzero',lambda p:p.update(automatic_promotions=1))
reject('source_flag_int',lambda p:p.update(source_card_cast=0))
reject('source_card',lambda p:p.update(source_card_cast=True))
reject('output_cast',lambda p:p.update(schema='ActualSNCEllipticTubeConstruction359'))
reject('boolean_segment',lambda p:p['sample'].update(segment=True))
reject('fractional_segment',lambda p:p['sample'].update(segment=1.0))
reject('parameter_outside',lambda p:p['sample'].update(parameter='6/5'))
reject('normal_turn_endpoint',lambda p:p['sample'].update(normal_turns=['1','0']))
reject('parameter_zero_denominator',lambda p:p['sample'].update(parameter='1/0'))
reject('parameter_noncanonical',lambda p:p['sample'].update(parameter='01/4'))
reject('parameter_whitespace',lambda p:p['sample'].update(parameter=' 1/4'))
reject('radius_float',lambda p:p.update(radius=0.25))
reject('radius_bool',lambda p:p.update(radius=True))
reject('zero_radius',lambda p:p.update(radius='0'))
reject('lost_radius_bound',lambda p:p.update(radius='2/3'))
reject('rational_ingress_numerator_budget',lambda p:p.update(radius='1000001/2000000'))
reject('rational_ingress_length_budget',lambda p:p.update(radius='1'+'0'*64))
reject('joint_conductor_budget',lambda p:p['sample'].update(parameter='1/61',normal_turns=['0','0']))
reject('joint_degree_budget',lambda p:p['sample'].update(parameter='1/3',normal_turns=['1/19','0']))
reject('extra_provenance_field',lambda p:p.update(source_paper='nearby-source'))

receipt={'schema':'Theory359PeriodIndependentCheckedIngressReceipt-v1','automatic_promotions':0,'input_freeze_sha256':sha256((OUT/'checker-prospective-freeze.json').read_bytes()).hexdigest(),'checks':dict(sorted(checks.items())),'total_exact_checks':sum(checks.values()),'novel_interior_cases':cases,'additional_seam_api_calls':24,'all_four_seams_for_projective_pairs':seams,'hostile_cases':hostiles,'hostile_rejected':len(hostiles),'independent_formula_and_chain_reconstruction':True,'producer_only_receipt_rerun':False,'expanded_product_minpoly_requested':False,'full84_integral_weight_CMKS_claimed':False}
p=OUT/'checker-review-receipt.json';p.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'sha256':sha256(p.read_bytes()).hexdigest(),'checks':receipt['total_exact_checks'],'cases':cases,'hostiles':len(hostiles)},sort_keys=True))
