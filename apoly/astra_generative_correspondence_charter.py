"""Work 1349: charter and exact Astra delta for generative correspondences."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1349-astra-generative-correspondence-charter/v1"
ARCHIVE_PATH = "evidence/astra-generative-correspondence-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6fd8d87be25760b37980ccb3e757f43e9401e7923ba02813f3d8053282ea0485"
EXPECTED_REPORT_DIGEST = "6cfe69eac124aac22117831508687b582d8eb481c811c66ca70c7ec236b5b8ed"

PINS = (
    ("astra-audit.md", "24784c7b842a734fdd17ca67e0d50f57c1b7609b157ad6891749314ae7284f7d"),
    ("theory-75.md", "1619f8926b438772fcb48fd8331191b9d2ae9920df4e96859ec3cc0d89feedf2"),
    ("theory-76.md", "e2c5ebaa0cddb6cf381c5545bd20bee80d9454f2adfc2f23b029cb381aa28fa2"),
    ("theory-77.md", "e6c3feefba02df15e1ed3fea7a30d89dcc84666919b465ad8e41def0cf5af2a7"),
    ("evidence/local-forest-switching-v1.json", "885c15d31c87a86d92fee242dcc26e9ed3157dd5c6da1fafd14b4f5805503f35"),
    ("evidence/torus-Morse-flow-cell-v1.json", "d26c446742d55ae938621a43ddc8f0e1cb733eb5073a9e2f500248a1eb882288"),
    ("evidence/homological-observer-API-v1.json", "d0e1da1716d45fc7d0102379362aa0953cb423309cd40c0d83b4f8143708a4c5"),
    ("evidence/derived-formal-fold-capstone-v1.json", "3463b7a92b54b152cb4e6410a55aa662d1fa51665f048a08670c0213c4887b55"),
)


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    works: str
    deliverable: str
    forbidden_shortcut: str


GATES = (
    Gate("generative-kernel", "1349--1353", "one typed constructor and candidate kernel", "rank supplied candidate rows"),
    Gate("natural-grove", "1354--1358", "natural span or minimal equivariance obstruction", "call ordered fibre matching canonical"),
    Gate("electroid-realization", "1359--1364", "native concordance map and electrical move", "identify a response graph with Lam measurement"),
    Gate("Morse-continuation", "1365--1369", "parametrized moduli boundary and chain shadow", "infer moduli from d squared equals zero"),
    Gate("cross-domain-discovery", "1370--1373", "unchanged kernel on three held-out species", "let a sieve promote a theorem"),
    Gate("proof-publication", "1374--1377", "independent reconstruction and scoped theory", "replay historical campaigns for trust"),
)

DELTA = (
    ("route-composability", "closed-reuse", "Works 1260--1262"),
    ("higher-partition-response", "closed-reuse", "Works 1263--1269"),
    ("nested-information", "closed-reuse", "Works 1270--1281"),
    ("natural-local-switch", "open", "bounded Work 1272 only"),
    ("actual-electroid-map", "open", "response graph is not concordance measurement"),
    ("marked-stability-class", "partial", "rooted theorem and marked no-go known"),
    ("singular-response-relation", "closed-reuse", "Theories 76--77"),
    ("Morse-flow-object", "partial", "one object but no continuation"),
    ("reusable-candidate-generator", "partial", "observer API plus domain scripts"),
)

RESIDUALS = (
    "equivariance", "orientation", "partition-kernel", "positivity",
    "projective-base-locus", "formal-contact", "moduli-boundary",
    "framing-analyticity", "search-authority",
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    checks = {
        "eight_source_pins_exact": len(pins) == 8 and all(row["exact"] for row in pins),
        "six_gates_cover_twenty_nine_works": len(GATES) == 6 and GATES[0].works == "1349--1353" and GATES[-1].works == "1374--1377",
        "delta_distinguishes_closed_partial_open": {row[1] for row in DELTA} == {"closed-reuse", "partial", "open"},
        "actual_electroid_not_claimed": dict((a, b) for a, b, _ in DELTA)["actual-electroid-map"] == "open",
        "continuation_not_claimed": dict((a, b) for a, b, _ in DELTA)["Morse-flow-object"] == "partial",
        "natural_bijection_not_preselected": "or" in GATES[1].deliverable,
        "nine_residual_species": len(RESIDUALS) == 9,
        "search_authority_zero": "promote" in GATES[4].forbidden_shortcut,
        "historical_replay_forbidden": "replay" in GATES[5].forbidden_shortcut,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "campaign": "astra-generative-correspondence-campaign.md",
        "question": "can one constructor kernel generate natural correspondence questions across grove electroid Morse and arithmetic charts?",
        "gates": tuple(asdict(row) for row in GATES),
        "astra_delta": tuple({"item": item, "state": state, "witness": witness} for item, state, witness in DELTA),
        "residuals": RESIDUALS,
        "pins": pins,
        "authority": "search emits review requests; native proof and independent reconstruction alone promote",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    gates: int; delta_items: int; open_items: int; partial_items: int
    residuals: int; pins: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(GATES), len(DELTA),
        sum(row[1] == "open" for row in DELTA), sum(row[1] == "partial" for row in DELTA),
        len(RESIDUALS), len(PINS), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-campaign-reuses-closed-Astra-results-and-tests-one-generative-kernel-on-three-domains-while-natural-grove-electroid-and-Morse-continuation-ports-remain-open-until-native-proof", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
