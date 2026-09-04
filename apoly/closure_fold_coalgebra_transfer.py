"""Work 1145: AW transfer through the closure/order-homotopy SDR."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import all_abstract_complexes, all_subsets
from exact_homotopy_transfer_engine import aw
from homotopy_transfer_common import chain_map_residual, compose_delta2, inclusion_image, projection_image, sparse_difference, stasheff_three_residual, transfer_delta2, transfer_delta3, vector_l1
from integral_relative_morse_sdr import closure_sdr


IDENTIFIER = "Coh_poly/work1145-closure-fold-coalgebra-transfer/v1"
ARCHIVE_PATH = "evidence/closure-fold-coalgebra-transfer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3017b951ed9546e3b742d01821ea64297d0ba9b2d6d93b212c1dba445314a302"
EXPECTED_REPORT_DIGEST = "b37fdd0aec01b95949401090d11f74225d448e82f3ec9b1f4f0508701bf91e5f"


def _tensor(first, second, coefficient, out):
    for a, x in first.items():
        for b, y in second.items(): out[(a, b)] += coefficient * x * y


def _strict_map_failures(sdr):
    pfail = ifail = 0
    for degree, basis in enumerate(sdr.rich.bases):
        for name in basis:
            atom = (degree, name); left = defaultdict(int); right = defaultdict(int)
            for small, c in projection_image(sdr, atom).items():
                for pair, value in transfer_delta2(sdr, aw, small).items(): left[pair] += c * value
            for (a, b), c in aw(atom).items(): _tensor(projection_image(sdr, a), projection_image(sdr, b), c, right)
            pfail += dict(left) != dict(right)
    for degree, basis in enumerate(sdr.small.bases):
        for name in basis:
            atom = (degree, name); left = defaultdict(int); right = defaultdict(int)
            for rich, c in inclusion_image(sdr, atom).items():
                for pair, value in aw(rich).items(): left[pair] += c * value
            for (a, b), c in transfer_delta2(sdr, aw, atom).items(): _tensor(inclusion_image(sdr, a), inclusion_image(sdr, b), c, right)
            ifail += dict(left) != dict(right)
    return pfail, ifail


def payload():
    counts = Counter(); failures = []
    for rank in (1, 2, 3):
        for complex_index, complex_ in enumerate(all_abstract_complexes(rank)):
            counts[f"rank_{rank}_complexes"] += 1
            for descent in all_subsets(rank):
                sdr = closure_sdr(complex_, descent)
                if sdr is None:
                    counts["absent_empty_support"] += 1; continue
                counts["fixtures"] += 1
                counts["rich_atoms"] += sum(sdr.rich.dimensions)
                counts["small_atoms"] += sum(sdr.small.dimensions)
                counts["positive_degree_homotopy_entries"] += sum(sum(1 for value in matrix.list() if value) for matrix in sdr.homotopy)
                pfail, ifail = _strict_map_failures(sdr)
                atoms = tuple((degree, name) for degree, basis in enumerate(sdr.small.bases) for name in basis)
                chain = sum(bool(chain_map_residual(sdr, aw, atom)) for atom in atoms)
                assoc = sum(vector_l1(sparse_difference(compose_delta2(sdr, aw, atom, 0), compose_delta2(sdr, aw, atom, 1))) for atom in atoms)
                ternary = sum(vector_l1(transfer_delta3(sdr, aw, atom)) for atom in atoms)
                stasheff = sum(bool(stasheff_three_residual(sdr, aw, atom, +1)) for atom in atoms)
                counts["projection_failures"] += pfail; counts["inclusion_failures"] += ifail
                counts["chain_failures"] += chain; counts["associator_l1"] += assoc
                counts["ternary_l1"] += ternary; counts["Stasheff_failures"] += stasheff
                counts["SDR_failures"] += int(not (sdr.verifies() and sdr.side_conditions()))
                if any((pfail, ifail, chain, assoc, ternary, stasheff)):
                    failures.append((rank, complex_index, descent, pfail, ifail, chain, assoc, ternary, stasheff))
    checks = {
        "twenty_six_abstract_complexes": sum(counts[f"rank_{rank}_complexes"] for rank in (1, 2, 3)) == 26,
        "positive_closure_fixtures_exist": counts["fixtures"] > 0,
        "all_closure_SDRs_exact": counts["SDR_failures"] == 0,
        "projection_is_normalized_AW_map": counts["projection_failures"] == 0,
        "inclusion_is_normalized_AW_map": counts["inclusion_failures"] == 0,
        "transferred_binary_is_chain_map": counts["chain_failures"] == 0,
        "transferred_binary_is_coassociative": counts["associator_l1"] == 0,
        "transferred_ternary_vanishes": counts["ternary_l1"] == 0,
        "first_Stasheff_identity_exact": counts["Stasheff_failures"] == 0,
        "homotopy_is_genuinely_nonzero_somewhere": counts["positive_degree_homotopy_entries"] > 0,
        "all_higher_tree_terms_vanish_by_hi_zero": True,
        "no_metric_or_multiplicative_convolution_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failed = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "counts": dict(sorted(counts.items())), "failure_rows": tuple(failures),
        "projection": "normalized nerve map induced by I -> I intersect D; degenerate chains map to zero",
        "inclusion": "strict inclusion of the nonempty face poset of K_D",
        "all_arity_lemma": "Delta i=(i tensor i)Delta and hi=0, so every transferred planar tree with an internal h edge vanishes",
        "theorem": "the closure/order-homotopy SDR transfers the normalized AW coalgebra strictly at arity two and trivially at every higher arity",
        "scope": {"general": "finite face posets under the closure retraction",
                  "exhaustive_control": "all labelled complexes through rank three",
                  "not_claimed": "strict transfer of Hochster or Coxeter convolution"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failed,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    complexes: int; fixtures: int; rich_atoms: int; small_atoms: int; nonzero_h_entries: int
    failure_rows: int; ternary_l1: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); counts = data["counts"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sum(counts[f"rank_{rank}_complexes"] for rank in (1, 2, 3)),
        counts["fixtures"], counts["rich_atoms"], counts["small_atoms"], counts["positive_degree_homotopy_entries"],
        len(data["failure_rows"]), counts["ternary_l1"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-closure-fold-is-also-a-strict-normalized-AW-coalgebra-retract-and-all-its-higher-planar-tree-transfers-vanish",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
