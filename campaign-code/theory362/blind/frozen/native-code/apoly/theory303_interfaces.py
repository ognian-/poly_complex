"""Three supplied native services; literal inputs never cast atlas records.

The coordinate service distinguishes actual constructed orbit membership from
conditional intrinsic pairing data. The native curvature service constructs a
restricted obstruction certificate, not a theorem excluding every K section.
"""
import theory302_interfaces as old
from theory299_interfaces import fields, rational
from theory299_transport import serial
from theory295_native import wrap, dependency_pins
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot
from theory257_adjudication import ROOT, file_sha
from theory303_hodge import coordinates
from theory303_geometry import two_block_projective_cycle
from theory303_native import construct


def coordinate_service(value):
    fields(value, ('character', 'pairings', 'membership'),
           'standard-fermat-octic-intrinsic-orbit-pairings')
    alpha = value['character']
    if (type(alpha) is not list or not 2 <= len(alpha) <= 16 or len(alpha) % 2
            or any(type(a) is not int or not 1 <= a <= 7 for a in alpha)):
        raise ValueError('even length2..16 exact character entries1..7 required')
    pairings = value['pairings']
    if type(pairings) is not list or not 1 <= len(pairings) <= 4:
        raise ValueError('one to four exact intrinsic orbit pairings required')
    pairing_values = [rational(q) for q in pairings]
    result = coordinates(tuple(alpha), pairing_values)
    membership = value['membership']
    verified = False
    if membership is not None:
        if (type(membership) is not dict
                or set(membership) != {'receiver', 'coefficients'}
                or membership['receiver'] != 'native-orbit-cycle-combination'):
            raise ValueError('membership requires an explicit native orbit combination, not an assertion')
        coefficients = membership['coefficients']
        if type(coefficients) is not list or len(coefficients) != result['gram']['rank']:
            raise ValueError('one coefficient for each actual native orbit cycle required')
        coefficients = [rational(q) for q in coefficients]
        if pairing_values != [result['gram']['diagonal']*q for q in coefficients]:
            raise ValueError('intrinsic pairings disagree with the explicit native orbit class')
        verified = True
        result['supplied_native_class'] = {
            'basis': result['gram']['basis'], 'coefficients': coefficients,
            'meaning': 'the class is defined by this actual cycle combination; not a certificate for an external unspecified class'}
    result['class_scope'] = ('whole-explicit-native-orbit-class' if verified
                             else 'orbit-projection-only')
    result['orbit_membership_verified_by_construction'] = verified
    result['intrinsic_pairings_verified_for_supplied_class'] = verified
    result['external_pairing_provenance_debt'] = not verified
    result['remaining_guard'] = (None if verified else
        'supplied rationals must be actual intrinsic pairings of the intended class; no arbitrary whole-class membership is inferred')
    result['fixed_receiver_source_premises'] = {
        'receiver': 'smooth complex Fermat octic, rational Chow correspondences',
        'finite_dimensional_motive': 'Guletskii-Pedrini math/0303170v1 prop4(iv)',
        'homologically_trivial_endomorphism_nilpotence': 'same source th2',
        'authority': 'source-authorized, combined with native exact Gram/idempotence proof',
        'source_theorems_proved_by_this_checker': False}
    return {'schema': 'Theory303FactoredOcticCoordinates-v1', 'input': value,
            'result': serial(result), 'arbitrary_period_comparison_constructed': False,
            'general_Hodge_claimed': False, 'automatic_promotions': 0}


def projective_service(value):
    fields(value, ('blocks', 'chart', 'parameter', 'component'),
           'fixed-fermat-octic-two-block-projective-family')
    blocks = value['blocks']
    if type(blocks) is not list or len(blocks) != 2:
        raise ValueError('exactly two addressed native exceptional blocks required')
    result = two_block_projective_cycle(tuple(blocks), value['chart'],
                                        rational(value['parameter']), value['component'])
    result['algebraic_constants'] = {
        'coefficient_extension': 'Q(i,a) embedded in C',
        'relations': ['i^2=-1', 'a^4=2'],
        'root_convention': 'one fixed choice of each root, shared by both blocks',
        'input_coefficient_Q_means': 'projective chart parameter, not descent of cycle equations to Q'}
    return {'schema': 'Theory303NativeProjectiveFamily-v1', 'input': value,
            'result': serial(result), 'automatic_promotions': 0}


def curvature_service(value):
    fields(value, ('x', 'y'), 'native-fixed-E-degree-two-prefix-corrections')
    result = construct({key: value[key] for key in ('x', 'y')})
    return {'schema': 'Theory303CurvatureCertificate-v1', 'input': value,
            'result': result, 'automatic_promotions': 0}


RULES = (
    Rule('factored-octic-cycle-coordinates', ('FactoredOcticCoordinateInput',),
         'FactoredOcticCoordinateCertificate', wrap(coordinate_service), 'T303-octic-coordinates-v1'),
    Rule('native-octic-projective-family', ('OcticProjectiveFamilyInput',),
         'NativeOcticProjectiveFamily', wrap(projective_service), 'T303-projective-family-v1'),
    Rule('native-coefficient-curvature', ('NativeCoefficientCurvatureInput',),
         'NativeCoefficientCurvatureCertificate', wrap(curvature_service), 'T303-coefficient-curvature-v1'))
INTERFACES = tuple(InterfaceSpec(rule.name, rule.inputs, rule.output,
                               (step(rule.name, slot(0)),)) for rule in RULES)


def pins():
    paths = ['apoly/theory303_interfaces.py', 'apoly/theory303_live_search_current.py',
             'apoly/theory303_hodge.py', 'apoly/theory303_geometry.py', 'apoly/theory303_native.py']
    return {**old.pins(), **dependency_pins(paths),
            **{path: file_sha(ROOT/path) for path in
               ('theory303-hodge.md', 'theory303-geometry.md', 'theory303-native.md')}}


def engine(given, *, include_new=True):
    inherited = old.engine([])
    base = SearchEngine(ObjectRegistry([]))
    rules = tuple(rule for key, rule in inherited._rules.items() if key not in base._rules)
    interfaces = tuple(rule for key, rule in inherited._interfaces.items() if key not in base._interfaces)
    raw = set(inherited.registry.raw_types)
    if include_new:
        rules += RULES
        interfaces += INTERFACES
        raw |= {rule.inputs[0] for rule in RULES}
    return SearchEngine(ObjectRegistry(given, extra_raw_types=raw), extra_rules=rules,
                        extra_interfaces=interfaces, pins=pins())
