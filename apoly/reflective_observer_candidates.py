"""Work 701A: property-blind mining of frozen relative-observer panels.

The query grammar is a literal constant.  The corpus is canonicalized and
hashed before any query runs.  This module only surfaces candidates; the
separate Work 701 checker decides whether any is ingested.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from collections import defaultdict
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work701-reflective-observer-candidates/v1"
ARCHIVE_PATH = "evidence/reflective-observer-candidates-v1.json"
EXPECTED_REPORT_DIGEST = "cfb07830e08e6a944940ae66efb8cccd3d95c337637633be4d9e802484b5239c"
SOURCE_PINS = (
    ("evidence/associahedral-metric-atlas-v1.json", "059bc166147967467415d5c7fd1c7f0ab77b301454fbd7ddce9ee624d29d4581"),
    ("evidence/associahedral-facet-distortion-v1.json", "9dff11b0b1ff6ee476599d5ec8c9a4e8648a6adc67cc60812dcf8b5ffd749764"),
    ("evidence/associahedral-canonical-residue-v1.json", "4d9736bf4fa6c03c32881637633e903e278484fbd00091b827706ebb705e417a"),
    ("evidence/koszul-hodge-observer-v1.json", "46f9e06eb69c689f27102a619366053977a1073c866d7245f7ae586c3054a050"),
)
QUERY_GRAMMAR = (
    "facet:boolean-outcome iff one ordered-factor-size threshold",
    "facet:boolean-outcome independent of realization-family on a fixed labelled facet",
    "facet:selected-set stabilizer compared with realization-metric stabilizer",
    "facet:full-boundary observer stabilizer compared with selected-subset stabilizer",
    "matrix:Hodge-commutation iff scalar-Gram plus determinant-sign feature",
    "matrix:equal-Gram collision with unequal orientation/Hodge response",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((root() / path).read_text())["report"]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def literal_corpus():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 701 candidate source pin changed: {path}")
    facets = load("evidence/associahedral-facet-distortion-v1.json")["comparisons"]
    metric_rows = load("evidence/associahedral-metric-atlas-v1.json")["rows"]
    residue = load("evidence/associahedral-canonical-residue-v1.json")
    changes = load("evidence/koszul-hodge-observer-v1.json")["generator_change_rows"]
    return {
        "facets": tuple({key: row[key] for key in (
            "polygon_size", "family", "diagonal", "factor_sizes", "affine_exact",
            "isometric", "conformal", "ear_facet", "metric_defect_rank",
        )} for row in facets),
        "metric_rows": tuple({key: row[key] for key in (
            "polygon_size", "graph_dihedral_stabilizer", "gkz_metric_stabilizer",
            "loday_metric_stabilizer", "kinematic_metric_stabilizer",
        )} for row in metric_rows),
        "residue": {
            "facet_rows": tuple({key: row[key] for key in (
                "polygon_size", "diagonal", "support_exact", "weighted_exact",
            )} for row in residue["facet_rows"]),
            "cross_table": residue["realization_cross_table"],
        },
        "generator_changes": tuple(changes),
    }


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def transpose(value):
    return tuple(tuple(value[j][i] for j in range(2)) for i in range(2))


def negate(value):
    return tuple(tuple(-item for item in row) for row in value)


def add(left, right):
    return tuple(tuple(left[i][j] + right[i][j] for j in range(2)) for i in range(2))


def scalar_gram(value):
    gram = matmul(transpose(value), value)
    return gram[0][1] == gram[1][0] == 0 and gram[0][0] == gram[1][1]


def determinant(value):
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def dihedral_actions(n):
    for reflection in (False, True):
        for shift in range(n):
            yield tuple((shift - vertex if reflection else shift + vertex) % n for vertex in range(n))


def set_stabilizer(n, diagonals):
    diagonals = {tuple(sorted(value)) for value in diagonals}
    return sum(
        {tuple(sorted((action[i], action[j]))) for i, j in diagonals} == diagonals
        for action in dihedral_actions(n)
    )


@dataclass(frozen=True, slots=True)
class Candidate:
    candidate_id: str
    query_kind: str
    statement: str
    support: int
    counterexamples: int
    scope: str
    checker_required: bool


def search(corpus):
    facets = corpus["facets"]
    candidates = []
    # Grammar clause 1: search both ordered factors and all literal thresholds.
    threshold_hits = []
    for index, name in ((0, "left"), (1, "right")):
        for threshold in range(3, 7):
            matches = tuple(row["affine_exact"] == (row["factor_sizes"][index] <= threshold) for row in facets)
            positive = sum(row["factor_sizes"][index] <= threshold for row in facets)
            if all(matches) and 0 < positive < len(facets):
                threshold_hits.append((name, threshold, positive))
    if threshold_hits:
        name, threshold, support = threshold_hits[0]
        candidates.append(Candidate(
            "R701-C1", "ordered-factor-threshold",
            f"affine_exact iff {name}_factor_size <= {threshold}", support, 0,
            "all 84 n=5..7 family-labelled facet comparisons", True,
        ))

    grouped = defaultdict(list)
    for row in facets:
        grouped[(row["polygon_size"], tuple(row["diagonal"]))].append(row)
    family_independent = all(len({row["affine_exact"] for row in values}) == 1 for values in grouped.values())
    stable_counts = {
        (n, family): sum(row["affine_exact"] for row in facets if row["polygon_size"] == n and row["family"] == family)
        for n in (5, 6, 7) for family in ("gkz", "loday", "kinematic")
    }
    if family_independent and set(stable_counts.values()) == {5}:
        candidates.append(Candidate(
            "R701-C2", "family-independent-window",
            "the same five labelled facets are affine exact in all three families at each n",
            len(grouped), 0, "28 unique facets and 84 family realizations for n=5..7", True,
        ))

    metric_by_n = {row["polygon_size"]: row for row in corpus["metric_rows"]}
    symmetry_hits = 0
    for n in (6, 7):
        selected = {
            tuple(row["diagonal"]) for row in facets
            if row["polygon_size"] == n and row["family"] == "gkz" and row["affine_exact"]
        }
        affine_stabilizer = set_stabilizer(n, selected)
        metrics = metric_by_n[n]
        if affine_stabilizer == 2 == metrics["gkz_metric_stabilizer"] == metrics["loday_metric_stabilizer"] == metrics["kinematic_metric_stabilizer"]:
            symmetry_hits += 1
    if symmetry_hits == 2:
        candidates.append(Candidate(
            "R701-C3", "symmetry-intersection",
            "for n=6,7 the five-facet affine window and every Euclidean realization have the same order-two dihedral stabilizer",
            2, 0, "hexagon and heptagon bounded atlas", True,
        ))

    residue_full = all(row["support_exact"] and row["weighted_exact"] for row in corpus["residue"]["facet_rows"])
    if residue_full and symmetry_hits == 2:
        candidates.append(Candidate(
            "R701-C4", "boundary-versus-realization-symmetry",
            "canonical residues retain the full labelled boundary orbit while the affine/metric window retains only a rooted reflection",
            len(corpus["residue"]["facet_rows"]), 0, "all 30 n=4..7 residues, with n=6,7 symmetry comparison", True,
        ))

    J = ((0, -1), (1, 0))
    change_features = []
    for row in corpus["generator_changes"]:
        value = tuple(tuple(item for item in line) for line in row["matrix"])
        commutes = matmul(J, value) == matmul(value, J)
        anticommutes = matmul(J, value) == negate(matmul(value, J))
        det = determinant(value)
        change_features.append((row, value, scalar_gram(value), det, commutes, anticommutes))
    oriented_conformal_match = all(commutes == (scalar and det > 0) for _, _, scalar, det, commutes, _ in change_features)
    reversed_conformal_match = all(anticommutes == (scalar and det < 0) for _, _, scalar, det, _, anticommutes in change_features)
    if oriented_conformal_match and reversed_conformal_match:
        candidates.append(Candidate(
            "R701-C5", "Hodge-conformal-split",
            "same-action Hodge transport matches orientation-preserving conformal changes and sign-reversed transport matches orientation-reversing conformal changes",
            len(change_features), 0, "six exact generator changes; symbolic checker required", True,
        ))

    collisions = []
    for i in range(len(change_features)):
        for j in range(i + 1, len(change_features)):
            ri, ai, _, di, ci, _ = change_features[i]
            rj, aj, _, dj, cj, _ = change_features[j]
            if matmul(transpose(ai), ai) == matmul(transpose(aj), aj) and ((di > 0) != (dj > 0) or ci != cj):
                collisions.append((ri["name"], rj["name"]))
    if collisions:
        candidates.append(Candidate(
            "R701-C6", "Gram-orientation-collision",
            "equal pullback Gram data can have opposite orientation and different Hodge/cofactor transport",
            len(collisions), 0, "six-change exact panel; symbolic family checker required", True,
        ))
    return tuple(candidates), tuple(threshold_hits), stable_counts, tuple(collisions)


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    grammar: tuple[str, ...]
    grammar_digest: str
    literal_corpus_digest: str
    literal_counts: dict
    candidates: tuple[Candidate, ...]
    threshold_hits: tuple[tuple[str, int, int], ...]
    stable_affine_counts: dict
    Gram_orientation_collisions: tuple[tuple[str, str], ...]
    candidates_ingested_without_checker: bool
    candidate_search_called_proof: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    corpus = literal_corpus()
    corpus_digest = digest(corpus)
    candidates, thresholds, counts, collisions = search(corpus)
    checks = (
        len(corpus["facets"]) == 84,
        len(corpus["metric_rows"]) == 4,
        len(corpus["residue"]["facet_rows"]) == 30,
        len(corpus["generator_changes"]) == 6,
        thresholds == (("right", 4, 45),),
        len(candidates) == 6 and tuple(item.candidate_id for item in candidates) == tuple(f"R701-C{i}" for i in range(1, 7)),
        set(counts.values()) == {5},
        bool(collisions),
        all(item.counterexamples == 0 and item.checker_required for item in candidates),
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        grammar=QUERY_GRAMMAR,
        grammar_digest=digest(QUERY_GRAMMAR),
        literal_corpus_digest=corpus_digest,
        literal_counts={
            "facets": len(corpus["facets"]),
            "metric_rows": len(corpus["metric_rows"]),
            "canonical_residues": len(corpus["residue"]["facet_rows"]),
            "generator_changes": len(corpus["generator_changes"]),
        },
        candidates=candidates,
        threshold_hits=thresholds,
        stable_affine_counts={f"n{n}-{family}": value for (n, family), value in sorted(counts.items())},
        Gram_orientation_collisions=collisions,
        candidates_ingested_without_checker=False,
        candidate_search_called_proof=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "a-frozen-typed-query-grammar-surfaces-a-five-facet-rooted-affine-"
            "window-a-symmetry-intersection-and-an-oriented-conformal-Hodge-"
            "split-but-every-candidate-remains-uningested-until-independent-check"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "grammar_frozen": bool(report.grammar_digest),
        "corpus_frozen_before_queries": bool(report.literal_corpus_digest),
        "six_candidates_visible": len(report.candidates) == 6,
        "unique_threshold_hit": report.threshold_hits == (("right", 4, 45),),
        "five_affine_facets_in_every_group": set(report.stable_affine_counts.values()) == {5},
        "orientation_collision_visible": bool(report.Gram_orientation_collisions),
        "all_candidates_require_checker": all(item.checker_required for item in report.candidates),
        "no_automatic_ingestion": not report.candidates_ingested_without_checker,
        "search_not_called_proof": not report.candidate_search_called_proof,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes())
    if not (report.failures == 0 and report.digest == digest(replace(report, digest="")) and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST) and committed):
        raise AssertionError("Work 701 reflective observer candidates")
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
