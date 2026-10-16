"""Exact original 324-cochain deck-equivariant selection obstruction.

No atlas changes, imported solver execution, completed-receiver promotion, or
floating arithmetic. The old native code is a necessary input to a new probe.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json
import sys
import gzip

sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
import theory348_integral as C
import theory349_integral as P


def pin(relative):
    data = (ROOT / relative).read_bytes()
    return dict(path=relative, bytes=len(data), sha256=sha256(data).hexdigest())


def sparse(value):
    return [[a, str(q)] for a, q in sorted(value.items()) if q]


def translated(k, value, shift):
    out = {}
    for a, q in value.items():
        vertex, axes = C.decode_cell(k, a)
        new = tuple((x + y) % 3 for x, y in zip(vertex, shift))
        out[C.cell_address(new, axes)] = q
    return out


def periods(value):
    return [Q(C.evaluate(value, row)) for row in rows]


# These B_v are retained 3-cycles, produced using the historical ambient
# incidence formula. Their occurrence does not attach retained C4 cells.
rows = [C.boundary(4, {v: 1}, C.COMPLETED) for v in range(81)]
rows += [C.coordinate_inclusion(3, {axes: 1}, C.RETAINED)
         for axes in C.AXIS_SETS[3]]
assert len(rows) == 85
assert all(C.boundary(3, row) == {} for row in rows)
assert C.add(*[(row, 1) for row in rows[:81]]) == {}
assert all(len(row) == 27 and set(row.values()) == {1} for row in rows[81:])

# All actual native signed boundary columns, checked against four translation
# generators. The four generators generate the explicitly enumerated G81.
generators = [tuple(int(i == j) for i in range(4)) for j in range(4)]
boundary_checks = 0
for k in range(1, 4):
    for a in range(C.CELL_COUNTS[k]):
        boundary = C.boundary(k, {a: 1})
        for g in generators:
            assert translated(k - 1, boundary, g) == C.boundary(k, translated(k, {a: 1}, g))
            boundary_checks += 1

axis_orbits = []
for axes in C.AXIS_SETS[3]:
    start = C.cell_address((0, 0, 0, 0), axes)
    orbit = sorted(next(iter(translated(3, {start: 1}, g))) for g in C.VERTICES)
    family = sorted(C.cell_address(v, axes) for v in C.VERTICES)
    assert orbit == family and len(set(orbit)) == 81
    axis_orbits.append(dict(axes=list(axes), orbit=orbit))

family_receipts = []
for i, axes in enumerate(C.AXIS_SETS[3]):
    f = {C.cell_address(v, axes): Q(1, 27) for v in C.VERTICES}
    target = [Q(0)] * 85
    target[81 + i] = Q(1)
    assert periods(f) == target
    assert all(translated(3, f, g) == f for g in C.VERTICES)
    # Actual integer seam cochain with the prescribed complete 85 periods.
    j0 = C.top_dual()[('torus', axes)]
    assert set(j0.values()) == {1} and len(j0) == 3
    assert periods(j0) == target
    difference = C.add((f, 1), (j0, -1))
    h0 = P.arithmetic_dual_contraction(3, difference)
    assert P.arithmetic_delta(2, h0) == difference

    members = []
    average = {}
    distinct = set()
    law = {}
    for g in C.VERTICES:
        j = translated(3, j0, g)
        h = translated(2, h0, g)
        assert all(type(x) is int for x in j.values())
        assert periods(j) == target
        assert P.arithmetic_delta(2, h) == C.add((f, 1), (j, -1))
        average = C.add((average, 1), (j, Q(1, 81)))
        key = tuple(sorted(j.items()))
        distinct.add(key)
        law[key] = law.get(key, 0) + 1
        members.append(dict(shift=list(g), integral_J=sparse(j), primitive_h=sparse(h)))
    assert average == f
    assert len(distinct) == 27 and set(law.values()) == {3}
    # The law is G81 invariant as an actual finite distribution, separately
    # from its fractional expectation and from any physical/reference law.
    distribution_checks = 0
    for g in C.VERTICES:
        moved = {}
        for key, count in law.items():
            new_key = tuple(sorted(translated(3, dict(key), g).items()))
            moved[new_key] = moved.get(new_key, 0) + count
        assert moved == law
        distribution_checks += 1
    constant_integral = {a: 1 for a in axis_orbits[i]['orbit']}
    assert periods(constant_integral) == [27 * x for x in target]
    scaled = C.add((f, 27))
    assert scaled == constant_integral
    defect = C.add((j0, 1), (f, -1))
    variance = sum((q * q for q in defect.values()), Q()) / 324
    assert variance == Q(13, 1458)
    assert max(abs(q) for q in defect.values()) == Q(26, 27)
    family_receipts.append(dict(
        axes=list(axes), literal_compact_row=sparse(rows[81 + i]),
        invariant_f=sparse(f), all85_periods=[str(x) for x in target],
        seam_J=sparse(j0), primitive_h=sparse(h0),
        all81_translated_exact_primitive_witnesses=members,
        integral_invariant_compact_period_modulus=27,
        translated_J_distinct_count=27, shift_stabilizer_order=3,
        uniform81_shift_law_checks=distribution_checks,
        average_equals_f=True, average_is_integral=False,
        uniform324_cochain_squared_noise=str(variance),
        sample_sup_distance_from_mean='26/27',
        minimum_unrestricted_Work2_radius='0',
        minimum_if_integral_J_is_G81_invariant='1/27',
        invariant_nonoptimal_witness=dict(J=[], h=[], residual=sparse(f)),
        source_periods_are_preserved_in_every_random_sample=True))

# Hostile controls expose exactly which hypothesis creates the obstruction.
hostiles = {
    'drop_integrality': 'The invariant rational output J=f preserves all85 periods.',
    'drop_equivariance': 'The explicit integral seam J0 with rational primitive h0 attains radius0.',
    'drop_exact_periods_or_optimality': 'The invariant integer output0 with r=f attains radius1/27.',
    'multiply_requested_compact_period_by27': 'J=27f is invariant and integral with compactperiod27.',
    'output_the_finite_orbit': 'All27 integral outputs survive; no invariant deterministic member exists.',
    'randomize_with_uniform_G81': 'Each output is integral, every period is exact, and the law is invariant; its expectation f is nonintegral.',
    'replace_representative_by_cohomology_class': 'Every translated J0 represents the same invariant integral class; nonexistence concerns invariant representatives.',
    'conflate_homology_and_cochains': 'The old homology splitting denominator3 is a distinct receiver from cochain compact-period divisor27.'
}

# Historical completion was located by the concurrent semantic reviewer after
# this requested reconstruction was run. Preserve precedence explicitly: this
# is not a new425 impossibility theorem or a fresh literature execution family.
old374_path = 'campaign-code/theory374/integral-history/higher-extension-and-integral-selector-receipt-v1.json'
old375_path = 'campaign-code/theory375/integral-history/native-period-rigidity-entropy-receipt-v1.json'
old374 = json.loads((ROOT / old374_path).read_text())['cochain']
old375 = json.loads((ROOT / old375_path).read_text())
assert old374['invariant_integer_compact_image'] == '27Z^4'
assert old374['distinct_J_count'] == 27 and old374['exact_optimal_radius'] == 0
assert old374['all85_periods'] == [int(x) for x in family_receipts[0]['all85_periods']]
assert old374['invariant_rational_f'] == family_receipts[0]['invariant_f']
assert old374['integral_J'] == [[a, int(q)] for a, q in family_receipts[0]['seam_J']]
assert old375['all85_native_period_matrix'] == [[row.get(a, 0) for a in range(324)] for row in rows]
assert old375['entropy']['distinct_atoms'] == 27
assert old375['entropy']['minimum'] == 'log27 natural units'
current_path = 'campaign-code/theory425/integral-history/work2-degeneracy-v1.json'
current = json.loads((ROOT / current_path).read_text())
current_first_puncture = Q(current['full85_periods'][0])
assert current_first_puncture != 0
assert Q(current['globally_certified_interval'][0]) > 0
handoff_path = 'campaign-code/theory424/review-continuity/successor-pending-binding-handoff-v2.json.gz'
handoff = json.loads(gzip.decompress((ROOT / handoff_path).read_bytes()))['rows']
bindings = [{k: handoff[i][k] for k in ('current_array_index', 'binding_index',
            'commitment_id', 'facet_id', 'original_question', 'original_completion_test',
            'original_parent_completion_test')} for i in (1958, 2264)]

out = dict(
    schema='Theory425OriginalNativeEquivariantIntegralSelectorProbe-v1',
    status='PASS', automatic_promotions=0, advisory_only=True,
    authority='exact original-module reconstruction plus written finite-group obstruction; root adjudication required',
    original_receiver='retained native 3-skeleton, 324 rational/integer C3 cochains, original85 period rows, G=(Z/3)^4 address translations',
    original_C4_attached=False, native_service_added=False,
    independent_original_problem_count=1, four_coordinate_instances=4,
    new_theorem_or_execution_family_credit=0,
    first_origin='Theory374 for exact cochain obstruction/orbit; Theory375 for entropy and positive-map rigidity',
    historical_completion_precedence=dict(
        source374=pin(old374_path), source375=pin(old375_path),
        original_matrix_equal_to375=True,
        original_first_axis_input_and_section_equal_to374=True,
        already_completed=['deterministic equivariant exact integer selector obstruction',
                           'exact81 translated integral representatives and rational primitives',
                           '27 distinct atoms and rational expectation f',
                           'minimum invariant selector law Shannon entropy log27',
                           'positive uniform-tracial all-period cochain-map rigidity'],
        not_a_new425_completion=True),
    changed425_applicability=dict(
        source=pin(current_path), selected_record_id='t425-integral-history-01',
        literal_first_puncture_period=str(current_first_puncture),
        first_puncture_period_is_nonzero=True,
        invariant_test_input_requires_all_puncture_periods_zero=True,
        current_input_cannot_be_G81_invariant=True,
        current_radius_is_positive_on_its_certified_interval=True,
        conclusion='The new425 chamber is not the invariant original test input. It neither supplies a deterministic equivariant exact selector nor invalidates the374 obstruction. Its chamber/energy certificates remain separate valid scoped inputs.',
        remaining='Actual original state/core/reference-law comparison and generic retained-choice or covariant-kernel interface; full84 parameter fan and changed-weight comparisons.'),
    literal_binding_inputs=dict(manifest=pin(handoff_path), rows=bindings),
    necessary_inputs=[pin(p) for p in [
        'apoly/theory345_overlap.py', 'apoly/theory347_primary.py',
        'apoly/theory348_integral.py', 'apoly/theory349_integral.py',
        'campaign-code/theory373/root/equivariant-Work2-selector-question-v1.json',
        'campaign-code/theory373/root/primary-sources/native-averaging-derivation-v1.md',
        'campaign-code/theory425/root/selected-records-input-v2.json',
        'campaign-code/theory425/review-lanes/independent-work2-energy-output-v1.json']],
    signed_boundary_translation_checks=boundary_checks,
    literal_four_transitive81_axis_orbits=axis_orbits,
    families=family_receipts, hostile_controls=hostiles,
    theorem='No deterministic G81-equivariant integral representative selector can preserve all85 periods at these invariant rational inputs. In particular no such global Work2 optimum selector exists on a G81-stable domain containing them (uniform original weights); the unrestricted optimum is0, whereas invariant integral output forces radius at least1/27.',
    guards=[
        'The action is the actual orientation-preserving address translation action; it is not arbitrary geometric or algebraic functoriality.',
        'All three-cell cochains are cocycles on the truncated receiver; comparison to an ambient four-torus does not attach native four-cells.',
        'The invariant integral cohomology class exists, but has no invariant integral cochain representative with compactperiod1.',
        'A single nonuniform phase with fixed asymmetric weights need not have this symmetry; current425 chamber optimality remains valid.',
        'The finite invariant distribution and retained orbit do not by themselves supply any original physical state, nonlinear observer, initialization, or heat/domain comparison.',
        'Rational primitives are permitted in the actual Work2 formulation; integer primitives are not asserted.',
        'No external paper intake or new source mechanism is claimed; this executes a retained original research question using its necessary native modules.'
    ],
    successor=[
        'Specify the retained-choice or equivariant-kernel API for generic inputs and transform weights/state along with deck action.',
        'Supply the actual original state/reference law and observable/domain map before asserting that this finite randomization preserves them.',
        'Retain the full84-parameter phase fan, changed-weight frontier and cochain/cup/metric comparisons from current425.'
    ],
    broad_parent_closed=False)
target = OUT / 'native-selector-probe-v1.json'
target.write_text(json.dumps(out, sort_keys=True, indent=2) + '\n')
print(json.dumps(dict(status='PASS', output=str(target.relative_to(ROOT)),
                      boundary_checks=boundary_checks, coordinate_instances=4,
                      exact_translated_pairs=324, distinct_outputs_per_instance=27,
                      unrestricted_radius='0', invariant_integral_output_radius='1/27')))
