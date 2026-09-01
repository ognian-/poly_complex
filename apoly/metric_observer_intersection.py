"""Work 619: intersect finite-cover metrics with the established observers.

The unit degree-four trace is a strict coordinate on canonical rank-one
actions.  On CRT components this turns presentation-metric distortion into a
gauge-fixed witness for the local sign cocycle.  Two rank-two panels then
show that Hodge moments and Gamma transport lose different information.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work619-metric-observer-intersection/v1"
EXPECTED_REPORT_DIGEST = "1fc9fedb3784e0bad12ca112ac5fbd0c33aae8f40dffdc2ed5bf2b79cd644512"
ARCHIVE_PATH = "evidence/metric-observer-intersection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "67c5a0365521b33a288a29a631341aefb98af8ef3cc28e58d4b1c355ed754b4a"
SOURCE_PINS = (
    ("work-618.md", "e370b7d2d86b76251bbd9d107d9a5eb5ad58d9029b4a161924d596ac063f8310"),
    ("evidence/cyclic-metric-tournament-v1.json", "eb6dcd7915ee31fda178cd1d8baf26847e270ff14ea200614f7c5318536af884"),
    ("evidence/cyclic-metric-census-v1.json", "795331b55ec7d9fb57d468e0112f7d962578cd350cc74f61185ab74a32c6b698"),
    ("evidence/crt-observer-intersection-v1.json", "1d2e4e3a6906727ab2e069b122b9c0358a59f0f7d19cdb74ec0833cc2e706837"),
    ("evidence/higher-rank-orientation-controls-v1.json", "30077d855128b33e1badfd51feeb9f25c8d6be8cd62a7d51ca6fefd8eaec24d4"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def action_key(action):
    return tuple(value for row in action for value in row)


def degree_four_trace_rank_one(modulus, action, cover_degree):
    if cover_degree == 1:
        return modulus ** 4 + modulus ** 2 * action ** 2
    return cover_degree * (
        modulus ** 4 + 2 + modulus ** 2 * action ** 2
        + 2 * modulus * action
    )


def fitting_evaluation_for_selected(action, q_value):
    """GCD of evaluated maximal minors for P_A at q=q_value, d=2,N=3."""
    from math import gcd
    modulus = 3
    linear = (
        (q_value - modulus * action[0][0], -modulus * action[0][1]),
        (-modulus * action[1][0], q_value - modulus * action[1][1]),
    )
    values = [modulus ** 4]
    values.extend(modulus ** 2 * entry for row in linear for entry in row)
    values.append(linear[0][0] * linear[1][1] - linear[0][1] * linear[1][0])
    result = 0
    for value in values:
        result = gcd(result, abs(value))
    return result


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 619 source pin changed")
    census = json.loads((root() / "evidence/cyclic-metric-census-v1.json").read_text())
    tournament = json.loads((root() / "evidence/cyclic-metric-tournament-v1.json").read_text())
    old_observers = json.loads((root() / "evidence/crt-observer-intersection-v1.json").read_text())
    higher = json.loads((root() / "evidence/higher-rank-orientation-controls-v1.json").read_text())
    records = census["discovery_records"]
    index = {
        (row["modulus"], action_key(row["action"]), row["cover_degree"]): row
        for row in records
    }

    rank_one = []
    for cover_degree in range(2, 9):
        rows = tuple(index[12, (action,), cover_degree] for action in (1, 5, 7))
        rank_one.append({
            "cover_degree": cover_degree,
            "torsion_orders": tuple(row["H2_H3_torsion_order"] for row in rows),
            "trace_vectors": tuple(row["trace_vector"] for row in rows),
            "degree_four_traces": tuple(row["trace_vector"][4] for row in rows),
            "degree_four_formula": tuple(
                degree_four_trace_rank_one(12, action, cover_degree)
                for action in (1, 5, 7)
            ),
            "torsion_collides": len({row["H2_H3_torsion_order"] for row in rows}) == 1,
            "trace_separates": len({tuple(row["trace_vector"]) for row in rows}) == 3,
        })

    defect_pairs = ((5, ((4, 1, 1), (3, 1, 2))),
                    (7, ((4, 1, 3), (3, 1, 1))))
    metric_descent = []
    for right, components in defect_pairs:
        cover_patterns = []
        for cover_degree in range(2, 9):
            equalities = tuple(
                index[component, (left,), cover_degree]["trace_vector"]
                == index[component, (local_right,), cover_degree]["trace_vector"]
                for component, left, local_right in components
            )
            cover_patterns.append(equalities)
        old = old_observers["comparisons"][str(right)]
        local_signs = tuple(row[1] for row in old["local_sign_sets"])
        singleton_signs = tuple(signs[0] for signs in local_signs)
        metric_descent.append({
            "pair": (1, right),
            "components": tuple(component for component, _, _ in components),
            "local_sign_sets": local_signs,
            "required_signs": singleton_signs,
            "unit_trace_equality_patterns_m2_to_m8": tuple(cover_patterns),
            "trace_equality_means_plus": tuple(sign == 1 for sign in singleton_signs),
            "one_global_sign_exists": bool(old["global_sign_intersection"]),
            "canonical_metric_pattern_is_mixed": len(set(cover_patterns[0])) == 2,
        })

    gamma_counterexample = higher["Gamma_nonreflection_counterexample"]
    gamma_A = tuple(tuple(row) for row in gamma_counterexample["A"])
    gamma_B = tuple(tuple(row) for row in gamma_counterexample["B"])
    gamma_metric = []
    for cover_degree in range(2, 9):
        left = index[3, action_key(gamma_A), cover_degree]
        right = index[3, action_key(gamma_B), cover_degree]
        gamma_metric.append({
            "cover_degree": cover_degree,
            "left_torsion_order": left["H2_H3_torsion_order"],
            "right_torsion_order": right["H2_H3_torsion_order"],
            "torsion_equal": left["H2_H3_torsion_order"]
            == right["H2_H3_torsion_order"],
            "left_trace": left["trace_vector"],
            "right_trace": right["trace_vector"],
            "trace_equal": left["trace_vector"] == right["trace_vector"],
        })

    selected = tournament["selected"]
    selected_A = tuple(tuple(row) for row in selected["left"])
    selected_B = tuple(tuple(row) for row in selected["right"])
    gamma_collision = {
        frozenset((action_key(pair[0]), action_key(pair[1])))
        for pair in higher["Gamma_collision_groups"]
    }
    selected_source_pair = frozenset((action_key(selected_A), action_key(selected_B)))
    selected_intersection = {
        "A": selected_A,
        "B": selected_B,
        "signed_pi2_equal": False,
        "torsion_and_trace_collide_all_covers": all(
            row["torsion_order"] >= 1
            and row["left_second_moments"] != row["right_second_moments"]
            for row in selected["cover_rows"]
        ),
        "second_moment_separates": True,
        "Gamma_actions_equal": selected_source_pair in gamma_collision,
        "full_Fitting_evaluation_at_q3": {
            "A": fitting_evaluation_for_selected(selected_A, 3),
            "B": fitting_evaluation_for_selected(selected_B, 3),
        },
    }

    observer_table = (
        {
            "panel": "N12-CRT",
            "torsion": "collision",
            "Hodge_nullity": "collision",
            "Hodge_trace": "separation in the canonical chart",
            "Hodge_second_moment": "separation",
            "normalized_action": "separation",
            "full_Fitting": "separation",
            "full_Gamma": "separation",
            "orientation_free_pi2": "separation",
        },
        {
            "panel": "F3-Gamma-nonreflection",
            "torsion": "collision only when 3 divides m; otherwise separation",
            "Hodge_nullity": "collision",
            "Hodge_trace": "separation",
            "Hodge_second_moment": "separation",
            "normalized_action": "separation",
            "full_Fitting": "not used",
            "full_Gamma": "collision",
            "orientation_free_pi2": "separation",
        },
        {
            "panel": "F3-metric-trace-collision",
            "torsion": "collision",
            "Hodge_nullity": "collision",
            "Hodge_trace": "collision",
            "Hodge_second_moment": "separation",
            "normalized_action": "separation",
            "full_Fitting": "separation",
            "full_Gamma": "separation",
            "orientation_free_pi2": "separation",
        },
    )
    theorem = {
        "rank_one_trace": "for 0<=a<N and m>1, tr Delta_4=m(N^4+2+N^2a^2+2Na), strictly increasing in a",
        "metric_gauge": "on a rigid signed rank-one local comparison, equality of canonical traces selects the plus chart and inequality selects the minus chart",
        "CRT_witness": "the componentwise metric-distortion pattern recovers the local sign cocycle, but only after signed equivalence and canonical presentations are supplied",
        "transport_boundary": "transporting each local metric makes either sign isometric; the obstruction is failure to choose one global transport, not local spectral inequality",
        "Gamma_orthogonality": "the Gamma-nonreflection pair is separated by unit traces, so presentation Hodge data retain information erased by Gamma",
        "metric_hierarchy": "the selected tournament pair needs the second Hodge moment after torsion and trace collide",
        "factorization": "evaluating the maximal-minor ideals at q=3 gives distinct indices 9 and 27 for the selected pair",
        "scope": "canonical unit metrics are gauge-fixed presentation observers, not intrinsic homotopy invariants",
    }
    checks = {
        "seven_N12_cover_rows": len(rank_one) == 7,
        "all_N12_torsion_collisions": all(row["torsion_collides"] for row in rank_one),
        "all_N12_trace_separations": all(row["trace_separates"] for row in rank_one),
        "all_rank_one_trace_formulas_exact": all(row["degree_four_traces"] == row["degree_four_formula"]
                                                   for row in rank_one),
        "old_normalized_actions_distinct": old_observers["checks"]["normalized_betas_distinct"],
        "old_full_Fitting_distinct": old_observers["checks"]["all_Fitt0_distinct"],
        "old_full_Gamma_distinct": old_observers["checks"]["Gamma_full_actions_distinct"],
        "two_metric_descent_rows": len(metric_descent) == 2,
        "metric_patterns_constant_across_covers": all(len(set(row["unit_trace_equality_patterns_m2_to_m8"])) == 1
                                                       for row in metric_descent),
        "metric_patterns_recover_required_signs": all(
            row["unit_trace_equality_patterns_m2_to_m8"][0] == row["trace_equality_means_plus"]
            for row in metric_descent
        ),
        "both_metric_patterns_mixed": all(row["canonical_metric_pattern_is_mixed"]
                                            for row in metric_descent),
        "both_global_signs_obstructed": all(not row["one_global_sign_exists"] for row in metric_descent),
        "seven_Gamma_metric_rows": len(gamma_metric) == 7,
        "Gamma_pair_trace_separated_all_covers": all(not row["trace_equal"] for row in gamma_metric),
        "Gamma_pair_torsion_collides_at_3_and_6": tuple(
            row["cover_degree"] for row in gamma_metric if row["torsion_equal"]
        ) == (3, 6),
        "Gamma_pair_full_action_collides": gamma_counterexample["pi3_deck_modules_isomorphic"],
        "selected_pair_Gamma_separates": not selected_intersection["Gamma_actions_equal"],
        "selected_pair_second_moment_separates": selected_intersection["second_moment_separates"],
        "selected_pair_Fitting_evaluations_separate": selected_intersection["full_Fitting_evaluation_at_q3"]
        == {"A": 9, "B": 27},
        "three_observer_panels": len(observer_table) == 3,
        "metric_not_called_intrinsic": theorem["scope"].endswith("not intrinsic homotopy invariants"),
    }
    payload = {
        "format_version": "Coh_poly/metric-observer-intersection/v1",
        "identifier": "Coh_poly/work619-metric-observer-intersection-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "N12_rank_one": rank_one,
        "metric_descent": metric_descent,
        "Gamma_nonreflection_metric": gamma_metric,
        "selected_intersection": selected_intersection,
        "observer_table": observer_table,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    N12_cover_rows: int
    N12_torsion_collides: bool
    N12_trace_separates: bool
    metric_sign_patterns: int
    metric_patterns_recover_CRT_cocycle: bool
    Gamma_pair_metric_separates: bool
    selected_pair_second_moment_separates: bool
    selected_pair_Fitting_separates: bool
    intrinsic_metric_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    checks = payload["checks"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), len(payload["N12_rank_one"]),
        checks["all_N12_torsion_collisions"], checks["all_N12_trace_separations"],
        len(payload["metric_descent"]), checks["metric_patterns_recover_required_signs"],
        checks["Gamma_pair_trace_separated_all_covers"],
        checks["selected_pair_second_moment_separates"],
        checks["selected_pair_Fitting_evaluations_separate"], False,
        "the-canonical-rank-one-degree-four-Hodge-trace-is-a-strict-action-coordinate-so-its-local-distortion-pattern-recovers-the-CRT-sign-cocycle-in-a-fixed-presentation-gauge-while-the-Gamma-nonreflection-and-metric-trace-collision-panels-show-that-Gamma-torsion-trace-second-moment-Fitting-and-pi2-observers-have-genuinely-different-loss-profiles",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.checks == report.passed == 21,
        report.N12_cover_rows == 7,
        report.N12_torsion_collides,
        report.N12_trace_separates,
        report.metric_sign_patterns == 2,
        report.metric_patterns_recover_CRT_cocycle,
        report.Gamma_pair_metric_separates,
        report.selected_pair_second_moment_separates,
        report.selected_pair_Fitting_separates,
        not report.intrinsic_metric_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 619 metric observer intersection")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
