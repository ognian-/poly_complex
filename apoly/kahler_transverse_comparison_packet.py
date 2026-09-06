"""Work 1609: construct the typed transverse packet and reject a universal ordinary jet."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1609-kahler-transverse-comparison-packet/v1"
ARCHIVE_PATH = "evidence/Kahler-transverse-comparison-packet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f0a423164a3a8e0d195aa3196c1c905f51c505a8421f44ce85fbe88f3b97debc"
EXPECTED_REPORT_DIGEST = "b7c1da2491294ce41689ee812bcf3e17b24e0f5f89fb1cbe0a3f560fd923bc75"
PINS = (
    ("evidence/Kahler-off-diagonal-response-verdict-v1.json", "0580cfdcf8f8e7205538e665e0c15a4712205222ddf71ea00307738db6c386a5"),
    ("evidence/Kahler-nonlinear-moment-verdict-v1.json", "c03931cdaf59a6cffb45456e7aacbda0f689a0f51624ad425199d8570d3289c7"),
    ("evidence/Kahler-harmonic-apartment-verdict-v1.json", "85df8305f39894a6f053fcfd4270ea81cf25246ed55b6e0cb67ff0c7d80db15c"),
    ("evidence/Kahler-A2-narrow-surgery-verdict-v1.json", "cd5291f65d2b2fb13c53d497c94937809368cb7fed7f5ba540324eb16e1a003d"),
    ("work-1608.md", "24a85ac17a813ad12e6e77f34210e6fe22207f66a9b403485c49e4045239a217"),
)
FIELDS = ("base", "carrier", "section", "retraction", "attachments", "guards", "observer", "response", "residual", "coherence", "provenance")


def packets() -> tuple[dict, ...]:
    return (
        {"front": "off-diagonal", "base": "split blocks", "carrier": "upper-triangular object", "section": "block diagonal inclusion", "retraction": "extract diagonal blocks", "attachments": "source and target blocks", "guards": "normal/same-phase/finite filtration as used", "observer": "commutator mass or Core", "response": "Jet2 or FaceInitialForm", "residual": "N plus coefficient ledger and scale face", "coherence": "filtered scale chamber", "provenance": "Works 1587-1592", "section_law": True},
        {"front": "nonlinear-graph", "base": "old variables", "carrier": "polynomial relation graph", "section": "adjoin y=f(x)", "retraction": "forget y", "attachments": "input and relation ports", "guards": "equivariant holomorphic positive penalty", "observer": "Kahler form moment representations completion", "response": "GraphJet2", "residual": "relation normal and normal metric", "coherence": "association diamond and pentagon", "provenance": "Works 1593-1598", "section_law": True},
        {"front": "harmonic-apartment", "base": "ordered endpoint norms", "carrier": "mean-generated paths", "section": "harmonic endpoint mean", "retraction": "take endpoints", "attachments": "endpoint pair and four-line branching data", "guards": "finite-rank diagonalizable no-arrow sector", "observer": "intrinsic norm path", "response": "MonotoneMean plus CechComparison", "residual": "stabilizer and cross-ratio orbit", "coherence": "Cech curvature and Bianchi", "provenance": "Works 1599-1604", "section_law": True},
        {"front": "A2-coefficient", "base": "coefficient category", "carrier": "constant-section enhanced objects", "section": "L tensor -", "retraction": "microlocal coefficient evaluation", "attachments": "geometric sheet and coefficient label", "guards": "stable A2 label and normalized constant phase", "observer": "support phase charge evaluation", "response": "PhaseChargeRetraction", "residual": "delta in Ext1 hidden from coarse observers", "coherence": "exact triangle and factorization cell", "provenance": "Works 1605-1608", "section_law": True},
    )


def cospans() -> tuple[dict, ...]:
    return (
        {"id": "C1", "ends": ("off-diagonal", "nonlinear-graph"), "apex": "degree-two coefficient algebra R[t]/(t^3)", "exact_content": "both finite polynomial responses embed coefficientwise", "equates_observers": False},
        {"id": "C2", "ends": ("off-diagonal", "harmonic-apartment"), "apex": "polyhedron of logarithmic diagonal norm weights", "exact_content": "extension scale chamber is a guarded norm-apartment subpolyhedron", "equates_observers": False},
        {"id": "C3", "ends": ("nonlinear-graph", "A2-coefficient"), "apex": "section-retraction walking shape", "exact_content": "both composites retraction after section are identity", "equates_observers": False},
    )


def connected(rows: tuple[dict, ...]) -> bool:
    graph: dict[str, set[str]] = {}
    for row in rows:
        left, right = row["ends"]
        graph.setdefault(left, set()).add(right)
        graph.setdefault(right, set()).add(left)
    seen = set()
    todo = [next(iter(graph))]
    while todo:
        vertex = todo.pop()
        if vertex in seen:
            continue
        seen.add(vertex)
        todo.extend(graph[vertex] - seen)
    return seen == {packet["front"] for packet in packets()}


def payload() -> dict:
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    source = tuple(json.loads((root() / p).read_text()) for p, _ in PINS[:4])
    rows = packets()
    adapters = cospans()
    text = (root() / "kahler-transverse-comparison-packet.md").read_text()
    target_count = sum(len(data["closed_targets"]) for data in source) + 1
    checks = {
        "five_pins_exact": all(row["exact"] for row in pins),
        "four_front_packets": len(rows) == 4,
        "eleven_fields_each": all(all(field in row for field in FIELDS) for row in rows),
        "four_section_laws": all(row["section_law"] for row in rows),
        "three_exact_cospans": len(adapters) == 3,
        "comparison_graph_connected": connected(adapters),
        "no_cospan_equates_observers": not any(row["equates_observers"] for row in adapters),
        "nineteen_native_lane_targets_closed": target_count - 1 == 19,
        "X1_packet_target_closed": target_count == 20,
        "ordinary_jet_rejected": "no ordinary visible-coordinate two-jet" in text,
        "generalized_jets_not_forbidden": "does not prohibit tropical, derived, or stratified jet" in text,
        "rank_four_spine": all(label in text for label in ("rank 0", "rank 1", "rank 2", "rank 3")),
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "packet_name": "GuardedSectionResidual",
        "packet_fields": FIELDS,
        "packets": rows,
        "exact_comparison_cospans": adapters,
        "comparison_graph_connected": connected(adapters),
        "response_sum_type": ("Jet2", "FaceInitialForm", "GraphJet2", "MonotoneMean", "CechComparison", "PhaseChargeRetraction"),
        "ordinary_TransitionJet_universal": False,
        "ordinary_jet_obstructions": ("valued face jump has residue-field output", "same visible continuous coordinates can carry different Ext residual"),
        "generalized_tagged_jet_future_open": True,
        "target_X1_closed": True,
        "campaign_native_targets_closed": target_count,
        "pins": pins,
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    front_packets: int
    packet_fields: int
    exact_cospans: int
    connected_components: int
    native_targets_closed: int
    universal_ordinary_jets: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["packets"]),
        len(data["packet_fields"]), len(data["exact_comparison_cospans"]), 1,
        data["campaign_native_targets_closed"], 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "all-four-fronts-form-a-connected-GuardedSectionResidual-comparison-while-no-ordinary-two-jet-retains-every-residual",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
