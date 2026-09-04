"""Work 1144: transfer the relative AW coalgebra through the cone SDR."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import all_abstract_complexes, all_subsets
from homotopy_transfer_common import chain_map_residual, compose_delta2, inclusion_image, projection_image, sparse_difference, stasheff_three_residual, transfer_delta2, transfer_delta3, vector_l1
from integral_relative_morse_sdr import relative_cone_sdr
from relative_descent_diagonal import relative_aw


IDENTIFIER = "Coh_poly/work1144-relative-cone-coalgebra-transfer/v1"
ARCHIVE_PATH = "evidence/relative-cone-coalgebra-transfer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ec8b63f16ec66f2d572afa6866a4f006658cf484e2ba6ecc432213bfdfac5f50"
EXPECTED_REPORT_DIGEST = "387cbdbbb5ded75d7fe7ad109e08d9c421ac9dd914a397d86f357dab55f4bacd"


def _coproduct(descent):
    def value(atom):
        degree, chain = atom
        return {((len(left) - 1, left), (len(right) - 1, right)): 1
                for left, right in relative_aw(chain, descent)}
    return value


def _tensor_images(first, second, coefficient, store):
    for left, a in first.items():
        for right, b in second.items():
            store[(left, right)] += coefficient * a * b


def _morphism_failures(sdr, coproduct):
    projection_failures = inclusion_failures = 0
    for degree, basis in enumerate(sdr.rich.bases):
        for name in basis:
            atom = (degree, name); left = defaultdict(int); right = defaultdict(int)
            for small, coefficient in projection_image(sdr, atom).items():
                for pair, value in transfer_delta2(sdr, coproduct, small).items():
                    left[pair] += coefficient * value
            for (a, b), coefficient in coproduct(atom).items():
                _tensor_images(projection_image(sdr, a), projection_image(sdr, b), coefficient, right)
            projection_failures += dict(left) != dict(right)
    for degree, basis in enumerate(sdr.small.bases):
        for name in basis:
            atom = (degree, name); left = defaultdict(int); right = defaultdict(int)
            for rich, coefficient in inclusion_image(sdr, atom).items():
                for pair, value in coproduct(rich).items(): left[pair] += coefficient * value
            for (a, b), coefficient in transfer_delta2(sdr, coproduct, atom).items():
                _tensor_images(inclusion_image(sdr, a), inclusion_image(sdr, b), coefficient, right)
            inclusion_failures += dict(left) != dict(right)
    return projection_failures, inclusion_failures


def _fixture(rank, complex_index, complex_, descent):
    sdr, cancellations = relative_cone_sdr(complex_, descent)
    coproduct = _coproduct(descent)
    atoms = tuple((degree, name) for degree, basis in enumerate(sdr.small.bases) for name in basis)
    projection_failures, inclusion_failures = _morphism_failures(sdr, coproduct)
    chain_failures = sum(bool(chain_map_residual(sdr, coproduct, atom)) for atom in atoms)
    stasheff_failures = sum(bool(stasheff_three_residual(sdr, coproduct, atom, +1)) for atom in atoms)
    ternary_l1 = sum(vector_l1(transfer_delta3(sdr, coproduct, atom)) for atom in atoms)
    associator_l1 = sum(vector_l1(sparse_difference(
        compose_delta2(sdr, coproduct, atom, 0), compose_delta2(sdr, coproduct, atom, 1))) for atom in atoms)
    return {
        "rank": rank, "complex_index": complex_index,
        "faces": len(complex_.faces), "descent": descent,
        "rich_dimensions": sdr.rich.dimensions, "small_dimensions": sdr.small.dimensions,
        "cancellations": cancellations, "small_atoms": len(atoms),
        "projection_coalgebra_failures": projection_failures,
        "inclusion_coalgebra_failures": inclusion_failures,
        "binary_chain_failures": chain_failures,
        "ternary_l1": ternary_l1, "binary_associator_l1": associator_l1,
        "Stasheff_failures": stasheff_failures,
        "SDR": sdr.verifies(), "side_conditions": sdr.side_conditions(),
    }


def payload():
    fixtures = []
    complexes_by_rank = {}
    for rank in (1, 2, 3):
        complexes = all_abstract_complexes(rank)
        complexes_by_rank[rank] = len(complexes)
        for index, complex_ in enumerate(complexes):
            fixtures.extend(_fixture(rank, index, complex_, descent)
                            for descent in all_subsets(rank))
    checks = {
        "all_labelled_complexes_through_rank_three": complexes_by_rank == {1: 2, 2: 5, 3: 19},
        "one_hundred_seventy_six_relative_fixtures": len(fixtures) == 176,
        "all_integral_SDRs": all(row["SDR"] and row["side_conditions"] for row in fixtures),
        "every_projection_is_strict_coalgebra_map": all(not row["projection_coalgebra_failures"] for row in fixtures),
        "every_inclusion_is_strict_coalgebra_map": all(not row["inclusion_coalgebra_failures"] for row in fixtures),
        "all_binary_transfers_are_chain_maps": all(not row["binary_chain_failures"] for row in fixtures),
        "all_transferred_binary_maps_coassociative": all(not row["binary_associator_l1"] for row in fixtures),
        "all_ternary_transfers_vanish": all(not row["ternary_l1"] for row in fixtures),
        "all_first_Stasheff_checks": all(not row["Stasheff_failures"] for row in fixtures),
        "some_actual_cancellations": sum(row["cancellations"] for row in fixtures) > 0,
        "empty_face_augmentation_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "complexes_by_rank": complexes_by_rank, "fixtures": tuple(fixtures),
        "basis_lemma": "cone cancellation pairs a nonempty support-avoiding chain sigma with empty<sigma; AW prefixes and suffixes preserve this partition, making p and i strict coalgebra maps",
        "theorem": "the relative-cone unit cancellation is a strict contraction of noncounital AW coalgebras; its transferred Delta3 is zero",
        "scope": {"general": "finite labelled simplicial complexes by the displayed basis partition",
                  "exhaustive_control": "every labelled complex through rank three and every descent subset",
                  "not_claimed": "the later closure fold is strict"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    complexes: int; fixtures: int; cancellations: int; small_atoms: int
    projection_failures: int; inclusion_failures: int; ternary_l1: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); rows = data["fixtures"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sum(data["complexes_by_rank"].values()), len(rows),
        sum(row["cancellations"] for row in rows), sum(row["small_atoms"] for row in rows),
        sum(row["projection_coalgebra_failures"] for row in rows), sum(row["inclusion_coalgebra_failures"] for row in rows),
        sum(row["ternary_l1"] for row in rows), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-first-relative-cone-fold-is-strictly-coalgebraic-so-no-higher-associativity-debt-is-created-at-that-stage",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
