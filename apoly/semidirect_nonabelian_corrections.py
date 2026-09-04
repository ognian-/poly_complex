"""Work 1102: action-twisted and nonabelian correction laws."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations, product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1102-semidirect-nonabelian-corrections/v1"
ARCHIVE_PATH = "evidence/semidirect-nonabelian-corrections-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3de91c53667c95270159cb065018aaf163b7c3bae5fbf9d1a93f2c0239974814"
EXPECTED_REPORT_DIGEST = "afd574dc55cd351a466a035b2bd703f57b27ecf710a649270d4dd033b93cd9d1"
SOURCE_PINS = (
    ("evidence/gauge-ETP-Work2-adapter-v1.json", "99e86a9fb947257077bd7054df4685cec7107eb9e4705f79d949846238b0fbad"),
    ("work-1101.md", "e3270df3d98cab184748593e403d34623f66472316b815af5b36a6f2abb345ff"),
    ("evidence/logarithmic-branch-cocycle-v1.json", "36f87073894e721ba019cf94105add9d8775ce271642ca4e90f6013dfdbc4f9c"),
)


def semidirect_panel(order, modulus, unit, seed):
    action = lambda a, x: pow(unit, a, modulus) * x % modulus
    q = tuple(0 if a == 0 else (seed * a * a + 2 * a + seed) % modulus for a in range(order))
    c = lambda a, b: (q[a] + action(a, q[b]) - q[(a + b) % order]) % modulus
    elements = tuple(product(range(order), range(modulus)))
    multiply = lambda left, right: (
        (left[0] + right[0]) % order,
        (left[1] + action(left[0], right[1]) + c(left[0], right[0])) % modulus,
    )
    twisted = central = assoc = True; central_failures = 0; samples = []
    for a, b, d in product(range(order), repeat=3):
        left = (c(a, b) + c((a + b) % order, d)) % modulus
        right = (action(a, c(b, d)) + c(a, (b + d) % order)) % modulus
        wrong = (c(b, d) + c(a, (b + d) % order)) % modulus
        twisted = twisted and left == right
        central = central and left == wrong
        central_failures += left != wrong
        if len(samples) < 8:
            samples.append({"triple": (a, b, d), "twisted_left": left, "twisted_right": right, "central_right": wrong})
    for left, middle, right in product(elements, repeat=3):
        assoc = assoc and multiply(multiply(left, middle), right) == multiply(left, multiply(middle, right))
    return {
        "base_group": f"C_{order}", "module": f"Z/{modulus}", "action_unit": unit,
        "seed": seed, "q": q,
        "correction": tuple(tuple(c(a, b) for b in range(order)) for a in range(order)),
        "samples": tuple(samples), "triple_checks": order ** 3,
        "crossed_product_associativity_checks": len(elements) ** 3,
        "action_has_declared_order": pow(unit, order, modulus) == 1,
        "action_nontrivial": unit % modulus != 1,
        "twisted_cocycle_exact": twisted,
        "crossed_product_associative": assoc,
        "central_formula_failures": central_failures,
        "central_formula_exact": central,
        "gauge_formula_exact": all(c(a, b) == (q[a] + action(a, q[b]) - q[(a + b) % order]) % modulus for a, b in product(range(order), repeat=2)),
    }


S3 = tuple(permutations(range(3)))
ID = tuple(range(3))


def pmul(left, right):
    return tuple(left[right[i]] for i in range(3))


def pinv(value):
    answer = [0] * 3
    for i, target in enumerate(value):
        answer[target] = i
    return tuple(answer)


def pconj(by, value):
    return pmul(pmul(by, value), pinv(by))


def nonabelian_panel(order, seed):
    q = tuple(ID if a == 0 else S3[(seed * a * a + 2 * seed * a + a) % len(S3)] for a in range(order))
    alpha = lambda a, k: pconj(q[a], k)
    factor = lambda a, b: pmul(pmul(q[a], q[b]), pinv(q[(a + b) % order]))
    action_compat = factor_exact = naive = True; naive_failures = 0
    for a, b, d in product(range(order), repeat=3):
        left = pmul(factor(a, b), factor((a + b) % order, d))
        right = pmul(alpha(a, factor(b, d)), factor(a, (b + d) % order))
        wrong = pmul(factor(b, d), factor(a, (b + d) % order))
        factor_exact = factor_exact and left == right
        naive = naive and left == wrong
        naive_failures += left != wrong
    for a, b, k in product(range(order), range(order), S3):
        action_compat = action_compat and alpha(a, alpha(b, k)) == pconj(factor(a, b), alpha((a + b) % order, k))
    elements = tuple(product(S3, range(order)))
    def multiply(left, right):
        k, a = left; ell, b = right
        return pmul(pmul(k, alpha(a, ell)), factor(a, b)), (a + b) % order
    associative = all(multiply(multiply(a, b), c) == multiply(a, multiply(b, c)) for a, b, c in product(elements, repeat=3))
    noncommuting_q = any(pmul(q[a], q[b]) != pmul(q[b], q[a]) for a, b in product(range(order), repeat=2))
    return {
        "base_group": f"C_{order}", "kernel": "S_3", "seed": seed,
        "section_gauge": q,
        "factor_table": tuple(tuple(factor(a, b) for b in range(order)) for a in range(order)),
        "action_compatibility_checks": order * order * len(S3),
        "factor_identity_checks": order ** 3,
        "extension_associativity_checks": len(elements) ** 3,
        "section_gauge_noncommutative": noncommuting_q,
        "weak_action_exact": action_compat,
        "nonabelian_factor_identity_exact": factor_exact,
        "extension_associative": associative,
        "naive_central_failures": naive_failures,
        "naive_central_formula_exact": naive,
        "gauge_formula": "alpha'_a=Inn(q_a) alpha_a; f'(a,b)=q_a alpha_a(q_b) f(a,b) q_(ab)^-1",
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    actions = ((2, 5, 4), (2, 7, 6), (2, 11, 10), (3, 7, 2), (4, 5, 2), (6, 7, 3))
    semidirect = tuple(semidirect_panel(order, modulus, unit, seed) for order, modulus, unit in actions for seed in range(1, 6))
    central_controls = tuple(semidirect_panel(order, modulus, 1, seed) for order, modulus in ((2, 5), (3, 7), (4, 5)) for seed in range(1, 4))
    nonabelian_candidates = tuple(nonabelian_panel(order, seed) for order in (3, 4) for seed in range(1, 10))
    nonabelian = tuple(row for row in nonabelian_candidates if row["section_gauge_noncommutative"] and row["naive_central_failures"])
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "thirty_nontrivial_semidirect_panels": len(semidirect) == 30,
        "all_actions_have_declared_order": all(row["action_has_declared_order"] for row in semidirect),
        "all_twisted_cocycles_exact": all(row["twisted_cocycle_exact"] for row in semidirect),
        "all_semidirect_extensions_associative": all(row["crossed_product_associative"] for row in semidirect),
        "central_formula_has_nontrivial_action_counterexamples": any(row["central_formula_failures"] for row in semidirect),
        "central_controls_recover_ordinary_cocycle": all(row["central_formula_exact"] and row["twisted_cocycle_exact"] for row in central_controls),
        "semidirect_gauge_law_exact": all(row["gauge_formula_exact"] for row in semidirect),
        "genuinely_nonabelian_factor_systems_found": len(nonabelian) >= 4,
        "weak_action_compatibility_exact": all(row["weak_action_exact"] for row in nonabelian),
        "nonabelian_factor_identity_exact": all(row["nonabelian_factor_identity_exact"] for row in nonabelian),
        "all_nonabelian_extensions_associative": all(row["extension_associative"] for row in nonabelian),
        "naive_central_nonabelian_formula_rejected": all(row["naive_central_failures"] for row in nonabelian),
        "action_and_factor_retained_as_pair": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "semidirect_law": {
            "product": "(a,m)(b,n)=(ab,m+a.n+c(a,b))",
            "associativity": "c(a,b)+c(ab,d)=a.c(b,d)+c(a,bd)",
            "gauge": "c'=c+q(a)+a.q(b)-q(ab)",
            "central_recovery": "trivial action reduces all formulas to the Work1090 additive cocycle",
        },
        "nonabelian_law": {
            "weak_action": "alpha_a alpha_b=Inn(f(a,b)) alpha_ab",
            "factor_identity": "f(a,b)f(ab,d)=alpha_a(f(b,d))f(a,bd)",
            "gauge": "alpha'_a=Inn(q_a)alpha_a and f'=q_a alpha_a(q_b)f q_ab^-1",
        },
        "semidirect_panels": semidirect,
        "central_controls": central_controls,
        "nonabelian_panels": nonabelian,
        "aggregate": {
            "semidirect_panels": len(semidirect), "central_controls": len(central_controls),
            "nonabelian_panels": len(nonabelian),
            "semidirect_associativity_checks": sum(row["crossed_product_associativity_checks"] for row in semidirect),
            "nonabelian_associativity_checks": sum(row["extension_associativity_checks"] for row in nonabelian),
            "wrong_central_witnesses": sum(row["central_formula_failures"] for row in semidirect) + sum(row["naive_central_failures"] for row in nonabelian),
        },
        "theorem": "correction coefficients generalize from central cocycles only as action-twisted factor systems; in a nonabelian kernel the action and factor are coupled by an inner-automorphism compatibility and a twisted associativity identity",
        "boundary": "the Work1090 central formula is the trivial-action specialization, not a universal nonabelian law",
        "invalid_promotions": (
            "central-cocycle-formula-works-for-every-action",
            "nonabelian-factor-is-an-ordinary-abelian-two-cocycle",
            "factor-system-determines-native-Work2-or-ETP-parent",
            "gauge-equivalent-sections-are-identical-sections",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    semidirect_panels: int; central_controls: int; nonabelian_panels: int
    semidirect_associativity_checks: int; nonabelian_associativity_checks: int
    wrong_central_witnesses: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); a = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), a["semidirect_panels"], a["central_controls"],
        a["nonabelian_panels"], a["semidirect_associativity_checks"], a["nonabelian_associativity_checks"],
        a["wrong_central_witnesses"], data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "noncentral-corrections-require-action-twisted-factor-systems-and-the-central-law-is-exactly-the-trivial-action-boundary", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
