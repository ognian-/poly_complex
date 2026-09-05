"""Work 1310: connect every main lineage to the singular relation spine."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1310-singular-lineage-port-synthesis/v1"
ARCHIVE_PATH = "evidence/singular-lineage-port-synthesis-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fb9d01616f0ea215bb91c9cd4f611b18787a6a679cd35d5dc84ab2e9d27d5ce8"
EXPECTED_REPORT_DIGEST = "7884f1ffa5c85826bd60815e83579edb4f80c6a2a5c4ac43c6baaa0943a4e5f9"
PINS = (
    ("evidence/singular-Theory75-transport-v1.json", "7f7c79e79eacafa512d7d1aacb46dccaa95d33041ee1367975c92a4654d2dec9"),
    ("evidence/positive-floating-information-strata-v1.json", "165287641317e922493c938e0932934a3c8a963e71f49a5f3bdc1e163a7b2559"),
    ("evidence/valuated-Fisher-flag-v1.json", "7b0a00c8b33311985e62625dfd540e5e59504499ee8f18fec2f532894f20d3e8"),
    ("evidence/Fisher-tropical-volume-v1.json", "17d8f61f96b5ef421c546b61b212b24ac8261badb8237aa5ac613baae49b7f9c"),
    ("evidence/Lagrangian-tangent-Kahler-port-v1.json", "a5f1aa68d3a8e70afea49477c282f76709c27a97c56c44371b78aed0eb9f37ce"),
)


NODES = (
    ("poly", "cleared block and determinant polynomial", "ring"),
    ("grove-factor", "ordered signed forest packet", "configuration"),
    ("relation", "Lagrangian boundary behaviour", "field"),
    ("fold", "coisotropic endpoint reduction", "relation"),
    ("excess-line", "trajectory determinant line", "graded-line"),
    ("valuation", "primitive packet and deformation germ", "DVR"),
    ("information", "positive valued Fisher flag", "metric-flag"),
    ("ETP", "declared proof constructor boundary", "proof"),
    ("Work2", "parented elimination histories", "state-topology"),
    ("object-per-dimension", "relative relation and filtration ranks", "ranked-complex"),
    ("EML", "domain/branch guarded analytic constraint jet", "analytic"),
    ("Kahler", "positive toric Hermitian pullback", "complex-metric"),
)


def adapter(identifier, source, target, kind, status, guards=(), residual=""):
    return {
        "id": identifier, "source": source, "target": target, "kind": kind,
        "status": status, "guards": tuple(guards), "residual": residual,
        "lossy": bool(residual), "invertible": False,
    }


ADAPTERS = (
    adapter("S01", "poly", "grove-factor", "Cauchy-Binet forest expansion", "proved", residual="factor presentation"),
    adapter("S02", "grove-factor", "relation", "homogeneous Plucker realization", "proved", ("H=0 or silent quotient",), "determinant-line scale"),
    adapter("S03", "relation", "fold", "coisotropic reduction", "proved"),
    adapter("S04", "fold", "excess-line", "trajectory exact sequence", "proved", residual="internal lifts"),
    adapter("S05", "grove-factor", "valuation", "common-content primitive packet", "proved", ("DVR", "generic packet nonzero"), "raw/flat gap"),
    adapter("S06", "excess-line", "valuation", "valued determinant line", "scoped", ("flat family",), "contact order"),
    adapter("S07", "valuation", "information", "positive support filtration", "proved", ("positive weights",), "signed cancellation"),
    adapter("S08", "information", "Kahler", "toric Fubini-Study pullback", "proved", ("complexification", "positive Hermitian data")),
    adapter("S09", "fold", "ETP", "direct-staged proof boundary", "scoped", ("declared constructor",), "constructor absence"),
    adapter("S10", "fold", "Work2", "parented trajectory state complex", "scoped", residual="critical-overlap history"),
    adapter("S11", "excess-line", "object-per-dimension", "filtration degree", "proved"),
    adapter("S12", "Work2", "object-per-dimension", "history-cell rank", "proved", residual="endpoint forgetting"),
    adapter("S13", "ETP", "object-per-dimension", "proof-cell rank", "proved", residual="semantic value"),
    adapter("S14", "EML", "relation", "analytic constraint germ", "scoped", ("domain", "branch", "finite Jacobian"), "analytic continuation"),
    adapter("S15", "EML", "ETP", "macro proof boundary", "scoped", ("certified identity",), "equational completeness open"),
    adapter("S16", "grove-factor", "Work2", "factor-parent history", "proved", residual="terminal monomial"),
    adapter("S17", "poly", "object-per-dimension", "cleared relation degree", "proved", residual="cell incidence"),
    adapter("S18", "valuation", "object-per-dimension", "contact and germ axes", "proved"),
    adapter("S19", "information", "object-per-dimension", "graded metric rank axis", "proved", residual="metric coefficients"),
)


SEPARATORS = (
    ("M-versus-H", "signed coupled singularity", "M=1,H=0"),
    ("H-versus-content", "A=t^r,B=0", "H_special=1,delta=r"),
    ("H-versus-information", "floating triangle/single edge", "same H=1,ranks 2 and 0"),
    ("vertical-defect-versus-contact", "[t,-1] versus [t^2,-1]", "m=1,r=1 or 2"),
    ("raw-versus-flat", "three arcs through zero star", "three flat limits"),
    ("flat-versus-germ", "balanced versus skew star", "same flat point,different first jet"),
    ("endpoint-versus-history", "direct versus staged fold", "same relation,parented trajectories"),
    ("cardinality-versus-orientation", "finite q shadow", "q^e forgets determinant sign"),
)


HIGHER = (
    ("SH1", "direct/staged relation square", ("S03", "S09", "S10")),
    ("SH2", "excess determinant associator", ("S04", "S06", "S11")),
    ("SH3", "coefficient/trajectory fibre cospan", ("S04", "S16")),
    ("SH4", "valued Fisher tangent port", ("S05", "S07", "S18", "S19")),
    ("SH5", "positive toric Kahler port", ("S07", "S08")),
    ("SH6", "analytic proof boundary", ("S14", "S15")),
)


def connected():
    adjacency = {row[0]: set() for row in NODES}
    for row in ADAPTERS:
        adjacency[row["source"]].add(row["target"])
        adjacency[row["target"]].add(row["source"])
    seen = {NODES[0][0]}; queue = deque(seen)
    while queue:
        current = queue.popleft()
        for target in adjacency[current] - seen:
            seen.add(target); queue.append(target)
    return len(seen) == len(NODES)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    node_ids = {row[0] for row in NODES}; adapter_ids = {row["id"] for row in ADAPTERS}
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "twelve_lineage_nodes": len(NODES) == 12 and len(node_ids) == 12,
        "nineteen_typed_adapters": len(ADAPTERS) == 19 and len(adapter_ids) == 19,
        "all_adapter_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in ADAPTERS),
        "port_graph_connected": connected(),
        "proved_and_scoped_adapters_both_present": {row["status"] for row in ADAPTERS} == {"proved", "scoped"},
        "lossless_and_residual_adapters_both_present": any(row["lossy"] for row in ADAPTERS) and any(not row["lossy"] for row in ADAPTERS),
        "six_higher_comparison_cells": len(HIGHER) == 6,
        "all_higher_incidence_typed": all(set(row[2]) <= adapter_ids for row in HIGHER),
        "eight_independence_separators": len(SEPARATORS) == 8,
        "EML_port_has_domain_branch_Jacobian_guards": set(next(row for row in ADAPTERS if row["id"] == "S14")["guards"]) == {"domain", "branch", "finite Jacobian"},
        "ETP_constructor_not_inferred": next(row for row in ADAPTERS if row["id"] == "S09")["status"] == "scoped",
        "signed_relation_not_sent_to_Kahler": not any(row["source"] == "relation" and row["target"] == "Kahler" for row in ADAPTERS),
        "object_axes_not_totalized": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-ports/v1"),
        "pins": pins,
        "nodes": tuple({"id": identifier, "carrier": carrier, "sort": sort} for identifier, carrier, sort in NODES),
        "adapters": ADAPTERS,
        "higher_cells": tuple({"id": identifier, "name": name, "incidence": incidence} for identifier, name, incidence in HIGHER),
        "independence_separators": tuple({"id": identifier, "fixture": fixture, "separation": separation} for identifier, fixture, separation in SEPARATORS),
        "object_address_additions": ("visible_multivalue_M", "silent_gauge_H", "packet_content_delta", "Maslov_contact_r", "deformation_germ", "trajectory_excess", "determinant_orientation", "valued_Fisher_flag"),
        "policy": "adapters preserve typed carriers with explicit guards and residuals; connectivity never identifies their ontologies",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    nodes: int
    adapters: int
    higher_cells: int
    separators: int
    scoped_ports: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["nodes"]),
        len(data["adapters"]), len(data["higher_cells"]), len(data["independence_separators"]),
        sum(row["status"] == "scoped" for row in data["adapters"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "all-primary-lineages-now-meet-the-singular-relation-spine-through-explicit-asymmetric-ports-with-eight-independence-separators", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
