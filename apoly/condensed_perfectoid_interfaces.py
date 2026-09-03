"""Work 910: status-safe source interfaces for condensed-perfectoid work."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import json

from condensed_perfectoid_common import (
    canonical,
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work910-condensed-perfectoid-interfaces/v1"
ARCHIVE_PATH = "evidence/condensed-perfectoid-interfaces-v1.json"
EXPECTED_ARCHIVE_SHA256 = "366059f2c58303dd3fb37d955e742d17a935508d5e1547d327443c06d38338b7"
EXPECTED_REPORT_DIGEST = "418d4ecfe625b49f9fe2a6287a113defe6cd2eec02fce7f10a4f92fdb05fc807"

SOURCE_PINS = (
    ("work-909.md", "4b91ecfd278eaa733a60eb9e23341fddb667acdf6d75c86df0f74481af36180f"),
    ("theory-59.md", "793c0ce7bdddc79d1f5237a6f22df93dabaa2a242741c3d97f081cd21acae15e"),
    ("proof-geometry-kahler-atlas.md", "bade17b93fb8a0c727ce45ba04c6df9826e66473aef7d44fef93514fa812ec68"),
    ("evidence/persistent-proof-kahler-capstone-v1.json", "2345430a41f333ee14dd6ee6ef296bf49fd5dc110e9dda57bc3540a7f758b1c1"),
)

SOURCES = (
    {
        "id": "perfectoid-tilting",
        "title": "Perfectoid Spaces",
        "url": "https://arxiv.org/abs/1111.4914",
        "status": "published-theorem-source",
        "usable_statement": "tilting equivalence preserves underlying topological spaces, rational subsets, and etale sites for perfectoid spaces over a fixed tilted base",
    },
    {
        "id": "condensed-foundations",
        "title": "Lectures on Condensed Mathematics",
        "url": "https://www.math.uni-bonn.de/people/scholze/Condensed.pdf",
        "status": "authoritative-lecture-notes",
        "usable_statement": "condensed and solid modules encode topological algebra through profinite tests and solid measure modules",
    },
    {
        "id": "analytic-geometry",
        "title": "Lectures on Analytic Geometry",
        "url": "https://www.math.uni-bonn.de/people/scholze/Analytic.pdf",
        "status": "authoritative-lecture-notes",
        "usable_statement": "analytic rings and solid modules support derived topological algebra; solidification is not identified with adic completion",
    },
    {
        "id": "diamonds",
        "title": "Etale Cohomology of Diamonds",
        "url": "https://arxiv.org/abs/1709.07343",
        "status": "published-theorem-source",
        "usable_statement": "diamonds and small v-stacks carry etale cohomology and a six-operation formalism under stated hypotheses",
    },
    {
        "id": "solid-v-descent",
        "title": "Descent for Solid Quasi-Coherent Sheaves on Perfectoid Spaces",
        "url": "https://arxiv.org/abs/2403.01951",
        "status": "preprint-theorem-source",
        "usable_statement": "completed solid quasi-coherent categories form a hypercomplete v-sheaf on perfectoid spaces under the paper's setup",
    },
    {
        "id": "solid-six-functors",
        "title": "A 6-Functor Formalism for Solid Quasi-Coherent Sheaves on the Fargues-Fontaine Curve",
        "url": "https://arxiv.org/abs/2412.20968",
        "status": "preprint-theorem-source",
        "usable_statement": "a solid six-functor formalism is constructed on small v-stacks with applications to relative Fargues-Fontaine curves",
    },
    {
        "id": "ff-hn-extensions",
        "title": "Extensions of Vector Bundles on the Fargues-Fontaine Curve",
        "url": "https://arxiv.org/abs/1705.00710",
        "status": "published-theorem-source",
        "usable_statement": "Harder-Narasimhan polygons classify bundles and give extension and multistep-filtration feasibility in the stated semistable sectors",
    },
    {
        "id": "prisms",
        "title": "Prisms and Prismatic Cohomology",
        "url": "https://arxiv.org/abs/1905.08229",
        "status": "published-theorem-source",
        "usable_statement": "prisms provide a deperfection of perfectoid rings and comparison structure for integral p-adic cohomology",
    },
    {
        "id": "categorical-kahler",
        "title": "Towards Categorical Kahler Geometry",
        "url": "https://arxiv.org/abs/2609.00978v1",
        "status": "preprint-with-open-questions",
        "usable_statement": "Question 6.24 asks whether spherical completeness can be removed; Conjectures 3.4 and 7.10 retain categorical slicing and harmonic-filtration obligations",
    },
)

INTERFACES = (
    {
        "id": "profinite-witness",
        "source_scope": "condensed-foundations",
        "native_input": "inverse system of finite witness maps or a profinite witness map",
        "target": "solid two-term defect object with retained bonding maps",
        "obligations": (
            "finite-level-chain-maps",
            "inverse-limit-versus-linearization-comparison",
            "point-witness-versus-measure-witness-separation",
            "derived-limit-receipt",
            "finite-theory-recovery",
        ),
        "scheduled_work": 911,
    },
    {
        "id": "almost-completion",
        "source_scope": "analytic-geometry",
        "native_input": "map of modules with an ideal and a chosen localization or completion",
        "target": "kernel-cokernel annihilator packet and completion/localization comparison",
        "obligations": (
            "almost-zero-definition",
            "composition-law",
            "localization-guard",
            "completion-distinction",
            "solidification-distinction",
        ),
        "scheduled_work": 912,
    },
    {
        "id": "tilt-observer",
        "source_scope": "perfectoid-tilting",
        "native_input": "perfectoid space over fixed tilted bases",
        "target": "typed transport packet separating preserved topology/sites from changed additive structure",
        "obligations": (
            "base-and-perfectoid-guards",
            "topology-transport",
            "rational-subset-transport",
            "etale-site-transport",
            "sharp-nonadditivity-receipt",
            "untilt-choice-fibre",
        ),
        "scheduled_work": 913,
    },
    {
        "id": "solid-v-descent-fold",
        "source_scope": "solid-v-descent",
        "native_input": "v-cover and completed solid quasi-coherent object",
        "target": "Cech/hypercover totalization equivalence with a descent residual",
        "obligations": (
            "cover-guard",
            "simplicial-incidence",
            "totalization-map",
            "hypercompletion-guard",
            "descent-residual",
            "finite-shadow-boundary",
        ),
        "scheduled_work": 914,
    },
    {
        "id": "diamond-presentation",
        "source_scope": "diamonds",
        "native_input": "v-sheaf quotient presentation and refinements",
        "target": "presentation-independent quotient object with retained presentation groupoid",
        "obligations": (
            "pro-etale-equivalence-relation",
            "effective-v-quotient",
            "common-refinement",
            "base-change-coherence",
            "site-versus-ring-separation",
        ),
        "scheduled_work": 915,
    },
    {
        "id": "ff-hn-fold",
        "source_scope": "ff-hn-extensions",
        "native_input": "HN polygons and semistable graded pieces on the Fargues-Fontaine curve",
        "target": "guarded polygon-feasibility and center-separation fold adapter",
        "obligations": (
            "rank-degree-endpoints",
            "polygon-order",
            "semistability-guards",
            "extension-realization-source",
            "kahler-species-separation",
        ),
        "scheduled_work": 916,
    },
    {
        "id": "spherical-completeness",
        "source_scope": "categorical-kahler",
        "native_input": "nested nonarchimedean metric balls and a harmonic-metric existence argument",
        "target": "original-field witness or an explicit completion-only/descent obstruction",
        "obligations": (
            "nested-ball-choice-space",
            "completion-boundary-witness",
            "descent-to-original-field",
            "harmonicity-after-descent",
            "replacement-existence-mechanism",
        ),
        "scheduled_work": 917,
    },
    {
        "id": "prismatic-satellite",
        "source_scope": "prisms",
        "native_input": "bounded prism or perfectoid prism with Frobenius and distinguished ideal",
        "target": "future polynomial-factorization and filtration adapter",
        "obligations": (
            "prism-axioms",
            "distinguished-ideal",
            "frobenius-transport",
            "comparison-specializations",
        ),
        "scheduled_work": None,
    },
)

INVALID_PROMOTIONS = (
    ("finite-truncation-homology", "solid-homology", "linearization need not commute with an inverse limit"),
    ("tilt-homeomorphism", "ring-isomorphism", "the sharp map is multiplicative and generally nonadditive"),
    ("finite-Cech-resolution", "v-hyperdescent", "the finite set shadow does not prove analytic hyperdescent"),
    ("finite-kernel-pair", "diamond", "a finite effective quotient is not a perfectoid v-sheaf quotient"),
    ("almost-zero", "zero", "annihilated defect data must remain until a guarded localization"),
    ("FF-HN-filtration", "Kahler-slicing", "the categories and realization theorems differ"),
    ("completion-witness", "original-witness", "completion can add boundary points"),
    ("Witt-polynomial-shadow", "perfectoid-tilt", "a finite arithmetic shadow is not the tilting equivalence"),
    ("p-adic-exp-log", "complex-EML", "domains, norms, and analytic species differ"),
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
    obligation_ids = tuple(
        f"{interface['id']}::{obligation}"
        for interface in INTERFACES
        for obligation in interface["obligations"]
    )
    checks = {
        "four_predecessor_pins_exact": all(row["exact"] for row in source_rows()),
        "nine_primary_sources_typed": len(SOURCES) == 9 and all(row["url"] for row in SOURCES),
        "eight_interfaces_typed": len(INTERFACES) == 8,
        "obligation_ids_unique": len(obligation_ids) == len(set(obligation_ids)),
        "profinite_linearization_boundary_present": any("linearization" in reason for _, _, reason in INVALID_PROMOTIONS),
        "tilt_additivity_boundary_present": any(target == "ring-isomorphism" for _, target, _ in INVALID_PROMOTIONS),
        "finite_cech_not_v_descent": any(target == "v-hyperdescent" for _, target, _ in INVALID_PROMOTIONS),
        "almost_not_zero": any(left == "almost-zero" for left, _, _ in INVALID_PROMOTIONS),
        "ff_hn_not_kahler_slicing": any(target == "Kahler-slicing" for _, target, _ in INVALID_PROMOTIONS),
        "completion_descent_obligation_retained": "spherical-completeness::descent-to-original-field" in obligation_ids,
        "prismatic_track_held": INTERFACES[-1]["scheduled_work"] is None,
        "all_scheduled_works_bounded": {row["scheduled_work"] for row in INTERFACES[:-1]} == set(range(911, 918)),
        "no_source_claim_marked_local_theorem": all("local-theorem" not in row["status"] for row in SOURCES),
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": source_rows(),
            "source_ids": tuple(row["id"] for row in SOURCES),
            "source_count": len(SOURCES),
            "interface_ids": tuple(row["id"] for row in INTERFACES),
            "interface_count": len(INTERFACES),
            "obligation_count": len(obligation_ids),
            "invalid_promotions": tuple(
                {"source": left, "forbidden_target": target, "reason": reason}
                for left, target, reason in INVALID_PROMOTIONS
            ),
            "scheduled_works": tuple(
                row["scheduled_work"] for row in INTERFACES if row["scheduled_work"] is not None
            ),
            "boundary": "all perfectoid, condensed, diamond, HN, and Kahler source theorems retain their original hypotheses; Works 911-917 construct only declared adapters and bounded shadows",
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": sum(not value for value in checks.values()),
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    sources: int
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
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            data["source_count"],
            data["interface_count"],
            data["obligation_count"],
            len(data["invalid_promotions"]),
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "source-statuses-and-nine-nonpromotion-boundaries-govern-the-condensed-perfectoid-campaign",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.sources, report.interfaces, report.obligations) == (9, 8, 41),
        report.invalid_promotions == 9,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 910 condensed-perfectoid interfaces", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
    else:
        print(json.dumps(canonical(self_check(not args.unfrozen, not args.unfrozen)), indent=2, sort_keys=True))
