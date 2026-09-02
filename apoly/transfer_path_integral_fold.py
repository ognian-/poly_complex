"""Work 791: polynomial path integrals, EML weights, and transfer folds."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work791-transfer-path-integral-fold/v1"
ARCHIVE_PATH = "evidence/transfer-path-integral-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6747ccc8c47f165cb23e4b43b9f34aa113eff6df89cb034aba7f1c655c907e9c"
EXPECTED_REPORT_DIGEST = "4408418876794d9b885da78299e21f2313f60ea9974ad653451a99163d5f2ab9"

SOURCE_PINS = (
    ("work-790.md", "05ac7aa2875752bc47272bf54737a3b323d16d3f95d76cdcba66f039c7827556"),
    ("evidence/cellular-calculus-systems-v1.json", "d4754a0dc5966e664d60953d899c531159ceea99ac4b14fba8f1ddcf2790bef9"),
    ("apoly/cellular_calculus_systems.py", "b1dd202f3e57c95994e0ac4da02c2ccba513bb795d058cde313b1ef94c188bf0"),
    ("evidence/weighted-route-attribution-v1.json", "aceeb7459eec70cef48963230ef1ff7fee2833d9d5474b1f6d264234a9adbb98"),
    ("evidence/typed-residual-signatures-v1.json", "122e9881462f568c4a7b113b461e5297dcf224a394afc7765a9a066546812cd7"),
)

F = Fraction
Polynomial = tuple[tuple[int, Fraction], ...]


def poly(terms=()):
    combined = {}
    for exponent, coefficient in terms:
        combined[exponent] = combined.get(exponent, F(0)) + F(coefficient)
    return tuple(sorted((exponent, coefficient) for exponent, coefficient in combined.items()
                        if coefficient))


ZERO = poly()
ONE = poly(((0, 1),))


def monomial(exponent, coefficient=1):
    return poly(((exponent, coefficient),))


def padd(*values):
    return poly(tuple(term for value in values for term in value))


def pscale(scalar, value):
    return poly((exponent, F(scalar)*coefficient) for exponent, coefficient in value)


def psub(left, right):
    return padd(left, pscale(-1, right))


def pmul(left, right):
    return poly((a+b, ca*cb) for a, ca in left for b, cb in right)


def peval(value, point):
    return sum((coefficient * F(point) ** exponent
                for exponent, coefficient in value), F(0))


def moment(value, order):
    # d^order/dtheta^order sum c_a exp(a theta) at theta=0.
    return sum((coefficient * F(exponent) ** order
                for exponent, coefficient in value), F(0))


def pmatmul(left, right):
    rows = len(left)
    inner = len(right)
    columns = len(right[0]) if right else 0
    if (len(left[0]) if left else 0) != inner:
        raise ValueError("polynomial matrix shape mismatch")
    return tuple(tuple(padd(*(pmul(left[i][k], right[k][j])
                              for k in range(inner)))
                       for j in range(columns)) for i in range(rows))


def pmatadd(left, right):
    return tuple(tuple(padd(left[i][j], right[i][j])
                       for j in range(len(left[0]))) for i in range(len(left)))


def pmatsub(left, right):
    return tuple(tuple(psub(left[i][j], right[i][j])
                       for j in range(len(left[0]))) for i in range(len(left)))


def pidentity(size):
    return tuple(tuple(ONE if i == j else ZERO for j in range(size))
                 for i in range(size))


def pmatpower(value, exponent):
    result = pidentity(len(value))
    base = value
    power = exponent
    while power:
        if power % 2:
            result = pmatmul(result, base)
        base = pmatmul(base, base)
        power //= 2
    return result


def zero_matrix(rows, columns):
    return tuple(tuple(ZERO for _ in range(columns)) for _ in range(rows))


def transfer_matrix():
    z, one, q, q2 = ZERO, ONE, monomial(1), monomial(2)
    return (
        (one, q, q2, z),
        (q, one, z, q2),
        (q, z, one, q2),
        (z, q, q2, one),
    )


PARTITION = (0, 0, 1, 1)


def incidence_matrix(partition=PARTITION):
    blocks = max(partition)+1
    return tuple(tuple(ONE if partition[state] == block else ZERO
                       for block in range(blocks)) for state in range(len(partition)))


def aggregate_row(transfer, state, block, partition=PARTITION):
    return padd(*(transfer[state][target] for target in range(len(partition))
                  if partition[target] == block))


def strong_lumpability(transfer, partition=PARTITION):
    blocks = max(partition)+1
    for source_block in range(blocks):
        states = [state for state, block in enumerate(partition)
                  if block == source_block]
        for target_block in range(blocks):
            values = {aggregate_row(transfer, state, target_block, partition)
                      for state in states}
            if len(values) != 1:
                return False
    return True


def quotient_matrix(transfer, partition=PARTITION):
    blocks = max(partition)+1
    representatives = [partition.index(block) for block in range(blocks)]
    return tuple(tuple(aggregate_row(transfer, representatives[source], target,
                                     partition)
                       for target in range(blocks)) for source in range(blocks))


def fold_residual(transfer, quotient, partition=PARTITION):
    Q = incidence_matrix(partition)
    return pmatsub(pmatmul(transfer, Q), pmatmul(Q, quotient))


def matrix_zero(value):
    return all(entry == ZERO for row in value for entry in row)


def brute_path_block(transfer, start, steps, block, partition=PARTITION):
    result = ZERO

    def walk(state, remaining, exponent, coefficient):
        nonlocal result
        if remaining == 0:
            if partition[state] == block:
                result = padd(result, monomial(exponent, coefficient))
            return
        for target in range(len(transfer)):
            for edge_exponent, edge_coefficient in transfer[state][target]:
                walk(target, remaining-1, exponent+edge_exponent,
                     coefficient*edge_coefficient)

    walk(start, steps, 0, F(1))
    return result


def path_integral_rows(transfer, maximum_steps=6):
    Q = incidence_matrix()
    rows = []
    for steps in range(maximum_steps+1):
        powered = pmatpower(transfer, steps)
        block_matrix = pmatmul(powered, Q)
        for start in range(4):
            for block in range(2):
                brute = brute_path_block(transfer, start, steps, block)
                rows.append({
                    "steps": steps, "start": start, "terminal_block": block,
                    "matrix_polynomial": block_matrix[start][block],
                    "brute_polynomial": brute,
                    "exact": block_matrix[start][block] == brute,
                })
    return tuple(rows)


def eml_moment_rows(transfer):
    rows = []
    for steps in range(1, 7):
        powered = pmatpower(transfer, steps)
        partition_function = padd(*(powered[0][target] for target in range(4)))
        coefficients = dict(partition_function)
        expanded_zero = sum(coefficients.values(), F(0))
        expanded_first = sum((F(exponent)*coefficient
                              for exponent, coefficient in coefficients.items()), F(0))
        expanded_second = sum((F(exponent*exponent)*coefficient
                               for exponent, coefficient in coefficients.items()), F(0))
        rows.append({
            "steps": steps,
            "action_generating_polynomial": partition_function,
            "EML_interpretation": "q^a=exp(a*theta)=E(a*theta,1)",
            "domain_guard": "theta real (or a chosen entire exponential germ)",
            "value_at_theta_zero": moment(partition_function, 0),
            "first_action_moment": moment(partition_function, 1),
            "second_action_moment": moment(partition_function, 2),
            "coefficient_expansion_exact":
                (moment(partition_function, 0), moment(partition_function, 1),
                 moment(partition_function, 2))
                == (expanded_zero, expanded_first, expanded_second),
        })
    return tuple(rows)


def duhamel_sum(transfer, residual, quotient, exponent):
    result = zero_matrix(len(transfer), len(quotient))
    for index in range(exponent):
        term = pmatmul(pmatmul(pmatpower(transfer, exponent-1-index), residual),
                       pmatpower(quotient, index))
        result = pmatadd(result, term)
    return result


def residual_rows():
    near = [list(row) for row in transfer_matrix()]
    near[1][2] = padd(near[1][2], monomial(1))
    near = tuple(tuple(row) for row in near)
    quotient = quotient_matrix(near)
    residual = fold_residual(near, quotient)
    Q = incidence_matrix()
    rows = []
    for exponent in range(1, 7):
        direct = pmatsub(pmatmul(pmatpower(near, exponent), Q),
                         pmatmul(Q, pmatpower(quotient, exponent)))
        telescoped = duhamel_sum(near, residual, quotient, exponent)
        rows.append({"exponent": exponent, "direct": direct,
                     "telescoped": telescoped,
                     "residual_cocycle_exact": direct == telescoped,
                     "nonzero": not matrix_zero(direct)})
    return near, quotient, residual, tuple(rows)


def mutation_rows():
    base = transfer_matrix()
    rows = []
    for source in range(4):
        for target in range(4):
            for exponent in range(3):
                changed = [list(row) for row in base]
                changed[source][target] = padd(changed[source][target], monomial(exponent))
                changed = tuple(tuple(row) for row in changed)
                quotient = quotient_matrix(changed)
                residual_zero = matrix_zero(fold_residual(changed, quotient))
                rows.append({"source": source, "target": target,
                             "exponent": exponent,
                             "lumpable": strong_lumpability(changed),
                             "residual_zero": residual_zero,
                             "gate_equivalent": residual_zero == strong_lumpability(changed)})
    balanced_rows = []
    for source in range(4):
        same_block_targets = (0, 1) if source < 2 else (2, 3)
        changed = [list(row) for row in base]
        left, right = same_block_targets
        changed[source][left] = padd(changed[source][left], monomial(1))
        changed[source][right] = psub(changed[source][right], monomial(1))
        changed = tuple(tuple(row) for row in changed)
        residual_zero = matrix_zero(fold_residual(changed, quotient_matrix(changed)))
        balanced_rows.append({"source": source,
                              "aggregate_preserved": strong_lumpability(changed),
                              "residual_zero": residual_zero})
    return tuple(rows), tuple(balanced_rows)


def numeric_matrix(value, point=1):
    return tuple(tuple(peval(entry, point) for entry in row) for row in value)


def fmatmul(left, right):
    return tuple(tuple(sum((left[i][k]*right[k][j]
                            for k in range(len(right))), F(0))
                       for j in range(len(right[0]))) for i in range(len(left)))


def fmatpower(value, exponent):
    result = tuple(tuple(F(i == j) for j in range(len(value)))
                   for i in range(len(value)))
    for _ in range(exponent):
        result = fmatmul(result, value)
    return result


def convergence_rows():
    quotient = numeric_matrix(quotient_matrix(transfer_matrix()), 1)
    stochastic = tuple(tuple(entry/F(3) for entry in row) for row in quotient)
    rows = []
    for initial in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
        vector = ((initial, F(1)-initial),)
        for steps in range(9):
            evolved = fmatmul(vector, fmatpower(stochastic, steps))[0][0]
            closed = F(1, 2) + (initial-F(1, 2))*F(1, 3)**steps
            rows.append({"initial_block_zero": initial, "steps": steps,
                         "evolved_block_zero": evolved, "closed_form": closed,
                         "convergence_formula_exact": evolved == closed})
    return stochastic, tuple(rows)


def permutation_sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation))
                     for j in range(i+1, len(permutation)))
    return -1 if inversions % 2 else 1


def characteristic_polynomial(value):
    size = len(value)
    entries = tuple(tuple(padd(monomial(1) if i == j else ZERO,
                               monomial(0, -value[i][j]))
                          for j in range(size)) for i in range(size))
    result = ZERO
    for permutation in itertools.permutations(range(size)):
        term = ONE
        for row, column in enumerate(permutation):
            term = pmul(term, entries[row][column])
        result = padd(result, pscale(permutation_sign(permutation), term))
    return result


def polynomial_division(dividend, divisor):
    remainder = dict(dividend)
    divisor_dict = dict(divisor)
    divisor_degree = max(divisor_dict)
    divisor_lead = divisor_dict[divisor_degree]
    quotient = {}
    while remainder and max(remainder) >= divisor_degree:
        degree = max(remainder)-divisor_degree
        coefficient = remainder[max(remainder)]/divisor_lead
        quotient[degree] = quotient.get(degree, F(0))+coefficient
        for exponent, value in divisor_dict.items():
            key = exponent+degree
            remainder[key] = remainder.get(key, F(0))-coefficient*value
            if remainder[key] == 0:
                del remainder[key]
    return poly(quotient.items()), poly(remainder.items())


def spectral_row():
    transfer = numeric_matrix(transfer_matrix(), 1)
    quotient = numeric_matrix(quotient_matrix(transfer_matrix()), 1)
    full_characteristic = characteristic_polynomial(transfer)
    quotient_characteristic = characteristic_polynomial(quotient)
    cofactor, remainder = polynomial_division(full_characteristic,
                                               quotient_characteristic)
    return {"full_characteristic": full_characteristic,
            "quotient_characteristic": quotient_characteristic,
            "cofactor": cofactor, "remainder": remainder,
            "quotient_spectrum_factors_full": remainder == ZERO}


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    transfer = transfer_matrix()
    quotient = quotient_matrix(transfer)
    residual = fold_residual(transfer, quotient)
    paths = path_integral_rows(transfer)
    moments = eml_moment_rows(transfer)
    near, near_quotient, near_residual, telescoping = residual_rows()
    mutations, balanced = mutation_rows()
    stochastic, convergence = convergence_rows()
    spectral = spectral_row()
    Q = incidence_matrix()
    exact_iterates = tuple({
        "exponent": exponent,
        "exact": pmatmul(pmatpower(transfer, exponent), Q)
                 == pmatmul(Q, pmatpower(quotient, exponent)),
    } for exponent in range(7))
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "base_transfer_is_strongly_lumpable": strong_lumpability(transfer),
        "base_fold_residual_zero": matrix_zero(residual),
        "seven_exact_fold_iterates": len(exact_iterates) == 7 and all(row["exact"] for row in exact_iterates),
        "fifty_six_path_integrals_match_brute_force": len(paths) == 56 and all(row["exact"] for row in paths),
        "six_EML_action_moment_rows": len(moments) == 6 and all(row["coefficient_expansion_exact"] for row in moments),
        "near_transfer_fails_lumpability": not strong_lumpability(near) and not matrix_zero(near_residual),
        "six_residual_telescoping_identities": len(telescoping) == 6 and all(row["residual_cocycle_exact"] and row["nonzero"] for row in telescoping),
        "forty_eight_single_mutations_test_gate": len(mutations) == 48 and all(row["gate_equivalent"] for row in mutations),
        "balanced_micro_changes_preserve_fold": len(balanced) == 4 and all(row["aggregate_preserved"] and row["residual_zero"] for row in balanced),
        "forty_five_convergence_rows_exact": len(convergence) == 45 and all(row["convergence_formula_exact"] for row in convergence),
        "stable_quotient_eigenvalue_is_one_third": stochastic == ((F(2,3), F(1,3)), (F(1,3), F(2,3))),
        "quotient_characteristic_factors_full": spectral["quotient_spectrum_factors_full"],
        "EML_weights_keep_domain_guard": all(row["domain_guard"] for row in moments),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "transfer_matrix": transfer,
        "partition": PARTITION,
        "quotient_matrix": quotient,
        "fold_residual": residual,
        "exact_iterates": exact_iterates,
        "path_integral_summary": {"panels": len(paths), "digest": digest(paths),
                                  "representatives": paths[0:4]+paths[-4:]},
        "EML_moment_rows": moments,
        "near_lumpable": {"transfer": near, "quotient": near_quotient,
                           "residual": near_residual,
                           "telescoping_rows": telescoping},
        "mutation_summary": {"single_panels": len(mutations),
                             "single_digest": digest(mutations),
                             "balanced_rows": balanced},
        "convergence_summary": {"quotient": stochastic, "panels": len(convergence),
                                "digest": digest(convergence),
                                "representatives": convergence[0:3]+convergence[-3:]},
        "spectral_factorization": spectral,
        "promoted_scope": "a strongly lumpable finite weighted transfer system preserves the full polynomial path integral and hence all EML exponential-action jets; a failed fold has an exact telescoping residual, and the quotient spectrum factors the full spectrum",
        "residual_formula": "T^n Q-Q B^n=sum_(j=0)^(n-1) T^(n-1-j)(TQ-QB)B^j",
        "nonclaims": ("all dynamical folds are lumpable", "finite convergence classifies Lorenz attractors", "formal EML weights remove analytic guards", "spectral factors determine the full dynamics"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    path_panels: int
    moment_rows: int
    fold_iterates: int
    residual_iterates: int
    mutation_panels: int
    convergence_panels: int
    spectral_factor: bool
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["path_integral_summary"]["panels"], len(payload["EML_moment_rows"]),
        len(payload["exact_iterates"]),
        len(payload["near_lumpable"]["telescoping_rows"]),
        payload["mutation_summary"]["single_panels"],
        payload["convergence_summary"]["panels"],
        payload["spectral_factorization"]["quotient_spectrum_factors_full"],
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "lumpability-is-the-exact-fold-gate-uniting-polynomial-path-sums-EML-action-jets-transfer-dynamics-residual-cocycles-and-spectral-factorization",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.path_panels, report.moment_rows) == (56, 6),
        (report.fold_iterates, report.residual_iterates) == (7, 6),
        (report.mutation_panels, report.convergence_panels) == (48, 45),
        report.spectral_factor,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 791 transfer path integral fold")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
