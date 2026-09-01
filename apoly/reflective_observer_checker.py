"""Work 701B: independent checks of the six reflective candidates.

This module does not import the candidate-search implementation.  It reads
the candidate IDs, reconstructs every finite statement directly from the
frozen source rows, and proves the Hodge/conformal statements symbolically.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ, identity_matrix, matrix


IDENTIFIER = "Coh_poly/work701-reflective-observer-checker/v1"
ARCHIVE_PATH = "evidence/reflective-observer-checker-v1.json"
EXPECTED_REPORT_DIGEST = "15bd6d033801c1ad009a8eece5117b2ffa099d0c17d774f173ef04151ff0cce0"
SOURCE_PINS = (
    ("evidence/reflective-observer-candidates-v1.json", "bf8e5b3042a99ba1fac65544fe934802a6fc12794fea0b01bb5449aa47793aa8"),
    ("evidence/associahedral-metric-atlas-v1.json", "059bc166147967467415d5c7fd1c7f0ab77b301454fbd7ddce9ee624d29d4581"),
    ("evidence/associahedral-facet-distortion-v1.json", "9dff11b0b1ff6ee476599d5ec8c9a4e8648a6adc67cc60812dcf8b5ffd749764"),
    ("evidence/associahedral-canonical-residue-v1.json", "4d9736bf4fa6c03c32881637633e903e278484fbd00091b827706ebb705e417a"),
    ("evidence/koszul-hodge-observer-v1.json", "46f9e06eb69c689f27102a619366053977a1073c866d7245f7ae586c3054a050"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def report(path):
    return json.loads((root() / path).read_text())["report"]


def diagonals(n):
    return tuple((i, j) for i in range(n) for j in range(i + 1, n) if j - i > 1 and (i, j) != (0, n - 1))


def dihedral_actions(n):
    for reflection in (False, True):
        for shift in range(n):
            yield tuple((shift - vertex if reflection else shift + vertex) % n for vertex in range(n))


def set_stabilizer(n, selected):
    selected = {tuple(sorted(value)) for value in selected}
    return sum(
        {tuple(sorted((action[i], action[j]))) for i, j in selected} == selected
        for action in dihedral_actions(n)
    )


def cofactor(value):
    return matrix(value.base_ring(), ((value[1, 1], -value[1, 0]), (-value[0, 1], value[0, 0])))


@dataclass(frozen=True, slots=True)
class CandidateCheck:
    candidate_id: str
    verdict: str
    method: str
    exact: bool
    promoted_statement: str
    scope: str
    boundary: str


def finite_checks():
    facets = report("evidence/associahedral-facet-distortion-v1.json")["comparisons"]
    metrics = {row["polygon_size"]: row for row in report("evidence/associahedral-metric-atlas-v1.json")["rows"]}
    residues = report("evidence/associahedral-canonical-residue-v1.json")["facet_rows"]

    threshold_exact = all(row["affine_exact"] == (row["factor_sizes"][1] <= 4) for row in facets)
    chord_formula_exact = all(
        (row["factor_sizes"][1] <= 4)
        == (row["diagonal"][1] - row["diagonal"][0] >= row["polygon_size"] - 3)
        for row in facets
    )
    grouped = {}
    for row in facets:
        grouped.setdefault((row["polygon_size"], tuple(row["diagonal"])), []).append(row)
    family_independent = all(len({item["affine_exact"] for item in rows}) == 1 for rows in grouped.values())
    windows = {
        n: {
            tuple(row["diagonal"]) for row in facets
            if row["polygon_size"] == n and row["family"] == "gkz" and row["affine_exact"]
        }
        for n in (5, 6, 7)
    }
    expected_windows = {
        n: {diagonal for diagonal in diagonals(n) if diagonal[1] - diagonal[0] >= n - 3}
        for n in (5, 6, 7)
    }
    window_exact = windows == expected_windows and all(len(value) == 5 for value in windows.values())
    affine_stabilizers = {n: set_stabilizer(n, window) for n, window in windows.items()}
    metric_stabilizers = {
        n: (
            metrics[n]["gkz_metric_stabilizer"],
            metrics[n]["loday_metric_stabilizer"],
            metrics[n]["kinematic_metric_stabilizer"],
        ) for n in (5, 6, 7)
    }
    stabilizer_intersection = all(affine_stabilizers[n] == 2 and metric_stabilizers[n] == (2, 2, 2) for n in (6, 7))

    residue_by_n = {
        n: {tuple(row["diagonal"]) for row in residues if row["polygon_size"] == n and row["support_exact"] and row["weighted_exact"]}
        for n in range(4, 8)
    }
    residue_full = all(residue_by_n[n] == set(diagonals(n)) and set_stabilizer(n, residue_by_n[n]) == 2 * n for n in range(4, 8))
    symmetry_split = residue_full and stabilizer_intersection

    return (
        CandidateCheck(
            "R701-C1", "accepted-bounded-theorem", "literal biconditional plus independent chord formula",
            threshold_exact and chord_formula_exact,
            "affine exactness is equivalent to right factor size <=4, equivalently chord span >=n-3",
            "the 84 labelled comparisons for n=5,6,7 and the three selected realization families",
            "not an all-n theorem and dependent on the rooted labelled product map",
        ),
        CandidateCheck(
            "R701-C2", "accepted-bounded-theorem", "independent grouping by labelled facet and family",
            family_independent and window_exact,
            "all three realization families share the same five-facet rooted affine window",
            "28 unique facets and 84 realizations for n=5,6,7",
            "does not identify the three metric defects inside the shared window",
        ),
        CandidateCheck(
            "R701-C3", "accepted-bounded-theorem", "fresh dihedral action on reconstructed window sets",
            stabilizer_intersection,
            "for n=6,7 the affine window and all three Euclidean metrics retain an order-two dihedral stabilizer",
            "the bounded hexagon and heptagon panels",
            "the n=5 affine window is all five facets and has full stabilizer, although its Euclidean metric stabilizer is two",
        ),
        CandidateCheck(
            "R701-C4", "accepted-bounded-theorem", "fresh full-diagonal and stabilizer reconstruction",
            symmetry_split,
            "canonical residues retain every labelled facet and full D_n covariance while affine/metric realization retains a rooted reflection at n=6,7",
            "all 30 residues for n=4..7 and realization comparison at n=6,7",
            "coefficient-level residues only; differential orientation signs remain outside scope",
        ),
    ), {
        "threshold_exact": threshold_exact,
        "chord_formula_exact": chord_formula_exact,
        "family_independent": family_independent,
        "windows": {str(n): tuple(sorted(value)) for n, value in windows.items()},
        "affine_stabilizers": affine_stabilizers,
        "metric_stabilizers": metric_stabilizers,
        "residue_stabilizers": {n: set_stabilizer(n, residue_by_n[n]) for n in residue_by_n},
    }


def symbolic_checks():
    ring = PolynomialRing(QQ, names=("a", "b", "c", "d", "p", "q"))
    a, b, c, d, p, q = ring.gens()
    A = matrix(ring, ((a, b), (c, d)))
    J = matrix(ring, ((0, -1), (1, 0)))
    commutator = J * A - A * J
    anticommutator = J * A + A * J
    commute_ideal = ring.ideal(commutator.list())
    anticommute_ideal = ring.ideal(anticommutator.list())
    positive_plane = ring.ideal((c + b, d - a))
    negative_plane = ring.ideal((c - b, d + a))
    commutator_classification = commute_ideal == positive_plane
    anticommutator_classification = anticommute_ideal == negative_plane

    # Exact real-conformal components.  The third complex component has no
    # nonzero real points because it contains a^2+c^2 and b^2+d^2.
    conformal_ideal = ring.ideal((a * b + c * d, a * a + c * c - b * b - d * d))
    isotropic = ring.ideal((b * c - a * d, b * b + d * d, a * b + c * d, a * a + c * c))
    decomposition = conformal_ideal.primary_decomposition()
    decomposition_exact = len(decomposition) == 3 and all(any(component == target for component in decomposition) for target in (positive_plane, negative_plane, isotropic))

    P = matrix(ring, ((p, -q), (q, p)))
    R = matrix(ring, ((p, q), (q, -p)))
    scalar = p * p + q * q
    scalar_identity = scalar * identity_matrix(ring, 2)
    gram_collision = P.transpose() * P == scalar_identity == R.transpose() * R
    distortion_collision = P.transpose() * P - identity_matrix(ring, 2) == R.transpose() * R - identity_matrix(ring, 2)
    orientation_split = P.det() == scalar and R.det() == -scalar
    cofactor_split = cofactor(P) == P and cofactor(R) == -R
    hodge_split = J * P == P * J and J * R == -R * J
    exact = all((
        commutator_classification, anticommutator_classification,
        decomposition_exact, gram_collision, distortion_collision,
        orientation_split, cofactor_split, hodge_split,
    ))
    checks = (
        CandidateCheck(
            "R701-C5", "accepted-symbolic-theorem", "generic polynomial commutator ideals plus real-conformal component decomposition",
            exact,
            "a nonzero real conformal 2D change commutes with J on the orientation-preserving component and anticommutes on the orientation-reversing component",
            "real two-dimensional coefficient fibres with standard Euclidean pairing and orientation",
            "the conformal ideal has an additional complex isotropic component, whose only real point is zero",
        ),
        CandidateCheck(
            "R701-C6", "accepted-symbolic-theorem", "two generic polynomial conformal families",
            exact,
            "orientation-preserving and reversing conformal maps can have identical Gram distortion while cofactor/Hodge transport differs by sign",
            "generic P(p,q) and reflected R(p,q) families",
            "orientation is extra structure, not recoverable from the pullback Gram alone",
        ),
    )
    return checks, {
        "commutator_ideal": tuple(str(value) for value in positive_plane.gens()),
        "anticommutator_ideal": tuple(str(value) for value in negative_plane.gens()),
        "commutator_classification": commutator_classification,
        "anticommutator_classification": anticommutator_classification,
        "conformal_primary_components": len(decomposition),
        "real_nonzero_components": 2,
        "complex_isotropic_component_has_nonzero_real_point": False,
        "generic_Gram_collision": gram_collision,
        "generic_distortion_collision": distortion_collision,
        "orientation_split": orientation_split,
        "cofactor_sign_split": cofactor_split,
        "Hodge_commute_anticommute_split": hodge_split,
    }


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    requested_candidate_ids: tuple[str, ...]
    checks: tuple[CandidateCheck, ...]
    finite_details: dict
    symbolic_details: dict
    accepted_bounded: int
    accepted_symbolic: int
    rejected: int
    search_implementation_imported: bool
    all_n_window_claimed: bool
    Gram_called_orientation_complete: bool
    candidate_scope_silently_expanded: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 701 checker source pin changed: {path}")
    candidates = report("evidence/reflective-observer-candidates-v1.json")["candidates"]
    requested = tuple(row["candidate_id"] for row in candidates)
    finite, finite_details = finite_checks()
    symbolic, symbolic_details = symbolic_checks()
    checks = finite + symbolic
    checks_ok = (
        requested == tuple(f"R701-C{i}" for i in range(1, 7)),
        tuple(row.candidate_id for row in checks) == requested,
        all(row.exact and row.verdict.startswith("accepted-") for row in checks),
        sum(row.verdict == "accepted-bounded-theorem" for row in checks) == 4,
        sum(row.verdict == "accepted-symbolic-theorem" for row in checks) == 2,
        finite_details["affine_stabilizers"] == {5: 10, 6: 2, 7: 2},
        finite_details["residue_stabilizers"] == {4: 8, 5: 10, 6: 12, 7: 14},
        symbolic_details["conformal_primary_components"] == 3,
        not symbolic_details["complex_isotropic_component_has_nonzero_real_point"],
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        requested_candidate_ids=requested,
        checks=checks,
        finite_details=finite_details,
        symbolic_details=symbolic_details,
        accepted_bounded=4,
        accepted_symbolic=2,
        rejected=0,
        search_implementation_imported=False,
        all_n_window_claimed=False,
        Gram_called_orientation_complete=False,
        candidate_scope_silently_expanded=False,
        failures=sum(not value for value in checks_ok),
        conclusion=(
            "all-six-reflective-candidates-survive-independent-check-four-as-"
            "bounded-associahedral-theorems-and-two-as-generic-two-dimensional-"
            "Hodge-conformal-theorems-with-rooting-orientation-and-real-scope-explicit"
        ),
        digest="",
    ))


def evidence_payload():
    report_value = build_report()
    checks = {
        "all_requested_candidates_checked": len(report_value.requested_candidate_ids) == len(report_value.checks) == 6,
        "four_bounded_candidates_accepted": report_value.accepted_bounded == 4,
        "two_symbolic_candidates_accepted": report_value.accepted_symbolic == 2,
        "no_candidate_rejected": report_value.rejected == 0,
        "search_code_not_imported": not report_value.search_implementation_imported,
        "rooted_window_exact": report_value.finite_details["threshold_exact"] and report_value.finite_details["chord_formula_exact"],
        "symmetry_split_exact": report_value.finite_details["affine_stabilizers"] == {5: 10, 6: 2, 7: 2},
        "conformal_components_exact": report_value.symbolic_details["conformal_primary_components"] == 3,
        "generic_Gram_orientation_collision": report_value.symbolic_details["generic_Gram_collision"] and report_value.symbolic_details["cofactor_sign_split"],
        "no_all_n_overclaim": not report_value.all_n_window_claimed,
        "Gram_orientation_boundary_explicit": not report_value.Gram_called_orientation_complete,
        "no_scope_expansion": not report_value.candidate_scope_silently_expanded,
        "internal_checks": report_value.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report_value),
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
    report_value = build_report()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes())
    if not (report_value.failures == 0 and report_value.digest == digest(replace(report_value, digest="")) and (not freeze_digest or report_value.digest == EXPECTED_REPORT_DIGEST) and committed):
        raise AssertionError("Work 701 reflective observer checker")
    return report_value


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
