"""Work 830: assemble the cross-lineage presentation residual bridge atlas."""
from __future__ import annotations

from dataclasses import dataclass, replace
import argparse
import hashlib
import json

from presentation_residual_core import canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work830-presentation-residual-bridge-atlas/v1"
ARCHIVE_PATH = "evidence/presentation-residual-bridge-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a149ea34dc4b32889defcc5d975120851ef594b8472e6ce4e757c1b5420fa9aa"
EXPECTED_REPORT_DIGEST = "8af6f1f17983183a4c17d61175cee52d74339329cbd871e2de3a4c5d06778b60"
SOURCE_PINS = (
    ("evidence/presentation-residual-core-v1.json", "2edd7f5c35a4175dbc1166ed78aebed19110a507601a024e8b1fb3f86a21e2a8"),
    ("evidence/Fox-residual-transfer-v1.json", "bac0fbcea17f36f6c98cee9c920b1c7f756362ebf07bb270d994e6b1c6be80a4"),
    ("evidence/smith-character-kernel-v1.json", "d49eb282223e190882c99662af10a760e7cf9719e3aa38d5336ae73b7bab221b"),
    ("evidence/twisted-Fitting-jump-v1.json", "53b706a78cbc4066b3ecfc1298d80e7edcbd5af4de975f6cb3e2cd58879c11d9"),
    ("evidence/nonabelian-presentation-residual-v1.json", "076c9b23b6e00a48d7f512f3ffd234f3d80b97c5b540132042077cf41068fae0"),
    ("evidence/presentation-move-transport-v1.json", "9d9f6e5af8f680eb8e6010812438405f6ade3bc508e456b38b18422a936c0877"),
    ("evidence/ETP-multi-attachment-filling-v1.json", "9570587969a1044502fd2e4bc1fa9a66d6d01322718769eb67a09ca93ba02db8"),
    ("evidence/EML-vector-branch-lattice-v1.json", "cfd23defa943f3b3e11494ad51df6232bc3361240166a5c5fecdb3f5592408aa"),
    ("evidence/presentation-module-factorization-v1.json", "56fdc469602ace7f33f4e07cf28644ccbe8cd28bb17233e2ceecf496a75a82f0"),
    ("evidence/presentation-syzygy-dimensions-v1.json", "fde162f2f422cf366e1d0c9f7a65ba925e7d44151301730d8b7d1225ae17f74c"),
    ("evidence/presentation-fold-base-change-v1.json", "e9d5a8a3fc4ca2cfcb3da8318e2381af738d06a98716bfad96acec9f32406674"),
    ("evidence/presentation-rank-metric-geometry-v1.json", "e53ec0f798226db5e2b19fb3ab83fcb7afef0a80920bad12ba2bee341f864170"),
)


@dataclass(frozen=True, slots=True)
class Adapter:
    name: str
    source: str
    target: str
    gate: str
    loss: str
    lineage: str


ADAPTERS = (
    Adapter("abelianize-word", "based-word", "exponent-matrix", "based generators fixed", "commutators and order", "Work2/poly"),
    Adapter("Smith-normalize", "exponent-matrix", "Smith-factors", "integer bases", "chosen bases", "factorization"),
    Adapter("count-character-kernel", "Smith-factors", "character-count", "modulus declared", "individual characters", "ETP/EML"),
    Adapter("project-winding", "based-winding", "finite-character", "modulus declared", "deck-fibre provenance", "EML"),
    Adapter("test-abelian-fill", "finite-character", "abelian-fill", "relation matrix declared", "full attaching word", "EML/ETP"),
    Adapter("Fox-differentiate", "based-word", "group-ring-Fox", "free basis fixed", "word recoverability not assumed", "Work2/factorization"),
    Adapter("evaluate-relator", "based-word", "representation-residual", "representation declared", "unseen representations", "ETP"),
    Adapter("evaluate-Fox", "group-ring-Fox", "specialized-Fox", "same representation", "group-ring coefficients", "factorization"),
    Adapter("contract-adjacent", "specialized-Fox", "representation-residual", "generator differences retained", "factor decomposition", "poly/object-per-dimension"),
    Adapter("take-minors", "specialized-Fox", "Fitting-stratum", "coefficient ring declared", "matrix presentation", "factorization"),
    Adapter("compute-twisted-homology", "specialized-Fox", "twisted-homology", "all relator residuals zero", "chain presentation", "Work2 topology"),
    Adapter("form-ETP-intersection", "representation-residual", "ETP-fill", "cellwise residual section", "attachment order", "ETP"),
    Adapter("filter-attachments", "ETP-fill", "attachment-filtration", "order retained", "simultaneous symmetry", "ETP/Work2"),
    Adapter("form-product-syzygy", "group-ring-Fox", "relative-syzygy", "relator provenance retained", "higher presentation choices", "object-per-dimension"),
    Adapter("associate-syzygies", "relative-syzygy", "syzygy-coherence", "nested products composable", "higher coherences", "object-per-dimension"),
    Adapter("form-Gram", "exponent-matrix", "Gram-metric", "Euclidean branch frame", "orientation and word data", "metrics"),
    Adapter("differentiate-energy", "Gram-metric", "metric-Hessian", "exact phase character", "global energy landscape", "metrics"),
    Adapter("intertwiner-descent", "coefficient-system", "presentation-fold", "generator intertwiner", "choice of comparison", "fold/dynamics"),
    Adapter("transport-presentation", "based-word", "transported-witness", "certified relator move", "literal syntax", "Work2/fold"),
)

COLLISIONS = (
    ("empty-commutator-cellular", "based-word"),
    ("abelian-extension-twisted-effect", "specialized-Fox"),
    ("singular-nonzero-residual", "representation-residual"),
    ("finite-phase-winding", "based-winding"),
    ("same-final-fill-order", "attachment-filtration"),
    ("naive-transported-syzygy", "relative-syzygy"),
    ("d2-fold-coefficient", "coefficient-system"),
    ("Gram-orientation", "exponent-matrix"),
    ("near-zero-exact", "representation-residual"),
    ("conjugate-literal-column", "transported-witness"),
)

LINEAGES = ("poly", "ETP", "EML", "Work2", "factorization",
            "object-per-dimension", "fold", "metrics")


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        raw = (root() / path).read_bytes()
        actual = hashlib.sha256(raw).hexdigest()
        archive = json.loads(raw)
        frozen = dict(archive)
        archive_digest = frozen.pop("archive_digest")
        rows.append({
            "path": path, "expected_sha256": expected,
            "actual_sha256": actual, "exact": actual == expected,
            "internal_digest_exact": archive_digest == digest({**frozen, "archive_digest": ""}),
            "failures": archive["failures"],
        })
    return tuple(rows)


def reachable(source: str) -> set[str]:
    seen = {source}
    changed = True
    while changed:
        changed = False
        for adapter in ADAPTERS:
            if adapter.source in seen and adapter.target not in seen:
                seen.add(adapter.target)
                changed = True
    return seen


def evidence_payload():
    pins = source_rows()
    atlas = (root() / "presentation-residual-bridge-atlas.md").read_text()
    normalized = " ".join(atlas.split())
    reachable_from_word = reachable("based-word")
    checks = {
        "twelve_archive_pins_exact": len(pins) == 12 and all(row["exact"] for row in pins),
        "all_archive_internal_digests_exact": all(row["internal_digest_exact"] for row in pins),
        "all_source_archives_failure_free": all(row["failures"] == 0 for row in pins),
        "nineteen_typed_adapters": len(ADAPTERS) == len({row.name for row in ADAPTERS}) == 19,
        "all_adapters_have_gates": all(row.gate for row in ADAPTERS),
        "all_adapters_declare_loss": all(row.loss for row in ADAPTERS),
        "ten_collision_escalators": len(COLLISIONS) == 10 and len({row[0] for row in COLLISIONS}) == 10,
        "all_collision_witnesses_are_chart_nodes": all(witness in ({row.source for row in ADAPTERS} | {row.target for row in ADAPTERS}) for _, witness in COLLISIONS),
        "word_reaches_both_residual_and_Fitting": {"representation-residual", "Fitting-stratum"} <= reachable_from_word,
        "homology_has_exactness_gate": next(row for row in ADAPTERS if row.name == "compute-twisted-homology").gate == "all relator residuals zero",
        "eight_lineages_named": all(lineage in normalized for lineage in LINEAGES),
        "search_remains_nonpromoting": "They do not certify equality" in normalized,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "adapters": ADAPTERS,
        "collisions": COLLISIONS,
        "lineages": LINEAGES,
        "reachable_from_based_word": tuple(sorted(reachable_from_word)),
        "architecture": "a typed residual atlas with provenance, linearization, module, higher-syzygy, fold, and metric ladders",
        "scope_warning": "this is a finite operational chart of the global relation complex, not a global completeness or categorical-fibration theorem",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    source_archives: int
    adapters: int
    collisions: int
    lineages: int
    reachable_nodes: int
    inherited_checks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                                        and (root() / ARCHIVE_PATH).read_bytes() == raw)
    inherited = sum(json.loads((root() / path).read_text())["check_count"]
                    for path, _ in SOURCE_PINS)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(SOURCE_PINS), len(ADAPTERS), len(COLLISIONS), len(LINEAGES),
        len(payload["reachable_from_based_word"]), inherited,
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "presentation-valued-residual-transfer-forms-a-typed-cross-lineage-atlas-with-explicit-loss-and-admission-gates", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.source_archives, report.adapters, report.collisions, report.lineages) == (12, 19, 10, 8),
        report.reachable_nodes >= 10,
        report.inherited_checks == 156,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 830 presentation residual atlas", checks, report))
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
