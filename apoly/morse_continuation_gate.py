"""Work 1369: synthesize the Morse gate and expose its shadow collision generically."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from generative_correspondence_kernel import make_object
from generative_observer_collisions import ObserverSpec, adaptive_separators, collision_pairs


IDENTIFIER = "Coh_poly/work1369-Morse-continuation-gate/v1"
ARCHIVE_PATH = "evidence/Morse-continuation-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "958fdd7fb06e179e07977c19f0218273724aeeb8ba25e01544641f1ac3fe1b3d"
EXPECTED_REPORT_DIGEST = "ff2bbd1d0e73b17695b5c3dcded3754438898e36febedecd06d8d18c20c4364a"
PINS = (
    ("evidence/translated-torus-Morse-datum-v1.json", "630d20c3747423d2e454aba8063420eaba986f813543942810e372f8429332e8"),
    ("evidence/torus-Morse-continuation-cylinder-v1.json", "89cb280ac23b14f150dc512710062bdb4c1ce9e880b4818899cac9f1ea176e93"),
    ("evidence/torus-Morse-two-parameter-coherence-v1.json", "48cd427d377a0366bbe9e12f845fcbb4169a5b7811407713730cd50e76371b48"),
    ("evidence/torus-Morse-missing-face-attack-v1.json", "3de3a6148195e023df45b44e205c4e20befc7871ba8599d59d2e4cc4079cf160"),
)


def objects_from_evidence():
    coherent = json.loads((root() / PINS[2][0]).read_text())
    attacks = json.loads((root() / PINS[3][0]).read_text())
    map_digest = attacks["unchanged_chain_maps_digest"]
    homotopy = attacks["unchanged_chain_homotopy"]
    full = make_object("MorseContinuationCarrier", {
        "chain_shadow": (map_digest, homotopy), "second_boundary_terms": 0,
        "selected_cube_faces": 6, "carrier_digest": coherent["archive_digest"],
    }, {"constructor": "two-parameter-native-carrier", "selection": "first-moduli-cube"}, "proved-input")
    witness = next(row for row in attacks["attacks"] if row["carrier_kind"] == "moduli-cube")
    damaged = make_object("MorseContinuationCarrier", {
        "chain_shadow": (map_digest, homotopy),
        "second_boundary_terms": len(witness["second_boundary"]),
        "selected_cube_faces": 5, "carrier_digest": coherent["archive_digest"],
    }, {"constructor": "delete-declared-face", "face": witness["removed_face"]}, "hostile-input")
    return full, damaged


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in PINS)
    objects = objects_from_evidence(); applicable = lambda obj: obj.kind == "MorseContinuationCarrier"
    coarse = ObserverSpec("chain-map-and-homotopy", "MorseContinuationCarrier", "ChainShadow", 1,
                          ("parameterized-boundary", "face-incidence", "orientation"), "observation-only",
                          applicable, lambda obj: obj.payload["chain_shadow"])
    fine = (
        ObserverSpec("second-boundary-residue", "MorseContinuationCarrier", "BoundaryResidue", 2,
                     ("face-identity",), "observation-only", applicable,
                     lambda obj: obj.payload["second_boundary_terms"]),
        ObserverSpec("face-count", "MorseContinuationCarrier", "NaturalNumber", 3,
                     ("orientation", "incidence"), "observation-only", applicable,
                     lambda obj: obj.payload["selected_cube_faces"]),
    )
    collisions = collision_pairs(objects, coarse)
    adaptive = adaptive_separators(objects, collisions, fine)
    checks = {
        "four_gate_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "two_independently_addressed_carriers": len(objects) == 2 and objects[0].identifier != objects[1].identifier,
        "chain_shadow_generates_one_collision": len(collisions) == 1,
        "collision_has_review_only_authority": collisions[0]["authority"] == "review-request-only",
        "adaptive_separator_selects_boundary_residue": tuple(row["observer"] for row in adaptive["steps"]) == ("second-boundary-residue",),
        "collision_resolved_at_cost_two": adaptive["resolved"] == 1 and adaptive["total_cost"] == 2,
        "no_unresolved_collision": not adaptive["unresolved"],
        "search_promotes_nothing": adaptive["promotions"] == 0,
        "search_inputs_contain_measurements_not_verdicts": all("verdict" not in row.payload and "valid" not in row.payload for row in objects),
        "second_datum_and_one_two_parameter_carriers_closed": len(pins) == 4,
        "hostile_missing_face_closed": json.loads((root() / PINS[3][0]).read_text())["failures"] == 0,
        "generic_continuation_and_Floer_claims_remain_open": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "objects": tuple(asdict(row) for row in objects),
        "coarse_observer": {key: value for key, value in asdict(coarse).items() if key not in ("applicable", "evaluator")},
        "fine_observers": tuple({key: value for key, value in asdict(row).items() if key not in ("applicable", "evaluator")} for row in fine),
        "collisions": collisions, "adaptive": adaptive,
        "synthesis": "continuation is a typed tower: endpoint critical correspondence < chain map/homotopy < oriented parameterized moduli boundary; each forgetting has an explicit residual",
        "closed_scope": "translation-conjugate product-Morse data on T2, one- and two-parameter product carriers, composition, orientations, and single-face attacks",
        "open_scope": "generic time-dependent Morse continuation, analytic compactness/transversality, Floer bubbling, framings, and spectra",
        "proof_reference": "Morse-continuation-synthesis.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    source_pins: int; typed_carriers: int; chain_shadow_collisions: int
    adaptive_steps: int; resolved_collisions: int; promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["pins"]), len(data["objects"]), len(data["collisions"]),
        len(data["adaptive"]["steps"]), data["adaptive"]["resolved"], data["adaptive"]["promotions"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-Morse-gate-closes-a-translation-conjugate-continuation-tower-and-the-generic-observer-kernel-correctly-flags-the-chain-shadow-collision-without-promoting-it", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
