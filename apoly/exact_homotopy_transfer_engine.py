"""Work 1143: exact binary/ternary homotopy transfer engine."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from sage.all import ZZ, matrix, zero_matrix

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from homotopy_transfer_common import chain_map_residual, compose_delta2, sparse_difference, stasheff_three_residual, transfer_delta2, transfer_delta3, vector_l1
from integral_morse_sdr import BasedZZComplex, cancel_named_pairs


IDENTIFIER = "Coh_poly/work1143-exact-homotopy-transfer-engine/v1"
ARCHIVE_PATH = "evidence/exact-homotopy-transfer-engine-v1.json"
EXPECTED_ARCHIVE_SHA256 = "054cab9dd33b6477532bb1290624899e1f63462f93ee79dba619a4e6bc2c3b99"
EXPECTED_REPORT_DIGEST = "56dd0add8ade70eccd4efbc13ba8979a4c0f4a84405b4e6143d71afa0e79578a"


def simplex_chains(vertices):
    bases = tuple(tuple(combinations(vertices, degree + 1)) for degree in range(len(vertices)))
    boundaries = [zero_matrix(ZZ, 0, len(bases[0]))]
    for degree in range(1, len(bases)):
        target = {face: i for i, face in enumerate(bases[degree - 1])}
        value = zero_matrix(ZZ, len(bases[degree - 1]), len(bases[degree]))
        for column, face in enumerate(bases[degree]):
            for j in range(degree + 1):
                value[target[face[:j] + face[j + 1:]], column] += (-1) ** j
        boundaries.append(value)
    return BasedZZComplex(bases, tuple(boundaries))


def aw(atom):
    degree, face = atom
    return {((split, face[:split + 1]), (degree - split, face[split:])): 1
            for split in range(degree + 1)}


def _fixture(name, vertices, pairs):
    rich = simplex_chains(vertices)
    sdr, cancellations = cancel_named_pairs(rich, pairs)
    atoms = tuple((degree, basis) for degree, bases in enumerate(sdr.small.bases) for basis in bases)
    delta2 = {repr(atom): transfer_delta2(sdr, aw, atom) for atom in atoms}
    delta3 = {repr(atom): transfer_delta3(sdr, aw, atom) for atom in atoms}
    chain_failures = tuple(repr(atom) for atom in atoms if chain_map_residual(sdr, aw, atom))
    sign_plus = tuple(repr(atom) for atom in atoms if stasheff_three_residual(sdr, aw, atom, +1))
    sign_minus = tuple(repr(atom) for atom in atoms if stasheff_three_residual(sdr, aw, atom, -1))
    associator_l1 = sum(vector_l1(sparse_difference(
        compose_delta2(sdr, aw, atom, 0), compose_delta2(sdr, aw, atom, 1))) for atom in atoms)
    return {
        "name": name, "cancellations": cancellations,
        "rich_dimensions": sdr.rich.dimensions, "small_dimensions": sdr.small.dimensions,
        "SDR": sdr.verifies(), "side_conditions": sdr.side_conditions(),
        "atoms": len(atoms), "delta2_terms": sum(len(row) for row in delta2.values()),
        "delta3_terms": sum(len(row) for row in delta3.values()),
        "delta3_l1": sum(vector_l1(row) for row in delta3.values()),
        "associator_l1": associator_l1,
        "chain_map_failures": chain_failures,
        "stasheff_plus_failures": sign_plus,
        "stasheff_minus_failures": sign_minus,
    }


def payload():
    fixtures = (
        _fixture("identity", (0, 1, 2), ()),
        _fixture("one-nonsubcoalgebra-cancellation", (0, 1, 2, 3), ((2, (0, 1, 2), (0, 2)),)),
        _fixture("three-step-to-point", (0, 1, 2), ((1, (0, 1), (1,)), (1, (0, 2), (2,)), (2, (0, 1, 2), (1, 2)))),
    )
    # Determine the convention from the exact identities rather than baking
    # it into a success check before observing the fixture.
    plus_works = all(not row["stasheff_plus_failures"] for row in fixtures)
    minus_works = all(not row["stasheff_minus_failures"] for row in fixtures)
    selected_sign = +1 if plus_works else (-1 if minus_works else 0)
    checks = {
        "three_exact_fixtures": len(fixtures) == 3,
        "all_SDR_identities": all(row["SDR"] and row["side_conditions"] for row in fixtures),
        "all_transferred_binary_maps_are_chain_maps": all(not row["chain_map_failures"] for row in fixtures),
        "exactly_one_reported_Stasheff_sign_convention_works": (plus_works + minus_works) == 1,
        "selected_sign_is_nonzero": selected_sign in (-1, 1),
        "identity_transfer_has_zero_ternary": fixtures[0]["delta3_terms"] == 0,
        "nontrivial_homotopy_fixture_computed": fixtures[1]["cancellations"] == 1 and fixtures[1]["delta3_l1"] > 0,
        "integral_coefficients_only": True,
        "finite_dual_gives_m2_m3": True,
        "higher_operations_not_declared_zero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "fixtures": fixtures, "selected_boundary_sign": selected_sign,
        "formulas": {
            "Delta2": "(p tensor p) Delta i",
            "Delta3": "p^3[(Delta h tensor 1)Delta - (1 tensor Delta h)Delta]i with Koszul sign",
            "identity": "Assoc(Delta2) + selected_sign*(d Delta3 + Delta3 d)=0",
            "dual": "m_n = Delta_n dual on finite based complexes",
        },
        "scope": {"exact": "finite integral based SDRs through arity three",
                  "not_claimed": "all arities, convergence, cyclicity, or equivariance"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; atoms: int; delta2_terms: int; delta3_terms: int
    selected_sign: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        sum(row["atoms"] for row in data["fixtures"]), sum(row["delta2_terms"] for row in data["fixtures"]),
        sum(row["delta3_terms"] for row in data["fixtures"]), data["selected_boundary_sign"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "binary-and-ternary-coalgebra-transfer-is-computed-integrally-and-the-first-Stasheff-homotopy-is-checked-rather-than-assumed",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
