"""Independent Work-154 review of the finite composed adapter atlas.

The clean phase rebuilds a small endpoint table directly from Works 149--153,
enumerates all primitive-arrow pairs, checks every direct witness and the
factor three-step path, and reconstructs the seven structural squares.  It
does not import :mod:`apoly.composed_adapter_atlas` until public comparison.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path
from typing import TypeVar

from . import colored_p4_tower as w149
from . import root_eml_branch_cover as w150
from . import factor_graph_adapter as w151
from . import coefficient_micro_adapter as w152
from . import branching_reconstruction as w153


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_COMPARISON_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanArrow", "CleanComposition",
    "CleanComposedAtlasReview", "PublicComparison", "ComposedAtlasReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_composed_adapter_atlas_review",
    "focused_attacks", "self_check",
]


T = TypeVar("T")

REVIEW_IDENTIFIER = "Coh_poly/work154-composed-adapter-atlas-clean-review/v1"
PUBLIC_MODULE_SHA256 = "51b332b6a194cf9933411538908c0e29cf496dceabfeb706e7ffda0d216db8eb"
PUBLIC_REPORT_DIGEST = "99db8cce85583467ce68a8791b61a68b8265c7219085448cad8273f9f6f1df36"
EXPECTED_CLEAN_DIGEST = "a536a94947c6061bc3c1c62491538be4d86a62e86684cce9eda068bdaa8cce5d"
EXPECTED_PUBLIC_COMPARISON_DIGEST = "1ccc15729c4efc0841b8697f7aa235c9645430a69df2f480201b818b41dad643"
EXPECTED_COMBINED_DIGEST = "79d6e0fbad2ed595a19cda071ca2190056a7fc2df1bd5c3cdd227318e4a011cb"

UPSTREAM = (
    (149, "apoly/colored_p4_tower.py",
     "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3",
     "0ea8d7f5914c57dce7c76bd18079525b697001c5d0f84aae35ccbc7ba2656ab3"),
    (150, "apoly/root_eml_branch_cover.py",
     "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca",
     "0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15"),
    (151, "apoly/factor_graph_adapter.py",
     "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2",
     "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83"),
    (152, "apoly/coefficient_micro_adapter.py",
     "dacc30de8a8eb659033fcbd75c8303aaec75be9e4b8c68a8b95762579d7502a9",
     "da4d1deb0fed900734fedaafc21ae7972794f7ca9f10114d5518fb181b1983d0"),
    (153, "apoly/branching_reconstruction.py",
     "933df200a2aeb60dcb1135d8d45de86165522af8bec659e1fa6bb0c040b0d21e",
     "74379d159f8db25fd07fcbbfed6ae153a19e07fb4b8882fb9f297eeb14cbe0fd"),
)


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


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True)
class CleanArrow:
    identifier: str
    sector: str
    source: str
    target: str
    primitive: bool
    direct: bool
    exact: bool
    evidence_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class CleanComposition:
    first: str
    second: str
    direct: str
    sector: str
    source: str
    middle: str
    target: str
    exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanComposedAtlasReview:
    identifier: str
    upstream_hashes: tuple[tuple[int, str], ...]
    upstream_report_digests: tuple[tuple[int, str], ...]
    sector_object_counts: tuple[tuple[str, int], ...]
    arrows: tuple[CleanArrow, ...]
    sector_arrow_counts: tuple[tuple[str, int], ...]
    primitive_arrow_count: int
    ordered_primitive_pair_count: int
    compositions: tuple[CleanComposition, ...]
    composable_pair_count: int
    ill_typed_pair_count: int
    cross_sector_pair_count: int
    cross_sector_composable_count: int
    same_sector_ill_typed_pair_count: int
    every_composite_has_direct_witness: bool
    every_composite_exact: bool
    factor_long_path_basis_checks: int
    factor_long_path_failures: int
    factor_long_path_associative: bool
    square_identifiers: tuple[str, ...]
    square_checks: tuple[int, ...]
    square_failures: tuple[int, ...]
    square_nontrivial: tuple[bool, ...]
    root_overlap_shifts: tuple[int, int]
    connecting_square_count: int
    connecting_class_transport_nonzero: bool
    supplied_comparison_cell_count: int
    root_global_map_absent: bool
    raw_fresh_map_absent: bool
    direct_coefficient_map_absent: bool
    global_dag_converse_absent: bool
    production_imported: bool
    global_category_claimed: bool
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
class ComposedAtlasReview:
    identifier: str
    clean: CleanComposedAtlasReview
    public: PublicComparison
    digest: str


def _arrow(
    identifier: str, sector: str, source: str, target: str, primitive: bool,
    direct: bool, exact: bool, evidence: str,
) -> CleanArrow:
    return _seal(CleanArrow(
        identifier, sector, source, target, primitive, direct, exact, evidence, "",
    ))


@lru_cache(maxsize=1)
def _build_clean() -> CleanComposedAtlasReview:
    p4 = w149.build_work149_colored_p4_tower_report()
    root = w150.build_work150_root_eml_branch_cover_report()
    factor = w151.build_work151_factor_graph_adapter_report()
    coefficient = w152.build_work152_coefficient_micro_adapter_report()
    branching = w153.build_work153_branching_reconstruction_report()
    reports = {149: p4, 150: root, 151: factor, 152: coefficient, 153: branching}
    minus, plus = root.patch_maps
    factor_maps = {row.identifier: row for row in factor.integral_maps}

    arrows = (
        _arrow("p4-fine-coarse", "p4", "p4-fine", "p4-coarse", True, False,
               all(p4.fine_to_coarse.chain_squares), p4.fine_to_coarse.digest),
        _arrow("p4-coarse-neutral", "p4", "p4-coarse", "p4-neutral", True, False,
               True, p4.kernel_extension.fine_to_coarse_fiber.digest),
        _arrow("p4-fine-neutral", "p4", "p4-fine", "p4-neutral", False, True,
               p4.composition_triangle_commutes, p4.digest),
        _arrow("root-minus-relation-cover", "root", "root-minus-relation",
               "root-minus-cover", True, False, minus.two_sheet_bijection_checked,
               minus.digest),
        _arrow("root-minus-cover-eml", "root", "root-minus-cover",
               "root-minus-eml", True, False, minus.local_eml_macro_checked,
               minus.digest),
        _arrow("root-minus-relation-eml", "root", "root-minus-relation",
               "root-minus-eml", False, True,
               minus.relation_values_checked and minus.local_eml_macro_checked,
               minus.digest),
        _arrow("root-plus-relation-cover", "root", "root-plus-relation",
               "root-plus-cover", True, False, plus.two_sheet_bijection_checked,
               plus.digest),
        _arrow("root-plus-cover-eml", "root", "root-plus-cover",
               "root-plus-eml", True, False, plus.local_eml_macro_checked,
               plus.digest),
        _arrow("root-plus-relation-eml", "root", "root-plus-relation",
               "root-plus-eml", False, True,
               plus.relation_values_checked and plus.local_eml_macro_checked,
               plus.digest),
        _arrow("factor-factored-shared", "factor", "factor-factored",
               "factor-shared", True, False, True,
               factor_maps["work151/map/factored-to-shared"].digest),
        _arrow("factor-shared-copy", "factor", "factor-shared", "factor-copy",
               True, False, True,
               factor_maps["work151/map/shared-to-explicit-copy"].digest),
        _arrow("factor-copy-boundary", "factor", "factor-copy", "factor-boundary",
               True, False, True,
               factor_maps["work151/map/copy-to-boundary"].digest),
        _arrow("factor-factored-copy", "factor", "factor-factored", "factor-copy",
               False, True, factor.composition.composite_equals_direct,
               factor.composition.digest),
        _arrow("factor-shared-boundary", "factor", "factor-shared", "factor-boundary",
               False, True, True,
               factor_maps["work151/map/shared-to-boundary"].digest),
        _arrow("factor-factored-boundary", "factor", "factor-factored", "factor-boundary",
               False, True, True,
               factor_maps["work151/map/factored-to-boundary"].digest),
        _arrow("coefficient-work2-common", "coefficient", "coefficient-work2",
               "coefficient-common", True, False,
               coefficient.work2_homomorphism.nonzero
                   and coefficient.work2_homomorphism.global_homomorphism_formula,
               coefficient.work2_homomorphism.digest),
        _arrow("coefficient-current-common", "coefficient", "coefficient-current",
               "coefficient-common", True, False,
               coefficient.current_homomorphism.nonzero
                   and coefficient.current_homomorphism.global_homomorphism_formula,
               coefficient.current_homomorphism.digest),
        _arrow("branch-path-terminals", "branching", "branch-path",
               "branch-terminals", True, False,
               branching.work137_adapter.endpoint_signatures_unique,
               branching.work137_adapter.digest),
        _arrow("branch-terminals-hull", "branching", "branch-terminals",
               "branch-hull", True, False,
               branching.work137_adapter.every_path_reconstructed,
               branching.finite_screen.digest),
        _arrow("branch-path-hull", "branching", "branch-path", "branch-hull",
               False, True,
               branching.work137_adapter.full_path_words_reconstructed_from_endpoints,
               branching.work137_adapter.digest),
    )
    primitive = tuple(row for row in arrows if row.primitive)
    direct = {(row.sector, row.source, row.target): row for row in arrows if row.direct}
    compositions: list[CleanComposition] = []
    cross = cross_composable = same_ill = 0
    for first, second in product(primitive, repeat=2):
        composable = first.target == second.source
        if first.sector != second.sector:
            cross += 1
            cross_composable += int(composable)
        elif not composable:
            same_ill += 1
        if composable:
            target = direct.get((first.sector, first.source, second.target))
            compositions.append(_seal(CleanComposition(
                first.identifier, second.identifier,
                "" if target is None else target.identifier,
                first.sector, first.source, first.target, second.target,
                target is not None and first.exact and second.exact and target.exact, "",
            )))

    path_ids = (
        "work151/map/factored-to-shared",
        "work151/map/shared-to-explicit-copy",
        "work151/map/copy-to-boundary",
    )
    path = tuple(factor_maps[name] for name in path_ids)
    direct_boundary = factor_maps["work151/map/factored-to-boundary"]
    composite = tuple(path[2].basis_rows[path[1].basis_rows[path[0].basis_rows[index]]]
                      for index in range(path[0].source_rank))
    long_failures = sum(left != right for left, right in zip(
        composite, direct_boundary.basis_rows, strict=True))

    transition_failures = tuple(int(not row.transition_matches)
                                for row in root.transitions)
    squares = (
        ("p4-connecting", 3, sum(not value for value in (
            p4.connecting_naturality.fine_lift_maps_to_coarse_lift,
            p4.connecting_naturality.fine_boundary_maps_to_coarse_boundary,
            p4.connecting_naturality.fine_kernel_defect_maps_to_coarse_defect,
        )), True),
        ("root-upper", 1, transition_failures[0], False),
        ("root-lower", 1, transition_failures[1], True),
        ("factor-projection", 27,
         int(not factor.composition.projection_triangle_commutes), True),
        ("coefficient-work2",
         coefficient.work2_homomorphism.addition_checks
             + coefficient.work2_homomorphism.reverse_checks,
         coefficient.work2_homomorphism.addition_failures
             + coefficient.work2_homomorphism.reverse_failures, True),
        ("coefficient-current",
         coefficient.current_homomorphism.addition_checks
             + coefficient.current_homomorphism.reverse_checks,
         coefficient.current_homomorphism.addition_failures
             + coefficient.current_homomorphism.reverse_failures, True),
        ("branch-terminal-hull", branching.work137_adapter.terminal_path_count,
         sum(not row.exact for row in branching.work137_adapter.endpoint_records), True),
    )

    object_counts = (("p4", 3), ("root", 6), ("factor", 4),
                     ("coefficient", 3), ("branching", 3))
    arrow_counter = Counter(row.sector for row in arrows)
    return _seal(CleanComposedAtlasReview(
        REVIEW_IDENTIFIER,
        tuple((work, hashlib.sha256((_root() / path).read_bytes()).hexdigest())
              for work, path, _sha, _digest_value in UPSTREAM),
        tuple((work, reports[work].digest) for work, _path, _sha, _digest_value in UPSTREAM),
        object_counts, arrows,
        tuple((name, arrow_counter[name]) for name, _count in object_counts),
        len(primitive), len(primitive) ** 2, tuple(compositions), len(compositions),
        len(primitive) ** 2 - len(compositions), cross, cross_composable, same_ill,
        all(row.direct for row in compositions), all(row.exact for row in compositions),
        len(composite), long_failures,
        long_failures == 0 and factor.composition.composite_equals_direct,
        tuple(row[0] for row in squares), tuple(row[1] for row in squares),
        tuple(row[2] for row in squares), tuple(row[3] for row in squares),
        tuple(row.sheet_shift_mod2 for row in root.transitions), 1,
        p4.connecting_naturality.torsion_generator_maps_nontrivially
            and p4.connecting_naturality.connecting_square_commutes,
        0, not any(row.direct_relation_to_eml_global_map_claimed for row in root.patch_maps),
        not factor.fresh_fiber.raw_fresh_to_common_total_adapter_declared,
        not coefficient.direct_obstruction.nonzero_direct_arrow_exists,
        not branching.global_branching_converse_claimed, False, False, "",
    ))


def build_clean_room_review() -> CleanComposedAtlasReview:
    report = _build_clean()
    if not verify_clean_room_review(report, require_frozen_digest=False):
        raise AssertionError("invalid Work154 clean-room review")
    return report


def verify_clean_room_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CleanComposedAtlasReview:
            return False
        if report != _seal(replace(report, digest="")) or report != _build_clean():
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        expected_hashes = tuple((work, sha) for work, _path, sha, _digest_value in UPSTREAM)
        expected_digests = tuple((work, digest) for work, _path, _sha, digest in UPSTREAM)
        return (
            report.identifier == REVIEW_IDENTIFIER
            and report.upstream_hashes == expected_hashes
            and report.upstream_report_digests == expected_digests
            and report.sector_object_counts
                == (("p4", 3), ("root", 6), ("factor", 4),
                    ("coefficient", 3), ("branching", 3))
            and report.sector_arrow_counts
                == (("p4", 3), ("root", 6), ("factor", 6),
                    ("coefficient", 2), ("branching", 3))
            and len(report.arrows) == 20 and all(row.exact for row in report.arrows)
            and report.primitive_arrow_count == 13
            and report.ordered_primitive_pair_count == 169
            and report.composable_pair_count == len(report.compositions) == 6
            and report.ill_typed_pair_count == 163
            and (report.cross_sector_pair_count, report.cross_sector_composable_count,
                 report.same_sector_ill_typed_pair_count) == (132, 0, 31)
            and report.every_composite_has_direct_witness and report.every_composite_exact
            and report.factor_long_path_basis_checks == 27
            and report.factor_long_path_failures == 0
            and report.factor_long_path_associative
            and len(report.square_identifiers) == 7
            and report.square_checks == (3, 1, 1, 27, 272, 15750, 8)
            and report.square_failures == (0, 0, 0, 0, 0, 0, 0)
            and report.square_nontrivial == (True, False, True, True, True, True, True)
            and report.root_overlap_shifts == (0, 1)
            and report.connecting_square_count == 1
            and report.connecting_class_transport_nonzero
            and report.supplied_comparison_cell_count == 0
            and report.root_global_map_absent and report.raw_fresh_map_absent
            and report.direct_coefficient_map_absent and report.global_dag_converse_absent
            and not report.production_imported and not report.global_category_claimed
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def review_public_artifacts() -> ComposedAtlasReview:
    clean = build_clean_room_review()
    production = importlib.import_module("apoly.composed_adapter_atlas")
    public_report = production.build_work154_composed_adapter_atlas_report()
    comparisons = (
        ("production identifier", public_report.identifier
         == "Coh_poly/work154-composed-adapter-atlas/v1"),
        ("report digest", public_report.digest == PUBLIC_REPORT_DIGEST),
        ("sector object counts", tuple((row.sector.value, row.object_count)
         for row in public_report.compatibility_lanes)
         == (("colored-P4", 3), ("root-EML-cover", 6), ("factor-graph", 4),
             ("Work2-current-coefficient", 3), ("tree-terminal-reconstruction", 3))),
        ("arrow count", public_report.arrow_count == len(clean.arrows) == 20),
        ("primitive count", public_report.primitive_arrow_count
         == clean.primitive_arrow_count == 13),
        ("pair census", (public_report.composition_census.ordered_primitive_pair_count,
                         public_report.composition_census.composable_primitive_pair_count,
                         public_report.composition_census.ill_typed_primitive_pair_count)
         == (clean.ordered_primitive_pair_count, clean.composable_pair_count,
             clean.ill_typed_pair_count)),
        ("cross-sector census", (public_report.composition_census.cross_sector_pair_count,
                                  public_report.composition_census.cross_sector_composable_count)
         == (clean.cross_sector_pair_count, clean.cross_sector_composable_count)),
        ("exact composites", public_report.exact_composition_count
         == clean.composable_pair_count == 6 and clean.every_composite_exact),
        ("long path", public_report.long_composition.basis_checks
         == clean.factor_long_path_basis_checks == 27
         and public_report.long_composition.basis_failures
         == clean.factor_long_path_failures == 0),
        ("square checks", tuple(row.checks for row in public_report.naturality_squares)
         == clean.square_checks),
        ("square failures", tuple(row.failures for row in public_report.naturality_squares)
         == clean.square_failures),
        ("root shifts", tuple(row.branch_shift for row in public_report.naturality_squares
                              if row.sector.value == "root-EML-cover")
         == clean.root_overlap_shifts),
        ("connecting class", public_report.connecting_class_square_count
         == clean.connecting_square_count == 1
         and clean.connecting_class_transport_nonzero),
        ("no cells", public_report.supplied_comparison_cell_count
         == clean.supplied_comparison_cell_count == 0),
        ("four source absences", clean.root_global_map_absent
         and clean.raw_fresh_map_absent and clean.direct_coefficient_map_absent
         and clean.global_dag_converse_absent),
        ("scope", not public_report.global_adapter_category_claimed
         and not public_report.cross_sector_ontology_merged),
    )
    public = _seal(PublicComparison(
        hashlib.sha256((_root() / "apoly/composed_adapter_atlas.py").read_bytes()).hexdigest(),
        public_report.digest, comparisons,
        tuple(production.focused_attacks(public_report)), clean.digest, "",
    ))
    return _seal(ComposedAtlasReview(REVIEW_IDENTIFIER, clean, public, ""))


def verify_composed_adapter_atlas_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not ComposedAtlasReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if not verify_clean_room_review(report.clean, require_frozen_digest=require_frozen_digest):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_PUBLIC_COMPARISON_DIGEST != "TO_FREEZE"
                and public.digest != EXPECTED_PUBLIC_COMPARISON_DIGEST):
            return False
        if (require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_COMBINED_DIGEST):
            return False
        return (
            report.identifier == REVIEW_IDENTIFIER
            and public.production_sha256 == PUBLIC_MODULE_SHA256
            and public.production_report_digest == PUBLIC_REPORT_DIGEST
            and public.clean_digest == report.clean.digest
            and len(public.comparison_rows) == 16
            and all(passed for _label, passed in public.comparison_rows)
            and len(public.production_attack_rows) == 12
            and all(passed for _label, passed in public.production_attack_rows)
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: ComposedAtlasReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or review_public_artifacts()
    clean = report.clean
    candidates = (
        ("invent seventh composite", _seal(replace(
            report, clean=_seal(replace(clean, composable_pair_count=7,
                                        ill_typed_pair_count=162, digest="")), digest=""))),
        ("invent cross-sector composition", _seal(replace(
            report, clean=_seal(replace(clean, cross_sector_composable_count=1,
                                        digest="")), digest=""))),
        ("hide long-path failure", _seal(replace(
            report, clean=_seal(replace(clean, factor_long_path_failures=1,
                                        digest="")), digest=""))),
        ("erase deck shift", _seal(replace(
            report, clean=_seal(replace(clean, root_overlap_shifts=(0, 0),
                                        digest="")), digest=""))),
        ("kill connecting transport", _seal(replace(
            report, clean=_seal(replace(clean,
                connecting_class_transport_nonzero=False, digest="")), digest=""))),
        ("invent comparison cell", _seal(replace(
            report, clean=_seal(replace(clean, supplied_comparison_cell_count=1,
                                        digest="")), digest=""))),
        ("promote root global map", _seal(replace(
            report, clean=_seal(replace(clean, root_global_map_absent=False,
                                        digest="")), digest=""))),
        ("promote global category", _seal(replace(
            report, clean=_seal(replace(clean, global_category_claimed=True,
                                        digest="")), digest=""))),
    )
    return tuple((label, not verify_composed_adapter_atlas_review(
        candidate, require_frozen_digest=False)) for label, candidate in candidates)


def self_check() -> ComposedAtlasReview:
    report = review_public_artifacts()
    if not verify_composed_adapter_atlas_review(report, require_frozen_digest=True):
        raise AssertionError("Work154 independent review failed")
    if not all(passed for _name, passed in focused_attacks(report)):
        raise AssertionError("Work154 review attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.clean.digest)
    print(built.public.digest)
    print(built.digest)
    print("primitive-pairs", built.clean.ordered_primitive_pair_count)
    print("compositions", built.clean.composable_pair_count)
    print("focused-attacks", len(focused_attacks(built)))
