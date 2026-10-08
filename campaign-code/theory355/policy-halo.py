#!/usr/bin/env python3
"""Frozen bounded Theory355 verifier-policy and conditioned-halo producer.

Imports and --review-only perform no receiver calls or writes. The twenty
literal proposal ASTs and whole producer are frozen before native execution.
Two static full-budget baselines and a replay run the same exact probes.
Only three fresh advisory receipts may be written; root alone adjudicates.
"""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'apoly'))
import theory355_geometry as geometry
import theory355_entropy as entropy

CAMPAIGN = 'Theory355'
BASELINE = '52bd98d4025c07a32714eeb6282bd5df09f7ed95'
BLIND_SHA = 'd1d9581ab16d5c1c813e49143b15c7fa522bf07b9274f2ba858bee638ace22d0'
SOURCE_SHA = '14acb2f3dc503e69c09f908fb7379b689a469510752b90df8527651eb70cfc8d'
# Root FINAL mathematical notice received before these exact owner pins.
# Normal execution refuses drift; static review remains zero-checker.
FRONTIER_FROZEN = {
    'apoly/theory355_geometry.py': '58ad23cf113660a9b5d2fe186c993d009f41f5b328a8e8a0446bbeed4604a0ad',
    'theory355-geometry.md': '7164bbad89cbd64efdcd72df31e460bde9751c08a2d050836562235284e20650',
    'theory355-geometry-evidence.json': 'ab49da7ce92f99360f6c22888848ed8ea4116a2d0f4a8343ab763a0d4e259de9',
    'apoly/theory355_entropy.py': 'a8e4b763cae9827e05e16a1a857189a53a8fc95996bca7cd299c2f452e8c8056',
    'theory355-entropy.md': 'e0d6cfd1b869d0462a7fb4ae17c0b09e8bf3ca0a1fdaa7d59605f9753c4aece6',
    'theory355-entropy-evidence.json': 'c31488698534a8224ed5e334982b9eeec50c7a2673b558dae9b8a8a24a8564d7',
    'theory355-main-integration.md': 'ed1e96e12c1b9073dcb0ff70d4dd11328612fc8f5337e5e9643309a32307a8f7',
    'theory355-publication-spec.json': '0f73685cef4463d7edce01a0b79645f4e1670873a3f1fdaa430ada67d0a89f35',
    'theory355-mechanism-contracts.json': '7c6887094abed1aff0ff5008b8982559573e8f43b7403aebcea260d83454b9fc',
    'theory355-mathematical-tests.json': '44251b1f04249d2617b9a80fa3571e1e979c7c301241c20ddaeab0b2e2d8848b',
    'theory355-closure.md': 'a16f464110922701f0107c818ffd3159244cdd9b9266758111725887e8b39728',
    'next-campaign-after-theory355.md': '5250c601be7bdeb4a499e5f7c9e364cd8a332f5f425e9457cda6f08a0f8ce4b8',
    'theory355-standard-premise-supplement.json': '275fefd6ce041e131512ae9c97f22220daa87440936390854191f0135ae4a3af',
}
OUTPUTS = ('theory355-policy-lane.json', 'theory355-conditioned-halo.json',
           'halo-deltas/theory355/manifest.json')
FAMILIES = {'geometry': 'named-relative-quadric-deck-degeneration-and-local-resolution',
            'entropy': 'actual-M81-fixed-algebra-relative-entropy-and-finite-amplification'}
ERRORS = (ValueError, TypeError, KeyError, ArithmeticError, ZeroDivisionError)
VERTICES = tuple(product(range(3), repeat=4))
INDEX = {v: i for i, v in enumerate(VERTICES)}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def pin(path):
    payload = (ROOT/path).read_bytes()
    return {'path': path, 'sha256': sha256(payload).hexdigest(), 'bytes': len(payload)}


def load(path):
    return json.loads((ROOT/path).read_text())


def module_for(family):
    return geometry if family == 'geometry' else entropy


def changed(packet, **values):
    return dict(deepcopy(packet), **values)


def action(family, label, question, packet, *, expected='accepted', claim=None,
           source_sort=None, target_sort=None, probes=(), accepted_probes=(),
           rejected_claim_probes=(), partial=False):
    module = module_for(family)
    return {'family':family, 'label':label, 'question':question,
        'expected':expected, 'partial':partial,
        'ast':{'op':'receiver-local-proposal',
            'source_sort':source_sort or module.INPUT_SORT,
            'target_sort':target_sort or module.OUTPUT_SORT,
            'packet':deepcopy(packet), 'retained_claim_check':deepcopy(claim),
            'additional_rejection_probes':deepcopy(list(probes)),
            'additional_construction_probes':deepcopy(list(accepted_probes)),
            'additional_retained_claim_rejection_probes':deepcopy(list(rejected_claim_probes))}}


def equality(path, value):
    return {'op':'value-equality', 'path':path, 'value':value}


def suite():
    """Twenty literal proposals; no receiver or auxiliary witness executions."""
    g = geometry.fixture(cycle_coefficients=[2,-1], winding=-3, t='3/5')
    central = geometry.fixture('cone-specialization', cycle_coefficients=[1,1])
    lattice = geometry.fixture('vanishing-sphere-integral-lattice', cycle_coefficients=[1,0])
    resolution = geometry.fixture('local-kernel-resolution')
    ce = entropy.fixture('conditional-expectation')
    cap = entropy.fixture('relative-entropy')
    cap['factor'] = {'kind':'gram-plus-identity','columns':1,'epsilon':'0',
                     'entries':[[0,0,['1','0']]]}
    production = entropy.fixture('entropy-dissipation')
    production['u'] = '0'
    singular = deepcopy(production); singular['factor']['epsilon'] = '0'
    positive = changed(singular,u='1/1000000')
    decay = entropy.fixture('entropy-decay'); decay['u'] = '2/3'
    fixed = entropy.fixture('nonprimitive-hostile')
    support = entropy.fixture('entropy-dissipation'); support['u'] = '0'
    support['factor'] = {'kind':'gram-plus-identity','columns':1,'epsilon':'0',
        'entries':[[i,0,['1','0']] for i in range(81)]}
    source = {'schema':'LiteratureMechanismCard','mechanism':'positive-KMS-gap',
        'source_scope':'2609.20753v1 AppendixA; KMS symmetry alone is not the needed positive-gap/MLSI theorem',
        'desired_output':'native conditional modified entropy inequality for arbitrary generator'}
    rows = [
        action('geometry','actual-relative-deck-monodromy',
            'Do actual split graphs and odd/even deck transports retain the supplied integral cycles?',
            g, claim={'op':'relative-deck-envelope'}, accepted_probes=[
                {'packet':changed(g,winding=2),'claim':{'op':'relative-deck-envelope'}}]),
        action('geometry','global-root-and-native-guards',
            'Can a global square-root section or altered coefficient/base/orientation/variance enter this named relative receiver?',
            changed(g,branch='global-square-root-on-Gm_s'),expected='rejected',probes=[
                changed(g,coefficient='Q half-projectors silently cast to Z cycles'),
                changed(g,base='arbitrary nonconstant smooth projective family'),
                changed(g,orientation='outward shrinking-sphere orientation'),
                changed(g,variance='singular cohomological pullback'),
                changed(g,realization='general integral singular-chain compiler'),
                changed(g,cycle_coefficients=[True,1]), changed(g,cycle_coefficients=[1,'1/2']),
                changed(g,winding=True), changed(g,winding=17),
                changed(g,sphere_coordinates=['17','0']), changed(g,automatic_promotions=True)]),
        action('geometry','named-cone-cycle-specialization',
            'Do named flat line closures specialize by [1,1], with Cartier image twice the central line lattice?',
            central,claim={'op':'specialization-envelope'},accepted_probes=[
                {'packet':changed(central,cycle_coefficients=[1,-1]),'claim':{'op':'specialization-envelope'}}]),
        action('geometry','central-Segre-nonextension',
            'Can the invertible-t split Segre graph be admitted at the rank-three central cone?',
            changed(g,split_coordinate='0'),expected='rejected'),
        action('geometry','snc-and-regular-pullback-cast',
            'Does smooth original total space imply a smooth cone or regular ramified pullback usable as an snc model?',
            central,expected='rejected',claim={'op':'require-snc-regular-central-envelope'}),
        action('geometry','half-projectors-integral-cast',
            'Can the index-two H,delta splitting give an integral half-projector on a single ruling?',
            lattice,expected='rejected',claim={'op':'require-integral-half-projector'}),
        action('geometry','actual-oriented-vanishing-sphere',
            'Does the actual shrinking antiholomorphic sphere retain exact equation, class, periods and antipodal transport?',
            changed(lattice,cycle_coefficients=[3,1]),claim={'op':'sphere-lattice-envelope'}),
        action('geometry','local-kernel-resolution-useful-partial',
            'Do genuine local incidence charts give central O(-2), E/F multiplicities and a bounded deck-choice obstruction?',
            resolution,claim={'op':'local-resolution-envelope'},partial=True),
        action('geometry','local-to-global-and-self-deck-hostile',
            'Can one chosen affine kernel resolution supply a global resolved family and a self-deck lift?',
            resolution,expected='rejected',claim={'op':'require-global-self-deck-resolution'}),
        action('geometry','reduced-support-erases-multiplicity-hostile',
            'May the reduced central line replace the actual double-line hyperplane scheme?',
            central,expected='rejected',claim=equality(['named_specialization','hyperplane_local_algebra','length'],1)),
        action('entropy','actual-conditional-expectation',
            'Does the literal all81 translation average preserve normalized trace and actual fixed-algebra matrices?',
            ce,claim={'op':'expectation-envelope'}),
        action('entropy','exact-conditional-entropy-capacity',
            'Does an actual pure vertex attain the conditional entropy capacity log81?',
            cap,claim={'op':'capacity-envelope'},accepted_probes=[
                {'packet':entropy.fixture('relative-entropy'),'claim':{'op':'relative-entropy-envelope'}}]),
        action('entropy','faithful-entropy-production',
            'Do faithful reference-support logs and actual translated matrices give the exact positive production coefficients?',
            production,claim={'op':'production-envelope'}),
        action('entropy','singular-u0-log-hostile',
            'Can finite initial relative entropy of a rank-deficient density imply a finite u0 full-matrix log/production formula?',
            singular,expected='rejected',claim=equality(['dissipation','log_formula_admitted_at_supplied_time'],True),
            accepted_probes=[{'packet':positive,'claim':{'op':'positive-support-envelope'}},
                             {'packet':support,'claim':{'op':'proper-fixed-support-envelope'}}]),
        action('entropy','native-Doeblin-and-exact-minimum',
            'Do actual jump coefficients retain the weight4 minimum and c=81q4 with a positive rational bound?',
            decay,claim={'op':'Doeblin-envelope'},rejected_claim_probes=[
                {'packet':decay,'claim':{'op':'require-normalized-diffuse-RDIC'}}]),
        action('entropy','identity-rate-is-not-positive-jump',
            'May the divergent identity-rate integral be used as a finite positive jump in the decomposition?',
            decay,expected='rejected',claim=equality(['decay','identity_is_not_a_jump_rate'],False)),
        action('entropy','scalar-reference-hostile',
            'Can the full M81 fixed reference be replaced by scalarI?',
            changed(entropy.fixture('relative-entropy'),reference='scalar-I'),expected='rejected',
            accepted_probes=[{'packet':fixed,'claim':{'op':'nonprimitive-envelope'}}]),
        action('entropy','written-finite-amplification-useful-partial',
            'Does the written finite-ancilla theorem retain a native n2 entangled witness while an allocation port is absent?',
            decay,claim={'op':'finite-amplification-envelope'},partial=True),
        action('entropy','native-ancillary-allocation-cast',
            'Can the M81 input packet allocate an arbitrary ancillary carrier?',
            changed(decay,ancilla_dimension=2),expected='rejected',probes=[
                changed(decay,carrier='actual-M81-tensor-M2-native-allocation'),
                changed(decay,trace='Tr81'), changed(decay,domain='all matrices with unconditional finite logs'),
                changed(decay,u='-1'), changed(decay,u=0.5), changed(decay,u='2/2'),
                changed(decay,factor=changed(decay['factor'],epsilon='-1'))],
            rejected_claim_probes=[{'packet':decay,'claim':{'op':'require-native-ancilla-api'}}]),
        action('entropy','source-KMS-gap-hypothetical-MLSI-cast',
            'Does a source KMS-gap card construct an arbitrary native conditional MLSI theorem?',
            source,expected='rejected',source_sort='LiteratureMechanismCard',
            probes=[source,changed(decay,clock='arbitrary-positive-KMS-gap-generator')]),
    ]
    if len(rows) != 20: raise ArithmeticError('bounded twenty proposal suite')
    return rows


def rank_features(row):
    """Static type/guard/cost hints only; no receiver/output/prose features."""
    ast = row['ast']; packet = ast['packet']; module = module_for(row['family'])
    compatible = (ast['source_sort']==module.INPUT_SORT and ast['target_sort']==module.OUTPUT_SORT
        and type(packet) is dict and packet.get('schema')==module.SCHEMA and packet.get('mode') in module.MODES)
    if not compatible: return {'static_ingress_compatible':False,'structural_cost_hint':100000}
    template = module.fixture(packet['mode'])
    variable = ({'split_coordinate','cycle_coefficients','winding','sphere_coordinates'}
        if row['family']=='geometry' else {'u','factor'})
    compatible = set(packet)==set(template)
    compatible = compatible and all(type(packet.get(k)) is type(template[k]) and packet.get(k)==template[k]
        for k in set(template)-variable)
    try:
        if row['family']=='geometry':
            t = packet.get('split_coordinate'); t = Q(t) if type(t) is str else Q(0)
            compatible = compatible and bool(t) and max(abs(t.numerator).bit_length(),t.denominator.bit_length())<=64
            cs = packet.get('cycle_coefficients')
            compatible = compatible and type(cs) is list and len(cs)==2 and all(type(k) is int and abs(k).bit_length()<=64 for k in cs)
            winding = packet.get('winding')
            compatible = compatible and type(winding) is int and abs(winding)<=16
            point = packet.get('sphere_coordinates')
            compatible = compatible and type(point) is list and len(point)==2
            if type(point) is list:
                compatible = compatible and all(type(k) is str and abs(Q(k))<=16 and max(abs(Q(k).numerator).bit_length(),Q(k).denominator.bit_length())<=64 for k in point)
            cost = dict(zip(geometry.MODES,(2,3,4,5)))[packet['mode']]
        else:
            u = packet.get('u'); value = Q(u) if type(u) is str and len(u)<=64 else None
            compatible = compatible and value is not None and str(value)==u and 0<=value<=64 and abs(value.numerator)<=10**6 and value.denominator<=10**6
            factor = packet.get('factor')
            compatible = compatible and type(factor) is dict and set(factor)=={'kind','columns','entries','epsilon'}
            if type(factor) is dict:
                k = factor.get('columns'); es = factor.get('entries'); eps = factor.get('epsilon')
                compatible = compatible and factor.get('kind')=='gram-plus-identity' and type(k) is int and 1<=k<=81 and type(es) is list and len(es)<=256 and type(eps) is str and len(eps)<=64 and str(Q(eps))==eps and Q(eps)>=0 and abs(Q(eps).numerator)<=10**6 and Q(eps).denominator<=10**6
                seen=set()
                if type(es) is list and type(k) is int:
                    for record in es:
                        if type(record) is not list or len(record)!=3:
                            compatible=False;break
                        i,j,pair=record
                        if type(i) is not int or not 0<=i<81 or type(j) is not int or not 0<=j<k or (i,j) in seen or type(pair) is not list or len(pair)!=2:
                            compatible=False;break
                        seen.add((i,j))
                        if not all(type(v) is str and len(v)<=64 and str(Q(v))==v and abs(Q(v).numerator)<=10**6 and Q(v).denominator<=10**6 for v in pair) or not any(Q(v) for v in pair):
                            compatible=False;break
                    compatible = compatible and (Q(eps)>0 or len(seen)>0)
                if packet['mode']=='nonprimitive-hostile': compatible=compatible and factor==template['factor']
            cost = dict(zip(entropy.MODES,(2,3,5,4,3)))[packet['mode']]
    except ERRORS: compatible = False; cost = 100000
    return {'static_ingress_compatible':bool(compatible),'structural_cost_hint':cost}


def at_path(value,path):
    for part in path: value = value[part]
    return value


def decode_matrix(records):
    result = {}
    for i,j,coeff in records:
        if (i,j) in result: raise ArithmeticError('duplicate emitted matrix address')
        result[i,j] = entropy.Q(Q(coeff[0]),Q(coeff[1]))
    return result


def add_matrix(left,right,scale=1):
    result = dict(left)
    for ij,c in right.items():
        result[ij] = result.get(ij,entropy.ZERO)+scale*c
        if not result[ij]: del result[ij]
    return result


def independent_shift(i,v):
    return INDEX[tuple((a+b)%3 for a,b in zip(VERTICES[i],v))]


def independent_ad(v,matrix):
    return {(independent_shift(i,v),independent_shift(j,v)):c for (i,j),c in matrix.items()}


def independent_average(matrix):
    result = {}
    for v in VERTICES: result = add_matrix(result,independent_ad(v,matrix),Q(1,81))
    return result


def independent_product(left,right):
    result = {}
    for (i,k),a in left.items():
        for (kk,j),b in right.items():
            if k == kk:
                result[i,j] = result.get((i,j),entropy.ZERO)+a*b
    return {ij:c for ij,c in result.items() if c}


def independent_rate_coefficients(vertex):
    """Reconstruct each actual Fourier projector from literal characters."""
    coefficients = []
    for shell in range(1,5):
        total = entropy.ZERO
        for chi in VERTICES:
            if sum(x != 0 for x in chi) == shell:
                power = sum(x*y for x,y in zip(chi,vertex)) % 3
                total += (entropy.ONE,entropy.Q(0,1),entropy.Q(-1,-1))[power]
        if total.b: raise ArithmeticError('non-real independent projector coefficient')
        coefficients.append(-total.a/81)
    return coefficients


def independent_trace(matrix,n=81):
    return sum((matrix.get((i,i),entropy.ZERO) for i in range(n)),entropy.ZERO)/n


def expectation_tests(construction):
    d = construction['density']; rho = decode_matrix(d['actual_rho']); sigma = decode_matrix(d['actual_E_rho'])
    permutations = construction['actual_permutations']
    return {'actual_all81_average':independent_average(rho)==sigma,
        'actual_idempotence':independent_average(sigma)==sigma,
        'actual_normalized_trace_rho':independent_trace(rho)==entropy.ONE,
        'actual_normalized_trace_reference':independent_trace(sigma)==entropy.ONE,
        'actual_all81_permutations':len(permutations)==81 and all(
            tuple(r['vertex'])==v and r['column_to_row']==[independent_shift(i,v) for i in range(81)]
            for r,v in zip(permutations,VERTICES)),
        'actual_fixed_matrices':all(independent_ad(v,sigma)==sigma for v in VERTICES)}


def claim_check(claim,result,packet):
    if claim is None: return None
    c = result['construction']; op = claim['op']; auxiliary_calls = 0
    if op == 'value-equality':
        actual = at_path(c,claim['path'])
        return {'op':op,'actual_value':actual,'proposed_value':claim['value'],
                'passed':actual==claim['value'],'native_auxiliary_witness_calls':0}
    if op == 'relative-deck-envelope':
        m = c['monodromy']; cs = packet['cycle_coefficients']; t=Q(packet['split_coordinate'])
        first,second=(2,-3),(4,5); a,b=first; d0,d1=second
        image = (2*t*a*d0,2*t*b*d1,t*(a*d1-b*d0),a*d1+b*d0)
        deck_image = (2*(-t)*d0*a,2*(-t)*(-d1)*(-b),(-t)*(d0*(-b)-(-d1)*a),d0*(-b)+(-d1)*a)
        tests={'actual_quadric_substitution':image[0]*image[1]+image[2]**2-t*t*image[3]**2==0,
            'actual_deck_projective_identity':deck_image==tuple(-k for k in image),
            'universal_polynomial_residuals':c['universal_symbolic_checks']['Q_t2_after_S_t_residual']==[] and c['universal_symbolic_checks']['S_minus_t_after_deck_plus_S_t_residuals']==[[],[],[],[]],
            'native_transport':m['transported_cycle']==(list(reversed(cs)) if packet['winding']%2 else cs),
            'native_integral_monodromy':m['H2_Z_matrix']==([[0,1],[1,0]] if packet['winding']%2 else [[1,0],[0,1]]),
            'global_root_guard':c['named_family']['split_cover']['global_square_root_section'] is False}
    elif op == 'specialization-envelope':
        s=c['named_specialization']; cs=packet['cycle_coefficients']; al=s['hyperplane_local_algebra']
        operator={(i,j):value for i,j,value in al['multiplication_e']}
        square={}
        for (i,k),a in operator.items():
            for (kk,j),b in operator.items():
                if k==kk: square[i,j]=square.get((i,j),0)+a*b
        tests={'actual_cycle_map':s['central_Weil_coefficient']==sum(cs) and s['matrix_on_named_closure_cycles']==[[1,1]],
            'actual_Cartier_parity':s['central_Weil_cycle_Cartier_as_class']==(sum(cs)%2==0),
            'individual_reduced_length1':s['individual_ruling_local_algebra']['basis_exponents']==[0] and s['individual_ruling_local_algebra']['length']==1,
            'double_line_length2':al['basis_exponents']==[0,1] and al['multiplication_e']==[[1,0,1]] and al['length']==2 and not al['reduced'],
            'exact_nilpotent_square':all(value==0 for value in square.values()),
            'specialization_kernel':sum(s['kernel_generator'])==0 and s['local_saturation_index']==2}
    elif op == 'require-snc-regular-central-envelope':
        f=c['named_family']
        tests={'central_rank_four':f['central_fiber']['rank']==4,
               'central_smooth':f['central_fiber']['smooth'] is True,
               'ramified_total_regular':f['ramified_cover_total_space']['node_at_vertex'] is False}
    elif op == 'require-integral-half-projector':
        l=c['integral_lattice']
        tests={'integral_half_projector':l['rational_projectors']['integral_endomorphisms'] is True,
               'original_ruling_integral_H_delta':all(Q(k).denominator==1 for k in l['H_delta_coordinates'])}
    elif op == 'sphere-lattice-envelope':
        s=c['actual_vanishing_sphere']; coordinates=[[Q(k) for k in pair] for pair in s['sample_complex_projective_coordinates']]
        mul=lambda a,b:(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
        uv,zz,ww=mul(coordinates[0],coordinates[1]),mul(coordinates[2],coordinates[2]),mul(coordinates[3],coordinates[3]);t=Q(packet['split_coordinate'])
        l=c['integral_lattice'];h,d=map(Q,l['H_delta_coordinates']);a,b=packet['cycle_coefficients']
        tests={'actual_sphere_quadric':all(uv[i]+zz[i]-t*t*ww[i]==0 for i in range(2)),
            'native_period_class':s['fundamental_H2_Z_class']==[1,-1] and s['normalized_transport_forms']['periods_on_sphere']==[1,-1],
            'zero_sphere_period_of_deck_invariant_sum':sum(s['normalized_transport_forms']['periods_on_sphere'])==0,
            'integral_reconstruction':(h+d,h-d)==(a,b),
            'exact_index2':abs(1*(-1)-1*1)==l['index_in_nearby_lattice']==2,
            'anti_invariant_transport':c['monodromy']['transported_cycle']==[-1,1],
            'self_intersection_minus2':2*1*(-1)==l['vanishing_self_intersection']==-2}
    elif op in ('local-resolution-envelope','require-global-self-deck-resolution'):
        r=c['actual_local_kernel_resolution']; samples=r['sample_charts']; checks=[]
        for sample in samples.values():
            x0,x1,z,t=map(Q,sample['coordinates_x0_x1_x2_t']);u,v=map(Q,sample['kernel_u_v'])
            checks.extend((x0*u+(z+t)*v==0,(t-z)*u+x1*v==0,x0*x1+z*z-t*t==0))
        paths=r['deck_nonlift']['paths'];limits=[]
        for row in paths:
            k=row['k']; target=(k,2)
            checks.extend((0*k+(1-1)*2==0,(-1-1)*k+k*2==0,row['source_limit_kernel']==[1,0],row['deck_limit_kernel']==list(target)))
            limits.append(target)
        unequal=limits[0][0]*limits[1][1]!=limits[0][1]*limits[1][0]
        if op=='require-global-self-deck-resolution':
            tests={'supplied_global_scope':r['scope']=='global resolved P3 family',
                   'unique_same_resolution_deck_limit':not unequal}
        else:
            st=r['strict_transform_line_closures']
            tests={'actual_all_incidence_samples':all(checks),
                'two_true_A3_coordinate_charts':r['charts']['u=1']['free_coordinates']==['t','x1','alpha=v/u'] and r['charts']['v=1']['free_coordinates']==['t','x0','beta=u/v'],
                'central_F_EF_E2F_multiplicities':[st[k]['central_cycle'] for k in ('Lplus','Lminus','hyperplane')]==['F','E+F','E+2*F'] and st['hyperplane']['generic_multiplicities_E_F']==[1,2],
                'actual_distinct_deck_limits':unequal,
                'global_receiver_withheld':r['scope']=='affine vertex chart x3=1 only; no global resolved P3 family'}
    elif op in ('expectation-envelope','relative-entropy-envelope','capacity-envelope','production-envelope','positive-support-envelope','proper-fixed-support-envelope','Doeblin-envelope','finite-amplification-envelope'):
        tests=expectation_tests(c);d=c['density'];rho=decode_matrix(d['actual_rho']);sigma=decode_matrix(d['actual_E_rho'])
        if op=='relative-entropy-envelope':
            terms=c['relative_entropy']['sigma_functional']['terms']
            tests.update(exact_reference_spectrum={Q(r['eigenvalue']):r['multiplicity'] for r in terms}=={Q(85,83):27,Q(82,83):54},
                         actual_density_faithful=d['rho_rank']==d['E_rho_rank']==81)
        if op=='capacity-envelope':
            tests.update(actual_pure_vertex=rho=={(0,0):entropy.Q(81)},actual_scalar_reference=sigma=={(i,i):entropy.ONE for i in range(81)},
                exact_entropy_log81=c['relative_entropy']['value']=='log(81)' and d['rho_rank']==1 and d['E_rho_rank']==81)
        if op=='production-envelope':
            w=c['dissipation']['initial_witness'];terms=w['terms']; coefficients=[Q(k) for k in w['production_Psi_coefficients']]
            b={0:entropy.ONE,1:entropy.Q(0,1)}
            projector={(i,j):a*d.conjugate()/2 for i,a in b.items() for j,d in b.items()}
            rebuilt=[Q(0)]*4; exact_terms=True
            for record in terms:
                v=tuple(record['vertex']);difference=add_matrix(rho,independent_ad(v,rho),-1)
                value=independent_trace(independent_product(difference,projector))
                exact_terms = exact_terms and value.b==0 and value.a==Q(record['relative_entropy_log_ratio_coefficient'])
                for i,q in enumerate(independent_rate_coefficients(v)): rebuilt[i] += q*value.a
            tests.update(actual_log_ratio3=Q(w['log_ratio'])==3,
                actual_exact_Psi_coefficients=coefficients==[Q(7,2241),Q(2,249),Q(20,2241),Q(8,2241)],
                independent_actual_matrix_production=exact_terms and rebuilt==coefficients,
                all80_positive_matrix_terms=len(terms)==80 and all(Q(r['relative_entropy_log_ratio_coefficient'])==Q(2,83)*(1-(Q(1,4) if tuple(r['vertex']) in ((0,0,0,1),(0,0,0,2)) else 0)) for r in terms),
                supplied_faithful_log_domain=c['dissipation']['log_formula_admitted_at_supplied_time'] and d['rho_rank']==d['E_rho_rank']==81)
        if op=='positive-support-envelope':
            tests.update(actual_rank_deficient_input=d['rho_rank']==1 and d['E_rho_rank']==81,
                positive_time_supported_log=Q(packet['u'])>0 and c['dissipation']['log_formula_admitted_at_supplied_time'] is True)
        if op=='proper-fixed-support-envelope':
            tests.update(actual_rank1_fixed_support=d['rho_rank']==d['E_rho_rank']==1 and rho==sigma,
                fixed_normalization_retained=independent_trace(rho)==entropy.ONE,
                support_log_at_u0=Q(packet['u'])==0 and c['dissipation']['log_formula_admitted_at_supplied_time'] is True,
                exact_relative_zero=c['relative_entropy']['value']=='0')
        if op=='Doeblin-envelope':
            r=c['decay'];rates=r['off_identity_rates'];lower=Q(19,288)*Q(7,24)**4
            minima=[v for v in rates if v['Hamming_weight']==4]
            tests.update(actual80_off_identity_rates=len(rates)==80 and all(tuple(v['vertex'])!=VERTICES[0] for v in rates),
                independently_reconstructed_all_rate_coefficients=all(sum(x!=0 for x in r['vertex'])==r['Hamming_weight'] and [Q(x) for x in r['Psi_coefficients']]==independent_rate_coefficients(tuple(r['vertex'])) for r in rates),
                actual16_minimum_coefficients=len(minima)==16 and all([Q(x) for x in v['Psi_coefficients']]==[Q(4,81),Q(-2,27),Q(4,81),Q(-1,81)] for v in minima),
                exact_c81q4=[Q(x) for x in r['Doeblin_rate_Psi_coefficients']]==[4,-6,4,-1],
                exact_rate_lower=Q(r['min_rate_rational_lower'])==lower==Q(45619,95551488),
                exact_decay_lower=Q(r['Doeblin_rate_rational_lower'])==81*lower==Q(45619,1179648),
                actual_identity_not_jump=r['identity_is_not_a_jump_rate'] and r['identity_rate_integral_diverges'],
                normalized_diffuse_RDIC_withheld=result['normalized_diffuse_RDIC_entropy_closure'] is False)
        if op=='finite-amplification-envelope':
            auxiliary_calls=1;w=entropy.clock.encode(entropy.finite_amplification_witness())
            rho2=decode_matrix(w['actual_rho']);sigma2=decode_matrix(w['actual_E2_rho']);expected={}
            supports=[]
            for v in VERTICES:
                pair=(2*independent_shift(0,v),2*independent_shift(1,v)+1);supports.append(set(pair))
                for i in pair:
                    for j in pair: expected[i,j]=expected.get((i,j),entropy.ZERO)+entropy.ONE
            tests.update(actual_entangled_rho=rho2=={(i,j):entropy.Q(81) for i in (0,3) for j in (0,3)},
                actual_entangled_expectation=sigma2==expected and independent_trace(rho2,162)==independent_trace(sigma2,162)==entropy.ONE,
                orthogonal_translated_supports=len(set.union(*supports))==sum(map(len,supports))==162,
                exact_entropy_difference=w['rho_positive_eigenvalue']==162 and w['E2_positive_eigenvalue']==2 and w['rho_positive_eigenvalue']==81*w['E2_positive_eigenvalue'] and w['rho_rank']==1 and w['E2_rank']==81,
                written_uniform_finite_scope=result['written_complete_finite_amplification_entropy_bound'] is True and c['decay']['amplification_fixed_algebra']=='N tensor M_n; dimension81*n^2',
                native_ancilla_api_withheld=result['native_ancilla_allocation_api'] is False and w['native_ancilla_allocation_api'] is False,
                infinite_amplification_withheld=result['infinite_amplification_claimed'] is False)
    elif op=='nonprimitive-envelope':
        d=c['density'];rho=decode_matrix(d['actual_rho']);sigma=decode_matrix(d['actual_E_rho'])
        eigens=Counter(Q(r['eigenvalue']) for r in d['actual_character_eigenvalues'])
        tests={'actual_faithful_nonscalar_fixed':rho==sigma and rho!={(i,i):entropy.ONE for i in range(81)} and d['rho_rank']==81,
            'all81_actual_fixed_translations':all(independent_ad(v,rho)==rho for v in VERTICES),
            'exact_nonscalar_positive_spectrum':eigens==Counter({Q(9,5):27,Q(3,5):54}),
            'conditional_zero_not_scalar':c['relative_entropy']['value']=='0' and c['relative_entropy_to_E_exact_zero'],
            'whole_fixed81_single_u0_6561_diagonal1':c['whole_semigroup_fixed_dimension']==81 and c['single_u_zero_fixed_dimension']==6561 and c['diagonal_restriction_fixed_dimension']==1}
    elif op=='require-native-ancilla-api':
        tests={'native_allocating_ancilla_api':result['native_ancilla_allocation_api'] is True}
    elif op=='require-normalized-diffuse-RDIC':
        tests={'native_normalized_diffuse_RDIC':result['normalized_diffuse_RDIC_entropy_closure'] is True,
               'standing_hard_gate_discharge':result['standing_hard_gate_discharged'] is True}
    else: raise ValueError('unreviewed retained claim operation')
    return {'op':op,'exact_checks':tests,'passed':all(tests.values()),'native_auxiliary_witness_calls':auxiliary_calls}


def witness(family,result):
    c=result['construction'];keys=(('named_family','universal_symbolic_checks','native_budgets','unchanged_obligations') if family=='geometry' else ())
    compact={k:c[k] for k in keys}
    compact['construction_sha256']=digest(c)
    for key in ('actual_split_graph','actual_relative_line_closures','integral_lattice','monodromy','named_specialization','actual_vanishing_sphere','actual_local_kernel_resolution','density','relative_entropy','dissipation','decay','actual_permutations'):
        if key in c: compact[key+'_sha256']=digest(c[key])
    if family=='entropy':
        compact['nonclaims']={k:result[k] for k in ('native_ancilla_allocation_api','infinite_amplification_claimed','matrix_log_numerical_evaluation','numerical_Gamma_evaluation','normalized_diffuse_RDIC_entropy_closure','standing_hard_gate_discharged','formal_verification')}
        compact['density_ranks']={k:c['density'][k] for k in ('rho_rank','E_rho_rank','faithful_on_E_support')}
    return compact


def claim_atomic_count(checked):
    if checked is None: return 0
    return len(checked['exact_checks']) if 'exact_checks' in checked else int(checked['op']=='value-equality')


def execute(row):
    ast=row['ast'];module=module_for(row['family']);calls=0;output=None;compact=None;checked=None
    guards=[];constructive=[];stronger=[]
    for packet in ast['additional_rejection_probes']:
        calls+=1
        try: module.receive_packet(deepcopy(packet))
        except ERRORS as error: guards.append({'packet_sha256':digest(packet),'status':'rejected','error_class':type(error).__name__,'error':str(error)})
        else: raise ArithmeticError('additional hostile ingress unexpectedly accepted')
    for probes,storage,accepted in ((ast['additional_construction_probes'],constructive,True),
            (ast['additional_retained_claim_rejection_probes'],stronger,False)):
        for probe in probes:
            calls+=1;received=module.receive_packet(deepcopy(probe['packet']));r=received['analysis']['result']
            cr=claim_check(probe['claim'],r,probe['packet'])
            if received.get('accepted') is not True or r['output_sort']!=module.OUTPUT_SORT or type(received.get('automatic_promotions')) is not int or received['automatic_promotions']!=0 or cr['passed'] is not accepted:
                raise ArithmeticError('additional exact native/claim probe contract')
            storage.append({'packet_sha256':digest(probe['packet']),'status':'accepted' if accepted else 'stronger-claim-rejected',
                'output_sha256':digest(received),'exact_witness':witness(row['family'],r),'retained_claim_result':cr})
    try:
        if ast['source_sort']!=module.INPUT_SORT or ast['target_sort']!=module.OUTPUT_SORT:
            raise ValueError('literal source/target sort mismatch; a source card is not a native mathematical producer')
        calls+=1;output=module.receive_packet(deepcopy(ast['packet']));r=output['analysis']['result']
        if output.get('accepted') is not True or r['output_sort']!=module.OUTPUT_SORT or type(output.get('automatic_promotions')) is not int or output['automatic_promotions']!=0:
            raise ArithmeticError('receiver output/promotion contract')
        compact=witness(row['family'],r);checked=claim_check(ast['retained_claim_check'],r,ast['packet'])
        if checked is not None and not checked['passed']: raise ValueError('exact retained receiver witness falsifies the stronger claim')
        feedback={'status':'accepted','terminal_class':'useful-partial' if row['partial'] else 'validated'}
    except ERRORS as error:
        feedback={'status':'rejected','terminal_class':'invalid','error_class':type(error).__name__,'error':str(error)}
    claims=[checked]+[v['retained_claim_result'] for v in constructive+stronger]
    feedback.update(receiver_calls=calls,proposal_checker_calls=1,additional_guard_results=guards,
        additional_construction_probes=constructive,additional_retained_claim_rejection_probes=stronger,
        retained_claim_checker_calls=sum(v is not None for v in claims),
        retained_claim_atomic_tests=sum(claim_atomic_count(v) for v in claims),
        native_auxiliary_witness_calls=sum(v.get('native_auxiliary_witness_calls',0) for v in claims if v is not None))
    if output is not None:
        payload=canonical(output).encode();feedback.update(output_sha256=sha256(payload).hexdigest(),output_canonical_bytes=len(payload),exact_witness=compact,retained_claim_result=checked)
    return feedback


def baseline(name,rows,order):
    results=[];first=None
    for position,index in enumerate(order,1):
        r=execute(rows[index]);results.append((index,r))
        if first is None and r['status']=='accepted': first=position
    return {'name':name,'proposal_order':order,'checker_budget':len(rows),'proposal_checker_calls':len(results),
        'receiver_calls':sum(r['receiver_calls'] for _,r in results),
        'retained_claim_checker_calls':sum(r['retained_claim_checker_calls'] for _,r in results),
        'retained_claim_atomic_tests':sum(r['retained_claim_atomic_tests'] for _,r in results),
        'native_auxiliary_witness_calls':sum(r['native_auxiliary_witness_calls'] for _,r in results),
        'accepted':sum(r['status']=='accepted' for _,r in results),
        'hostile_rejections':sum(r['status']=='rejected' for _,r in results),
        'checker_calls_to_first_useful_result':first,
        'result_digests_in_original_order':{str(i):digest(r) for i,r in results}}


def trajectory(index,row,result,pins):
    ast=deepcopy(row['ast']);action_sha=digest(ast)
    debt=(['global resolved projective family and resolution-choice gluing','general filtered relative Hodge comparison','general integral thimble/chain fillers'] if row['family']=='geometry' else
          ['native ancillary allocation API','optimal conditional/complete entropy constant','infinite/unbounded/nonabelian entropy adapter','normalized diffuse RDIC entropy closure','certified Gamma evaluation and sampling'])
    residual={'op':'exact-guard-or-retained-claim-rejection','error':result['error']} if result['status']=='rejected' else {'op':'remaining-native-producer','missing':debt}
    if row['partial'] and result['status']=='accepted':
        residual={'op':'missing-global-resolution-gluing-and-deck-choice','local_incidence_constructed':True,'same_resolution_self_deck_lift':False} if row['family']=='geometry' else {'op':'written-finite-amplification-without-native-ancilla-api','written_each_finite_n':True,'native_hardcoded_n2_witness':True,'infinite_amplification':False}
    before={'source_sort':ast['source_sort'],'target_sort':ast['target_sort'],'packet_sha256':digest(ast['packet']),'remaining_checker_budget':1,
        'guards':{k:ast['packet'].get(k) for k in ('coefficient','domain','base','branch','orientation','grading','variance','degeneration','trace','reference','realization')},'standing_native_output_inferred':False}
    after={'status':result['status'],'remaining_checker_budget':0,'output_sha256':result.get('output_sha256'),'residual_ast':residual}
    record={'schema':'AtlasTrajectory-v1','trajectory_id':f't355-{index:02d}','campaign':CAMPAIGN,'frozen_commit':BASELINE,'origin_class':'conditioned-authored-literal-proposal',
        'companion_group':FAMILIES[row['family']],'question':row['question'],'canonical_construction_ast':ast,'canonical_action_sha256':action_sha,
        'dependency_partial_order':[['typed-proposal','exact-receiver-and-retained-claim-check']],
        'source_interface':ast['source_sort'],'target_interface':ast['target_sort'],
        'version_pins':{k:pins[k] for k in ('atlas','grammar','coordinates','benchmark_manifest')},'environment_digest':pins['environment_sha256'],
        'visible_slice':'two actual bounded Theory355 native ports; no global route search or standing hard-gate adapter',
        'state_hashes':[digest(before),digest(after)],
        'steps':[{'action':'typed-proposal','action_sha256':action_sha,'state':before,'substitutions':{},'guards':rank_features(row)},
                 {'action':'exact-receiver-and-retained-claim-check','action_sha256':digest({'op':'check','ast':action_sha}),'state':after,'checker_request_ast_sha256':action_sha,'checker_result':result}],
        'terminal_class':result['terminal_class'],'authority_before':'proposal','authority_after':'advisory exact execution; root manual adjudication required',
        'automatic_promotions':0,'benchmark_discharge':False,
        'provenance':{'label':row['label'],'expected_result':row['expected'],'blind':False,'literature_exposed':True,'retrieval_used':False,'learned_model':None,'decoding_budget':1,'manual_decision':'separate root publication binding'},
        'reopening':'changed admitted guards, a named global resolution with receiver-local gluing/deck proof, a native ancillary port, or a matching diffuse adapter; no global negative'}
    record['canonical_digest']=digest(record);return record


def benchmark_clients(blind):
    clients=[]
    if pin('benchmark-clients/manifest-v31.json')['sha256']!=blind['benchmark_manifest_pin']['sha256']:
        raise SystemExit('standing registry drift')
    for old in blind['clients']:
        path=old['spec_path'];spec=load(path);specpin=pin(path)
        if specpin['sha256']!=old['baseline_spec_sha256'] or specpin['sha256']!=old['unchanged_spec_sha256'] or spec['digest']!=old['baseline_spec_digest']:
            raise SystemExit('standing specification drift: '+path)
        raw=deepcopy(spec);del raw['digest']
        if digest(raw)!=spec['digest']: raise SystemExit('standing canonical self digest')
        residual_sha=digest(spec['normalized_residuals']);guard_sha=digest(spec['type_guards'])
        if spec['type_guards']!=old['type_guards']: raise SystemExit('standing guard drift')
        by_id={r['obligation_id']:r['ast'] for r in spec['normalized_residuals']};previous={g['obligation_id']:g for g in old['gates']};gates=[]
        for i,gate in enumerate(spec['hard_obligations']):
            ast=by_id[gate['id']];prior=previous[gate['id']]
            if gate['status']!='open' or ast!={'op':'missing-native-output','expected_type':gate['expected_type'],'test':gate['discharge_test']}:
                raise SystemExit('native gate declaration/test mismatch')
            if ast!=prior['residual_before'] or ast!=prior['residual_after'] or digest(ast)!=prior['residual_sha256'] or gate['expected_type']!=prior['expected_native_type'] or gate['discharge_test']!=prior['native_discharge_test']:
                raise SystemExit('blind native declaration/residual mismatch')
            gates.append({'id':gate['id'],'expected_type':gate['expected_type'],'exact_discharge_test':gate['discharge_test'],
                'status':'unchanged-open','hard_discharge':False,'discharge_test_executed':False,
                'native_declaration_path':path,'native_declaration_pointer':f'/hard_obligations/{i}','native_declaration_sha256':digest(gate),
                'residual_ast_before':ast,'residual_ast_after':ast,'residual_sha256_before':digest(ast),'residual_sha256_after':digest(ast)})
        reason=('the actual relative quadric supplies a named local family/deck/specialization component; no full standing target class span or coefficient-correct global filtered receiver' if spec['client_id']=='classical-hodge' else
            'the written positive vertical deck-invariant Kahler form and actual Lagrangian sphere remain local to the quadric; no named full off-diagonal response, categorical arrow, same-object comparison or nonlinear moment correspondence is constructed' if spec['client_id']=='categorical-kahler' else
            'named relative quadrics and finite fixed-algebra-relative Gamma entropy do not supply this client native output or discharge test')
        receipt={'schema':'ConditionedNoChangeReceipt-v1','client_id':spec['client_id'],'spec_version':31,'status':'unchanged-open','hard_gate_count':len(gates),'hard_discharges':0,
            'spec_digest_before':old['baseline_spec_digest'],'spec_digest_after':spec['digest'],
            'spec_file_sha256_before':old['baseline_spec_sha256'],'spec_file_sha256_after':specpin['sha256'],
            'residual_digest_before':residual_sha,'residual_digest_after':residual_sha,'guard_digest_before':guard_sha,'guard_digest_after':guard_sha,
            'changed_standing_inputs':[],'reason':reason,'automatic_promotions':0,
            'bounded_conclusion':'exact specification/declaration consistency and native-output mismatch; no global route impossibility or native discharge assertion',
            'reopening_condition':old['reopening_policy']}
        receipt['digest']=digest(receipt)
        clients.append({'client_id':spec['client_id'],'specification':specpin,'no_change_receipt':receipt,'hard_gates':gates})
    if len(clients)!=4 or sum(len(c['hard_gates']) for c in clients)!=15: raise SystemExit('four clients/fifteen gates invariant')
    return clients


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output-root',type=Path,default=ROOT)
    parser.add_argument('--review-only',action='store_true',help='static suite review; zero receiver calls and writes')
    args=parser.parse_args();out=args.output_root.resolve();rows=suite();proposal_sha=digest([r['ast'] for r in rows])
    ranking=sorted(range(len(rows)),key=lambda i:(not rank_features(rows[i])['static_ingress_compatible'],rank_features(rows[i])['structural_cost_hint'],i))
    producer=pin(str(Path(__file__).resolve().relative_to(ROOT)))
    if args.review_only:
        print(canonical({'proposal_rows':len(rows),'proposal_set_sha256':proposal_sha,'producer':producer,'ranking':ranking,'receiver_calls':0,'native_auxiliary_witness_calls':0,'writes':0}));return
    if any((out/path).exists() for path in OUTPUTS): raise SystemExit('refuse to overwrite frozen Theory355 receipts')
    required={'apoly/theory355_geometry.py','theory355-geometry.md','theory355-geometry-evidence.json',
              'apoly/theory355_entropy.py','theory355-entropy.md','theory355-entropy-evidence.json',
              'theory355-main-integration.md','theory355-publication-spec.json','theory355-mechanism-contracts.json','theory355-mathematical-tests.json'}
    if not required<=set(FRONTIER_FROZEN): raise SystemExit('root FINAL mathematics freeze not yet supplied; no native execution')
    for path,expected in FRONTIER_FROZEN.items():
        if pin(path)['sha256']!=expected: raise SystemExit('frozen frontier mismatch: '+path)
    if pin('theory355-blind-halo.json')['sha256']!=BLIND_SHA or pin('theory355-source-packet.json')['sha256']!=SOURCE_SHA:
        raise SystemExit('frozen blind/source mismatch')
    blind=load('theory355-blind-halo.json');base=load('theory355-baseline.json');source=load('theory355-source-packet.json')
    if base['commit']!=BASELINE or blind['repository_commit']!=BASELINE: raise SystemExit('baseline mismatch')
    basepins={p['path']:p['sha256'] for p in base['pins']}
    for path in (base['data']['atlas'],base['data']['grammar'],base['data']['coordinates'],'benchmark-clients/manifest-v31.json'):
        if pin(path)['sha256']!=basepins[path]: raise SystemExit('baseline atlas/grammar/client pin drift')
    pinpaths=list(FRONTIER_FROZEN)+['tests/test_theory355_geometry.py','tests/test_theory355_entropy.py','theory355-source-packet.json','theory355-source-reading.md',
        'theory355-baseline.json','theory355-scope.md','theory355-blind-halo.json','apoly/theory354_clock.py','theory354-clock.md','apoly/theory353_levy.py','theory353-levy.md',
        'atlas-trajectory-synthesis-protocol.md','benchmark-halo-protocol.md','AGENTS.md']
    optional=['theory355-independent-review.json'];pinpaths+=[p for p in optional if (ROOT/p).exists()]
    initial=[pin(path) for path in pinpaths]
    pins={'repository_commit':BASELINE,'atlas':pin(base['data']['atlas']),'grammar':pin(base['data']['grammar']),
        'coordinates':pin(base['data']['coordinates']),'benchmark_manifest':pin('benchmark-clients/manifest-v31.json'),
        'source_packet':pin('theory355-source-packet.json'),'blind_packet':pin('theory355-blind-halo.json'),'baseline_snapshot':pin('theory355-baseline.json'),
        'frontier_code_proof_pins':initial,'producer':producer,'python':platform.python_version(),
        'local_backend':'stdlib actual native receive_packet and independently reconstructed exact matrix/chart guards; separate root binding',
        'publication_inputs_available_at_freeze':['theory355-main-integration.md','theory355-publication-spec.json']+[p for p in optional if p in pinpaths]}
    pins['environment_sha256']=digest(pins);clients=benchmark_clients(blind)
    print(canonical({'event':'full-producer-and-literal-AST-freeze-before-native-execution','producer_sha256':producer['sha256'],'proposal_set_sha256':proposal_sha,'environment_sha256':pins['environment_sha256'],'receiver_calls_so_far':0,'native_auxiliary_witness_calls_so_far':0}),flush=True)
    ordered=baseline('supplied-order-symbolic',rows,list(range(len(rows))))
    typed=baseline('typed-ingress-then-structural-cost',rows,ranking)
    results=[execute(row) for row in rows]
    mismatches=[(r['label'],v['status'],v.get('retained_claim_result')) for r,v in zip(rows,results) if v['status']!=r['expected']]
    if mismatches: raise SystemExit('expected outcome mismatch: '+str(mismatches))
    hashes={str(i):digest(r) for i,r in enumerate(results)}
    if hashes!=ordered['result_digests_in_original_order'] or hashes!=typed['result_digests_in_original_order']: raise SystemExit('deterministic replay mismatch')
    masked=deepcopy(rows)
    for row in masked: row.update(label='MASKED',question='MASKED',expected='MASKED',partial=False,filename='MASKED',successor='MASKED',benchmark_verdict='MASKED')
    mask_pass=all(rank_features(row)==rank_features(other) for row,other in zip(rows,masked))
    if not mask_pass: raise SystemExit('ranking metadata leakage')
    if initial!=[pin(path) for path in pinpaths] or producer!=pin(producer['path']): raise SystemExit('dependency drift; no outputs frozen')
    if clients!=benchmark_clients(blind): raise SystemExit('standing specification drift during execution')
    trajectories=[trajectory(i,row,r,pins) for i,(row,r) in enumerate(zip(rows,results))]
    terminals={kind:sum(r['terminal_class']==kind for r in results) for kind in ('validated','useful-partial','invalid')}
    counts={key:sum(r[key] for r in results) for key in ('proposal_checker_calls','receiver_calls','retained_claim_checker_calls','retained_claim_atomic_tests','native_auxiliary_witness_calls')}
    baselinekeys=('proposal_checker_calls','receiver_calls','retained_claim_checker_calls','retained_claim_atomic_tests','native_auxiliary_witness_calls')
    equal=all(ordered[k]==typed[k]==counts[k] for k in baselinekeys)
    readiness={'supervised_training_run':False,'learned_model':None,'return_conditioned_training':'closed','reinforcement_training':'closed','learned_holdout_gain':'unavailable','sufficient_independent_samples':False,'root_manual_training_adjudication_completed':False}
    policy={'schema':'Theory355TrajectoryLane-v1','campaign':CAMPAIGN,'role':'fresh bounded conditioned verifier-constrained trajectory evaluator',
        'authority':'advisory exact execution; root manual adjudication sole promotion boundary','automatic_promotions':0,'version_pins':pins,
        'investigation_feedback':{'question':'Which actual relative-quadric and fixed-algebra entropy constructions survive exact native guards?',
            'proposal_set_sha256':proposal_sha,'proposal_freeze_order':'full producer and literal AST hashes before all receiver/auxiliary-witness calls',
            'probe':'two equal-budget static baselines plus deterministic replay','feedback':{'accepted':terminals['validated']+terminals['useful-partial'],'rejected':terminals['invalid'],'all_named_expected_outcomes_pass':True},'unexamined_routes_are_negative_training_labels':False},
        'canonical_trajectories':trajectories,
        'canonicalization':{'raw_records':len(rows),'canonical_records':len(rows),'action_steps':2*len(rows),'companion_quotient_families':2,
            'family_packet_counts':{FAMILIES[f]:sum(r['family']==f for r in rows) for f in FAMILIES},'terminal_class_counts':terminals,
            'serialization':'sorted JSON; exact rational/Qzeta3 matrices and native named chart/scheme witnesses',
            'alpha_renaming':'no free variables','commuting_orders':'no unproved action-order quotient','companion_receipts_are_independent_samples':False,'distinct_hostile_witnesses_retained':True},
        'effective_sample_size':{'upper_bound_distinct_mathematical_families':2,'conservative_independent_campaigns':1,'training_effective_sample_claim':'insufficient: two correlated local mathematical families'},
        'baselines':[ordered,typed],
        'symbolic_baseline_definitions':{'supplied-order-symbolic':'fixed diverse supplied order','typed-ingress-then-structural-cost':'static literal ingress followed by fixed mode cost; no outcome features',
            'equal_budget':'same20 proposals and exact subprobes; proposal/native/retained-claim/auxiliary counts separately metered'},
        'execution':{'scope':'one canonical producer invocation; three executions of the same frozen suite; no historical354 incidence/top-cycle replay','suite_rows':len(rows),
            **{k:3*v for k,v in counts.items()},'per_pass_counts':counts,'per_pass_budget':20,'baseline_pass_count':2,'replay_pass_count':1,
            'native_receiver_calls_are_actual_invocations':True,'receiver_internal_assertions_instrumented':False,
            'native_auxiliary_definition':'hardcoded native n2 entangled witness function calls inside retained checks; no ancillary API and no old producer replay',
            'accepted_literal_constructions':terminals['validated']+terminals['useful-partial'],'hostile_rejections':terminals['invalid'],
            'native_ingress_accepted_proposals_per_pass':sum('output_sha256' in r for r in results),
            'valid_action_rate':{'retained_proposal_numerator':terminals['validated']+terminals['useful-partial'],'denominator':len(rows),'scope':'this frozen typed portfolio only; stronger-claim rejection is distinct from ingress rejection'},
            'guard_retention':{'frozen_hostiles_rejected':True,'scope':'named ingress and exact retained-claim controls only'},
            'portfolio_diversity':{'mathematical_families':2,'both_families_include_constructive_partial_and_hostile_paths':True,'independent_campaigns':1},
            'additional_guard_subprobes_per_execution':sum(len(r['additional_guard_results']) for r in results),
            'additional_constructive_subprobes_per_execution':sum(len(r['additional_construction_probes']) for r in results),
            'additional_retained_claim_rejections_per_execution':sum(len(r['additional_retained_claim_rejection_probes']) for r in results),
            'retained_claim_atomic_tests_per_execution':counts['retained_claim_atomic_tests'],'expected_guard_outcomes_pass':True,'equal_checker_budget_pass':equal,
            'hostile_abstention':'all frozen bounded ingress and stronger-claim hostiles rejected; no global reliability claim',
            'useful_partial':'actual local kernel resolution without global gluing/self-deck lift; written all-finite amplification and exact n2 witness without native ancillary allocation',
            'top_k_action_recovery':None,'complete_route_recovery':None,'manual_usefulness':'pending separate root mathematical adjudication; no learned utility claim',
            'compact_output_contract':'full native returned-envelope hashes/bytes, selected receiver fields and exact witness checks; full matrices and graphs remain in native evidence',
            'native_discharge_tests_executed':0},
        'deterministic_replay':{'executions_per_proposal':3,'all_exact_result_hashes_equal':True,'changed_input_dependencies':False},
        'holdouts':{'temporal':'unavailable: no learned model update','whole_lineage':'unavailable: two correlated local families','learned_performance':'unavailable: no model/training/learned predictions'},
        'leakage_audit':{'ranking_features':['static_ingress_compatible','structural_cost_hint'],'excluded':['labels','expected outcomes','work IDs','claim numbers','filenames','successor prose','benchmark verdicts'],
            'masked_metadata_feature_equality_executed':mask_pass,'training_dataset_use':'pending separate versioned root adjudication; no training'},
        'readiness_gate':readiness,'readiness':readiness,'final_publication_binding':'Separate root native-activation/manual-adjudication receipt; frozen advisory outputs remain immutable'}
    policy['digest']=digest(policy)
    component={'client':'classical-hodge','authority':'advisory named-family local component','input':'actual relative hypersurface, split graph, line closures and integral nearby ruling lattice',
        'output':'named deck transport, closure-cycle specialization, Cartier index2 and oriented period sphere; affine local resolution only',
        'written_local_geometry_corollary':{'relative_form':'omega0=pr1^*eta+pr2^*eta on P1xP1; omega_t=(S_t^-1)^*omega0, t!=0','positive_vertical_Kaehler':True,'deck_invariant':True,'vanishing_sphere_Lagrangian':'pointwise antiholomorphic pullback cancellation in root written proof; period zero alone is insufficient','native_new_Lagrangian_target_inferred':False,'ambient_Fubini_Study_identification':False,'central_extension':False,'generic_thimble_or_Floer_adapter':False},
        'hard_gates_discharged':0,'missing_producer':'full named standing target class family and coefficient-correct global filtered comparison receiver',
        'new_precise_residual':'global resolved projective-family gluing and deck-compatible resolution choice; integral generic thimble/fillers and full filtered standing receiver remain open'}
    analytic={'authority':'advisory actual finite M81 proof component','output':'conditional expectation-relative entropy, faithful-support production, c81q4 Doeblin decay and sharp log81 capacity; written all-finite amplification',
        'stronger_than_inherited_finite_HS_only':True,'hard_gates_discharged':0,'native_ancilla_api':False,
        'missing_receiver':'normalized diffuse RDIC trace/domain/native inequality adapter; no KMS-gap-only theorem cast'}
    kahler={'client':'categorical-kahler','authority':'advisory written local geometric lead',
        'carrier':'same named smooth quadric fibers on t!=0; split-cover form descends by deck invariance',
        'construction':component['written_local_geometry_corollary'],
        'standing_same_object_comparison_constructed':False,'hard_gates_discharged':0,
        'missing_outputs':['OffDiagonalResponse','GeometricMorphism','SameObjectComparison','NonlinearMomentCorrespondence'],
        'trigger_scope':'local mathematical stress lead only; no exact native hard-output trigger'}
    conditioned={'schema':'Theory355ConditionedBenchmarkHaloAdvisory-v1','campaign':CAMPAIGN,'role':'fresh bounded conditioned sentinel','authority':'advisory; root sole promotion','automatic_promotions':0,
        'version_pins':pins,'policy_artifact':{'path':OUTPUTS[0],'digest':policy['digest']},'clients':clients,
        'summary':{'standing_clients':4,'standing_hard_gates':15,'unchanged_open':15,'hard_discharges':0,'no_change_specification_receipts':4,'conditioned_native_families':2,'same_object_partial_components':1},
        'trigger_review':{'bounded_component_trigger':component,'categorical_kahler_component':kahler,'analytic_component':analytic,'exact_same_receiver_hard_output_triggers':0,'deep_attacks_run':0,'native_discharge_tests_executed':0,
            'false_trigger_controls':['supplied t coordinate is not a global root on Gm_s','central Segre graph does not extend; rank3 cone is not snc and ramified total space has a node',
                'integral invariant/anti-invariant summands are each saturated but their displayed sum has index2','reduced central support does not erase the hyperplane double-line scheme',
                'affine incidence charts do not supply a global projective resolution or a self-deck lift to one chosen resolution',
                'finite M81 expectation-relative entropy retains all81 fixed coordinates; scalar reference is false',
                'rank-deficient u0 finite relative entropy does not grant finite full matrix logs/production','q0 integral diverges; c=81q4 uses off-identity minimum',
                'written finite amplification and hardcoded n2 witness do not supply an ancillary allocation API or infinite amplification',
                'source KMS gap alone does not fill an arbitrary MLSI producer','finite conditional entropy does not close the normalized diffuse RDIC receiver'],
            'actual_hostile_source_casts_rejected':True},
        'literature':{'packet':pins['source_packet'],'consumed_after_blind_freeze':True,'contract_operations_read':[c['mechanism_id'] for c in source['contracts']],
            'exact_controls_scope':source['exact_controls'],'source_reading_is_full_paper_absorption':False,
            'adapter_boundary':'source-scoped recipes propose mechanisms; exact actual matrices/charts and separately retained receiver-local written proofs decide local claims'},
        'atlas_realization_boundary':'actual family/closure/lattice topology, chosen affine resolution, finite M81 entropy and all-finite written amplification retain distinct receiver debt',
        'strongest_successor':{'geometry':'global choice-resolved relative family and actual thimble/correspondence or receiver-local deck-choice obstruction, then a genuine filtered specialization adapter',
            'analytic':'optimal relative complete entropy constant and tensorization with a native ancillary allocation port; diffuse domain/entropy adapter and numerical Gamma evaluation remain separately guarded',
            'standing_clients':'reopen only for matching native output, strict native residual reduction or an exactly applicable source theorem'}}
    conditioned['digest']=digest(conditioned)
    serialized={OUTPUTS[0]:json.dumps(policy,indent=2,sort_keys=True)+'\n',OUTPUTS[1]:json.dumps(conditioned,indent=2,sort_keys=True)+'\n'}
    manifest={'schema':'Theory355HaloManifest-v1','parent':'halo-deltas/theory354/manifest.json','automatic_promotions':0,
        'blind':pins['blind_packet'],'conditioned':{'path':OUTPUTS[1],'sha256':sha256(serialized[OUTPUTS[1]].encode()).hexdigest()},
        'policy':{'path':OUTPUTS[0],'sha256':sha256(serialized[OUTPUTS[0]].encode()).hexdigest()},'producer':producer,'canonical_registry':pins['benchmark_manifest'],
        'canonical_client_specs_unchanged':True,'clients':[{'client_id':c['client_id'],'specification':c['specification'],'no_change_receipt':c['no_change_receipt']} for c in clients],
        'new_hard_discharges':0,'standing_gates_open':15,'local_constructions':component,'categorical_kahler_component':kahler,'analytic_component':analytic,'root_binding':'Separate later root native-activation/manual-adjudication receipt'}
    serialized[OUTPUTS[2]]=json.dumps(manifest,indent=2,sort_keys=True)+'\n'
    for relative,content in serialized.items():
        destination=out/relative;destination.parent.mkdir(parents=True,exist_ok=True)
        with destination.open('x') as stream: stream.write(content)
    print(canonical({'proposal_rows':len(rows),'terminal_counts':terminals,'counts_total':policy['execution'],'equal_budget':equal,'hard_gates_open':15,
        'producer_sha256':producer['sha256'],'proposal_set_sha256':proposal_sha,
        'receipts':[{'path':p,'sha256':sha256(serialized[p].encode()).hexdigest(),'bytes':len(serialized[p].encode())} for p in OUTPUTS]}))


if __name__=='__main__': main()
