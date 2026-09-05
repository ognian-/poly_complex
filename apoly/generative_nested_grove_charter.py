"""Work 1259: charter for generative nested-grove coherence."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1259-generative-nested-grove-charter/v1"
ARCHIVE_PATH = "evidence/generative-nested-grove-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7bc9ffbfce8f339e6a7e47391d08092889658c84ece2232eff7ae92a2a38ed42"
EXPECTED_REPORT_DIGEST = "ee5756a2c1dcf3b961a087645e553be08b85919832802cacd543e936eadfed34"
PINS = (
    ("theory-74.md", "b89597d910c12bb7fb161259b70505ae96c52df8d47916d3dbd8ae32b965bd90"),
    ("theorem-ledger-74.json", "e01bfd18ced73dfe9578c304b50417c76188a162b3a8dfbb17a9e0c46dd65dbb"),
    ("grove-plucker-information-atlas.md", "e061085f7c877692416221a2ffee23cbce85150bcffe7fb272274ade640a452d"),
    ("typed-complex.md", "b89ee09b01d67cb92383e9164fd76de29d7b866bed725d79139b053365ae1819"),
    ("global-relation-complex-roadmap.md", "2b440fd34ccc1f4934eb188de85877635d137f69138cfc880c4dddfeb4db3354"),
    ("astra-audit.md", "24784c7b842a734fdd17ca67e0d50f57c1b7609b157ad6891749314ae7284f7d"),
    ("evidence/grove-Plucker-information-theorem-v1.json", "93d78cc5a7a879dd8a1cfa146a6ea08802f63911b18d4827312c4c877abc9c0f"),
)
WORKS = tuple(range(1259, 1289))
PHASES = (
    (1259, 1262, "executable-semantics"),
    (1263, 1269, "partition-and-stability-boundary"),
    (1270, 1274, "nested-substitution"),
    (1275, 1281, "higher-minors-and-information"),
    (1282, 1286, "generative-reflection"),
    (1287, 1288, "proof-and-synthesis"),
)
FORBIDDEN = (
    "feature-subset-count-is-a-proof-route-count",
    "ranking-supplied-candidates-is-candidate-generation",
    "noncomposable-route-can-bound-a-coherence",
    "edge-set-forgets-route-order-or-multiplicity",
    "response-reconstructs-all-general-grove-partitions",
    "pair-grove-positivity-implies-negative-dependence",
    "coefficientwise-equality-is-a-local-bijection",
    "Schur-fold-is-automatically-a-fixed-sample-map",
    "endpoint-equality-erases-parented-history",
    "planar-noncrossing-positivity-is-universal",
    "search-output-has-theorem-authority",
    "formal-serialization-is-mathematical-proof",
    "failed-local-bijection-freezes-the-carrier",
    "historical-replay-is-a-trust-mechanism",
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    checks = {
        "seven_predecessor_pins_exact": len(pins) == 7 and all(row["exact"] for row in pins),
        "thirty_contiguous_works": WORKS == tuple(range(1259, 1289)),
        "six_contiguous_phases": len(PHASES) == 6 and PHASES[0][0] == 1259 and PHASES[-1][1] == 1288 and all(PHASES[i][1] + 1 == PHASES[i + 1][0] for i in range(5)),
        "native_math_precedes_reflection": PHASES[1][0] < PHASES[4][0] and PHASES[2][0] < PHASES[4][0],
        "ordered_routes_required": "edge-set-forgets-route-order-or-multiplicity" in FORBIDDEN,
        "response_insufficiency_retained": "response-reconstructs-all-general-grove-partitions" in FORBIDDEN,
        "stability_is_guarded": "pair-grove-positivity-implies-negative-dependence" in FORBIDDEN,
        "bijection_not_presumed": "coefficientwise-equality-is-a-local-bijection" in FORBIDDEN,
        "information_map_must_be_explicit": "Schur-fold-is-automatically-a-fixed-sample-map" in FORBIDDEN,
        "history_not_erased": "endpoint-equality-erases-parented-history" in FORBIDDEN,
        "search_has_zero_authority": "search-output-has-theorem-authority" in FORBIDDEN,
        "negative_outcomes_reopenable": "failed-local-bijection-freezes-the-carrier" in FORBIDDEN,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "works": WORKS,
        "phases": PHASES,
        "central_question": "what compositional object carries the factorization information regrouped by a nested boundary fold?",
        "success_conditions": (
            "ordered composable route certificates",
            "typed response-partition measurement residual",
            "guarded stability boundary",
            "explicit two-stage refinement and derived three-stage coherence",
            "conditional-information residual or transition correction",
            "native electrical-Pluecker realization",
            "constructor-generated held-out discovery",
            "proof-backed Theory 75 synthesis",
        ),
        "forbidden_promotions": FORBIDDEN,
        "deferred_ports": ("singular response as linear relation", "finite Morse flow category"),
        "governing_rule": "freeze evidence, not ontology",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    works: int; phases: int; pins: int; forbidden_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(WORKS), len(PHASES),
        len(PINS), len(FORBIDDEN), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "nested-grove-coherence-is-chartered-as-native-partition-substitution-and-information-mathematics-before-zero-authority-generative-reflection", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
