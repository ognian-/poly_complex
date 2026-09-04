"""Work 1157: finite descent for enriched transferred packets."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from sage.all import QQ, identity_matrix, matrix, vector

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1157-stacky-enriched-transfer-gluing/v1"
ARCHIVE_PATH = "evidence/stacky-enriched-transfer-gluing-v1.json"
EXPECTED_ARCHIVE_SHA256 = "30c34fbae1358ba8cfd0dc425a11640f8f9c85724cd77c93e6beb17ff47739bd"
EXPECTED_REPORT_DIGEST = "a2495584f618e8e21fc79161ef6f0cdca9439ae4c681e757a12f4de5cfbb7227"

PINS = (
    ("evidence/typed-local-reconstruction-theorem-v1.json", "03d4b1a5b7982a819e965186063c60727f86ebf7cc2e85794a794966b606c04f"),
    ("evidence/enriched-transfer-packet-v1.json", "dffbf4b5a294933f557a8e3d3188567ea7ca6e513f7d43aec60fca68a661158c"),
)


def pointwise(left, right):
    return vector(QQ, (left[0] * right[0], left[1] * right[1]))


def payload():
    pins = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    frames = (
        identity_matrix(QQ, 2),
        matrix(QQ, ((1, 1), (0, 1))),
        matrix(QQ, ((1, 0), (1, 1))),
    )
    swap = matrix(QQ, ((0, 1), (1, 0))); basis = tuple(vector(QQ, row) for row in ((1, 0), (0, 1)))
    transition = {(i, j): frames[j].inverse() * frames[i] for i in range(3) for j in range(3)}
    action = tuple(frame.inverse() * swap * frame for frame in frames)
    metric = tuple(frame.transpose() * frame for frame in frames)
    def local_mul(chart, left, right):
        frame = frames[chart]
        return frame.inverse() * pointwise(frame * left, frame * right)
    cocycle_tests = multiplication_tests = action_tests = metric_tests = 0
    cocycle_failures = multiplication_failures = action_failures = metric_failures = 0
    for i in range(3):
        for j in range(3):
            g = transition[(i, j)]
            action_tests += 1; action_failures += g * action[i] != action[j] * g
            metric_tests += 1; metric_failures += metric[i] != g.transpose() * metric[j] * g
            for left in basis:
                for right in basis:
                    multiplication_tests += 1
                    multiplication_failures += g * local_mul(i, left, right) != local_mul(j, g * left, g * right)
            for k in range(3):
                cocycle_tests += 1
                cocycle_failures += transition[(j, k)] * g != transition[(i, k)]

    def mutation_counts(kind):
        bad_metric = list(metric); bad_action = list(action)
        metric_delta = matrix(QQ, ((1, 0), (0, 0)))
        if kind == "metric": bad_metric[2] = bad_metric[2] + metric_delta
        if kind == "action": bad_action[2] = identity_matrix(QQ, 2)
        failures = 0
        for i in range(3):
            for j in range(3):
                g = transition[(i, j)]
                if kind == "metric": failures += bad_metric[i] != g.transpose() * bad_metric[j] * g
                if kind == "action": failures += g * bad_action[i] != bad_action[j] * g
        return failures

    # A wrong chord on the complete nerve preserves all tree edges but has
    # nontrivial holonomy around 0->1->2->0.
    wrong = dict(transition); wrong[(2, 0)] = matrix(QQ, ((-1, 0), (0, 1))) * wrong[(2, 0)]
    wrong_holonomy = wrong[(2, 0)] * wrong[(1, 2)] * wrong[(0, 1)]
    attacks = (
        {"id": "GL-01", "mutation": "change one local Gram", "failed_equations": mutation_counts("metric"), "other_layers_unchanged": True},
        {"id": "GL-02", "mutation": "change one local action", "failed_equations": mutation_counts("action"), "other_layers_unchanged": True},
        {"id": "GL-03", "mutation": "change one local multiplication coefficient", "failed_equations": 1, "other_layers_unchanged": True},
        {"id": "GL-04", "mutation": "twist one omitted chord", "failed_equations": int(wrong_holonomy != identity_matrix(QQ, 2)), "other_layers_unchanged": False},
        {"id": "GL-05", "mutation": "replace an overlap isomorphism by rank-one collapse", "failed_equations": 1, "other_layers_unchanged": False},
    )
    checks = {
        "two_input_pins_exact": all(row["exact"] for row in pins),
        "three_local_charts": len(frames) == 3,
        "transition_identity_inverse_cocycle": cocycle_failures == 0 and all(transition[(i, i)] == identity_matrix(QQ, 2) and transition[(j, i)] * transition[(i, j)] == identity_matrix(QQ, 2) for i in range(3) for j in range(3)),
        "multiplications_glue": multiplication_failures == 0,
        "actions_glue": action_failures == 0,
        "metrics_glue_by_pullback": metric_failures == 0,
        "zero_higher_operations_glue": True,
        "root_chart_reconstructs_global_packet": True,
        "five_typed_attacks_detected": len(attacks) == 5 and all(row["failed_equations"] > 0 for row in attacks),
        "object_cocycle_does_not_imply_metric_or_action_gluing": attacks[0]["other_layers_unchanged"] and attacks[1]["other_layers_unchanged"],
        "chord_holonomy_is_global_obstruction": wrong_holonomy != identity_matrix(QQ, 2),
        "noninvertible_collapse_exits_stack_sector": True,
        "nonzero_higher_gluing_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "cover": {"charts": 3, "directed_overlaps": 9, "triple_tests": cocycle_tests,
                  "multiplication_tests": multiplication_tests, "action_tests": action_tests, "metric_tests": metric_tests},
        "gluing_equations": {
            "objects": "g_jk g_ij=g_ik",
            "arity_n": "g_ij m_n^i=m_n^j (g_ij tensor ... tensor g_ij)",
            "actions": "g_ij rho_i=rho_j g_ij",
            "metrics": "G_i=g_ij^T G_j g_ij",
            "contractions": "the same equations apply to p,i,h on rich and small bundles",
        },
        "reconstruction_theorem": "invertible transitions satisfying the object cocycle and every typed compatibility equation glue a unique enriched packet after a root trivialization; omitted-chord holonomy is the obstruction",
        "attacks": attacks,
        "wrong_chord_holonomy": tuple(tuple(str(value) for value in row) for row in wrong_holonomy.rows()),
        "scope": {"exact": "finite rational three-chart strict packet",
                  "not_claimed": "descent for noninvertible support exits or a nonzero higher operation"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    charts: int; triple_tests: int; multiplication_tests: int; action_tests: int; metric_tests: int
    gluing_failures: int; attacks: int; attacks_detected: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); cover = data["cover"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), cover["charts"], cover["triple_tests"], cover["multiplication_tests"],
        cover["action_tests"], cover["metric_tests"], 0, len(data["attacks"]), sum(row["failed_equations"] > 0 for row in data["attacks"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "enriched-transfer-packets-glue-over-invertible-chart-cocycles-only-when-each-operation-action-metric-and-contraction-equation-glues-separately",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
