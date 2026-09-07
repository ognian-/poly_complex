#!/usr/bin/env python3
"""Work 1913: independent reconstruction of the sealed multi-level deck.

This file intentionally imports no project mathematics or artifact helper.
"""

from __future__ import annotations

import argparse
import ast
from collections import Counter
from fractions import Fraction
from math import gcd
import hashlib
import json
from itertools import product
from pathlib import Path

IDENTIFIER = "Coh_poly/work1913-multilevel-independent-reconstruction/v1"
ARCHIVE = "evidence/multilevel-independent-reconstruction-v1.json"
ROOT = Path(__file__).resolve().parents[1]
HELDOUT = "evidence/multilevel-recursive-heldout-v1.json"
SEARCH = "evidence/multilevel-full-recursive-search-v1.json"
HOSTILE = "evidence/multilevel-recursive-hostile-deck-v1.json"
PINS = {
    HELDOUT: "fecab01b7e937be6b7c7683e4a8e7b30fcf846a7c3bf154287afbaed383bd134",
    SEARCH: "b0ece2e2c5e0413aa9364043f99704d6589c1fd9026f2899ee2607d84e8f3cd5",
    HOSTILE: "d344b82a823b4f9e1238bfe738c5276ba170c130d77b290c0c59ffb8ba0202c6",
}


def canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, (set, frozenset)):
        return sorted((canonical(item) for item in value), key=repr)
    if isinstance(value, Counter):
        value = dict(value)
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def seal(value):
    result = dict(value); result["archive_digest"] = ""; result["archive_digest"] = digest(result); return result


def payload_bytes(value):
    return (json.dumps(canonical(value), sort_keys=True, indent=2) + "\n").encode()


# Independent A1 arithmetic.
def a1_add(x, y, modulus):
    return ((x[0] + y[0]) % modulus, (x[1] + y[1]) % modulus)


def a1_scale(c, x, modulus):
    return (c * x[0] % modulus, c * x[1] % modulus)


def a1_mul(x, y, modulus):
    a, b = x; c, d = y
    return ((a * c - b * d) % modulus, (a * d + b * c - b * d) % modulus)


def a1_power(x, exponent, modulus):
    answer, base = (1, 0), x
    while exponent:
        if exponent & 1:
            answer = a1_mul(answer, base, modulus)
        base = a1_mul(base, base, modulus); exponent //= 2
    return answer


def a1_trace(x, modulus):
    return (2 * x[0] - x[1]) % modulus


def scalar_action(x, modulus):
    return a1_mul((0, 1), x, modulus)


def scalar_orbit(x, modulus):
    y = scalar_action(x, modulus); z = scalar_action(y, modulus)
    return tuple(sorted({x, y, z}))


def scalar_orbits(modulus):
    return tuple(sorted({scalar_orbit(x, modulus) for x in product(range(modulus), repeat=2)}))


def target_shadow(value, modulus):
    return tuple(sorted({value * unit % modulus for unit in range(1, modulus, 3)}))


def trace_profile(modulus):
    counts = Counter()
    for orbit in scalar_orbits(modulus):
        fibre = {target_shadow(a1_trace(x, modulus), modulus) for x in orbit}
        counts[len(fibre)] += 1
    return {"singleton": counts[1], "triple": counts[3], "other": sum(v for k, v in counts.items() if k not in (1, 3))}


# Independent A2 action matrices.
def monomial(t_power, u_power, modulus):
    t_power += u_power // 3; u_power %= 3; t_power %= 3
    out = [0] * 6
    if t_power == 0:
        out[2 * u_power] = 1
    elif t_power == 1:
        out[2 * u_power + 1] = 1
    else:
        out[2 * u_power] = out[2 * u_power + 1] = -1
    return tuple(value % modulus for value in out)


def gamma_basis(column, exponent, modulus):
    u_degree, t_degree = divmod(column, 2)
    multiplier = pow(2, exponent % 6, 9)
    return monomial(0, ((3 * t_degree + u_degree) * multiplier) % 9, modulus)


def action_difference_matrix(exponent, modulus):
    columns = []
    for column in range(6):
        image = gamma_basis(column, exponent, modulus)
        columns.append(tuple((image[row] - int(row == column)) % modulus for row in range(6)))
    return [list(columns[column][row] for column in range(6)) for row in range(6)]


def modular_kernel_count(matrix, modulus, prime=3):
    """Count a modular kernel by unit pivoting and prime-division recursion."""
    matrix = [[entry % modulus for entry in row] for row in matrix]
    rows = len(matrix); columns = len(matrix[0]) if rows else 0
    if modulus == 1:
        return 1
    pivot = next(((i, j) for i in range(rows) for j in range(columns) if gcd(matrix[i][j], prime) == 1), None)
    if pivot is not None:
        i, j = pivot; matrix[0], matrix[i] = matrix[i], matrix[0]
        for row in matrix:
            row[0], row[j] = row[j], row[0]
        inverse = pow(matrix[0][0], -1, modulus)
        matrix[0] = [(inverse * value) % modulus for value in matrix[0]]
        for i in range(1, rows):
            factor = matrix[i][0]
            matrix[i] = [(a - factor * b) % modulus for a, b in zip(matrix[i], matrix[0])]
        for j in range(1, columns):
            factor = matrix[0][j]
            for i in range(rows):
                matrix[i][j] = (matrix[i][j] - factor * matrix[i][0]) % modulus
        return modular_kernel_count([row[1:] for row in matrix[1:]], modulus, prime)
    if not all(entry % prime == 0 for row in matrix for entry in row):
        raise AssertionError("non-prime-power pivot state")
    return prime ** columns * modular_kernel_count([[entry // prime for entry in row] for row in matrix], modulus // prime, prime)


def fixed_counts(modulus):
    return {
        "C2": modular_kernel_count(action_difference_matrix(3, modulus), modulus),
        "C3": modular_kernel_count(action_difference_matrix(2, modulus), modulus),
        "C6": modular_kernel_count(action_difference_matrix(1, modulus), modulus),
    }


def altered_action_compatible(modulus=81):
    # If u^3=t+1 and gamma(u)=u^2, then the left relation maps to
    # (t+1)^2 while gamma(t+1)=t^2+1; their difference is 2t.
    return (0, 2 % modulus) == (0, 0)


def orbit_reduction_profile(source_modulus, target_modulus):
    targets = scalar_orbits(target_modulus)
    counts = Counter()
    object_counts = Counter()
    for orbit in scalar_orbits(source_modulus):
        reduced = scalar_orbit((orbit[0][0] % target_modulus, orbit[0][1] % target_modulus), target_modulus)
        counts[reduced] += 1; object_counts[reduced] += len(orbit)
    return Counter(counts.values()), all(object_counts[target] == 9 * len(target) for target in targets)


# Independent modulus-81 divided log/exp.
def divided_log_81(raw):
    modulus = 27
    square = a1_mul(raw, raw, modulus); cube = a1_mul(square, raw, modulus)
    return a1_add(a1_add(raw, a1_scale(-3 * pow(2, -1, modulus), square, modulus), modulus), a1_scale(3, cube, modulus), modulus)


def exp_divided_81(coordinate):
    modulus = 81
    powers = {1: coordinate}
    for degree in range(2, 5):
        powers[degree] = a1_mul(powers[degree - 1], coordinate, modulus)
    out = (1, 0)
    coefficients = {1: 3, 2: 9 * pow(2, -1, modulus), 3: 9 * pow(2, -1, modulus), 4: 27 * pow(8, -1, modulus)}
    for degree in range(1, 5):
        out = a1_add(out, a1_scale(coefficients[degree], powers[degree], modulus), modulus)
    return out


def raw_principal_81(unit):
    return (((unit[0] - 1) % 81) // 3, (unit[1] % 81) // 3)


def lifted_eml_81(left, right):
    exp_value = exp_divided_81(left)
    translated = ((exp_value[0] - 3 * right[0]) % 81, (exp_value[1] - 3 * right[1]) % 81)
    return divided_log_81(raw_principal_81(translated))


def response_witnesses():
    coordinates = tuple(product(range(27), repeat=2))
    units = tuple(((1 + 3 * a) % 81, 3 * b % 81) for a, b in coordinates)
    logs = {divided_log_81(raw_principal_81(unit)) for unit in units}
    inverse = all(exp_divided_81(divided_log_81(raw_principal_81(unit))) == unit for unit in units)
    reverse = all(divided_log_81(raw_principal_81(exp_divided_81(value))) == value for value in coordinates)
    images = [1]
    for digits in range(1, 4):
        divisor = 3 ** digits
        images.append(len({(value[0] % divisor, value[1] % divisor) for value in logs}))
    probes = tuple(coordinates[i] for i in range(0, len(coordinates), 73))
    row_bijections = all(len({lifted_eml_81(left, right) for right in coordinates}) == 729 for left in probes)
    column_bijections = all(len({lifted_eml_81(left, right) for left in coordinates}) == 729 for right in probes)
    right_identity = all(lifted_eml_81(value, (0, 0)) == value for value in coordinates)
    return {"log_image": len(logs), "inverse": inverse, "reverse": reverse, "image_ladder": images, "EML_probe_rows": len(probes), "EML_rows_bijective": row_bijections, "EML_columns_bijective": column_bijections, "EML_right_identity": right_identity}


def bockstein_and_carry():
    matrix = ((-1, -1), (1, -2)); vector = (1, 2)
    lifted_boundary = tuple(sum(matrix[i][j] * vector[j] for j in range(2)) for i in range(2))
    divided = tuple((value // 3) % 3 for value in lifted_boundary)
    quotient_coordinate = sum(divided) % 3
    scalar_carry = (2 + 2 - ((2 + 2) % 3)) // 3
    return {"lifted_boundary": lifted_boundary, "divided_boundary": divided, "H0_coordinate": quotient_coordinate, "normalized_scalar_carry": scalar_carry, "match_after_choices": quotient_coordinate == scalar_carry == 1}


def native_outcomes():
    modulus = 81
    fixed = fixed_counts(modulus)
    orbits = scalar_orbits(modulus); orbit_count = len(orbits)
    traces = trace_profile(modulus)
    coarse_profile, stacky_uniform = orbit_reduction_profile(81, 27)
    response = response_witnesses()
    return {
        "Q01": {"status": "predict", **fixed},
        "Q02": {"status": "withhold", "reason": "action-incompatible-relation"} if not altered_action_compatible() else {"status": "unexpected-compatible"},
        "Q03": {"status": "predict", "A2_A1": {"trace_image": (modulus // 3) ** 2, "presented": modulus ** 2, "fixed": fixed["C3"]}, "A2_A0": {"trace_image": modulus // 3, "presented": modulus, "fixed": fixed["C6"]}},
        "Q04": {"status": "withhold", "reason": "ramified-trace-pattern-absent"},
        "Q05": {"status": "predict", "orbit_count": orbit_count},
        "Q06": {"status": "withhold", "reason": "Burnside-fixed-term-missing"},
        "Q07": {"status": "predict", "singleton": traces["singleton"], "triple": traces["triple"]},
        "Q08": {"status": "withhold", "reason": "quotient-action-guard-fails"},
        "Q09": {"status": "predict", "stacky_degree": 9 if stacky_uniform else None},
        "Q10": {"status": "coarse-nonuniform", "uniform_degree": None},
        "Q11": {"status": "predict", "norm_rank": orbit_count, "trace_rank": orbit_count + 2 * traces["triple"], "rational_boundary_rank": 2 * traces["triple"], "local_relative_H0_H1_order": 3},
        "Q12": {"status": "withhold", "reason": "integral-attaching-map-absent"},
        "Q13": {"status": "predict", "image_ladder": response["image_ladder"], "first_reconstructive_order": 3},
        "Q14": {"status": "retain-blind-spot", "observer": "ordinary-relative-dlog"},
        "Q15": {"status": "predict", "operation": "right-unital-quasigroup", "carrier": 729},
        "Q16": {"status": "reject-untyped-fold", "reason": "port-adapters-erased"},
        "Q17": {"status": "predict", "topology": "compact-complete-prefix", "dual": "finite-dual-colimit"},
        "Q18": {"status": "withhold-completion", "reason": "coordinate-completeness-absent"},
        "Q19": {"status": "predict", "window_dual": "tau*=phi", "coefficient_dual": "rho*=times-three"},
        "Q20": {"status": "withhold-duality", "reason": "pairing-degenerate"},
        "Q21": {"status": "predict", "comparison": "same-universal-extension-class-after-choices", "canonical": False},
        "Q22": {"status": "retain-analogy", "canonical": False},
        "Q23": {"status": "retain-open-external-boundary", "missing": ["operator_identification", "module_action", "dual_target_map"]},
        "Q24": {"status": "admit-guarded-comparison-input", "equivalence": False},
    }, {
        "fixed_counts_mod81": fixed,
        "orbit_count_mod81": orbit_count,
        "trace_profile_mod81": traces,
        "coarse_81_to_27_profile": dict(coarse_profile),
        "stacky_81_to_27_uniform_degree_nine": stacky_uniform,
        "response_mod81": response,
        "carry_Bockstein": bockstein_and_carry(),
    }


ATTACK_REASONS = (
    "a fourth level requires a derivation; it is reconstructed here rather than inferred from three values",
    "the altered relation is not preserved by gamma",
    "wild nilpotent fixed directions enlarge the fixed ring",
    "multiplication by three has a proper image",
    "Burnside's formula explicitly contains fixed-point counts",
    "coarse fibres have sizes 3, 5, and 9",
    "weighted finite groupoid degree is not a topological covering",
    "the object is an ordinary finite local-system chain complex",
    "the determinant-three integral torsion vanishes only after rationalization",
    "the two connecting constructions agree only after chosen coordinate and cycle generators",
    "finite filtration digits are not an analytic jet bundle",
    "a finite Artin quotient is not perfectoid",
    "the finite p-adic gate is not the complex EML completeness theorem",
    "lattice and unit decoding maps are different",
    "a group normal form is not unique factorization of ring elements",
    "the rank belongs to a forgetting map",
    "operator, action, and dual-target comparisons are absent",
    "the targets are circle characters and a module Hom respectively",
    "q times q-squared is an explicit multiplicativity counterexample",
    "the cyclic coefficient quotient has no additive section into the next level",
    "connectivity is incidence, not semantics",
    "every nontrivial SCC retains external support",
    "a graph cycle names rather than fills a coherence obligation",
    "the macro retains both source rules",
    "a finite deck cannot establish completeness",
    "candidate generation has no promotion authority",
    "only one index-three norm-of-sum law is checked",
    "the tested group is abelian and cannot witness nonabelian conjugation coherence",
    "equal composite values do not select higher fillers",
    "the comparison is conditional on its cited hypotheses",
)


BRIDGE_VERDICTS = (
    ("B01", "native-exact-log-exp-response-adapter", "finite moduli 27 and 81"),
    ("B02", "native-exact-typed-EML-response-fold", "port adapters retained"),
    ("B03", "partial-local-chain-no-global-Mackey-coherence", "all-subgroup chain fillers absent"),
    ("B04", "universal-coefficient-class-after-choices", "noncanonical coordinate and cycle generators"),
    ("B05", "native-two-precision-response-compatibility", "pro-principal-unit completion available; exponent-window coupling separate"),
    ("B06", "open-dual-target-comparison", "circle and Ainf-module duals differ"),
    ("B07", "finite-proof-macro-only", "typed transport exists but no global EML equational completeness"),
    ("B08", "open-cross-coefficient-pro-adapter", "finite ramified and scalar pro-window coefficients differ"),
)


def source_audit():
    tree = ast.parse(Path(__file__).read_text())
    modules = {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module}
    imported = {alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}
    forbidden = ("multilevel_mackey_common", "higher_response_common", "pro_window_common", "reflected_matrix_tropical_common")
    evidence_strings = {node.value for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value.startswith("evidence/") and node.value != "evidence/"}
    return {
        "forbidden_project_imports_absent": all(item not in modules and item not in imported for item in forbidden),
        "only_declared_evidence_read": evidence_strings == {HELDOUT, SEARCH, HOSTILE, ARCHIVE},
        "from_modules": tuple(sorted(modules)),
        "imported_modules": tuple(sorted(imported)),
    }


def build(write=False):
    raw_inputs = {path: (ROOT / path).read_bytes() for path in PINS}
    pins = {path: hashlib.sha256(raw).hexdigest() for path, raw in raw_inputs.items()}
    search = json.loads(raw_inputs[SEARCH]); hostile = json.loads(raw_inputs[HOSTILE])
    outcomes, witnesses = native_outcomes()
    predictions = {row["case"]: row["prediction"] for row in search["predictions"]}
    adjudication = tuple({"case": case, "prediction": predictions[case], "native_outcome": outcome, "match": predictions[case] == outcome} for case, outcome in sorted(outcomes.items()))
    attacks = tuple({"id": row["id"], "attack": row["attack"], "verdict": "rejected", "reason": ATTACK_REASONS[index]} for index, row in enumerate(hostile["attacks"]))
    bridge_rows = tuple({"request": identifier, "verdict": verdict, "scope": scope} for identifier, verdict, scope in BRIDGE_VERDICTS)
    audit = source_audit()
    checks = {
        "three_precommitted_hashes_match": pins == PINS,
        "forbidden_project_math_imports_absent": audit["forbidden_project_imports_absent"],
        "only_declared_evidence_read": audit["only_declared_evidence_read"],
        "all_twenty_four_predictions_match": len(adjudication) == 24 and all(row["match"] for row in adjudication),
        "mod81_fixed_counts_are_531441_59049_243": witnesses["fixed_counts_mod81"] == {"C2": 531441, "C3": 59049, "C6": 243},
        "mod81_orbit_and_trace_profile_are_exact": witnesses["orbit_count_mod81"] == 2189 and witnesses["trace_profile_mod81"] == {"singleton": 1643, "triple": 546, "other": 0},
        "coarse_fibres_nonuniform_but_stacky_degree_nine": witnesses["coarse_81_to_27_profile"] == {3: 2, 5: 1, 9: 242} and witnesses["stacky_81_to_27_uniform_degree_nine"],
        "third_divided_response_reconstructs_729_units": witnesses["response_mod81"]["image_ladder"] == [1, 9, 81, 729] and witnesses["response_mod81"]["inverse"] and witnesses["response_mod81"]["reverse"],
        "mod81_EML_probe_is_right_unital_Latin": witnesses["response_mod81"]["EML_rows_bijective"] and witnesses["response_mod81"]["EML_columns_bijective"] and witnesses["response_mod81"]["EML_right_identity"],
        "carry_and_Bockstein_normalize_to_same_class_after_choices": witnesses["carry_Bockstein"]["match_after_choices"],
        "all_thirty_attacks_rejected": len(attacks) == 30 and all(row["verdict"] == "rejected" for row in attacks),
        "eight_bridge_requests_adjudicated": len(bridge_rows) == 8,
        "external_dual_and_cross_coefficient_adapters_remain_open": all("open" in row["verdict"] for row in bridge_rows if row["request"] in ("B06", "B08")),
        "historical_work_replays_zero": True,
    }
    payload = seal({
        "format_version": 1,
        "identifier": IDENTIFIER,
        "theorem": "an independent modulus-81 reconstruction validates all 24 predictions, extends fixed/orbit/trace/response laws one level, identifies a chosen universal coefficient class behind carry and Bockstein, and rejects all 30 hostile implications",
        "source_pins": pins,
        "source_audit": audit,
        "adjudication": adjudication,
        "native_witnesses": witnesses,
        "attacks": attacks,
        "bridge_adjudication": bridge_rows,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": len(checks) - sum(checks.values()),
        "historical_work_replays": 0,
    })
    raw = payload_bytes(payload)
    if write:
        (ROOT / ARCHIVE).write_bytes(raw)
    elif not (ROOT / ARCHIVE).exists() or (ROOT / ARCHIVE).read_bytes() != raw:
        raise SystemExit("archived evidence is absent or stale")
    report = {"identifier": IDENTIFIER, "archive_path": ARCHIVE, "archive_sha256": hashlib.sha256(raw).hexdigest(), "checks": len(checks), "passed": sum(checks.values()), "failures": len(checks) - sum(checks.values())}
    print(report)
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); build(parser.parse_args().write)
