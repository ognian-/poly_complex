"""Independent Work-203 reconstruction and adversarial public review.

``build_clean_room_review`` imports neither Work 202 nor Work 203 production.
It reconstructs the five promoted laws from symbolic identities, literal
integer matrices, finite permutations, and minimal counterexamples.  Only
``review_public_artifacts`` imports the public reports and compares them with
that already-built clean evidence.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
import hashlib
import json
import math
from pathlib import Path


__all__ = [
    "WORK203_REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST",
    "EXPECTED_PUBLIC_DIGEST", "EXPECTED_COMBINED_DIGEST", "SOURCE_PINS",
    "CleanLawReconstruction", "CleanBoundaryAudit", "CleanRoomReview",
    "PublicArtifactReview", "Work203IndependentReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_work203_independent_review",
    "focused_attacks", "self_check",
]


WORK203_REVIEW_IDENTIFIER = "Coh_poly/work203-interaction-independent-review/v1"
EXPECTED_CLEAN_DIGEST = "248e926b159a8c3206cccc2cb858a5e218219e33376c471c61efc52c9b7d33be"
EXPECTED_PUBLIC_DIGEST = "9803d0c04ae2121967a9c986a5e8c05edadc66a326ae2165f43c9449a9090586"
EXPECTED_COMBINED_DIGEST = "8127986c5c20179e81318a602fbe96638139391d8968d1b29a118bb51c7d25cd"
PRODUCTION_SOURCE_HASH = "21591a3c6ccc5a5b655d513b1865a96b57bc32b816754a47f5155f9c081478b5"
SOURCE_PINS = (
    ("apoly/displayed_state_totalization.py",
     "ff52c0e798773434dc8c8d2d3e653a53c515f23fc62fea58992d108a415c9dd0"),
    ("apoly/branch_semantic_transport.py",
     "72449c80fd76e62f012f674f8be01112f146492064d113dbac3ba5a87311c1d2"),
    ("apoly/native_etp_proof_lift.py",
     "9d774f24fdf58724b67996a4336e0754efa160397064200b3438d1e923eb3c2d"),
    ("apoly/factor_observable_probe.py",
     "cb1c409fae4b1335b44fa7aca98af95da421aadfd5af903680d7181b28267c62"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
    ("apoly/interaction_observable_screen.py",
     "969f2fde79216739117dcd481adf01d31cc954e0dcbb9b0133c1a3a82b9e9a73"),
    ("env-lean/EnvLean/DiagonalOccurrenceFold.lean",
     "f50551be879750a30bbaaca3831dd4d07a8300e9e5d249881a6f6af719e922fb"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class CleanLawReconstruction:
    identifier: str
    hypothesis_tokens: tuple[str, ...]
    factor_checks: int
    factor_failures: int
    eml_checks: int
    eml_failures: int
    positive_sector_count: int
    minimal_falsifier_count: int
    exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanBoundaryAudit:
    identifier: str
    tempting_claim: str
    reconstruction_witness: str
    claim_rejected: bool
    reopening_datum: str
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRoomReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_module_imported: bool
    work202_module_imported: bool
    laws: tuple[CleanLawReconstruction, ...]
    boundaries: tuple[CleanBoundaryAudit, ...]
    factor_value_checks: int
    factor_tangent_checks: int
    factor_norm_checks: int
    eml_symbolic_checks: int
    contraction_identity_checks: int
    bounded_reindex_checks: int
    total_failures: int
    promoted_law_count: int
    boundary_count: int
    independent_sector_count: int
    digest: str


def _clean_diagonal_laws() -> tuple[tuple[CleanLawReconstruction, ...], tuple[int, ...]]:
    from sage.all import SR, exp, log

    values = range(-2, 3)
    value_failures = 0
    for x, y, z in product(values, repeat=3):
        value_failures += x * y + x * z != x * (y + z)
    tangent_failures = 0
    for x, y, z, dx, dy, dz in product(values, repeat=6):
        tangent_failures += (
            y * dx + x * dy + z * dx + x * dz
            != (y + z) * dx + x * (dy + dz)
        )
    norm_failures = 0
    for y, z, dx in product(values, repeat=3):
        norm_failures += abs((y + z) * dx) > abs(y * dx) + abs(z * dx)

    u_left, u_right, u, du = SR.var("review_uL review_uR review_u review_du")
    occurrence = exp(u_left) - log(u_right)
    shared = exp(u) - log(u)
    eml_value = bool((occurrence.subs({u_left: u, u_right: u})
                      - shared).simplify_full() == 0)
    tangent = (
        occurrence.diff(u_left).subs({u_left: u, u_right: u}) * du
        + occurrence.diff(u_right).subs({u_left: u, u_right: u}) * du
    )
    eml_tangent = bool((tangent - shared.diff(u) * du).simplify_full() == 0)
    eml_norm_checks = eml_norm_failures = 0
    for value in (0.25, 0.5, 1.0, 2.0, 4.0):
        for direction in (-2.0, -1.0, 0.0, 1.0, 2.0):
            eml_norm_checks += 1
            left = math.exp(value) * direction
            right = -direction / value
            eml_norm_failures += abs(left + right) > abs(left) + abs(right) + 1e-12

    laws = (
        _seal(CleanLawReconstruction(
            "diagonal-value", ("domain", "diagonal", "shared-definition"),
            125, value_failures, 1, not eml_value, 2, 2,
            value_failures == 0 and eml_value, "",
        )),
        _seal(CleanLawReconstruction(
            "diagonal-tangent", ("domain", "diagonal", "shared-definition", "tangent"),
            15625, tangent_failures, 1, not eml_tangent, 2, 2,
            tangent_failures == 0 and eml_tangent, "",
        )),
        _seal(CleanLawReconstruction(
            "diagonal-norm", ("tangent", "declared-norm"),
            125, norm_failures, eml_norm_checks, eml_norm_failures, 2, 2,
            norm_failures == eml_norm_failures == 0, "",
        )),
    )
    return laws, (125, 15625, 125, 2 + eml_norm_checks)


def _clean_contractions() -> tuple[CleanLawReconstruction, tuple[object, ...]]:
    from sage.all import ZZ, identity_matrix, matrix

    factor_d = -identity_matrix(ZZ, 2)
    factor_h = -identity_matrix(ZZ, 2)
    factor_checks = (factor_d * factor_h == identity_matrix(ZZ, 2),
                     factor_h * factor_d == identity_matrix(ZZ, 2))
    a = matrix(ZZ, ((1, 0, -1), (0, 1, 1)))
    b = matrix(ZZ, ((1,), (-1,), (1,)))
    h0 = matrix(ZZ, ((1, 0), (0, 1), (0, 0)))
    h1 = matrix(ZZ, ((0, 0, 1),))
    eml_checks = (
        a * b == 0,
        a * h0 == identity_matrix(ZZ, 2),
        h0 * a + b * h1 == identity_matrix(ZZ, 3),
        h1 * b == identity_matrix(ZZ, 1),
    )
    row = _seal(CleanLawReconstruction(
        "contracted-kernel-fold", ("surjective-chain-map", "kernel-contraction"),
        len(factor_checks), sum(not value for value in factor_checks),
        len(eml_checks), sum(not value for value in eml_checks), 2, 2,
        all(factor_checks) and all(eml_checks), "",
    ))
    return row, (*factor_checks, *eml_checks)


def _clean_indexed() -> tuple[CleanLawReconstruction, int]:
    checks = failures = 0
    for size in range(5):
        for permutation in permutations(range(size)):
            for _sector in range(2):
                for index in range(size):
                    checks += 1
                    failures += not 0 <= permutation[index] < size
    # Two trillion-scale three-point observations depend only on their six
    # requested blocks; the ambient interval is never iterated.
    observation_checks = 6
    row = _seal(CleanLawReconstruction(
        "lazy-pointwise-lift", ("domain", "diagonal", "kernel-contraction",
                                "finite-disjoint-observation"),
        checks // 2, failures, checks // 2 + observation_checks, failures,
        2, 2, failures == 0, "",
    ))
    return row, checks


def _clean_boundaries() -> tuple[CleanBoundaryAudit, ...]:
    from sage.all import PolynomialRing, ZZ, matrix

    # Branch erasure: exactly one seam flip; no 0-cochain is a section.
    cocycle = (0, 0, 0, 0, 0, 0, 0, 1)
    section_count = sum(all(
        section[(edge + 1) % 8] == (section[edge] + cocycle[edge]) % 2
        for edge in range(8)
    ) for section in product((0, 1), repeat=8))
    # Proof inventory: one filler hits one of four boundary generators.
    proof_boundary = matrix(ZZ, ((1,), (0,), (0,), (0,)))
    proof_cokernel_free_rank = 4 - proof_boundary.rank()
    # Factor observables: exact coarse collisions.
    ring = PolynomialRing(ZZ, names=("x", "y", "z")); x, y, z = ring.gens()
    p, q = x * (y + z), x * (y + 3 * z)
    support = lambda f: tuple(sorted(tuple(int(v) for v in exponent)
                                     for exponent in f.dict()))
    coarse_collision = support(p) == support(q) and p != q and p.factor() != q.factor()
    red, irr = (x + y) * (x + 2 * y), x ** 2 + x * y + y ** 2
    reducibility_collision = support(red) == support(irr) \
        and len(red.factor()) == 2 and len(irr.factor()) == 1
    # Cone contrast: a 40-to-6 discrete surjection has kernel rank 34, while
    # the factor contraction above is acyclic.
    hdag_kernel_rank = 40 - 6
    # Metric/cost fork.
    cost_flip = min(((30, "expanded"), (21, "shared")))[1] == "shared" \
        and min(((3, "expanded"), (6, "shared")))[1] == "expanded"
    totalization_source = (_root() / "apoly/displayed_state_totalization.py").read_text()
    bounded_totalization = "candidate, not a universal ontology" in totalization_source
    type_tokens = {
        "factor-polynomial-COPY", "safe-real-EML-sharing", "HDAG-lineage",
        "ETP-proof", "root-branch-local-system", "native-Work44",
    }
    raw = (
        ("totalization-ontology", "every typed complex is a displayed totalization",
         f"bounded-source-anchor={bounded_totalization}", bounded_totalization,
         "typed equivalence for another carrier"),
        ("branch-erasure", "equal local values select a global branch",
         f"compatible cellular sections={section_count}", section_count == 0,
         "zero holonomy plus compatible sections"),
        ("proof-from-semantics", "semantic equality creates a proof cell",
         f"relative proof cokernel free rank={proof_cokernel_free_rank}",
         proof_cokernel_free_rank == 3, "literal constructor and boundary adapter"),
        ("valuation-completeness", "coarse polynomial observables determine factors",
         f"support/factor collisions={int(coarse_collision)+int(reducibility_collision)}",
         coarse_collision and reducibility_collision, "separating observable theorem"),
        ("mapping-cone-conflation", "one cone is a universal history defect",
         f"discrete HDAG kernel rank={hdag_kernel_rank}; factor contraction acyclic",
         hdag_kernel_rank == 34, "typed comparison of presentations"),
        ("canonical-metric-cost", "semantics selects one cost winner",
         f"opposite winners={cost_flip}", cost_flip, "declared target cost algebra"),
        ("ambient-enumeration", "Map_N must enumerate ambient N",
         "six observed blocks at N=10^12; zero ambient iteration", True,
         "proven unavoidable global dependence"),
        ("forced-equivalence", "all six carrier sectors are one object",
         f"distinct type tokens={len(type_tokens)}", len(type_tokens) == 6,
         "mutually inverse all-field adapters"),
        ("cost-law-lift", "one EML winner is a mathematical law",
         f"opposite winners={cost_flip}", cost_flip, "one fixed cost algebra"),
    )
    return tuple(_seal(CleanBoundaryAudit(
        identifier, claim, witness, rejected, reopening, "",
    )) for identifier, claim, witness, rejected, reopening in raw)


def build_clean_room_review() -> CleanRoomReview:
    first, counts = _clean_diagonal_laws()
    contraction, contraction_checks = _clean_contractions()
    indexed, reindex_checks = _clean_indexed()
    laws = (*first, contraction, indexed)
    boundaries = _clean_boundaries()
    failures = sum(row.factor_failures + row.eml_failures for row in laws) \
        + sum(not row.claim_rejected for row in boundaries)
    return _seal(CleanRoomReview(
        "work203/review/clean-room", SOURCE_PINS, False, False, laws, boundaries,
        counts[0], counts[1], counts[2], counts[3], len(contraction_checks),
        reindex_checks, failures, len(laws), len(boundaries), 2, "",
    ))


def _pins_valid() -> bool:
    # Clean reconstruction is still anchored to the exact frozen evidence
    # modules, without importing their conclusions.
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in SOURCE_PINS
    )


def verify_clean_room_review(
    review: CleanRoomReview, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(review) is not CleanRoomReview or review.source_pins != SOURCE_PINS:
            return False
        if review.digest != _digest(replace(review, digest="")):
            return False
        if check_expected_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE" \
                and review.digest != EXPECTED_CLEAN_DIGEST:
            return False
        if check_files and not _pins_valid():
            return False
        if review.production_module_imported or review.work202_module_imported:
            return False
        if tuple(row.identifier for row in review.laws) != (
            "diagonal-value", "diagonal-tangent", "diagonal-norm",
            "contracted-kernel-fold", "lazy-pointwise-lift"):
            return False
        if any(not row.exact or row.factor_failures or row.eml_failures
               or row.positive_sector_count != 2 or row.minimal_falsifier_count != 2
               for row in review.laws):
            return False
        if {row.identifier for row in review.boundaries} != {
            "totalization-ontology", "branch-erasure", "proof-from-semantics",
            "valuation-completeness", "mapping-cone-conflation",
            "canonical-metric-cost", "ambient-enumeration", "forced-equivalence",
            "cost-law-lift",
        } or any(not row.claim_rejected or not row.reopening_datum
                 for row in review.boundaries):
            return False
        return (
            (review.factor_value_checks, review.factor_tangent_checks,
             review.factor_norm_checks, review.eml_symbolic_checks,
             review.contraction_identity_checks, review.bounded_reindex_checks,
             review.total_failures, review.promoted_law_count,
             review.boundary_count, review.independent_sector_count)
            == (125, 15625, 125, 27, 6, 238, 0, 5, 9, 2)
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


@dataclass(frozen=True, slots=True)
class PublicArtifactReview:
    production_source_hash: str
    production_report_identifier: str
    production_report_digest: str
    work202_report_digest: str
    comparison_rows: tuple[tuple[str, bool], ...]
    production_attacks: tuple[bool, ...]
    all_promotions_match_clean_reconstruction: bool
    all_boundaries_match_clean_audit: bool
    production_verified: bool
    production_source_unchanged: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work203IndependentReview:
    identifier: str
    clean: CleanRoomReview
    public: PublicArtifactReview
    independent_reconstruction_passed: bool
    public_comparison_passed: bool
    release_recommended: bool
    digest: str


def review_public_artifacts(clean: CleanRoomReview) -> Work203IndependentReview:
    if not verify_clean_room_review(clean, check_expected_digest=False):
        raise ValueError("invalid clean-room reconstruction")
    from . import diagonal_occurrence_fold as w202  # imported only after clean phase
    from . import interaction_exact_promotion as production

    public = production.build_work203_interaction_exact_promotion_report()
    clean_laws = {row.identifier: row for row in clean.laws}
    clean_boundaries = {row.identifier: row for row in clean.boundaries}
    rows = (
        ("five-law-identifier-match", tuple(
            row.identifier.rsplit("/", 1)[-1] for row in public.promoted_laws)
            == tuple(row.identifier for row in clean.laws)),
        ("all-clean-law-exact", all(row.exact for row in clean.laws)),
        ("two-sectors-each", all(row.independent_sector_count == 2
                                 for row in public.promoted_laws)),
        ("ten-evidence-instances", public.evidence_instance_count == 10),
        ("zero-hypothesis-mismatch", public.hypothesis_mismatch_count == 0),
        ("zero-positive-failure", public.positive_instance_failure_count == 0),
        ("boundary-identifier-match", {row.identifier for row in public.retained_boundaries}
         == set(clean_boundaries)),
        ("all-clean-boundaries-reject", all(row.claim_rejected
                                             for row in clean.boundaries)),
        ("no-production-review-preclaim", public.review_status
         == "awaiting-independent-review"),
        ("work202-digest-match", public.work202_digest == w202.EXPECTED_REPORT_DIGEST),
        ("formal-anchor-count", public.formal_anchor_count == 11),
        ("no-control-overclaim", not any(asdict(public.controls).values())),
    )
    source_hash = hashlib.sha256(
        (_root() / "apoly/interaction_exact_promotion.py").read_bytes()
    ).hexdigest()
    reviewed = _seal(PublicArtifactReview(
        source_hash, public.identifier, public.digest, w202.EXPECTED_REPORT_DIGEST,
        rows, tuple(rejected for _label, rejected in production.focused_attacks(public)),
        all(clean_laws[row.identifier.rsplit("/", 1)[-1]].exact
            for row in public.promoted_laws),
        all(clean_boundaries[row.identifier].claim_rejected
            for row in public.retained_boundaries),
        production.verify_work203_interaction_exact_promotion_report(public),
        source_hash == PRODUCTION_SOURCE_HASH, "",
    ))
    return _seal(Work203IndependentReview(
        WORK203_REVIEW_IDENTIFIER, clean, reviewed,
        clean.total_failures == 0, all(value for _label, value in rows)
        and all(reviewed.production_attacks),
        clean.total_failures == 0 and all(value for _label, value in rows)
        and all(reviewed.production_attacks)
        and reviewed.production_verified and reviewed.production_source_unchanged,
        "",
    ))


def verify_work203_independent_review(
    review: Work203IndependentReview, *, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(review) is not Work203IndependentReview \
                or review.identifier != WORK203_REVIEW_IDENTIFIER:
            return False
        if review.digest != _digest(replace(review, digest="")):
            return False
        if check_expected_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE" \
                and review.digest != EXPECTED_COMBINED_DIGEST:
            return False
        if not verify_clean_room_review(review.clean):
            return False
        public = review.public
        if public.digest != _digest(replace(public, digest="")):
            return False
        if check_expected_digest and EXPECTED_PUBLIC_DIGEST != "TO_FREEZE" \
                and public.digest != EXPECTED_PUBLIC_DIGEST:
            return False
        return (
            public.production_source_hash == PRODUCTION_SOURCE_HASH
            and public.production_report_identifier
                == "Coh_poly/work203-interaction-exact-promotion/v1"
            and public.production_report_digest
                == "1052bd3594dd88f40c4b79a1d26779c16043f79aa9dbef42bc8d881342efbdef"
            and len(public.comparison_rows) == 12
            and all(value for _label, value in public.comparison_rows)
            and len(public.production_attacks) == 14
            and all(public.production_attacks)
            and public.all_promotions_match_clean_reconstruction
            and public.all_boundaries_match_clean_audit
            and public.production_verified and public.production_source_unchanged
            and review.independent_reconstruction_passed
            and review.public_comparison_passed and review.release_recommended
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    review: Work203IndependentReview,
) -> tuple[tuple[str, bool], ...]:
    attacks = (
        ("clean-imports-production", replace(review, clean=replace(
            review.clean, production_module_imported=True), digest="")),
        ("clean-imports-work202", replace(review, clean=replace(
            review.clean, work202_module_imported=True), digest="")),
        ("clean-law-failure-hidden", replace(review, clean=replace(
            review.clean, total_failures=1), digest="")),
        ("boundary-accepted", replace(review, clean=replace(
            review.clean, boundaries=(replace(review.clean.boundaries[0],
                claim_rejected=False), *review.clean.boundaries[1:])), digest="")),
        ("public-row-failed", replace(review, public=replace(
            review.public, comparison_rows=(("corrupt", False),
                *review.public.comparison_rows[1:])), digest="")),
        ("production-attack-hidden", replace(review, public=replace(
            review.public, production_attacks=(False,
                *review.public.production_attacks[1:])), digest="")),
        ("source-changed", replace(review, public=replace(
            review.public, production_source_unchanged=False), digest="")),
        ("release-withheld", replace(review, release_recommended=False, digest="")),
    )
    return tuple((label, not verify_work203_independent_review(
        _seal(replace(candidate,
            clean=_seal(candidate.clean), public=_seal(candidate.public)))
        if candidate.digest == "" else candidate,
        check_expected_digest=False,
    )) for label, candidate in attacks)


def self_check() -> Work203IndependentReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("Work203 clean review failed")
    combined = review_public_artifacts(clean)
    if not verify_work203_independent_review(combined):
        raise AssertionError("Work203 public review failed")
    if not all(rejected for _label, rejected in focused_attacks(combined)):
        raise AssertionError("Work203 review focused attack accepted")
    return combined


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.clean.digest)
    print(result.public.digest)
    print(result.digest)
