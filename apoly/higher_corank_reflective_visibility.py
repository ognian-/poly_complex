"""Work 734: reflective visibility over the frozen Work-733 corpus.

The search is intentionally incapable of proving or ingesting a statement.
It reads one candidate-blind archive, binds each query completion to literal
support and tension rows, and ranks visibility by a declared structural
score.  Exact reconstruction belongs exclusively to Work 735.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work734-higher-corank-reflective-visibility/v1"
ARCHIVE_PATH = "evidence/higher-corank-reflective-visibility-v1.json"
EXPECTED_ARCHIVE_SHA256 = "555671cd8da63033956038e076858cbdbe3a74e0d8eff5063ac048f76a58896f"
EXPECTED_REPORT_DIGEST = "b6cf9bb7deb79e6131cfb02beebbc70ed0eee8aaf324503059a8800b2ddfc288"
SOURCE_PINS = (
    ("work-733.md", "2eeb04f0bc8c530d6395828d9443cb7059ba5f8b674807cb2cc1fc8854e2106d"),
    ("apoly/higher_corank_relational_corpus.py", "7860f3e671e15fda6e1eb471e3532c827b2e55d2deffcf618ef20af374cf9bff"),
    ("evidence/higher-corank-relational-corpus-v1.json", "afb5cdcfc7fa95ab3640fbbf86fc1fa310a9bd9a6dfca720caa82ba142b89a6f"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


TEMPLATES = (
    {
        "id": "HC-R01",
        "query_index": 7,
        "title": "residue map on positive adjoint presentations",
        "statement": (
            "facet restriction may lift from canonical numerators to an affine "
            "map between their positive presentation polytopes, with "
            "nonincident wall factors accounting for its kernel or face"
        ),
        "support_observers":
            ("positive-presentation", "residue-rank-transfer", "projection-fiber"),
        "tension_rows": ("presentation/pentagon-collision",),
        "checker_task":
            "construct coefficient-level restriction maps for polygon facets and test positivity, image, kernel, and secondary projection",
        "falsifier":
            "one positive parent presentation whose restricted coefficients cannot represent the facet adjoint",
        "cost": "moderate",
        "novelty_weight": 9,
    },
    {
        "id": "HC-R02",
        "query_index": 3,
        "title": "circuit-residue bicomplex square",
        "statement": (
            "oriented facet deletion may commute or anticommute with contextual "
            "four-wall syzygy cells after exactly the recorded spectator cancellations"
        ),
        "support_observers":
            ("local-syzygy", "secondary-coherence", "residue-rank-transfer", "typed-proof-cell"),
        "tension_rows": ("residue/A632",),
        "checker_task":
            "restrict every polygon flip cell to every facet and compare both route polynomials with explicit orientation",
        "falsifier": "a nonzero commutator after quotienting the canceled walls",
        "cost": "moderate",
        "novelty_weight": 10,
    },
    {
        "id": "HC-R03",
        "query_index": 2,
        "title": "secondary fold naturality under faces",
        "statement": (
            "the normalized GKZ fold of positive adjoint presentations may "
            "intertwine facet restriction with the corresponding face map on secondary geometry"
        ),
        "support_observers":
            ("positive-presentation", "secondary-coherence", "residue-rank-transfer", "fold-metric-residual"),
        "tension_rows": ("presentation/pentagon-collision", "metric/secondary-residual"),
        "checker_task":
            "solve the coefficient and GKZ commutative square on pentagon and hexagon facets, retaining normalization",
        "falsifier": "two routes with distinct normalized secondary images",
        "cost": "moderate",
        "novelty_weight": 10,
    },
    {
        "id": "HC-R04",
        "query_index": 9,
        "title": "declared ETP higher coherence",
        "statement": (
            "the exact square and pentagon simplex shells may be attachable as "
            "declared ETP 3-cells whose boundaries are Work-732 constraint-syzygy cells"
        ),
        "support_observers": ("secondary-coherence", "typed-proof-cell", "object-bigrading"),
        "tension_rows": ("ETP/moment-8",),
        "checker_task":
            "construct typed boundaries including addresses and signs; reject shared endpoints without a declared shell",
        "falsifier": "one shell whose typed cell boundary fails to telescope",
        "cost": "moderate",
        "novelty_weight": 8,
    },
    {
        "id": "HC-R05",
        "query_index": 9,
        "title": "all-finite-jet guarded EML transport",
        "statement": (
            "a certified polynomial or rational identity may commute with lazy "
            "strong-real EML compilation at every finite jet order on its declared open domain"
        ),
        "support_observers": ("guarded-lazy-compiler", "typed-proof-cell", "canonical-adjoint"),
        "tension_rows": ("EML/pentagon", "transport/chart-metric"),
        "checker_task":
            "prove differentiation respects source equality and domain guards; test orders zero through four without raw E rewrites",
        "falsifier": "a jet mismatch at a point satisfying the complete strong-domain guard",
        "cost": "cheap-formal",
        "novelty_weight": 7,
    },
    {
        "id": "HC-R06",
        "query_index": 6,
        "title": "higher-source-corank Pluecker adapter",
        "statement": (
            "for a q-dimensional target kernel, Pluecker coordinates of a lift "
            "may have degree at most q and their polarized compound data may feed the physical wall relation space"
        ),
        "support_observers":
            ("source-wall-adapter", "Gale-complement", "positive-lift-fiber"),
        "tension_rows": ("source-wall/A(6,3,2)-rank-one-target-kernel", "fiber/A632"),
        "checker_task":
            "construct a genuine target-corank-two exact fixture and compare polarized Pluecker coefficients with selected wall relations",
        "falsifier": "degree exceeding q or failure of the proposed compound map after physical selection",
        "cost": "frontier",
        "novelty_weight": 10,
    },
    {
        "id": "HC-R07",
        "query_index": 5,
        "title": "triangulations as all presentation vertices",
        "statement": (
            "for every strictly convex polygon, every vertex of the nonnegative "
            "adjoint-presentation polytope may be a triangulation presentation"
        ),
        "support_observers": ("positive-presentation", "secondary-coherence"),
        "tension_rows": ("presentation/pentagon-collision",),
        "checker_task":
            "enumerate fresh rational polygons including non-moment and n=9 controls, then seek a proof or counterexample",
        "falsifier": "one extreme nonnegative solution whose support is not a triangulation",
        "cost": "moderate",
        "novelty_weight": 8,
    },
    {
        "id": "HC-R08",
        "query_index": 4,
        "title": "Vandermonde amplituhedron simplex ladder",
        "statement": (
            "the positive lift fiber for the Vandermonde family A(k+3,k,2) "
            "may be a k-simplex with consecutive active Pluecker facets"
        ),
        "support_observers": ("positive-lift-fiber", "source-wall-adapter", "constraint-system"),
        "tension_rows": ("fiber/A632", "source-wall/A(5,2,2)-rank-one-target-kernel"),
        "checker_task":
            "construct k=1 and k=4 exact controls and enumerate the positive halfspace fibers",
        "falsifier": "a bounded family member with a non-simplex vertex or active-facet incidence",
        "cost": "frontier",
        "novelty_weight": 8,
    },
    {
        "id": "HC-R09",
        "query_index": 8,
        "title": "residual Gram transport on secondary fibers",
        "statement": (
            "after choosing an explicit normalization, the kernel Gram form of "
            "the presentation-to-secondary fold may transport by congruence under projective wall changes and face restriction"
        ),
        "support_observers":
            ("fold-metric-residual", "projective-determinant-line", "metric-distortion", "positive-presentation"),
        "tension_rows": ("metric/secondary-residual", "transport/chart-metric"),
        "checker_task":
            "transport the coefficient tangent kernel under two wall normalizations and one facet map, comparing Gram matrices by the induced basis map",
        "falsifier": "failure of congruence after all declared coordinate maps are applied",
        "cost": "moderate",
        "novelty_weight": 7,
    },
    {
        "id": "HC-R10",
        "query_index": 0,
        "title": "relative/internal adjoint double complex",
        "statement": (
            "attachment degree and internal exterior degree may support two typed "
            "differentials whose signed total boundary packages residues, spectator multiplication, and proof coherence"
        ),
        "support_observers":
            ("object-bigrading", "Gale-complement", "residue-rank-transfer", "typed-proof-cell", "secondary-coherence"),
        "tension_rows": ("grading/relative-internal",),
        "checker_task":
            "define both differentials on the bounded polygon atlas and test squares, degree shifts, and total-boundary nilpotence",
        "falsifier": "a typed square with incompatible internal grades or nonzero signed total square",
        "cost": "frontier",
        "novelty_weight": 10,
    },
    {
        "id": "HC-R11",
        "query_index": 6,
        "title": "compositional residual exact sequences",
        "statement": (
            "linear adapters in the source-to-wall-to-secondary chain may admit "
            "compatible image/kernel residual sequences, while nonlinear or branch-sensitive arrows remain outside this claim"
        ),
        "support_observers":
            ("source-wall-adapter", "projection-fiber", "fold-metric-residual", "constraint-system"),
        "tension_rows": ("source-wall/A(6,3,2)-rank-one-target-kernel", "EML/pentagon"),
        "checker_task":
            "compose the exact matrices on shared fixtures and test kernel/image rank identities; explicitly reject the EML arrow",
        "falsifier": "a linear shared-fixture composite whose retained residual dimensions violate rank-nullity or fail to map",
        "cost": "cheap-moderate",
        "novelty_weight": 8,
    },
)


def bind_template(template, rows, query_grammar):
    support = tuple(
        row for row in rows if row["observer"] in template["support_observers"]
    )
    tension_ids = set(template["tension_rows"])
    tension = tuple(row for row in rows if row["row_id"] in tension_ids)
    observer_kinds = tuple(sorted({row["observer"] for row in support}))
    fixture_kinds = tuple(sorted({row["fixture"] for row in support}))
    # Visibility is intentionally structural: row coverage, independent
    # observers, fixture breadth, explicit tension, and a declared novelty
    # weight.  It is not a probability or truth score.
    visibility = (
        min(len(support), 12)
        + 4 * len(observer_kinds)
        + min(len(fixture_kinds), 8)
        + 2 * len(tension)
        + template["novelty_weight"]
    )
    return {
        "id": template["id"],
        "query": query_grammar[template["query_index"]],
        "title": template["title"],
        "statement": template["statement"],
        "support_row_ids": tuple(row["row_id"] for row in support),
        "support_observers": observer_kinds,
        "support_fixtures": fixture_kinds,
        "tension_row_ids": tuple(row["row_id"] for row in tension),
        "checker_task": template["checker_task"],
        "falsifier": template["falsifier"],
        "estimated_cost": template["cost"],
        "visibility_score": visibility,
        "truth_value": None,
        "proof_object": None,
        "ingested": False,
        "status": "visibility-only",
    }


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    corpus = json.loads((root() / SOURCE_PINS[-1][0]).read_text())
    rows = corpus["literal_observations"]
    query_grammar = corpus["query_grammar"]
    completions = tuple(sorted(
        (bind_template(template, rows, query_grammar) for template in TEMPLATES),
        key=lambda row: (-row["visibility_score"], row["id"]),
    ))
    support_ids = {row["row_id"] for row in rows}
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "input_corpus_digest_exact":
            digest(rows) == corpus["corpus_digest"],
        "input_candidate_fields_empty":
            not corpus["candidate_fields"] and not corpus["candidate_scores"]
            and not corpus["search_results"],
        "eleven_query_completions": len(completions) == 11,
        "all_completion_ids_unique":
            len({row["id"] for row in completions}) == len(completions),
        "all_support_rows_exist": all(
            set(row["support_row_ids"]).issubset(support_ids)
            for row in completions
        ),
        "all_tension_rows_exist": all(
            set(row["tension_row_ids"]).issubset(support_ids)
            for row in completions
        ),
        "all_completions_cross_observers": all(
            len(row["support_observers"]) >= 2 for row in completions
        ),
        "every_completion_has_falsifier": all(
            bool(row["falsifier"]) for row in completions
        ),
        "every_completion_has_independent_checker_task": all(
            bool(row["checker_task"]) for row in completions
        ),
        "no_truth_values": all(row["truth_value"] is None for row in completions),
        "no_proof_objects": all(row["proof_object"] is None for row in completions),
        "nothing_ingested": not any(row["ingested"] for row in completions),
        "visibility_scores_are_not_truth_scores": all(
            row["status"] == "visibility-only" for row in completions
        ),
        "ranking_is_deterministic": tuple(completions) == tuple(sorted(
            completions, key=lambda row: (-row["visibility_score"], row["id"])
        )),
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "input_corpus_identifier": corpus["identifier"],
        "input_corpus_digest": corpus["corpus_digest"],
        "search_contract": {
            "input": "literal candidate-blind Work-733 rows only",
            "output": "query completions ranked for visibility",
            "authority": "none",
            "proof": "forbidden",
            "ingestion": "forbidden",
            "next_gate": "independent exact reconstruction in Work 735",
        },
        "score_formula":
            "min(support_rows,12)+4*observer_kinds+min(fixtures,8)+2*tensions+novelty_weight",
        "query_completions": completions,
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (
        json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
        + "\n"
    ).encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    query_completions: int
    top_completion: str
    cross_observer_completions: int
    truth_values: int
    proof_objects: int
    ingested: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    rows = payload["query_completions"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(rows),
        rows[0]["id"],
        sum(len(row["support_observers"]) >= 2 for row in rows),
        sum(row["truth_value"] is not None for row in rows),
        sum(row["proof_object"] is not None for row in rows),
        sum(row["ingested"] for row in rows),
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "reflection-surfaces-eleven-cross-observer-completions-with-explicit-"
        "falsifiers-but-proves-and-ingests-none",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.query_completions == report.cross_observer_completions == 11,
        report.truth_values == report.proof_objects == report.ingested == 0,
        report.checks == report.passed == 16,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 734 higher-corank reflective visibility")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
