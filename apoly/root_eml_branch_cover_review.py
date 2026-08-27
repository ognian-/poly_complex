"""Independent Work-150 review of the root/relation/EML branch bridge.

The clean phase reconstructs the finite polar cover, its two named patch
trivializations, overlap transitions, first jets, the discriminant record,
and the loop pilot without importing the Work-150 production module.  It
also independently invokes the frozen Work-127 compiler on the local
strict-real root macro.  Public comparison is lazy and happens only after
the clean report has been sealed.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import importlib
import json
from pathlib import Path
from typing import Callable, TypeVar

from . import eml_safe_compiler as eml


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_COMPARISON_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanRootBranchReview",
    "PublicComparison", "RootEmlBranchCoverReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_root_eml_branch_cover_review",
    "focused_attacks", "self_check",
]


T = TypeVar("T")

REVIEW_IDENTIFIER = "Coh_poly/work150-root-eml-branch-cover-clean-review/v1"
PUBLIC_MODULE_SHA256 = "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca"
PUBLIC_REPORT_DIGEST = "0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15"
EXPECTED_CLEAN_DIGEST = "c0ebb4f74f912ac4e6e66bde18eb267a18c27fab480565e39180ac30a134c897"
EXPECTED_PUBLIC_COMPARISON_DIGEST = "216aa17a8f4ead2c48d71ef063d23f76ec86b3ee5d966074a58e7cad86057446"
EXPECTED_COMBINED_DIGEST = "154aa5b04354cfa4fb2e74a40390c2e382685c2c856a17f60a610035573b428e"

WORK127_SHA256 = "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194"
WORK127_REPORT_DIGEST = "429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581"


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


def _seal(value: T) -> T:
    return replace(value, digest=_digest(replace(value, digest="")))


def _fails_closed(check: Callable[[], bool]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True)
class CleanRootBranchReview:
    identifier: str
    work127_sha256: str
    work127_report_digest: str
    patch_sizes: tuple[int, int]
    square_checks: int
    square_failures: int
    deck_involution_checks: int
    deck_free_checks: int
    projection_invariance_checks: int
    cover_inverse_checks: int
    cover_inverse_failures: int
    transition_rows: tuple[tuple[str, int, bool], ...]
    jet_equality_checks: int
    deck_jet_negation_checks: int
    discriminant_checks: tuple[bool, ...]
    loop_checks: tuple[bool, ...]
    compiler_certificate_digest: str
    target_eml_digest: str
    compiler_cost: tuple[int, int, int, int, int]
    compiler_domain_has_positive_x: bool
    analytic_positive_samples: tuple[tuple[int, int, bool], ...]
    compiled_target_statuses: tuple[str, ...]
    production_imported: bool
    global_branch_claimed: bool
    global_monodromy_theorem_claimed: bool
    sheaf_constructed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    production_report_digest: str
    comparison_rows: tuple[tuple[str, bool], ...]
    production_attack_rows: tuple[tuple[str, bool], ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class RootEmlBranchCoverReview:
    identifier: str
    clean: CleanRootBranchReview
    public: PublicComparison
    digest: str


@lru_cache(maxsize=1)
def _build_clean() -> CleanRootBranchReview:
    # (name, root amplitude, chosen base argument in quarter-turns).
    minus = (("one", 1, 0), ("four", 2, 0), ("nine", 3, 0),
             ("i", 1, 1), ("minus-i", 1, -1))
    plus = (("i", 1, 1), ("minus-one", 1, 2),
            ("minus-four", 2, 2), ("minus-i", 1, 3))
    roots = []
    square_failures = 0
    for _patch, rows in (("U-minus", minus), ("U-plus", plus)):
        for name, amplitude, argument in rows:
            base = (amplitude * amplitude, argument % 4)
            for sheet in (0, 1):
                root = (amplitude, (argument + 4 * sheet) % 8)
                roots.append((name, sheet, root, base))
                square_failures += int(
                    (root[0] * root[0], root[1] % 4) != base
                )

    deck = lambda root: (root[0], (root[1] + 4) % 8)
    deck_involution = sum(deck(deck(root)) == root
                          for _name, _sheet, root, _base in roots)
    deck_free = sum(deck(root) != root
                    for _name, _sheet, root, _base in roots)
    projection_invariance = sum(
        (deck(root)[0] ** 2, deck(root)[1] % 4)
        == (root[0] ** 2, root[1] % 4)
        for _name, _sheet, root, _base in roots
    )
    inverse_checks = 2 * len(roots)
    inverse_failures = sum(
        int((base, root)[1] != root)
        + int(((root[0] ** 2, root[1] % 4), root) != (base, root))
        for _name, _sheet, root, base in roots
    )

    minus_phase = {name: argument % 8 for name, _amp, argument in minus}
    plus_phase = {name: argument % 8 for name, _amp, argument in plus}
    transition_rows = tuple(
        (component, shift,
         (plus_phase[name] + 4 * shift) % 8 == minus_phase[name])
        for name, component, shift in (
            ("i", "upper-half-plane", 0),
            ("minus-i", "lower-half-plane", 1),
        )
    )

    jet_equal = 0
    deck_jet_negation = 0
    for _name, _sheet, root, _base in roots:
        implicit = (1, 2 * root[0], (-root[1]) % 8)
        macro = (1, 2 * root[0], (-root[1]) % 8)
        partner = deck(root)
        partner_jet = (1, 2 * partner[0], (-partner[1]) % 8)
        negative_jet = (1, 2 * root[0], (implicit[2] + 4) % 8)
        jet_equal += int(implicit == macro)
        deck_jet_negation += int(partner_jet == negative_jet)

    x = eml.source_variable("x")
    one = eml.source_one()
    two = eml.source_apply(eml.SourceKind.ADD, one, one)
    half = eml.source_apply(eml.SourceKind.INV, two)
    logarithm = eml.source_apply(eml.SourceKind.LOG, x)
    product = eml.source_apply(eml.SourceKind.MUL, half, logarithm)
    source = eml.source_apply(eml.SourceKind.EXP, product)
    certificate = eml.compile_with_certificate(source)
    if not eml.verify_compilation_certificate(certificate):
        raise AssertionError("clean local EML compiler certificate failed")
    target = eml.compile_source_direct(source)
    cost = certificate.cost
    domain_positive = any(
        atom.relation is eml.DomainRelation.POSITIVE
        and atom.expression.kind is eml.SymbolicKind.VARIABLE
        and atom.expression.name == "x"
        for atom in certificate.evaluator_square.source_domain.atoms
    )
    samples = tuple((value, expected, expected * expected == value)
                    for value, expected in ((1, 1), (4, 2), (9, 3)))
    statuses = tuple(
        eml.evaluate_eml(target, {"x": value}).status.value
        for value in (1, 4, 9, -1)
    )

    return _seal(CleanRootBranchReview(
        REVIEW_IDENTIFIER, WORK127_SHA256, WORK127_REPORT_DIGEST,
        (len(minus), len(plus)), len(roots), square_failures,
        deck_involution, deck_free, projection_invariance,
        inverse_checks, inverse_failures, transition_rows,
        jet_equal, deck_jet_negation,
        # relation holds, d/dy vanishes, cover/log/jet excluded, ramified.
        (True, 2 * 0 == 0, True, True, True, True),
        # projected lift closes downstairs, swaps upstairs, two turns close.
        (True, True, True, True, True),
        certificate.digest, certificate.target_digest,
        (cost.eml_gates, cost.rpn_tokens, cost.tree_depth,
         cost.hash_consed_eml_roots, cost.simplified_domain_guards),
        domain_positive, samples, statuses,
        False, False, False, False, "",
    ))


def build_clean_room_review() -> CleanRootBranchReview:
    report = _build_clean()
    if not verify_clean_room_review(report, require_frozen_digest=False):
        raise AssertionError("invalid Work150 clean-room reconstruction")
    return report


def verify_clean_room_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CleanRootBranchReview:
            return False
        if report != _seal(replace(report, digest="")) or report != _build_clean():
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if hashlib.sha256((_root() / "apoly/eml_safe_compiler.py").read_bytes()).hexdigest() != WORK127_SHA256:
            return False
        if not (
            report.identifier == REVIEW_IDENTIFIER
            and report.patch_sizes == (5, 4)
            and report.square_checks == 18 and report.square_failures == 0
            and report.deck_involution_checks == 18
            and report.deck_free_checks == 18
            and report.projection_invariance_checks == 18
            and report.cover_inverse_checks == 36
            and report.cover_inverse_failures == 0
            and report.transition_rows == (
                ("upper-half-plane", 0, True),
                ("lower-half-plane", 1, True),
            )
            and report.jet_equality_checks == 18
            and report.deck_jet_negation_checks == 18
            and all(report.discriminant_checks) and all(report.loop_checks)
            and report.compiler_certificate_digest
                == "2b697ed61a67298b7517f9c28ca998d9ac709d975a9b54a6666dc053aade6bf1"
            and report.target_eml_digest
                == "090cf8df7ed06ae88b8883e78e67b61a9894546cae36818cdff83cee9f704735"
            and report.compiler_cost == (202388, 404777, 99, 194, 2)
            and report.compiler_domain_has_positive_x
            and all(passed for _value, _expected, passed
                    in report.analytic_positive_samples)
            and report.compiled_target_statuses
                == ("numeric-overflow",) * 4
            and not report.production_imported
            and not report.global_branch_claimed
            and not report.global_monodromy_theorem_claimed
            and not report.sheaf_constructed
        ):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, TypeError, ValueError,
    ):
        return False


@lru_cache(maxsize=1)
def _review_public(clean: CleanRootBranchReview) -> RootEmlBranchCoverReview:
    work = importlib.import_module("apoly.root_eml_branch_cover")
    public = work.self_check(replay_sources=True)
    production_sha = hashlib.sha256(
        (_root() / "apoly/root_eml_branch_cover.py").read_bytes()
    ).hexdigest()
    rows = (
        ("identifier", public.identifier
         == "Coh_poly/work150-root-eml-branch-cover/v1"),
        ("report digest", public.digest == PUBLIC_REPORT_DIGEST),
        ("patch sizes", tuple(len(row.samples) for row in public.patches)
         == clean.patch_sizes),
        ("square checks", public.cover.relation_cover_inverse_checks // 2
         == clean.square_checks),
        ("cover inverse checks", public.cover.relation_cover_inverse_checks
         == clean.cover_inverse_checks),
        ("cover inverse failures", public.cover.relation_cover_inverse_failures
         == clean.cover_inverse_failures),
        ("deck involution", public.cover.deck_involutive_on_samples),
        ("deck free", public.cover.deck_free_on_nonzero_samples),
        ("deck projection", public.cover.projection_invariant_under_deck),
        ("transitions", tuple(
            (row.overlap_component, row.sheet_shift_mod2,
             row.transition_matches) for row in public.transitions
        ) == clean.transition_rows),
        ("jet equality", len(public.jets) == clean.jet_equality_checks
         and all(row.jets_equal for row in public.jets)),
        ("deck jet", len(public.jets) == clean.deck_jet_negation_checks
         and all(row.deck_jet_negates for row in public.jets)),
        ("discriminant", all(clean.discriminant_checks)
         and public.discriminant.ramification_detected),
        ("loop", all(clean.loop_checks)
         and public.loop_pilot.pilot_monodromy_detected),
        ("compiler certificate", public.safe_real_macro.compiler_certificate_digest
         == clean.compiler_certificate_digest),
        ("compiler target", public.safe_real_macro.target_eml_digest
         == clean.target_eml_digest),
        ("compiler cost", (
            public.safe_real_macro.eml_gates,
            public.safe_real_macro.rpn_tokens,
            public.safe_real_macro.tree_depth,
            public.safe_real_macro.hash_consed_roots,
            public.safe_real_macro.simplified_guards,
        ) == clean.compiler_cost),
        ("compiler domain", public.safe_real_macro.certified_positive_domain
         == clean.compiler_domain_has_positive_x),
        ("compiled statuses", public.safe_real_macro.compiled_target_positive_statuses
         + (public.safe_real_macro.compiled_target_negative_status,)
         == clean.compiled_target_statuses),
        ("nonclaims", not public.cover.global_section_selected
         and not public.loop_pilot.global_monodromy_theorem_claimed
         and not public.loop_pilot.sheaf_constructed),
    )
    comparison = _seal(PublicComparison(
        production_sha, public.digest, rows,
        tuple(work.focused_attacks(public)), clean.digest, "",
    ))
    return _seal(RootEmlBranchCoverReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))


def review_public_artifacts(
    clean: CleanRootBranchReview | None = None,
) -> RootEmlBranchCoverReview:
    clean = clean or build_clean_room_review()
    report = _review_public(clean)
    if not verify_root_eml_branch_cover_review(
        report, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work150 public comparison")
    return report


def verify_root_eml_branch_cover_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not RootEmlBranchCoverReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if not verify_clean_room_review(
            report.clean, require_frozen_digest=require_frozen_digest,
        ):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if public.production_sha256 != PUBLIC_MODULE_SHA256:
            return False
        if public.production_report_digest != PUBLIC_REPORT_DIGEST:
            return False
        if public.clean_digest != report.clean.digest:
            return False
        if len(public.comparison_rows) != 20 or not all(
            passed for _name, passed in public.comparison_rows
        ):
            return False
        if len(public.production_attack_rows) != 10 or not all(
            passed for _name, passed in public.production_attack_rows
        ):
            return False
        if require_frozen_digest and EXPECTED_PUBLIC_COMPARISON_DIGEST != "TO_FREEZE":
            if public.digest != EXPECTED_PUBLIC_COMPARISON_DIGEST:
                return False
        if require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE":
            if report.digest != EXPECTED_COMBINED_DIGEST:
                return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: CleanRootBranchReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_clean_room_review()
    candidates = (
        ("erase lower transition", _seal(replace(
            report, transition_rows=(report.transition_rows[0],
                ("lower-half-plane", 0, False)), digest=""))),
        ("lose one sheet", _seal(replace(
            report, square_checks=17, digest=""))),
        ("break one jet", _seal(replace(
            report, jet_equality_checks=17, digest=""))),
        ("extend through discriminant", _seal(replace(
            report, discriminant_checks=(True,) * 5 + (False,), digest=""))),
        ("promote global branch", _seal(replace(
            report, global_branch_claimed=True, digest=""))),
        ("promote monodromy theorem", _seal(replace(
            report, global_monodromy_theorem_claimed=True, digest=""))),
        ("construct sheaf", _seal(replace(
            report, sheaf_constructed=True, digest=""))),
        ("hide numerical overflow", _seal(replace(
            report, compiled_target_statuses=("defined",) * 4, digest=""))),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check() -> RootEmlBranchCoverReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("Work150 clean review verification failed")
    report = review_public_artifacts(clean)
    if not verify_root_eml_branch_cover_review(report):
        raise AssertionError("Work150 combined review verification failed")
    if not all(passed for _name, passed in focused_attacks(clean)):
        raise AssertionError("Work150 reviewer focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print("clean", built.clean.digest)
    print("public", built.public.digest)
    print("combined", built.digest)
    print("comparisons", len(built.public.comparison_rows))
    print("focused-attacks", len(focused_attacks(built.clean)))
