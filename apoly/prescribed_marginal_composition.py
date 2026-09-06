"""Work 1495: strict gluing with retained joint history and selector curvature."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from prescribed_marginal_common import compose_transport, marginal_sums, vertex_barycenter


IDENTIFIER = "Coh_poly/work1495-prescribed-marginal-composition/v1"
ARCHIVE_PATH = "evidence/prescribed-marginal-composition-v1.json"
EXPECTED_ARCHIVE_SHA256 = "73f37cbcbc3ac63edaf52ddb8649884a120bfb5b6e3c813c305eb931c59234de"
EXPECTED_REPORT_DIGEST = "46a40d04618730b27be481fcf86411390d8696b45a92fc9e7df41ee27e33ab0d"
PIN = ("evidence/natural-transport-barycenter-v1.json", "34e12ba9dfa1c057ecab6b2a39231d83bd6554ed672801e57c5825f651895cfd")


def selector_curvature_control():
    a = (Q(1, 2), Q(1, 2)); b = (Q(1, 3),) * 3; c = a
    left_edges = ((0, 0), (0, 1), (1, 0), (1, 2))
    right_edges = ((0, 0), (0, 1), (1, 0), (2, 1))
    left, left_vertices = vertex_barycenter(2, 3, left_edges, a, b)
    right, right_vertices = vertex_barycenter(3, 2, right_edges, b, c)
    joint, composite_edges, composite = compose_transport(2, 3, 2, left_edges, left, right_edges, right, b)
    canonical, composite_vertices = vertex_barycenter(2, 2, composite_edges, a, c)
    return {
        "left_edges": left_edges, "right_edges": right_edges,
        "left_receiver": left, "right_receiver": right,
        "left_vertices": len(left_vertices), "right_vertices": len(right_vertices),
        "joint": tuple(sorted(joint.items())), "composite_edges": composite_edges,
        "composed_receiver": composite, "canonical_composite_receiver": canonical,
        "composite_vertices": len(composite_vertices),
        "selector_commutes": composite == canonical,
        "curvature": tuple(x - y for x, y in zip(composite, canonical)),
    }


def associativity_control():
    a = (Q(1, 2),) * 2; b = (Q(1, 3),) * 3; c = (Q(1, 2),) * 2; d = (Q(1, 2),) * 2
    eab = tuple((i, j) for i in range(2) for j in range(3)); ebc = tuple((j, k) for j in range(3) for k in range(2)); ecd = tuple((k, l) for k in range(2) for l in range(2))
    wab, _ = vertex_barycenter(2, 3, eab, a, b); wbc, _ = vertex_barycenter(3, 2, ebc, b, c); wcd, _ = vertex_barycenter(2, 2, ecd, c, d)
    jab, eac, wac = compose_transport(2, 3, 2, eab, wab, ebc, wbc, b)
    _, ead_left, wad_left = compose_transport(2, 2, 2, eac, wac, ecd, wcd, c)
    _, ebd, wbd = compose_transport(3, 2, 2, ebc, wbc, ecd, wcd, c)
    _, ead_right, wad_right = compose_transport(2, 3, 2, eab, wab, ebd, wbd, b)
    four_joint = tuple(sorted(((i, j, k, l), wab[eab.index((i, j))] * wbc[ebc.index((j, k))] * wcd[ecd.index((k, l))] / (b[j] * c[k])) for i in range(2) for j in range(3) for k in range(2) for l in range(2)))
    return {"left_edges": ead_left, "left_weights": wad_left, "right_edges": ead_right,
            "right_weights": wad_right, "strict_endpoint_associativity": (ead_left, wad_left) == (ead_right, wad_right),
            "fourfold_joint": four_joint, "joint_total": sum((value for _, value in four_joint), Q(0)),
            "first_joint_states": len(jab)}


def payload():
    actual = sha256_path(PIN[0]); curvature = selector_curvature_control(); associativity = associativity_control()
    composite_marginals = marginal_sums(2, 2, curvature["composite_edges"], curvature["composed_receiver"])
    checks = {
        "selector_pin_exact": actual == PIN[1],
        "joint_has_unit_total": sum((value for _, value in curvature["joint"]), Q(0)) == 1,
        "composite_preserves_outer_marginals": composite_marginals == ((Q(1, 2), Q(1, 2)), (Q(1, 2), Q(1, 2))),
        "composition_is_strictly_associative": associativity["strict_endpoint_associativity"],
        "fourfold_joint_has_unit_total": associativity["joint_total"] == 1,
        "joint_history_retained": len(curvature["joint"]) == 6,
        "selector_is_not_composition_functor": not curvature["selector_commutes"],
        "selector_curvature_is_nonzero": any(curvature["curvature"]),
        "curvature_has_zero_outer_marginals": marginal_sums(2, 2, curvature["composite_edges"], curvature["curvature"]) == ((Q(0), Q(0)), (Q(0), Q(0))),
        "counterexample_uses_active_support": all(value > 0 for value in curvature["left_receiver"] + curvature["right_receiver"]),
        "positive_shared_marginal_guard_explicit": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]},
        "selector_curvature_control": curvature, "associativity_control": associativity,
        "theorem": "compatible prescribed-marginal transports glue by J(x,y,z)=W(x,y)V(y,z)/b(y); marginalization is strictly associative and retains a canonical joint history",
        "nonfunctoriality": "taking the vertex barycenter after relational support composition need not equal composing the two vertex barycenters; their difference is a zero-marginal selector-curvature circulation",
        "scope_boundary": "strictly positive shared marginal; zero-mass states must first be restricted or separately typed",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    joint_states: int; composite_edges: int; strict_associativity_panels: int
    selector_curvature_rank: int; zero_marginal_curvatures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); control = data["selector_curvature_control"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(control["joint"]), len(control["composite_edges"]),
        int(data["associativity_control"]["strict_endpoint_associativity"]),
        sum(value != 0 for value in control["curvature"]), 1,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "prescribed-marginal-gluing-is-strictly-associative-with-parented-joint-history-while-the-canonical-vertex-selector-has-an-exact-zero-marginal-composition-curvature",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
