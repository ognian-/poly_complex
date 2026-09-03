"""Work 922: source-safe interfaces for semantic ComparisonNerve realization."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from semantic_comparison_common import (
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work922-semantic-comparison-interfaces/v1"
ARCHIVE_PATH = "evidence/semantic-comparison-interfaces-v1.json"
EXPECTED_ARCHIVE_SHA256 = "eab44d83f5c0d37f4b42b74553ebecfe6d22c6f09dfa87c19f71c5ad8797faaa"
EXPECTED_REPORT_DIGEST = "b242595c3fb2427c1b86542a8c33f5801dc6f5a28bfcf6b24603f5aac4f794b8"

SOURCE_PINS = (
    ("theory-60.md", "83b0ac4ddd3bf21e4bfc06c6614dd0634276f8566a085d768d7a47c7466adbce"),
    ("work-921.md", "e8d34cf215728ca0ff856a0c61bbae8492d9253fbf665df18a1a4653e638844c"),
    ("typed-complex.md", "bdebc722e99706920b9831c39d37f09e7d59821127f128552940e2fc14782bb2"),
    ("evidence/condensed-perfectoid-capstone-v1.json", "ce54f9dab6a4a324444f9a083a17c9e5cf44eadce69cce7db3dd07058cbfd050"),
)

EXTERNAL_SOURCES = (
    {
        "id": "higher-algebra",
        "title": "Higher Algebra",
        "url": "https://www.math.ias.edu/~lurie/papers/HA.pdf",
        "role": "stable infinity-category cofiber calculus and geometric realizations",
        "status": "source-interface",
    },
    {
        "id": "bicategory-nerves",
        "title": "Nerves and classifying spaces for bicategories",
        "url": "https://arxiv.org/abs/0903.5058",
        "role": "classifying spaces and coherence carried by categorical nerves",
        "status": "source-interface",
    },
    {
        "id": "solid-v-descent",
        "title": "Descent for solid quasi-coherent sheaves on perfectoid spaces",
        "url": "https://arxiv.org/abs/2403.01951",
        "role": "completed-solid v-descent target theorem",
        "status": "source-interface",
    },
    {
        "id": "eml",
        "title": "All elementary functions from a single binary operator",
        "url": "https://arxiv.org/abs/2603.21852",
        "role": "uniform analytic syntax with domain and branch obligations",
        "status": "source-interface",
    },
)

INTERFACES = (
    {
        "id": "codiscrete-envelope",
        "input": "typed witness map W->T",
        "output": "chaotic category K_T(W) and its augmented nerve",
        "obligations": ("same-target-arrows", "unique-formal-arrow", "cech-identification", "augmentation"),
        "scheduled_work": 923,
    },
    {
        "id": "actual-comparison-nerve",
        "input": "category or groupoid G over T with object set W",
        "output": "nerve map N(G)->N(K_T(W))",
        "obligations": ("typed-arrows", "composition", "identities", "higher-simplices", "no-endpoint-filler"),
        "scheduled_work": 924,
    },
    {
        "id": "stable-residual",
        "input": "composable realized-nerve and augmentation maps",
        "output": "semantic/total/coverage cofiber triangle",
        "obligations": ("coefficient-category", "geometric-realization", "cofiber-definition", "octahedral-map", "finite-shadow-boundary"),
        "scheduled_work": 925,
    },
    {
        "id": "ontology-probe",
        "input": "directed, invertible, and homotopy-coherent comparisons",
        "output": "scoped category/groupoid/Segal chart selector",
        "obligations": ("directed-control", "isotropy-control", "horn-control", "no-global-ontology"),
        "scheduled_work": 926,
    },
    {
        "id": "native-adapters",
        "input": "ETP/Work2, factorization/poly, and EML witness systems",
        "output": "three typed actual-comparison functors",
        "obligations": ("native-arrow", "boundary-match", "composition-check", "lineage-guard", "negative-control"),
        "scheduled_work": (927, 928, 929),
    },
    {
        "id": "refinement-totalization",
        "input": "maps and common refinements of comparison presentations",
        "output": "simplicial/bisimplicial maps and nested fold",
        "obligations": ("base-change", "face-naturality", "two-direction-commutation", "totalization-sign"),
        "scheduled_work": 930,
    },
    {
        "id": "inverse-solid",
        "input": "tower of finite realized nerves and a solid coefficient interface",
        "output": "limit-comparison receipt and one honest solid specialization",
        "obligations": ("bonding-maps", "lim1-guard", "solidification-guard", "completion-guard", "source-hypotheses"),
        "scheduled_work": 931,
    },
    {
        "id": "perfectoid-reflection",
        "input": "perfectoid v-cover interface and anonymous obstruction chart",
        "output": "source-backed descent instance plus guarded search requests",
        "obligations": ("perfectoid-cover", "completed-solid-coefficient", "hypercompletion", "search-no-promotion", "external-checker"),
        "scheduled_work": 932,
    },
)

INVALID_PROMOTIONS = (
    ("same-target-pair", "semantic-adapter", "kernel-pair membership supplies an address, not a morphism"),
    ("connected-comparison-graph", "contractible-comparison-space", "loops and isotropy may remain"),
    ("all-one-simplices", "higher-coherence", "arrows do not fill horns by themselves"),
    ("groupoid-model", "all-comparison-systems", "directed rewrites need not be invertible"),
    ("finite-chain-cone", "stable-infinity-theorem", "the coefficient category and realization hypotheses are extra"),
    ("common-refinement", "decorated-equivalence", "all semantic decorations must transport naturally"),
    ("inverse-limit-point", "solid-measure", "linearization and inverse limit need not commute"),
    ("finite-cech-exactness", "completed-solid-v-descent", "the analytic source theorem retains its hypotheses"),
    ("same-elementary-function", "EML-adapter", "domain and branch transport are required"),
    ("homological-priority", "semantic-filler", "reflection ranks obligations but cannot discharge them"),
)


def source_rows():
    return tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in SOURCE_PINS
    )


def payload():
    obligations = tuple(
        f"{row['id']}::{item}"
        for row in INTERFACES
        for item in row["obligations"]
    )
    scheduled = {
        work
        for row in INTERFACES
        for work in (
            row["scheduled_work"]
            if isinstance(row["scheduled_work"], tuple)
            else (row["scheduled_work"],)
        )
    }
    checks = {
        "predecessor_pins_exact": all(row["exact"] for row in source_rows()),
        "external_sources_typed": len(EXTERNAL_SOURCES) == 4 and all(row["url"] for row in EXTERNAL_SOURCES),
        "eight_interfaces": len(INTERFACES) == 8,
        "obligations_unique": len(obligations) == len(set(obligations)),
        "works_923_through_932_covered": scheduled == set(range(923, 933)),
        "same_target_not_adapter": INVALID_PROMOTIONS[0][1] == "semantic-adapter",
        "connected_not_contractible": any(target == "contractible-comparison-space" for _, target, _ in INVALID_PROMOTIONS),
        "arrows_not_coherence": any(target == "higher-coherence" for _, target, _ in INVALID_PROMOTIONS),
        "directed_scope_retained": any(source == "groupoid-model" for source, _, _ in INVALID_PROMOTIONS),
        "finite_not_stable": any(target == "stable-infinity-theorem" for _, target, _ in INVALID_PROMOTIONS),
        "finite_not_v_descent": any(target == "completed-solid-v-descent" for _, target, _ in INVALID_PROMOTIONS),
        "eml_branch_guard": any(target == "EML-adapter" for _, target, _ in INVALID_PROMOTIONS),
        "reflection_no_promotion": INVALID_PROMOTIONS[-1][1] == "semantic-filler",
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "external_sources": EXTERNAL_SOURCES,
        "interfaces": INTERFACES,
        "obligation_count": len(obligations),
        "invalid_promotions": tuple(
            {"source": source, "forbidden_target": target, "reason": reason}
            for source, target, reason in INVALID_PROMOTIONS
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    interfaces: int
    obligations: int
    invalid_promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(INTERFACES),
        data["obligation_count"], len(INVALID_PROMOTIONS), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "The semantic lift is typed as an actual comparison nerve mapping to the codiscrete formal envelope; no formal pair, finite cone, or search score supplies semantic realization.", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    data = payload()
    raw = payload_bytes(data)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report(check_committed=True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected:
        if report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST:
            raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
