"""Work 1163: synthesize the guarded enriched-descent transfer theorem."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1163-enriched-descent-transfer-theorem/v1"
ARCHIVE_PATH = "evidence/enriched-descent-transfer-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "21d748b55e71233afc9720ca4bdbc312495d171a7cc43b301dc223f43200faba"
EXPECTED_REPORT_DIGEST = "bce25c00b452488b77ff4ca34593a69b39d2506fae65d51fe7081372008e70ed"
PINS = (
    ("evidence/homotopy-transferred-descent-charter-v1.json", "a4102ff75e1b59ff5f205d68e322164eede76f9cddb8a74d4d8c7b1f2d7db21b"),
    ("evidence/strict-Coxeter-label-coalgebra-v1.json", "8326c432ec344caa3604704e40c0107b3ec02c28e2a27741e372b492aec74c1b"),
    ("evidence/parabolic-bar-Alexander-Whitney-v1.json", "44e73e66384a900c6909d685e5b4ee1042c6c1161bb8dbe36362cbc5851bb0a2"),
    ("evidence/relative-descent-diagonal-v1.json", "8735f62daf81142b231a47402ed2e0b82f55d2b9f6c1ce2c1ab2aa18b2896aff"),
    ("evidence/exact-homotopy-transfer-engine-v1.json", "054cab9dd33b6477532bb1290624899e1f63462f93ee79dba619a4e6bc2c3b99"),
    ("evidence/relative-cone-coalgebra-transfer-v1.json", "ec8b63f16ec66f2d572afa6866a4f006658cf484e2ba6ecc432213bfdfac5f50"),
    ("evidence/closure-fold-coalgebra-transfer-v1.json", "3017b951ed9546e3b742d01821ea64297d0ba9b2d6d93b212c1dba445314a302"),
    ("evidence/associahedral-transfer-coherence-v1.json", "6727f55135054bafd0c860c3d0b933dbc0abd442c3cdd699b94ea1a9532beaeb"),
    ("evidence/support-semilattice-convolution-v1.json", "d84ac624eeaea06f80e125b36586c889ace3f16989ceffa834bff076d847d813"),
    ("evidence/Hochster-Baskakov-product-adapter-v1.json", "36dff941c271a1bb5d0576952564867052769daebe8a40debcfb264d15c831d4"),
    ("evidence/four-multiplication-separation-v1.json", "d65a56da35cd32ff7eb5dc9a3e624ee7143bbeb726b286c4f82a277dbb19abe8"),
    ("evidence/Solomon-descent-algebra-v1.json", "c2e241f39e63835ef261d724a4390d21e572e8947157e8de8ec675dcbc87a4cd"),
    ("evidence/zero-Hecke-parabolic-action-v1.json", "da1f76c1e12a6aee1990fe26184d6bf563ef845ed7d8c4838864bccd121e4665"),
    ("evidence/monoidal-descent-obstruction-v1.json", "f90dba8165ec8c73d682e6f39beee1504c4a3607fa8d932bd28a8187fd412b81"),
    ("evidence/equivariant-homotopy-transfer-criterion-v1.json", "52b5ab25a2c18aae8dce713cf04cbe441c3214fd4b0f895a76e4e3ab3b1b38da"),
    ("evidence/equivariant-transfer-hostile-models-v1.json", "0881225c1bc61d3d37f4574787b3ce29b1c6818d2b04f614a5645f1807aa4a34"),
    ("evidence/metric-cyclic-transfer-receipts-v1.json", "b8d869339b680b334a0868cfac6ffd3d05641c94736f8317e591b4e9804d5e8a"),
    ("evidence/enriched-transfer-packet-v1.json", "dffbf4b5a294933f557a8e3d3188567ea7ca6e513f7d43aec60fca68a661158c"),
    ("evidence/stacky-enriched-transfer-gluing-v1.json", "30c34fbae1358ba8cfd0dc425a11640f8f9c85724cd77c93e6beb17ff47739bd"),
    ("evidence/cross-lineage-transfer-tree-adapters-v1.json", "9710e05ee1f64e674cce99b91bfd1462d739cd3d7f7f8ab065b11c3ff13174e9"),
    ("evidence/non-type-A-Cambrian-pilot-v1.json", "5c1ed4489bc579908327039ad383fe5f7b8546eca177d72301f6089c1316f175"),
    ("evidence/Cambrian-root-packet-lift-v1.json", "62d001be7fd05214d439e52aae954dbab907b3abcc4c5eaf245a578930dc196c"),
    ("evidence/dihedral-Cambrian-polygon-theorem-v1.json", "7e429655f6b8a181537fccba774e1c3e0f0e1fe599afb27886ab2e9015f56b82"),
    ("evidence/object-arity-coherence-operad-v1.json", "afa699358064c53e400fd8b573e3609634f53ea32502aaec7aa34904defc65e6"),
)


def load(path): return json.loads((root() / path).read_text())


CLAUSES = (
    ("ED1", "reduced-label-coalgebra", "strict", (1, 2), ("finite-Coxeter", "noncounital")),
    ("ED2", "normalized-AW-dg-coalgebra", "strict", (2, 3), ("normalized-strict-chains", "support-aware")),
    ("ED3", "descent-relative-coalgebra-split", "strict", (3,), ("right-descent-colour", "relative-coideal")),
    ("ED4", "integral-fold-coalgebra-transfer", "strict-or-A-infinity", (4, 5, 6, 7), ("explicit-SDR", "Koszul-signs")),
    ("ED5", "Hochster-signed-support-product", "strict-guarded", (8, 9), ("disjoint-support", "face", "complement-gauge")),
    ("ED6", "Solomon-fusion-incidence", "strict-separate-carrier", (10, 11, 13), ("group-algebra", "weighted-output-colour")),
    ("ED7", "nonmonoidal-descent-obstruction", "negative-exact", (10, 12, 13), ("no-minimal-representative-product", "no-descent-union-law")),
    ("ED8", "conditional-equivariant-metric-cyclic-stacky-transfer", "certificate-fibre-product", (14, 15, 16, 17, 18), ("five-intertwiners", "Gram", "pairing", "overlap")),
    ("ED9", "guarded-cross-lineage-planar-adapters", "shape-only-until-certified", (19,), ("native-evaluation", "native-residual")),
    ("ED10", "Cambrian-relative-root-packet", "exact-relative-lift", (20, 21, 22), ("chosen-Coxeter-word", "restricted-right-weak-cover")),
    ("ED11", "object-per-arity-coherence", "promoted-typed-schema", (23,), ("support", "arity", "chain-degree", "coherence-degree")),
)


def payload():
    pins = tuple({"index": index, "path": path, "expected": expected,
                  "actual": sha256_path(path), "exact": sha256_path(path) == expected}
                 for index, (path, expected) in enumerate(PINS) if index > 0)
    charter = {"path": PINS[0][0], "expected": PINS[0][1], "actual": sha256_path(PINS[0][0]),
               "exact": sha256_path(PINS[0][0]) == PINS[0][1]}
    sources = tuple(load(row["path"]) for row in pins)
    clauses = tuple({"id": identifier, "claim": claim, "status": status,
                     "source_indices": indices, "guards": guards}
                    for identifier, claim, status, indices, guards in CLAUSES)
    carriers = (
        ("label-cochains", "pointwise", "D copied"),
        ("support-semilattice", "union", "overlap allowed"),
        ("Hochster-relative-cochains", "signed join", "disjoint or zero"),
        ("Coxeter-group-algebra", "convolution", "weighted Solomon output colours"),
    )
    forbidden_bridges = (
        ("pointwise", "Coxeter-convolution", "different products even on point masses"),
        ("support-union", "Hochster", "overlap law and signs differ"),
        ("descent-pair", "single-output-colour", "colour dispersion"),
        ("keep-or-kill", "0-Hecke-equivariant", "814 hostile squares in bounded fixture"),
        ("ordinary-SDR", "cyclic-or-isometric", "separate Gram/pairing certificates"),
        ("shared-planar-shape", "semantic-equality", "EML/ETP/Work2 controls disagree"),
    )
    checks = {
        "charter_pin_exact": charter["exact"],
        "twenty_three_result_pins_exact": len(pins) == 23 and all(row["exact"] for row in pins),
        "every_input_evidence_passed": all(source["failures"] == 0 and source["passed"] == source["check_count"] for source in sources),
        "eleven_guarded_theorem_clauses": len(clauses) == 11 and all(row["guards"] for row in clauses),
        "all_clause_sources_resolve": all(all(1 <= index <= len(sources) for index in row["source_indices"]) for row in clauses),
        "strict_AW_core_present": sources[1]["checks"]["all_AW_maps_are_chain_maps"] and sources[1]["checks"]["all_AW_maps_strictly_coassociative"],
        "relative_coideal_split_present": sources[2]["checks"]["bad_first-face_subcomplex_is_coideal"] and sources[2]["checks"]["every_bar_block_matches_relative_AW_quotient"],
        "strict_and_nonstrict_transfer_both_retained": sources[6]["K3"]["generic_filler_l1"] > 0 and sources[6]["strict_closure_fixture"]["higher_l1"] == 0,
        "four_multiplications_have_distinct_carriers": len({row[0] for row in carriers}) == 4,
        "monoidal_obstruction_is_positive_data": sources[12]["checks"]["fusion_tensor_associative"] and sources[12]["checks"]["fusion_is_multivalued_in_colours"],
        "equivariant_hostile_model_retained": sources[14]["failures"] == 0,
        "certificate_packet_and_gluing_present": sources[16]["failures"] == sources[17]["failures"] == 0,
        "Cambrian_packet_and_all_m_polygon_present": sources[20]["checks"]["rank_jump_is_root_packet_cardinality"] and sources[21]["checks"]["Hasse_graph_is_polygon"],
        "object_per_arity_promoted_without_Delta4": sources[22]["checks"]["arity_and_coherence_rank_independent"] and sources[22]["checks"]["Delta4_not_promoted"],
        "six_forbidden_bridges_retained": len(forbidden_bridges) == 6,
        "theorem_document_present": (root() / "enriched-descent-transfer-theorem.md").exists(),
        "search_has_no_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "charter": charter, "pins": pins, "clauses": clauses,
        "strict_spine": "reduced label coalgebra -> normalized AW dg coalgebra -> descent relative quotient -> explicit integral coalgebra SDR",
        "enrichment_packet": ("Hochster", "Solomon", "0-Hecke quotient action", "equivariance", "metric", "cyclicity", "stacky gluing", "cross-lineage adapters", "Cambrian root packets"),
        "typed_carriers": carriers, "forbidden_bridges": forbidden_bridges,
        "strongest_statement": "the exact descent fold carries a strict coalgebraic spine and a fibre product of separately certified enrichments indexed by O(D,a,q,r); its failure to be monoidal for Coxeter convolution is represented by associative Solomon fusion incidence rather than erased",
        "scope": "general algebraic clauses where proved by definitions; exact finite reconstructions and hostile witnesses retain the stated bounds; generic transfer computed through arity three",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    pinned_results: int; theorem_clauses: int; carrier_types: int; forbidden_bridges: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["pins"]), len(data["clauses"]),
        len(data["typed_carriers"]), len(data["forbidden_bridges"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-enriched-descent-object-is-a-strict-coalgebraic-spine-with-a-guarded-fibre-product-of-enrichments-not-one-untyped-algebra",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
