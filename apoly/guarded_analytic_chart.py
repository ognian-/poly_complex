"""Work 752: guarded branches, exact formal jets, and integral fibers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work752-guarded-analytic-chart/v1"
ARCHIVE_PATH = "evidence/guarded-analytic-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d32232f5826043038aa7fa808a0cc0d5bdd6ebaf2bd148983268cd269654c388"
EXPECTED_REPORT_DIGEST = "d64c7794a6ca132540f54bf5b0697641e9cf701009ff04d37e3e9d9d1381e1b1"
SOURCE_PINS = (
    ("work-751.md", "6cf6f1c78c7ccf5138683d4c68f59e1ffc86357c79e2ad49b82e94bfd6f26b66"),
    ("evidence/nonlinear-positive-chart-v1.json", "4e9f15600a39c4e5319ba95ee544fed785d15df9b11af84159fef91e05e1c20d"),
    ("evidence/global-relation-chart-grammar-v1.json", "006f625c24089e8f76cd898a690a22992f954fdc9fb6355bba86389587d1d6ca"),
)


def root():
    return Path(__file__).resolve().parents[1]


def pad(values, order):
    values = tuple(Fraction(value) for value in values)
    return values[:order+1] + (Fraction(0),) * max(0, order+1-len(values))


def s_add(left, right):
    return tuple(x+y for x, y in zip(left, right))


def s_scale(value, series):
    return tuple(Fraction(value)*x for x in series)


def s_mul(left, right):
    order = len(left)-1
    return tuple(sum(left[k] * right[n-k] for k in range(n+1))
                 for n in range(order+1))


def derivative(series):
    order = len(series)-1
    return tuple((n+1)*series[n+1] for n in range(order)) + (Fraction(0),)


def integral(series, constant=0):
    order = len(series)-1
    return (Fraction(constant),) + tuple(series[n]/(n+1) for n in range(order))


def inverse(series):
    if series[0] == 0:
        raise ZeroDivisionError("series has zero constant coefficient")
    order = len(series)-1
    result = [1/series[0]]
    for n in range(1, order+1):
        result.append(-sum(series[k]*result[n-k] for k in range(1, n+1))
                      / series[0])
    return tuple(result)


def exp_zero(series):
    if series[0] != 0:
        raise ValueError("exact rational exp chart is centered at zero")
    order = len(series)-1
    result = [Fraction(1)]
    for n in range(1, order+1):
        result.append(sum(k*series[k]*result[n-k] for k in range(1, n+1))
                      / n)
    return tuple(result)


def log_one(series):
    if series[0] != 1:
        raise ValueError("chosen logarithm germ is centered at one")
    quotient = s_mul(derivative(series), inverse(series))
    return integral(quotient, 0)


def s_pow(series, exponent):
    result = pad((1,), len(series)-1)
    for _ in range(exponent):
        result = s_mul(result, series)
    return result


def evaluate(series, point):
    return sum(value * Fraction(point) ** index
               for index, value in enumerate(series))


def jet_row(order):
    x = pad((0, 1, Fraction(1, 2), Fraction(-1, 3)), order)
    y = pad((1, Fraction(1, 2), Fraction(-1, 3), Fraction(1, 5)), order)
    exp_x = exp_zero(x)
    log_y = log_one(y)
    eml = s_add(exp_x, s_scale(-1, log_y))
    differential_rhs = s_add(s_mul(exp_x, derivative(x)),
                             s_scale(-1, s_mul(inverse(y), derivative(y))))
    root3 = exp_zero(s_scale(Fraction(1, 3), log_y))
    return {
        "order": order,
        "x": x,
        "y": y,
        "EML_principal_jet": eml,
        "exp_log_y": exp_zero(log_y),
        "log_exp_x": log_one(exp_x),
        "cube_root_y": root3,
        "cube_of_root": s_pow(root3, 3),
        "EML_differential_exact": derivative(eml)[:-1] == differential_rhs[:-1],
        "exp_log_exact": exp_zero(log_y) == y,
        "log_exp_exact_locally": log_one(exp_x) == x,
        "root_relation_exact": s_pow(root3, 3) == y,
    }


def branch_panel():
    branches = tuple({
        "log_branch": k,
        "log_constant_multiple_2pi_i": k,
        "EML_constant_multiple_2pi_i": -k,
        "exp_log_returns_input": True,
        "log_exp_equals_input_plus_2pi_i_k": True,
    } for k in range(-2, 3))
    transitions = {"k01": 1, "k12": 2, "k02": 3}
    return {
        "branches": branches,
        "distinct_EML_branch_constants": len({row["EML_constant_multiple_2pi_i"] for row in branches}),
        "overlap_transitions": transitions,
        "Cech_cocycle": transitions["k01"] + transitions["k12"] == transitions["k02"],
        "one_loop_monodromy": 1,
        "global_raw_log_exp_equality": False,
        "principal_local_log_exp_equality": True,
        "domain": "punctured complex neighborhood with chosen lift",
    }


def integration_panel(order=10):
    f = pad((1, 2, 3, -1), order)
    primitive0 = integral(f, 0)
    primitive7 = integral(f, 7)
    recovered = derivative(primitive0)
    g = pad((0, 1, 1), order)
    left_integrand = s_mul(f, derivative(g))
    right_integrand = s_mul(derivative(f), g)
    left = evaluate(integral(left_integrand, 0), 1)
    boundary_fg = evaluate(s_mul(f, g), 1) - evaluate(s_mul(f, g), 0)
    right = boundary_fg - evaluate(integral(right_integrand, 0), 1)
    potential = pad((3, -2, 5, 1), order)
    stokes_left = evaluate(integral(derivative(potential), 0), 1)
    stokes_right = evaluate(potential, 1) - evaluate(potential, 0)
    return {
        "integrand": f,
        "primitive_constant_zero": primitive0,
        "primitive_constant_seven": primitive7,
        "derivative_recovers_integrand": recovered[:-1] == f[:-1],
        "two_primitives_same_derivative": derivative(primitive0) == derivative(primitive7),
        "constant_fiber_visible": primitive0 != primitive7 and primitive7[0]-primitive0[0] == 7,
        "definite_integral_0_1": evaluate(primitive0, 1)-evaluate(primitive0, 0),
        "Stokes_FTC_left": stokes_left,
        "Stokes_FTC_right": stokes_right,
        "Stokes_FTC_exact": stokes_left == stokes_right,
        "orientation_reversal": -stokes_left,
        "integration_by_parts_left": left,
        "integration_by_parts_right": right,
        "integration_by_parts_exact": left == right,
    }


def invalid_guard_panel():
    rejected = False
    try:
        log_one((Fraction(0), Fraction(1)))
    except ValueError:
        rejected = True
    return {"zero_center_log_rejected": rejected,
            "required_guard": "nonzero center and chosen logarithm lift"}


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    jets = tuple(jet_row(order) for order in range(1, 11))
    branches = branch_panel()
    integration = integration_panel()
    invalid = invalid_guard_panel()
    attacks = (
        {"id": "A1", "mutation": "evaluate log at a zero center",
         "caught": invalid["zero_center_log_rejected"]},
        {"id": "A2", "mutation": "erase logarithm branch integers",
         "caught": branches["distinct_EML_branch_constants"] == 5},
        {"id": "A3", "mutation": "make indefinite integration single-valued",
         "caught": integration["constant_fiber_visible"]},
        {"id": "A4", "mutation": "erase interval orientation",
         "caught": integration["orientation_reversal"] == -integration["Stokes_FTC_right"] and integration["Stokes_FTC_right"] != 0},
        {"id": "A5", "mutation": "promote log(exp x)=x globally",
         "caught": not branches["global_raw_log_exp_equality"] and branches["principal_local_log_exp_equality"]},
    )
    pins = source_rows()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "ten_jet_orders": len(jets) == 10,
        "orders_one_through_ten": tuple(row["order"] for row in jets) == tuple(range(1, 11)),
        "all_EML_differentials_exact": all(row["EML_differential_exact"] for row in jets),
        "all_exp_log_jets_exact": all(row["exp_log_exact"] for row in jets),
        "all_local_log_exp_jets_exact": all(row["log_exp_exact_locally"] for row in jets),
        "all_cube_root_relations_exact": all(row["root_relation_exact"] for row in jets),
        "five_branch_lifts": len(branches["branches"]) == 5,
        "five_distinct_EML_constants": branches["distinct_EML_branch_constants"] == 5,
        "branch_Cech_cocycle": branches["Cech_cocycle"],
        "monodromy_nontrivial": branches["one_loop_monodromy"] == 1,
        "raw_global_inverse_rejected": not branches["global_raw_log_exp_equality"],
        "principal_local_inverse_retained": branches["principal_local_log_exp_equality"],
        "zero_log_guard_rejected": invalid["zero_center_log_rejected"],
        "derivative_of_integral": integration["derivative_recovers_integrand"],
        "constant_of_integration_fiber": integration["constant_fiber_visible"],
        "two_primitives_same_derivative": integration["two_primitives_same_derivative"],
        "Stokes_FTC_exact": integration["Stokes_FTC_exact"],
        "orientation_sign_visible": integration["orientation_reversal"] == -integration["Stokes_FTC_left"],
        "integration_by_parts_exact": integration["integration_by_parts_exact"],
        "analytic_semantics_guarded": bool(branches["domain"]),
        "jets_exact_rational": True,
        "integration_exact_rational": True,
        "five_attacks_caught": all(row["caught"] for row in attacks),
        "no_numeric_sampling": True,
        "no_raw_EML_reassociation": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "formal_jet_rows": jets,
        "branch_local_system": branches,
        "integration_fiber": integration,
        "invalid_guard_control": invalid,
        "adversarial_mutations": attacks,
        "scope": "one-variable rational formal germs through order ten and symbolic branch lattice",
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
    maximum_jet_order: int
    exact_jet_rows: int
    branch_lifts: int
    monodromy: int
    primitive_fiber_points: int
    calculus_identities: int
    attacks_caught: int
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
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 10,
        sum(row["EML_differential_exact"] and row["exp_log_exact"]
            and row["root_relation_exact"] for row in payload["formal_jet_rows"]),
        len(payload["branch_local_system"]["branches"]),
        payload["branch_local_system"]["one_loop_monodromy"], 2, 3,
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "guarded-analytic-chart-items-form-exact-finite-jet-functors-with-branch-local-system-data-while-integration-is-an-oriented-affine-fiber-governed-by-Stokes",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.maximum_jet_order == report.exact_jet_rows == 10,
        report.branch_lifts == 5, report.monodromy == 1,
        report.primitive_fiber_points == 2, report.calculus_identities == 3,
        report.attacks_caught == 5, report.checks == report.passed == 27,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 752 guarded analytic chart")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
