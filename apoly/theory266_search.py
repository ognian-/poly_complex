"""Object-bound Theory266 producers; no record-to-operand casts or promotion."""
from copy import deepcopy
from dataclasses import asdict
import ast
import hashlib
from pathlib import Path

from theory258_constructors import GuardError, require
from theory260_planner import out
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot, digest
from theory261_extensions import RULES as R261, INTERFACES as I261, RAW as T261
from theory262_search import RULES as R262, INTERFACES as I262, RAW as T262
from theory263_search import RULES as R263, INTERFACES as I263, RAW as T263
from theory264_search import RULES as R264, INTERFACES as I264, RAW as T264, clean
from theory265_search import RULES as R265, INTERFACES as I265, RAW as T265, exact, call
from theory266_hodge import polarized_retraction, transfer_detector, join_packet
from theory266_solid import tower_check, nilpotent_inverse_check, DenominatorArray
import theory266_ac_acquisition as aq
import theory264_ac_receiver as ac
import theory265_ac_substitution as sub

RAW = ('PolarizedRetractionInput', 'SourceCoinvariantDetector', 'NamedJoinInput',
       'GrowingSolidTowerInput', 'SolidNilpotentInput', 'GrowingDenominatorInput',
       'ACRawAcquisitionInput')


def retraction(values):
    p = values[0]
    exact(p, ('injection', 'source_transport', 'target_transport', 'target_pairing'))
    return out(call(polarized_retraction, **p))


def transferred(values):
    packet, p = values
    exact(p, ('source_detector', 'source_vector'))
    result = call(transfer_detector, retraction_packet=packet, **p)
    return out({**result, 'validation_costs': {'pairing_retraction_recomputations': 1},
                'cost_scope': 'one rule call includes a full guarded retraction recomputation; not equal CPU work'})


def named_join(values):
    p = values[0]
    exact(p, ('family', 'central_t', 'unit_exponent'))
    return out(call(join_packet, **p))


def growing_solid(values):
    p = values[0]
    exact(p, ('m',))
    result = call(tower_check, **p)
    return out({'finite_polynomial_check': result,
                'authority': 'finite native polynomial identities only; source-scoped all-index proof is separate',
                'native_solid_category_evaluator': False, 'finite_prefix_proves_infinite_comparison': False,
                'automatic_promotions': 0})


def nilpotent(values):
    p = values[0]
    exact(p, ('precision', 'rows'))
    return out({**call(nilpotent_inverse_check, **p),
                'authority': 'finite exact inverse pilot, not an all-index solid limit evaluator',
                'automatic_promotions': 0})


def growing_denominators(values):
    p = values[0]
    exact(p, ('p', 'c', 'r', 's'))
    family = call(DenominatorArray, **p)
    falsifiers = []
    for bound in (0, 1, 4, 17, 64):
        point = family.global_falsifier(bound)
        scaled = None if point is None else str(family.p ** bound * family.coefficient(*point))
        falsifiers.append({'claimed_global_exponent': bound, 'coordinate': point,
                           'scaled_coefficient': scaled})
    return out(clean({'parameters': p, 'membership': family.membership(), 'falsifiers': falsifiers,
                      'authority': 'proved affine-exponent symbolic family classifier, not arbitrary infinite-array recognition',
                      'Gamma_is_assumed_conservative': False, 'automatic_promotions': 0}))


def ac_input(p):
    exact(p, ('source', 'acquisition_limits', 'native_budget', 'native_limits'))
    require(type(p['source']) is list and all(type(w) is list for w in p['source']),
            'literal word lists required')
    exact(p['acquisition_limits'], ('max_row_generator_scans', 'max_occurrence_rewrites', 'max_intermediate_word_length'))
    exact(p['native_limits'], ('max_path_length', 'max_total_relator_length', 'max_work'))
    require(type(p['native_budget']) is int and 0 <= p['native_budget'] <= 100000,
            'bounded literal native probe budget required')
    acquisition_limits = aq.AcquisitionLimits(**p['acquisition_limits'])
    native_limits = ac.Limits(**p['native_limits'])
    call(acquisition_limits.validate)
    call(native_limits.validate)
    return tuple(map(tuple, p['source'])), acquisition_limits, native_limits


def acquire_ac(values):
    p = values[0]
    source, limits, _ = ac_input(p)
    packet = call(aq.acquire, source, limits)
    encoded = clean(packet)
    value = {'input': deepcopy(p), 'acquisition': encoded, 'acquisition_digest': digest(encoded),
             'authority': 'exact raw-word acquisition; not yet a native empty-target certificate',
             'automatic_promotions': 0}
    if packet.status != 'acquired':
        value['reason'] = packet.reason
        return out(value, 'budget-stop' if packet.status == 'bounded_stop' else 'rejected')
    return out(value)


def compile_ac(values):
    """Recompute the serialized acquisition, then retain every native attempt.

    Intermediate sorts cannot be registered as raw objects. Revalidation is
    still mandatory: a cached JSON label/digest is not witness authority.
    """
    supplied = values[0]
    exact(supplied, ('input', 'acquisition', 'acquisition_digest', 'authority', 'automatic_promotions'))
    source, acquisition_limits, native_limits = ac_input(supplied['input'])
    rebuilt = call(aq.acquire, source, acquisition_limits)
    encoded = clean(rebuilt)
    validation_costs = {'acquisition_recomputations': 1,
                        'recomputed_acquisition_counters': clean(rebuilt.costs),
                        'independent_witness_validations': 0}
    expected = {'input': deepcopy(supplied['input']), 'acquisition': encoded,
                'acquisition_digest': digest(encoded),
                'authority': 'exact raw-word acquisition; not yet a native empty-target certificate',
                'automatic_promotions': 0}
    # Python equality aliases True/1 and 1.0/1. Compare canonical JSON bytes
    # through their digests as well as values, including metadata fields.
    if digest(supplied) != digest(expected) or supplied != expected or rebuilt.status != 'acquired':
        return out({'reason': 'serialized acquisition is stale or forged',
                    'validation_costs': validation_costs, 'certificate': None,
                    'automatic_promotions': 0}, 'rejected')
    # Native realization matches aq.compile_acquisition; this metered wrapper
    # additionally exposes the partial native trace on failure.
    compiler = None
    try:
        sub.evaluate_witness(source, rebuilt.witness, exclude=rebuilt.target_row)
        validation_costs['independent_witness_validations'] = 1
        compiler = sub.Compiler(source, budget=supplied['input']['native_budget'], limits=native_limits)
        for factor in rebuilt.witness.factors:
            compiler.append_factor(rebuilt.target_row, factor)
        factor_atoms = len(compiler.moves)
        acquired_endpoint = compiler.state
        while compiler.state:
            row = next((i for i, word in enumerate(compiler.state) if len(word) == 1), None)
            if row is None:
                raise ac.GuardError('acquired endpoint has no singleton frontier')
            sub.eliminate_singleton(compiler, row)
        certificate = compiler.certificate(())
        return out(clean({'certificate': certificate, 'validation_costs': validation_costs,
                          'native_costs': {'atomic_probes': compiler.atomic_probes,
                                           'acquisition_factor_atoms': factor_atoms,
                                           'collapse_atoms': len(compiler.moves) - factor_atoms,
                                           'acquired_endpoint': acquired_endpoint,
                                           'final_replay_atoms_outside_probe_budget': len(compiler.moves)},
                          'cost_scope': 'native probes plus disclosed acquisition recomputation; primitive checker calls are not equal CPU work',
                          'authority': 'exact native stable empty-target certificate, not ordinary AC',
                          'automatic_promotions': 0}))
    except ac.GuardError as error:
        return out(clean({'reason': str(error), 'validation_costs': validation_costs,
                          'partial_native': None if compiler is None else {
                              'moves': compiler.moves, 'state': compiler.state,
                              'atomic_probes': compiler.atomic_probes,
                              'work': compiler.work, 'peak_total_length': compiler.peak,
                              'warning': 'failed cost checks can leave the attempted move/cost appended before state assignment; this is not a replay certificate'},
                          'certificate': None, 'automatic_promotions': 0}), 'rejected')


RULES = (
    Rule('polarized-retraction', ('PolarizedRetractionInput',), 'PolarizedRetraction', retraction, 'T266-retraction-v1'),
    Rule('transfer-coinvariant-detector', ('PolarizedRetraction', 'SourceCoinvariantDetector'),
         'TransferredCoinvariantDetection', transferred, 'T266-transfer-detector-v1'),
    Rule('named-resolved-join', ('NamedJoinInput',), 'NamedResolvedJoinReceipt', named_join, 'T266-join-v1'),
    Rule('growing-solid-tower', ('GrowingSolidTowerInput',), 'GrowingSolidPolynomialCheck', growing_solid, 'T266-growing-solid-v1'),
    Rule('solid-nilpotent-pilot', ('SolidNilpotentInput',), 'SolidNilpotentPilot', nilpotent, 'T266-nilpotent-v1'),
    Rule('growing-denominator-family', ('GrowingDenominatorInput',), 'GrowingDenominatorComparison', growing_denominators, 'T266-denominators-v1'),
    Rule('ac-acquire-witness', ('ACRawAcquisitionInput',), 'AcquiredACWitness', acquire_ac, 'T266-ac-acquire-v1'),
    Rule('ac-compile-acquired', ('AcquiredACWitness',), 'AcquiredACCertificate', compile_ac, 'T266-ac-compile-v1'),
)

INTERFACES = (
    InterfaceSpec('polarized-retraction', ('PolarizedRetractionInput',), 'PolarizedRetraction',
                  (step('polarized-retraction', slot(0)),), (r'Construct the polarized retraction (.+?)[.?]?',)),
    InterfaceSpec('transfer-coinvariant-detector', ('PolarizedRetractionInput', 'SourceCoinvariantDetector'),
                  'TransferredCoinvariantDetection',
                  (step('transfer-coinvariant-detector', step('polarized-retraction', slot(0)), slot(1)),),
                  (r'Transfer the detector (.+?) with (.+?)[.?]?',)),
    InterfaceSpec('named-resolved-join', ('NamedJoinInput',), 'NamedResolvedJoinReceipt',
                  (step('named-resolved-join', slot(0)),), (r'Construct the named resolved join (.+?)[.?]?',)),
    InterfaceSpec('growing-solid-tower', ('GrowingSolidTowerInput',), 'GrowingSolidPolynomialCheck',
                  (step('growing-solid-tower', slot(0)),), (r'Check the growing solid tower (.+?)[.?]?',)),
    InterfaceSpec('solid-nilpotent-pilot', ('SolidNilpotentInput',), 'SolidNilpotentPilot',
                  (step('solid-nilpotent-pilot', slot(0)),), (r'Check the solid nilpotent pilot (.+?)[.?]?',)),
    InterfaceSpec('growing-denominator-family', ('GrowingDenominatorInput',), 'GrowingDenominatorComparison',
                  (step('growing-denominator-family', slot(0)),), (r'Classify the growing denominator family (.+?)[.?]?',)),
    InterfaceSpec('ac-acquire-and-compile', ('ACRawAcquisitionInput',), 'AcquiredACCertificate',
                  (step('ac-compile-acquired', step('ac-acquire-witness', slot(0))),),
                  (r'Acquire and compile the raw AC presentation (.+?)[.?]?',)),
)


def implementation_pins():
    """Static local import closure; no dynamic import/runtime completeness claim."""
    root = Path(__file__).resolve().parents[1]
    pending, seen = [Path(__file__).resolve()], {}
    while pending:
        path = pending.pop()
        if path in seen:
            continue
        raw = path.read_bytes()
        seen[path] = hashlib.sha256(raw).hexdigest()
        for node in ast.walk(ast.parse(raw)):
            names = ([node.module] if isinstance(node, ast.ImportFrom) and node.module else
                     [a.name for a in node.names] if isinstance(node, ast.Import) else [])
            for name in names:
                local = root / 'apoly' / (name.split('.')[0] + '.py')
                if local.is_file():
                    pending.append(local)
    return {str(p.relative_to(root)): sha for p, sha in sorted(seen.items())}


def engine(given):
    return SearchEngine(ObjectRegistry(given, extra_raw_types=T261 + T262 + T263 + T264 + T265 + RAW),
                        extra_rules=R261 + R262 + R263 + R264 + R265 + RULES,
                        extra_interfaces=I261 + I262 + I263 + I264 + I265 + INTERFACES,
                        pins=implementation_pins())
