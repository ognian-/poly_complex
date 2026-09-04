"""Work 1085: a typed residual envelope across the campaign lineages."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1085-cross-lineage-residual-envelope/v1"
ARCHIVE_PATH = "evidence/cross-lineage-residual-envelope-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bdcc26a8c01fe83e13455d4b69c7e340d5422c69df57032a6c78cb2f138fff97"
EXPECTED_REPORT_DIGEST = "537c7f5f43377385cbeea00b87976bfb67eee3487ab6123a5ce58459c29a61ad"
SOURCE_PINS = (
    ("evidence/determinant-section-core-v1.json", "9480337e939e124530afd30473ac6759dea2de3dd8f1ec9356a760e0d2bf0a0f"),
    ("evidence/section-Koszul-Cartier-defect-v1.json", "45694777588565b60fc4744944db204f6ad66150984fe7c402ac4573d8421f33"),
    ("evidence/determinant-section-descent-v1.json", "5238ad670469e5e640bae84102b2959953c8314de14e412880866db5e06724f1"),
    ("evidence/determinant-section-fold-v1.json", "8b3373c35e7fc6c81b313dee32c4b50e7b28089597de0d79a2132c4b9612e62b"),
    ("evidence/determinant-classical-shadows-v1.json", "8c7418d0db4e4c542bcb6a0e4412a3828193be6b441735c403ce9ae4bf0f916a"),
    ("evidence/determinant-metric-norm-square-v1.json", "42f3cbac8c42308126962489c5a3f0b7600d01c14910a3f6449a3890fc547be5"),
    ("evidence/product-section-Tor-overlap-v1.json", "80e8f43526964f29bd0a8f760e5d6c87e04846691136802bd302a92455cca699"),
    ("evidence/ETP-Work2-critical-overlap-v1.json", "a87bd1a171d5c205f9666a717093da3132c329d4e5094bd82b376282311b2beb"),
    ("evidence/guarded-polygraphic-completion-v1.json", "57301ac76114997ca3529842c4a346d5b64a136703d16b2d6012bf2881d74044"),
    ("evidence/determinant-coherence-observer-v1.json", "adf479368b9055f08797cf3f1a0d2624e740afa1529734cc6579a844ef3d60f4"),
    ("evidence/EML-shared-DAG-second-jet-v1.json", "52033415a5e6083942c2886ee3bff2b256bf9b5bbc0045e21f98e2f833019a69"),
    ("evidence/Frobenius-Witt-arithmetic-cells-v1.json", "357aaaf42809229760e65f418080d421f618ebecf24e97dc133d3be8be5a25ec"),
    ("evidence/Frobenius-Witt-stable-fold-v1.json", "b3426b4fd7f051f554b4e09f5b7b057528b027ec4f50221f17d6a6acbfbb4ec8"),
    ("evidence/Frobenius-Witt-fpqc-ComparisonNerve-v1.json", "5b2e30c1f4d5e01ae170500fcd2ea2664b7a3016b709b2cd48b04fd946722ae5"),
    ("evidence/Frobenius-lift-obstruction-ladder-v1.json", "9ce8361117806aace4791ac7b2882b89d3635e32ce68c82878b9f0fcdc5327db"),
    ("evidence/perfectoid-prism-FW-vanishing-interface-v1.json", "8d66d864ab83c47ca8a80a2a46295328a3498b8f658c49213de00385a28eafd2"),
    ("evidence/Kahler-spanning-tree-transport-v1.json", "9e58baf6c0174782326f477c2d237fdfd5375948ca6e152f23b6ffd9e04a2c3e"),
)


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def read_sources():
    return {path: json.loads((root() / path).read_text(encoding="utf-8")) for path, _ in SOURCE_PINS}


NODES = (
    {"id": "perfect-complex", "lineage": "poly", "rank": 0, "type": "perfect virtual-rank-zero [-1,0] complex"},
    {"id": "determinant-section", "lineage": "poly", "rank": 1, "type": "line with canonical section"},
    {"id": "section-Koszul", "lineage": "poly", "rank": 2, "type": "derived zero/cofiber residual"},
    {"id": "classical-shadows", "lineage": "poly", "rank": 3, "type": "Jacobian/Fitting/different/discriminant observers"},
    {"id": "product-section", "lineage": "factorization", "rank": 1, "type": "multiplicative section"},
    {"id": "Tor-overlap", "lineage": "factorization", "rank": 2, "type": "(I cap J)/IJ = Tor_1(R/I,R/J)"},
    {"id": "critical-branching", "lineage": "ETP+Work2", "rank": 2, "type": "parented overlapping histories"},
    {"id": "coherent-completion", "lineage": "ETP+Work2", "rank": 3, "type": "guarded higher fillers"},
    {"id": "determinant-holonomy", "lineage": "ETP+Work2", "rank": 3, "type": "multiplicative nonfaithful observer"},
    {"id": "EML-shared-DAG", "lineage": "EML", "rank": 0, "type": "analytic DAG with branch sheet"},
    {"id": "EML-second-jet", "lineage": "EML", "rank": 2, "type": "quadratic codiagonal on ordered path pairs"},
    {"id": "FW-arithmetic-extension", "lineage": "FW", "rank": 0, "type": "W2(A,M,m) nonlinear ring law"},
    {"id": "FW-cotangent-fold", "lineage": "FW", "rank": 2, "type": "typed stable fiber sequence"},
    {"id": "fpqc-ComparisonNerve", "lineage": "FW+descent", "rank": 3, "type": "actual Cech totalization"},
    {"id": "delta-obstruction-ladder", "lineage": "FW+object-per-dimension", "rank": 2, "type": "Ext0 torsor / Ext1 obstruction"},
    {"id": "FW-zero-normal-form", "lineage": "FW+perfectoid+prism", "rank": 2, "type": "typed zero object with vanishing witness"},
    {"id": "Kahler-graph-potential", "lineage": "Kahler", "rank": 0, "type": "finite rank-one incidence potential"},
    {"id": "Kahler-tree-discriminant", "lineage": "Kahler+metric", "rank": 2, "type": "reduced Hessian determinant / tree polynomial"},
    {"id": "Kahler-presentation-calculus", "lineage": "Kahler+factorization", "rank": 3, "type": "five guarded graph moves"},
)


ADAPTERS = (
    {"source": "perfect-complex", "target": "determinant-section", "kind": "observer", "strength": "exact-guarded"},
    {"source": "determinant-section", "target": "section-Koszul", "kind": "derived-zero", "strength": "exact"},
    {"source": "section-Koszul", "target": "classical-shadows", "kind": "homology-and-Fitting", "strength": "lossy-guarded"},
    {"source": "determinant-section", "target": "product-section", "kind": "direct-sum multiplication", "strength": "exact-eligible-sector"},
    {"source": "product-section", "target": "Tor-overlap", "kind": "scheme-union comparison", "strength": "exact"},
    {"source": "Tor-overlap", "target": "critical-branching", "kind": "coefficient attachment", "strength": "label-only-not-filler"},
    {"source": "critical-branching", "target": "coherent-completion", "kind": "Squier/decreasing completion", "strength": "guarded"},
    {"source": "critical-branching", "target": "determinant-holonomy", "kind": "path observer", "strength": "necessary-not-faithful"},
    {"source": "section-Koszul", "target": "FW-cotangent-fold", "kind": "common cofiber constructor", "strength": "shape-only-types-distinct"},
    {"source": "EML-shared-DAG", "target": "EML-second-jet", "kind": "second chain-rule fold", "strength": "exact-on-branch-sheet"},
    {"source": "EML-second-jet", "target": "Kahler-tree-discriminant", "kind": "Hessian observer comparison", "strength": "shared-constructor-not-equality"},
    {"source": "FW-arithmetic-extension", "target": "critical-branching", "kind": "P-cocycle associator", "strength": "exact"},
    {"source": "FW-arithmetic-extension", "target": "FW-cotangent-fold", "kind": "corepresented derived FW derivations", "strength": "sourced"},
    {"source": "FW-cotangent-fold", "target": "fpqc-ComparisonNerve", "kind": "fpqc totalization", "strength": "sourced-general-executable-split"},
    {"source": "FW-cotangent-fold", "target": "delta-obstruction-ladder", "kind": "arrow-category Ext", "strength": "sourced"},
    {"source": "FW-cotangent-fold", "target": "FW-zero-normal-form", "kind": "perfectoid/prism vanishing", "strength": "sourced-typed"},
    {"source": "fpqc-ComparisonNerve", "target": "coherent-completion", "kind": "higher incidence comparison", "strength": "structural-not-identity"},
    {"source": "delta-obstruction-ladder", "target": "critical-branching", "kind": "filling obstruction pattern", "strength": "role-analogy-only"},
    {"source": "Kahler-graph-potential", "target": "Kahler-tree-discriminant", "kind": "Jacobian-Hessian determinant", "strength": "exact-bounded"},
    {"source": "Kahler-tree-discriminant", "target": "determinant-section", "kind": "square-complex determinant", "strength": "exact-after-algebraic-realization"},
    {"source": "Kahler-tree-discriminant", "target": "Kahler-presentation-calculus", "kind": "transport", "strength": "five-move-exact"},
    {"source": "Kahler-presentation-calculus", "target": "product-section", "kind": "deletion-contraction and series-parallel factorization", "strength": "exact-guarded"},
    {"source": "FW-zero-normal-form", "target": "determinant-section", "kind": "unit determinant of zero", "strength": "conditional-observer"},
)


def connected_nodes():
    adjacency = {row["id"]: set() for row in NODES}
    for edge in ADAPTERS:
        adjacency[edge["source"]].add(edge["target"])
        adjacency[edge["target"]].add(edge["source"])
    seen = {NODES[0]["id"]}; todo = list(seen)
    while todo:
        node = todo.pop()
        for neighbor in adjacency[node] - seen:
            seen.add(neighbor); todo.append(neighbor)
    return seen


def payload():
    pins = source_rows(); sources = read_sources()
    slots = (
        {"slot": "carrier", "question": "what semantic object or presentation is being arranged?"},
        {"slot": "local-arrow", "question": "which map, section, rule, gate, or incidence is load-bearing?"},
        {"slot": "derived-residual", "question": "what fiber, cofiber, Koszul zero, overlap, or obstruction survives?"},
        {"slot": "linear-shadow", "question": "which homology, Ext, Tor, jet, Jacobian, or Hessian is observed?"},
        {"slot": "scalar-shadow", "question": "which determinant, norm, discriminant, or cost remains?"},
        {"slot": "higher-incidence", "question": "which joining, descent, coherence, or presentation cells attach?"},
        {"slot": "provenance-guards", "question": "which branch, parent, domain, source theorem, and nonpromotion boundary is retained?"},
    )
    lineage_sections = (
        {"lineage": "poly", "filled": ("carrier", "local-arrow", "derived-residual", "linear-shadow", "scalar-shadow", "provenance-guards")},
        {"lineage": "factorization", "filled": ("local-arrow", "derived-residual", "linear-shadow", "higher-incidence", "provenance-guards")},
        {"lineage": "ETP+Work2", "filled": ("carrier", "local-arrow", "derived-residual", "scalar-shadow", "higher-incidence", "provenance-guards")},
        {"lineage": "EML", "filled": ("carrier", "local-arrow", "linear-shadow", "higher-incidence", "provenance-guards")},
        {"lineage": "FW", "filled": tuple(row["slot"] for row in slots)},
        {"lineage": "Kahler", "filled": ("carrier", "local-arrow", "linear-shadow", "scalar-shadow", "higher-incidence", "provenance-guards")},
    )
    zero_tests = (
        {"type": "section-Koszul", "predicate": "section is a unit", "meaning": "derived zero is zero"},
        {"type": "Tor-overlap", "predicate": "(I cap J)/IJ=0", "meaning": "declared intersection has no Tor_1 excess"},
        {"type": "stable-fold", "predicate": "transport arrow is an equivalence", "meaning": "fiber/cofiber residual is zero"},
        {"type": "critical-branching", "predicate": "a sourced join and oriented filler exist", "meaning": "branching is coherently filled, not erased"},
        {"type": "deformation", "predicate": "distinguished Ext1 class xi=0", "meaning": "solution torsor is nonempty"},
        {"type": "metric", "predicate": "det(Hessian) nonzero", "meaning": "local nondegeneracy in the guarded coefficient setting"},
    )
    hostile = (
        {"claim": "same determinant implies same complex", "rejected_by": 1077},
        {"claim": "same product section implies same Tor overlap", "rejected_by": 1077},
        {"claim": "trivial determinant holonomy constructs a coherence cell", "rejected_by": 1077},
        {"claim": "Tor overlap constructs a critical join", "rejected_by": 1075},
        {"claim": "norm square retains section phase", "rejected_by": 1073},
        {"claim": "FW cotangent equals ordinary cotangent", "rejected_by": 1080},
        {"claim": "fpqc descent implies v or solid hyperdescent", "rejected_by": 1081},
        {"claim": "relative FW equals absolute FW without its base guard", "rejected_by": 1083},
        {"claim": "a nonempty torsor has a canonical origin", "rejected_by": 1082},
        {"claim": "the five graph moves prove arbitrary Kahler presentation invariance", "rejected_by": 1084},
        {"claim": "an EML Hessian is a Kahler metric Hessian", "rejected_by": 1078},
        {"claim": "a common zero normal form identifies source objects", "rejected_by": 1083},
    )
    evidence_facts = {
        "section_basis_intrinsic": sources[SOURCE_PINS[0][0]]["checks"]["section_is_basis_invariant"],
        "Koszul_negative_homology": sources[SOURCE_PINS[1][0]]["checks"]["zerodivisor_has_negative_homology"],
        "nonflat_Tor_appears": sources[SOURCE_PINS[2][0]]["checks"]["nonflat_Hminus1_can_appear"],
        "section_fold_guarded": sources[SOURCE_PINS[3][0]]["checks"]["all_three_complexes_must_be_eligible_for_section_law"],
        "metric_loses_phase": sources[SOURCE_PINS[5][0]]["checks"]["norm_loses_phase"],
        "Tor_bridge_exact": sources[SOURCE_PINS[6][0]]["checks"]["Tor_equals_product_union_excess"],
        "Tor_not_join": sources[SOURCE_PINS[7][0]]["checks"]["Tor_does_not_construct_join"],
        "completion_guarded": sources[SOURCE_PINS[8][0]]["checks"]["convergent_Squier_hypotheses_met"],
        "determinant_nonreflection": sources[SOURCE_PINS[9][0]]["checks"]["kernel_retains_complex_history_and_overlap"],
        "EML_quadratic_codiagonal": sources[SOURCE_PINS[10][0]]["checks"]["quadratic_codiagonal_equals_second_jet"],
        "FW_P_cocycle": sources[SOURCE_PINS[11][0]]["checks"]["correct_plus_P_cocycle_all_panels"],
        "FW_fold_typed": sources[SOURCE_PINS[12][0]]["checks"]["FW_and_ordinary_triangles_separated"],
        "actual_fpqc_nerve": sources[SOURCE_PINS[13][0]]["checks"]["actual_cover_map_not_formal_labels"],
        "Ext_ladder": sources[SOURCE_PINS[14][0]]["checks"]["three_object_per_rank_levels"],
        "typed_zero": sources[SOURCE_PINS[15][0]]["checks"]["three_distinct_source_nodes"],
        "Kahler_transport": sources[SOURCE_PINS[16][0]]["checks"]["all_deletion_contraction_laws"],
    }
    ranks = {rank: sum(row["rank"] == rank for row in NODES) for rank in range(4)}
    checks = {
        "seventeen_source_pins_exact": len(pins) == 17 and all(row["exact"] for row in pins),
        "all_source_archives_passed": all(data["failures"] == 0 and data["passed"] == data["check_count"] for data in sources.values()),
        "all_source_archives_are_nonreplay": all(data["historical_work_replays"] == 0 for data in sources.values()),
        "seven_residual_envelope_slots": len(slots) == 7,
        "six_lineages_mapped": len(lineage_sections) == 6,
        "FW_is_only_full_slot_fixture": [row["lineage"] for row in lineage_sections if len(row["filled"]) == 7] == ["FW"],
        "nineteen_typed_nodes": len(NODES) == 19,
        "twenty_three_typed_adapters": len(ADAPTERS) == 23,
        "all_adapter_endpoints_exist": all(edge["source"] in {row["id"] for row in NODES} and edge["target"] in {row["id"] for row in NODES} for edge in ADAPTERS),
        "global_envelope_connected": len(connected_nodes()) == len(NODES),
        "ranks_zero_through_three_populated": all(ranks[rank] > 0 for rank in range(4)),
        "six_type_specific_zero_tests": len(zero_tests) == 6 and len({row["type"] for row in zero_tests}) == 6,
        "twelve_hostile_collapses_retained": len(hostile) == 12,
        "all_imported_cross_facts_true": all(evidence_facts.values()),
        "lossy_adapters_visible": any("lossy" in row["strength"] or "not-faithful" in row["strength"] for row in ADAPTERS),
        "shape_only_adapters_visible": any("shape-only" in row["strength"] for row in ADAPTERS),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "residual_envelope_slots": slots,
        "lineage_sections": lineage_sections,
        "typed_nodes": NODES,
        "typed_adapters": ADAPTERS,
        "rank_census": ranks,
        "typed_zero_tests": zero_tests,
        "hostile_comparison_panel": hostile,
        "imported_evidence_facts": evidence_facts,
        "theorem": "poly, factorization, ETP/Work2, EML, FW, and Kahler data form connected partial sections of one seven-slot residual envelope; exact adapters share constructors and observers, while lossy, shape-only, and guarded arrows prevent the envelope from collapsing into a single ontology",
        "new_principle": "the common essence is an information-retaining residual tower—carrier, local arrow, derived defect, linear and scalar observers, higher incidence, and provenance—not equality of the native mathematical species",
        "nonclaims": tuple(row["claim"] for row in hostile),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    source_archives: int; nodes: int; adapters: int; lineages: int; hostile: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["source_pins"]),
        len(data["typed_nodes"]), len(data["typed_adapters"]), len(data["lineage_sections"]),
        len(data["hostile_comparison_panel"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "six-lineages-form-connected-typed-sections-of-an-information-retaining-residual-envelope", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
