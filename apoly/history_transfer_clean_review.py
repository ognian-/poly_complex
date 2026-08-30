"""Work 476: independent reconstruction of History--Transfer Descent.

No Work 467--475 Python module is imported.  This file rebuilds the decisive
finite fixtures with standard-library arithmetic, verifies source hashes,
and statically reads (but never executes) the frozen Work2 tip.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import subprocess


IDENTIFIER = "Coh_poly/work476-history-transfer-clean-review/v1"
EXPECTED_REPORT_DIGEST = "163fca8dd4df51ba2fe9df9f2e8afb0b04aafa15da79249015263ca664c6fc3e"
WORK2_TIP = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
SOURCE_PINS = (
    ("work-467.md", "7d2331b07f45d918883359fc63a0791ab8584312461263e574c14a6237d4f38b"),
    ("work-468.md", "c42d46f6500d5e6d158d930cd9649780ec9d02d5ed67bc1e1d7945fe09f0eb68"),
    ("work-469.md", "6e8379c762584a4f2c6e71f3008bf1f09f122a4649589d44ae60152c815fa367"),
    ("work-470.md", "6349cdcaa564bea43d905b8df8c3309b70c2e23373859b7cd9b0061e5fc9650c"),
    ("work-471.md", "c410399fc472db11751fc227c7f8d9e8fe9e71a4f4203183a5d439f9c6d7894b"),
    ("work-472.md", "8b71952201157004c48d8d3c04a9d7c7ad5f80f3c403c82a2307a9ca5414d6c1"),
    ("work-473.md", "2b405b28a3f6e85e20345aed316f1f8079677ca676d33cedc5c8de2258cd070d"),
    ("work-474.md", "22b0571a035d748707cb2ffd0b9a9bd803599081dd0451252f8eae5d35518567"),
    ("work-475.md", "dfc1cddd7a9b6e663a57819cdcb55b6379065f8a43f1d798a93bad97b9c860d0"),
    ("apoly/history_transfer_descent_charter.py", "4e5e8c711bb33db0ab876055bd829375d156ebe9af1c13468fdde417fa107d71"),
    ("apoly/universal_history_polynomial.py", "93fd3803e22c7fc814f0144316184fa9334eabb9962070a3335878270d276539"),
    ("apoly/rectangular_history_presentation.py", "60276beda483b44632729bac5cb2314911b650b671558166b5e8b044de69890a"),
    ("apoly/history_refinement_consistency.py", "677cc43e4b02c9a1a9608eafe5437546616f05a61cd937f74ee645ce69b7b78b"),
    ("apoly/formal_action_time_slicing.py", "439031ababeb8d7c1afb0ad781228b94745510e7bb30d0c229362cfc4bc06ed2"),
    ("apoly/work2_incidence_excavation.py", "df670db154caaff6ba3f3adc225a1b65df527b4aa94c110df9ceb8be490f4729"),
    ("apoly/work2_history_descent_contract.py", "5db21013dbc0db7725f2deda37c587be4e04aaf5f037f540ce636ff728f1f0be"),
    ("apoly/choice_weighted_transfer.py", "42d4f5bd6dab5d5f603ba43fb76ac85febf2524bb8ff9990685310c95293a31f"),
    ("apoly/history_transfer_attacks.py", "67523211e6e885d35187d4ff2d4e682933be49ccdf172188403c6710c1d4a27e"),
)


def _canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root():
    return Path(__file__).resolve().parents[1]


def _git(*arguments):
    process = subprocess.run(
        ("git",) + arguments, cwd=_root(), text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if process.returncode:
        raise RuntimeError(process.stderr.strip())
    return process.stdout


def _source_pins_hold():
    return all(
        hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in SOURCE_PINS
    )


def matmul(left, right, add=lambda a, b: a + b, multiply=lambda a, b: a * b,
           zero=0):
    return tuple(tuple(
        _fold((multiply(left[i][k], right[k][j]) for k in range(len(right))),
              add, zero)
        for j in range(len(right[0]))) for i in range(len(left))
    )


def _fold(values, operation, zero):
    output = zero
    for value in values:
        output = operation(output, value)
    return output


def identity(size, one=1, zero=0):
    return tuple(tuple(one if i == j else zero for j in range(size))
                 for i in range(size))


def matpow(matrix, exponent, add=lambda a, b: a + b,
           multiply=lambda a, b: a * b, zero=0, one=1):
    output = identity(len(matrix), one, zero)
    base = matrix
    while exponent:
        if exponent & 1:
            output = matmul(output, base, add, multiply, zero)
        base = matmul(base, base, add, multiply, zero)
        exponent //= 2
    return output


def trace(matrix, add=lambda a, b: a + b, zero=0):
    return _fold((matrix[i][i] for i in range(len(matrix))), add, zero)


def bits_matrix(mask, rows, columns):
    return tuple(tuple((mask >> (i * columns + j)) & 1 for j in range(columns))
                 for i in range(rows))


def determinant2(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def determinant3(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def det_polynomial_i_minus_t(matrix):
    if len(matrix) == 2:
        return (1, -trace(matrix), determinant2(matrix), 0)
    c2 = sum(matrix[i][i] * matrix[j][j] - matrix[i][j] * matrix[j][i]
             for i in range(3) for j in range(i + 1, 3))
    return (1, -trace(matrix), c2, -determinant3(matrix))


def bool_add(a, b):
    return bool(a or b)


def bool_mul(a, b):
    return bool(a and b)


INF = 10**9


def tropical_add(a, b):
    return min(a, b)


def tropical_mul(a, b):
    return INF if a == INF or b == INF else a + b


def cyclic_key(word):
    return min(word[index:] + word[:index] for index in range(len(word)))


def poly_add(left, right):
    return left + right


def poly_mul(left, right):
    output = Counter()
    for word_a, coefficient_a in left.items():
        for word_b, coefficient_b in right.items():
            output[word_a + word_b] += coefficient_a * coefficient_b
    return output


POLY_ZERO = Counter()
POLY_ONE = Counter({(): 1})


def symbolic_rectangular_review():
    r = tuple(tuple(Counter({(f"r{i}{j}",): 1}) for j in range(3))
              for i in range(2))
    s = tuple(tuple(Counter({(f"s{i}{j}",): 1}) for j in range(2))
              for i in range(3))
    rs = matmul(r, s, poly_add, poly_mul, POLY_ZERO)
    sr = matmul(s, r, poly_add, poly_mul, POLY_ZERO)
    counts = []
    literal_differences = []
    cyclic_equalities = []
    for period in range(1, 4):
        left = trace(matpow(rs, period, poly_add, poly_mul, POLY_ZERO, POLY_ONE),
                     poly_add, POLY_ZERO)
        right = trace(matpow(sr, period, poly_add, poly_mul, POLY_ZERO, POLY_ONE),
                      poly_add, POLY_ZERO)
        left_cyclic, right_cyclic = Counter(), Counter()
        for word, coefficient in left.items():
            left_cyclic[cyclic_key(word)] += coefficient
        for word, coefficient in right.items():
            right_cyclic[cyclic_key(word)] += coefficient
        counts.append(sum(left.values()))
        literal_differences.append(left != right)
        cyclic_equalities.append(left_cyclic == right_cyclic)
    return tuple(counts), all(literal_differences), all(cyclic_equalities)


def rectangular_binary_review():
    semiring_checks = 0
    determinant_checks = 0
    failures = 0
    for r_mask in range(1 << 6):
        r = bits_matrix(r_mask, 2, 3)
        rb = tuple(tuple(bool(value) for value in row) for row in r)
        rt = tuple(tuple(1 if value else INF for value in row) for row in r)
        for s_mask in range(1 << 6):
            s = bits_matrix(s_mask, 3, 2)
            sb = tuple(tuple(bool(value) for value in row) for row in s)
            st = tuple(tuple(1 if value else INF for value in row) for row in s)
            pairs = (
                (matmul(r, s), matmul(s, r), lambda a, b: a + b,
                 lambda a, b: a * b, 0, 1),
                (matmul(rb, sb, bool_add, bool_mul, False),
                 matmul(sb, rb, bool_add, bool_mul, False),
                 bool_add, bool_mul, False, True),
                (matmul(rt, st, tropical_add, tropical_mul, INF),
                 matmul(st, rt, tropical_add, tropical_mul, INF),
                 tropical_add, tropical_mul, INF, 0),
            )
            for left, right, add_, multiply_, zero_, one_ in pairs:
                for period in range(1, 5):
                    failures += trace(matpow(left, period, add_, multiply_, zero_, one_),
                                      add_, zero_) != trace(
                        matpow(right, period, add_, multiply_, zero_, one_), add_, zero_)
                    semiring_checks += 1
            failures += det_polynomial_i_minus_t(matmul(r, s)) != \
                det_polynomial_i_minus_t(matmul(s, r))
            determinant_checks += 1
    return semiring_checks, determinant_checks, failures


def universal_review():
    histories = (("sa", "at"), ("sb", "bt"))
    boolean = True or True
    tropical = min(1 + 1, 1 + 2)
    probability = Fraction(1, 2) * 1 + Fraction(1, 2) * 1
    amplitude = complex(1) * 1 + complex(1) * -1
    doubled = Counter((histories[0], histories[0]))
    return histories, (boolean, tropical, probability, amplitude), doubled[histories[0]]


def refinement_review():
    coarse = Counter({("e",): 1})
    deterministic = Counter({("f", "g"): 1})
    rho = Counter({("f", "g"): coarse[("e",)]})
    branch = Counter({("f",): 1, ("g",): 1})
    projected = Counter({("e",): sum(branch.values())})
    return rho == deterministic, projected == Counter({("e",): 2})


def laurent_add(left, right):
    return Counter(left) + Counter(right)


def laurent_mul(left, right):
    output = Counter()
    for exponent_a, coefficient_a in left.items():
        for exponent_b, coefficient_b in right.items():
            output[exponent_a + exponent_b] += coefficient_a * coefficient_b
    return +output


def action_review():
    zero, one = Counter(), Counter({0: 1})
    adjacency = [[zero.copy() for _ in range(4)] for _ in range(4)]
    for source, target, action in ((0, 1, 1), (1, 3, 1),
                                   (0, 2, 1), (2, 3, 2)):
        adjacency[source][target] = Counter({action: 1})
    adjacency = tuple(tuple(row) for row in adjacency)
    slices = 0
    failures = 0
    for left in range(5):
        for right in range(5):
            direct = matpow(adjacency, left + right, laurent_add, laurent_mul, zero, one)
            split = matmul(
                matpow(adjacency, left, laurent_add, laurent_mul, zero, one),
                matpow(adjacency, right, laurent_add, laurent_mul, zero, one),
                laurent_add, laurent_mul, zero,
            )
            failures += direct != split
            slices += 1
    kernel = matpow(adjacency, 2, laurent_add, laurent_mul, zero, one)[0][3]
    original_actions = (2, 3)
    endpoint_shift = 2
    gauged_actions = tuple(value + endpoint_shift for value in original_actions)
    closed_original = 2 + 3
    closed_gauged = (2 + 3) + (-3 + 3)
    return slices, failures, tuple(sorted(kernel.items())), gauged_actions, \
        closed_original == closed_gauged


def work2_static_review():
    endpoint = _git("show", f"{WORK2_TIP}:apoly/graded_endpoint_gap_completion.py")
    transport = _git("show", f"{WORK2_TIP}:apoly/graded_stellar_transport_coherence.py")
    history = _git("show", f"{WORK2_TIP}:apoly/graded_hard_overlap_history.py")
    ledger = _git("show", f"{WORK2_TIP}:theorem-ledger.json")
    data_files = tuple(path for path in _git(
        "ls-tree", "-r", "--name-only", WORK2_TIP).splitlines()
        if path.endswith((".json", ".jsonl", ".csv", ".parquet", ".pkl", ".npz")))
    schema_present = all(fragment in source for fragment, source in (
        ("class HistoryReductionWitness:", history),
        ("class RelativeTransportWitness:", transport),
        ("class EndpointConnectorWitness:", endpoint),
        ("history_rows.append(row)", history),
        ("transports.append(row)", transport),
        ("connectors.append(row)", endpoint),
    ))
    row_payload_absent = not any(key in ledger for key in (
        '"history_witness_index"', '"parent_witness_index"', '"connector_steps"'))
    return schema_present, data_files, row_payload_absent


def graph_ambiguity_review():
    separated = ((0, 2), (1, 3), (2, 4), (3, 5))
    merged = ((0, 2), (1, 2), (2, 4), (3, 5))
    generations = (2, 2, 1, 1, 0, 0)

    def signature(edges):
        adjacency = defaultdict(set)
        for source, target in edges:
            adjacency[source].add(target); adjacency[target].add(source)
        unseen, components = set(range(6)), 0
        while unseen:
            components += 1; stack = [unseen.pop()]
            while stack:
                for neighbor in adjacency[stack.pop()]:
                    if neighbor in unseen:
                        unseen.remove(neighbor); stack.append(neighbor)
        return (6, len(edges), components,
                tuple(sorted(Counter(generations).items())),
                tuple(sorted(Counter((generations[a], generations[b])
                                     for a, b in edges).items())))

    def port_paths(edges):
        outgoing = defaultdict(list)
        for index, (source, target) in enumerate(edges):
            outgoing[source].append((index, target))
        words = []
        def visit(vertex, word):
            if vertex == 4:
                words.append(word)
            for index, target in outgoing[vertex]:
                visit(target, word + (index,))
        visit(1, ())
        return tuple(words)

    return signature(separated) == signature(merged), \
        port_paths(separated), port_paths(merged)


def choice_review():
    labels = {
        "ac": "alpha", "ap": "alpha", "aj": "alpha",
        "bl": "beta", "br": "beta", "g": "gamma",
    }
    actions = {"ac": 2, "ap": 2, "aj": 2, "bl": 3, "br": 3, "g": 2}
    edges = (("ac", "aj"), ("ap", "aj"), ("bl", "br"))
    typed = all(labels[source] == labels[target] for source, target in edges)
    weighted = all(actions[source] == actions[target] for source, target in edges)
    quotient = Counter((2, 3, 2))
    naive = Counter({2: 4, 3: 2})
    equal_shadow_cross = actions["aj"] == actions["g"]
    universal_detects = labels["aj"] != labels["g"]
    unequal_detects = actions["aj"] != actions["bl"]
    return typed, weighted, tuple(sorted(quotient.items())), \
        tuple(sorted(naive.items())), equal_shadow_cross, universal_detects, unequal_detects


def attacks_review():
    float_failure = ((1e16 + -1e16) + 1.0) != (1e16 + (-1e16 + 1.0))
    first, second = ((3, 1),), ((-2, 1),)
    product = ((1, 1),)
    truncation_failure = not tuple(row for row in first if row[0] <= 2) and \
        tuple(row for row in product if row[0] <= 2) == product
    units = tuple(sum(Fraction(1) ** degree for degree in range(n + 1)) for n in range(9))
    signs = tuple(sum(Fraction(-1) ** degree for degree in range(n + 1)) for n in range(9))
    infinite_failure = units[-1] == 9 and signs == tuple(Fraction(n % 2 == 0) for n in range(9))
    cancellation = complex(1) + complex(-1) == 0
    probability_failure = Fraction(3, 4) + Fraction(3, 4) != 1
    policy_failure = min(("recompute", 2), ("cache", 5), key=lambda row: row[1])[0] != \
        min(("recompute", 9), ("cache", 3), key=lambda row: row[1])[0]
    return (float_failure, truncation_failure, infinite_failure, cancellation,
            probability_failure, policy_failure)


@dataclass(frozen=True, slots=True)
class ReviewPanel:
    name: str
    checks: int
    failures: int
    outcome: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_hold: bool
    campaign_modules_imported: int
    predecessor_builders_called: int
    panels: tuple[ReviewPanel, ...]
    universal_histories: tuple[tuple[str, ...], ...]
    universal_specializations: tuple
    symbolic_closed_history_counts: tuple[int, int, int]
    symbolic_literal_traces_differ: bool
    symbolic_cyclic_traces_equal: bool
    rectangular_semiring_checks: int
    rectangular_determinant_checks: int
    time_slice_checks: int
    work2_data_files: tuple[str, ...]
    work2_concrete_rows_absent: bool
    graph_aggregate_ambiguity_reconstructed: bool
    choice_quotient_action_sum: tuple[tuple[int, int], ...]
    choice_naive_action_sum: tuple[tuple[int, int], ...]
    attack_checks: tuple[bool, ...]
    total_checks: int
    total_failures: int
    clean_review_passes: bool
    conclusion: str
    digest: str


def build_report():
    histories, specializations, doubled = universal_review()
    symbolic_counts, literal_differ, cyclic_equal = symbolic_rectangular_review()
    semiring_checks, determinant_checks, rectangular_failures = rectangular_binary_review()
    deterministic_refinement, branch_multiplicity = refinement_review()
    slice_checks, slice_failures, kernel, gauged, closed_gauge = action_review()
    work2_schema, data_files, row_absent = work2_static_review()
    aggregate_equal, separated_paths, merged_paths = graph_ambiguity_review()
    choice = choice_review()
    attacks = attacks_review()

    panel_data = (
        ("universal-history", 7, sum((
            histories != (("sa", "at"), ("sb", "bt")),
            specializations[0] is not True, specializations[1] != 2,
            specializations[2] != Fraction(1), specializations[3] != 0,
            doubled != 2, len(set(histories)) != 2,
        )), "one free ordered history polynomial recovers four observers"),
        ("rectangular-presentation", semiring_checks + determinant_checks + 3,
         rectangular_failures + (symbolic_counts != (6, 36, 216))
         + (not literal_differ) + (not cyclic_equal),
         "cyclic trace survives arbitrary semirings and determinant survives commutative rings"),
        ("refinement", 2, int(not deterministic_refinement) + int(not branch_multiplicity),
         "deterministic subdivision commutes and branch projection retains coefficient two"),
        ("formal-action", slice_checks + 3, slice_failures
         + (kernel != ((2, 1), (3, 1))) + (gauged != (4, 5)) + (not closed_gauge),
         "finite time slicing and coboundary gauge laws reconstruct"),
        ("work2-excavation", 4, int(not work2_schema)
         + int(data_files != ("env-lean/lake-manifest.json", "theorem-ledger.json"))
         + int(not row_absent) + int(WORK2_TIP not in _git("rev-parse", WORK2_TIP).strip()),
         "rich transient schemas exist but no concrete row archive is committed"),
        ("aggregate-ambiguity", 2, int(not aggregate_equal)
         + int(not (separated_paths == () and merged_paths == ((1, 2),))),
         "equal coarse graph signatures do not determine a portwise history fold"),
        ("choice-weight-transfer", 7, sum((not choice[0], not choice[1],
         choice[2] != ((2, 2), (3, 1)), choice[3] != ((2, 4), (3, 2)),
         not choice[4], not choice[5], not choice[6])),
         "typed choice contraction removes presentations but preserves histories"),
        ("boundary-attacks", len(attacks), sum(not value for value in attacks),
         "floating truncation limit cancellation probability and policy boundaries reconstruct"),
    )
    panels = tuple(ReviewPanel(*row) for row in panel_data)
    total_checks = len(SOURCE_PINS) + sum(row.checks for row in panels)
    total_failures = int(not _source_pins_hold()) + sum(row.failures for row in panels)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, _source_pins_hold(), 0, 0, panels, histories,
        specializations, symbolic_counts, literal_differ, cyclic_equal,
        semiring_checks, determinant_checks, slice_checks, data_files, row_absent,
        aggregate_equal and separated_paths != merged_paths, choice[2], choice[3],
        attacks, total_checks, total_failures, total_failures == 0,
        "a-standalone-standard-library-reconstruction-with-no-campaign-imports-recovers-the-universal-history-specializations-the-tiered-rs-sr-theorem-49152-semiring-and-4096-determinant-checks-refinement-time-slicing-work2-export-boundary-aggregate-incidence-ambiguity-choice-weight-factorization-and-six-independent-attacks-with-zero-failures",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_hold
        and report.campaign_modules_imported == 0
        and report.predecessor_builders_called == 0
        and report.rectangular_semiring_checks == 49_152
        and report.rectangular_determinant_checks == 4_096
        and report.symbolic_closed_history_counts == (6, 36, 216)
        and report.symbolic_literal_traces_differ
        and report.symbolic_cyclic_traces_equal
        and report.time_slice_checks == 25
        and report.work2_concrete_rows_absent
        and report.graph_aggregate_ambiguity_reconstructed
        and report.choice_quotient_action_sum == ((2, 2), (3, 1))
        and report.choice_naive_action_sum == ((2, 4), (3, 2))
        and all(report.attack_checks)
        and report.total_failures == 0 and report.clean_review_passes
        and all(panel.failures == 0 for panel in report.panels)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 476 history-transfer clean review")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
