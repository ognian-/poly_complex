"""Work 1614: seal the source and exact-model contract."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1614-stratified-extension-geometry-source-model-contract/v1"
ARCHIVE_PATH = "evidence/stratified-extension-geometry-source-model-contract-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3c06a794288032b3090d7eb3dd6e91820b0e5253de7d0ef71421713d36460b18"
EXPECTED_REPORT_DIGEST = "f651695af2dae491a7c43549af582089be02ec8c375a0576ebc60ab8c5406486"
PINS = (
    ("evidence/stratified-extension-geometry-charter-v1.json", "1ae75413b99fffe03ad4c4f9d4b58cf845d340860dc3153fa21f40c388835493"),
    ("work-1613.md", "26dbc5e49dbb07706d94e159b2e5b40e25e4fb71a724c1eafb947ae5fc641ce3"),
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("theory-86.md", "dbaa70ca5940eabd7b4e9a50ae42c0bd7a38e818bec9d0ef8aab096b1d8edd55"),
)
MODELS = (
    "A2-universal-arrow", "A2-quotient-stack-tangent",
    "valued-Rees-Core-wall", "ordered-Mbar04-cross-ratio",
    "nodal-smoothing", "relation-penalty-Kahler-graph",
    "Jordan-product-flow",
)


def payload() -> dict:
    source = json.loads((root() / PINS[2][0]).read_text())
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "stratified-extension-geometry-source-model-contract.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "five_source_interfaces_inherited": len(source["normalized_statements"]) == 5,
        "twenty_nine_obligations_inherited": source["obligation_count"] == 29,
        "seven_native_models": len(MODELS) == 7,
        "A2_orientation_fixed": all(token in text for token in ("Q=(1\\to2)", "\\operatorname{Ext}^1(S_1,S_2)", "g_2ug_1^{-1}")),
        "tangent_degrees_fixed": "degrees \\((-1,0)\\)" in text,
        "three_crossratio_charts": all(token in text for token in ("q_0=\\chi", "q_1=1-\\chi", "q_\\infty=1/\\chi")),
        "node_model_fixed": "xy=q" in text,
        "metric_declared_decorated": "decorated relation-penalty model" in text,
        "algebraic_arrow_fixed_under_flow": "algebraic arrow \\(u\\) remains fixed" in text,
        "source_claims_open_at_entry": source["status"] == "all-five-source-interfaces-open-globally-at-campaign-entry",
        "no_historical_replay": "No historical Work is replayed" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": source["source"], "source_interfaces": source["normalized_statements"],
        "source_obligation_count": source["obligation_count"], "pins": pins,
        "models": MODELS,
        "A2_convention": {"quiver": "1->2", "family": "M_u=(k--u->k)", "gauge": "u->g2*u*g1^-1", "extension": "0->S2->M_u->S1->0"},
        "tangent_complex": {"degrees": (-1, 0), "map": "(xi1,xi2)->u(xi2-xi1)", "cohomology": ("End(M_u)", "Ext1(M_u,M_u)")},
        "valued_convention": {"effective_valuation": "v(u)-s", "strict": "invisible", "wall": "initial-form-visible"},
        "crossratio_charts": ("chi", "1-chi", "1/chi"),
        "node": "xy=q", "normal_rescaling": "q->a*b*q",
        "authority": "source-v1 plus named proof; checks and reflection are witnesses",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    source_interfaces: int; obligations: int; models: int; framings: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["source_interfaces"]),
        data["source_obligation_count"], len(data["models"]), 4,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "five-open-source-interfaces-and-seven-native-models-fixed-with-coordinate-scale-lift-and-normal-Ext-framings-retained", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
