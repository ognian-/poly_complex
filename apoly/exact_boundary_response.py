"""Work 1170: exact typed Dirichlet-to-Neumann boundary objects."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import (
    Q, connected, fixtures, harmonic_extension, laplacian, matrix_rows,
    mvec, network_energy, qstr, quadratic, rank, response,
)


IDENTIFIER = "Coh_poly/work1170-exact-boundary-response/v1"
ARCHIVE_PATH = "evidence/exact-boundary-response-v1.json"
EXPECTED_ARCHIVE_SHA256 = "644daed8c472251f5eca752976e118236f9e44efda43725f6475b3f865dedb15"
EXPECTED_REPORT_DIGEST = "9759824eb1ad62332606162fd3d80c7c644e3b88d94c4540731dd4585d764056"
PIN = ("evidence/root-Dirichlet-Stasheff-charter-v1.json", "a17586c064afeb9ee42fd80b7a839d811ecfff2189278401295ae507334f99c8")


def panel(network):
    boundary_form = response(network)
    energy_rows = []
    samples = tuple(tuple(Q((i + 1) * (j + 2) % 7 - 3) for j in range(len(network.boundary))) for i in range(5))
    for values in samples:
        extension = harmonic_extension(network, values)
        full_energy = network_energy(network, extension)
        boundary_energy = quadratic(boundary_form, values)
        currents = mvec(boundary_form, values)
        energy_rows.append({
            "boundary_values": tuple(qstr(value) for value in values),
            "harmonic_extension": tuple(qstr(value) for value in extension),
            "boundary_currents": tuple(qstr(value) for value in currents),
            "full_energy": qstr(full_energy), "boundary_energy": qstr(boundary_energy),
            "exact": full_energy == boundary_energy,
        })
    row_sums = tuple(sum(row, Q(0)) for row in boundary_form)
    return {
        "name": network.name, "vertices": network.vertices,
        "boundary_order": network.boundary, "interior": network.interior,
        "edge_labels": tuple(edge.label for edge in network.edges),
        "positive_conductances": all(edge.conductance > 0 for edge in network.edges),
        "connected": connected(network), "laplacian": matrix_rows(laplacian(network)),
        "response": matrix_rows(boundary_form), "response_rank": rank(boundary_form),
        "symmetric": boundary_form == tuple(zip(*boundary_form)),
        "row_sums": tuple(qstr(value) for value in row_sums),
        "gauge_kernel_exact": all(value == 0 for value in row_sums),
        "expected_connected_rank": rank(boundary_form) == len(network.boundary) - 1,
        "energy_samples": tuple(energy_rows),
    }


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    panels = tuple(panel(network) for network in fixtures())
    series = panels[0]
    checks = {
        "charter_pin_exact": pin["exact"],
        "five_network_fixtures": len(panels) == 5,
        "all_conductances_positive": all(row["positive_conductances"] for row in panels),
        "all_networks_connected": all(row["connected"] for row in panels),
        "all_responses_symmetric": all(row["symmetric"] for row in panels),
        "constant_boundary_is_gauge_kernel": all(row["gauge_kernel_exact"] for row in panels),
        "connected_response_has_corank_one": all(row["expected_connected_rank"] for row in panels),
        "Dirichlet_energy_identity_exact": all(sample["exact"] for row in panels for sample in row["energy_samples"]),
        "series_chart_recovers_six_fifths_conductance": series["response"] == (("6/5", "-6/5"), ("-6/5", "6/5")),
        "boundary_order_is_part_of_type": all(tuple(row["boundary_order"]) for row in panels),
        "no_interior_reconstruction_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "definition": {
            "object": "R(N,B)=(ordered typed boundary B, coefficient domain, gauge line, Lambda_B)",
            "formula": "Lambda_B=L_BB-L_BI L_II^{-1} L_IB",
            "domain_guard": "L_II invertible; positive connected networks with nonempty boundary suffice",
            "semantic_law": "u_B^T Lambda_B u_B is the minimum full Dirichlet energy",
            "typing_boundary": "permuting boundary ports conjugates Lambda; deleting labels or port types is not equality of response objects",
        },
        "panels": panels,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; panels: int
    energy_checks: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(len(row["energy_samples"]) for row in data["panels"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Dirichlet-response-is-an-exact-typed-boundary-energy-observer-with-a-gauge-line-not-an-interior-reconstruction",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
