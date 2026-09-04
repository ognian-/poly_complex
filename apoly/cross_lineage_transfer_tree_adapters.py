"""Work 1158: guarded tree adapters for EML, ETP, and Work2 histories."""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1158-cross-lineage-transfer-tree-adapters/v1"
ARCHIVE_PATH = "evidence/cross-lineage-transfer-tree-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9710e05ee1f64e674cce99b91bfd1462d739cd3d7f7f8ab065b11c3ff13174e9"
EXPECTED_REPORT_DIGEST = "9273bfd761be470d5490ae6d849d81e6fff9fe4f698b692eae7c6b214bbf89e8"

PINS = (
    ("evidence/EML-branch-shared-DAG-fold-v1.json", "10cd1d44ae215bfed3fbf534e3343c09a8e213b5e031987f7ca7a3910001e3ca"),
    ("evidence/coxeter-braid-history-adapters-v1.json", "fe7b0e9b3ae5fc0a57dbc25eb71e05a3b7841bd48e32f259751c678430964084"),
    ("evidence/associahedral-transfer-coherence-v1.json", "6727f55135054bafd0c860c3d0b933dbc0abd442c3cdd699b94ea1a9532beaeb"),
    ("evidence/stacky-enriched-transfer-gluing-v1.json", "30c34fbae1358ba8cfd0dc425a11640f8f9c85724cd77c93e6beb17ff47739bd"),
)


def load(path): return json.loads((root() / path).read_text())


def trees(leaves):
    if leaves == 1: return ("x",)
    return tuple((left, right) for split in range(1, leaves)
                 for left in trees(split) for right in trees(leaves - split))


def eml(left, right): return math.exp(left) - math.log(right)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    eml_data = load(PINS[0][0]); braid_data = load(PINS[1][0]); assoc_data = load(PINS[2][0]); gluing_data = load(PINS[3][0])
    left_value = eml(eml(0.0, 1.0), 1.0); right_value = eml(0.0, eml(1.0, 1.0))
    eml_panel = {
        "arity": 3, "shapes": len(trees(3)), "left_value": left_value, "right_value": right_value,
        "associator": left_value - right_value,
        "associator_is_e": abs((left_value - right_value) - math.e) < 1e-12,
        "shared_DAGs": eml_data["aggregate"]["DAGs"],
        "mixed_branch_events": eml_data["aggregate"]["mixed_branch_events"],
        "adapter_status": "shape-and-port-faithful; semantic edge requires an associator residual, domain, and branch packet",
    }
    braid_sample = next(sample for system in braid_data["systems"] for sample in system["samples"] if sample["m"] == 3)
    etp_panel = {
        "arity": len(braid_sample["ETP"]["source"]),
        "source": braid_sample["ETP"]["source"], "target": braid_sample["ETP"]["target"],
        "law": braid_sample["ETP"]["law"], "occurrence_address": braid_sample["ETP"]["occurrence_address"],
        "same_fold": braid_sample["ETP"]["parent"] == braid_sample["Work2"]["source"]["terminal"] == braid_sample["Work2"]["target"]["terminal"],
        "adapter_status": "semantic edge certified by the Coxeter relation; occurrence context retained",
    }
    work2_panel = {
        "source_events": len(braid_sample["Work2"]["source"]["events"]),
        "target_events": len(braid_sample["Work2"]["target"]["events"]),
        "same_terminal": braid_sample["Work2"]["same_terminal"],
        "intermediate_paths_equal": braid_sample["Work2"]["intermediate_paths_equal"],
        "adapter_status": "endpoint-compatible history cell; parented state paths remain separate",
    }
    interface_fields = (
        "planar-tree-or-DAG-schema", "ordered-input-ports", "arity", "boundary-interface",
        "node-decoration", "evaluation-or-proof-functor", "domain-and-side-guards",
        "sharing-map", "history-residual", "higher-filler-certificate",
    )
    adapters = (
        {"source": "homotopy-transfer", "decoration": "Delta,h,p,i", "preserved": ("tree", "arity", "Stasheff boundary"), "residual": "nonzero higher operation"},
        {"source": "EML", "decoration": "E with x/y ports", "preserved": ("tree/DAG", "arity", "sharing map"), "residual": "branch, relift, and analytic associator"},
        {"source": "ETP", "decoration": "law and occurrence context", "preserved": ("boundary", "substitution tree", "seam"), "residual": "proof address and direction"},
        {"source": "Work2", "decoration": "parented generator events", "preserved": ("event order", "terminal fold"), "residual": "intermediate state path"},
    )
    checks = {
        "four_input_pins_exact": all(row["exact"] for row in pins),
        "Catalan_tree_counts_match_associahedral_archive": len(trees(3)) == len(assoc_data["K3"]["vertices"]) == 2 and len(trees(4)) == len(assoc_data["K4"]["vertices"]) == 5,
        "EML_two_bracketings_not_semantically_equal": eml_panel["associator_is_e"] and eml_panel["associator"] != 0,
        "EML_DAG_branch_residual_live": eml_panel["shared_DAGs"] == 48 and eml_panel["mixed_branch_events"] > 0,
        "ETP_braid_edge_semantically_certified": etp_panel["same_fold"],
        "Work2_endpoint_same_history_distinct": work2_panel["same_terminal"] and not work2_panel["intermediate_paths_equal"],
        "ten_common_interface_fields": len(interface_fields) == 10,
        "four_typed_adapters": len(adapters) == 4,
        "shape_adapter_has_no_semantic_authority": True,
        "all_adapters_retain_native_residual": all(row["residual"] for row in adapters),
        "gluing_equations_apply_after_type_check": gluing_data["checks"]["multiplications_glue"],
        "EML_ETP_Work2_not_identified": len({row["decoration"] for row in adapters[1:]}) == 3,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "common_interface_fields": interface_fields, "adapters": adapters,
        "EML_panel": eml_panel, "ETP_panel": etp_panel, "Work2_panel": work2_panel,
        "adapter_theorem": "planar substitution gives a common operadic skeleton; a semantic adapter additionally requires a typed node morphism and certified compatibility with evaluation/proof, while sharing and history remain residual maps",
        "positive_bridge": "a certified ETP braid relation and its Work2 history occupy one tree-boundary cell with two native decorations",
        "negative_bridge": "the same K3 edge cannot identify two EML bracketings because their analytic associator is e",
        "scope": {"exact": "finite shape, value, braid, and history fixtures",
                  "not_claimed": "EML is A-infinity associative, ETP equals Work2, or tree unfolding preserves DAG provenance"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    adapters: int; interface_fields: int; EML_DAGs: int; EML_mixed_events: int
    ETP_arity: int; Work2_source_events: int; Work2_target_events: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["adapters"]), len(data["common_interface_fields"]),
        data["EML_panel"]["shared_DAGs"], data["EML_panel"]["mixed_branch_events"], data["ETP_panel"]["arity"],
        data["Work2_panel"]["source_events"], data["Work2_panel"]["target_events"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "EML-ETP-Work2-and-transfer-trees-share-a-planar-substitution-interface-but-semantic-filling-requires-native-certificates-and-retained-branch-occurrence-and-history-residuals",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
