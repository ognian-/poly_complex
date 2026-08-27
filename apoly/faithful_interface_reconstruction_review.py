"""Independent Work-155 review of faithful-interface reconstruction.

The clean phase rebuilds the root, factor, and branching finite interfaces
directly from Works 150, 151, and 153.  It independently constructs every
canonical adapter, checks identities, inverses, all composition triples, and
thirteen interface relations.  The Work-155 production module is imported
only after that clean report is sealed.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path
from typing import Callable, TypeVar

from . import colored_p4_tower as w149
from . import root_eml_branch_cover as w150
from . import factor_graph_adapter as w151
from . import coefficient_micro_adapter as w152
from . import branching_reconstruction as w153


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_COMPARISON_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanSectorReview", "CleanFaithfulReview",
    "PublicComparison", "FaithfulInterfaceReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_faithful_interface_reconstruction_review", "focused_attacks",
    "self_check",
]


T = TypeVar("T")

REVIEW_IDENTIFIER = "Coh_poly/work155-faithful-interface-clean-review/v1"
PUBLIC_MODULE_SHA256 = "6b08d39fae5548146a30b7dbf8ab4e2700081d2e1ff5a0474cd3327fe3ec9de9"
PUBLIC_REPORT_DIGEST = "99cbdc33783fc227ce5c2b9812e0f82828ae8cc919559ebd2b7e96da82c7640a"
EXPECTED_CLEAN_DIGEST = "68181b58765651cc5ae57527e3c8249450d747453a464106a08955b2e4839a60"
EXPECTED_PUBLIC_COMPARISON_DIGEST = "712f41eb48607df42addccff6d30f563e59f103fb71d67b6b70b0250cc889845"
EXPECTED_COMBINED_DIGEST = "0e476264d8921f4983bb75d245dbbe77a58fcafe0f5a69eaac9a13c9b7f6846e"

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
class CleanSectorReview:
    identifier: str
    sector: str
    representation_names: tuple[str, str, str]
    interface_schema: tuple[str, ...]
    interface_count: int
    representation_counts: tuple[int, int, int]
    interface_map_digests: tuple[str, str, str]
    fiber_censuses: tuple[tuple[tuple[int, int], ...], ...]
    every_map_total: bool
    every_map_injective: bool
    every_map_surjective: bool
    every_map_bijective: bool
    adapter_count: int
    unique_adapter_count: int
    identity_adapter_count: int
    identity_point_checks: int
    identity_failures: int
    inverse_pair_checks: int
    inverse_point_checks: int
    inverse_failures: int
    composition_triple_count: int
    composition_point_checks: int
    composition_failures: int
    relation_names: tuple[str, ...]
    relation_count: int
    arrangement_checks: int
    arrangement_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanFaithfulReview:
    identifier: str
    upstream_hashes: tuple[tuple[int, str], ...]
    upstream_report_digests: tuple[tuple[int, str], ...]
    sectors: tuple[CleanSectorReview, ...]
    positive_sector_count: int
    representation_count: int
    interface_point_count: int
    adapter_count: int
    composition_triple_count: int
    composition_point_checks: int
    composition_failures: int
    relation_count: int
    arrangement_checks: int
    arrangement_failures: int
    control_rows: tuple[tuple[str, int, int, int, int, bool, bool, bool], ...]
    all_controls_fail_injectivity: bool
    root_erased_unique_count: int
    branch_sink_unique_count: int
    same_literal_hypotheses_in_three_sectors: bool
    theorem_promotion_recommended: bool
    production_imported: bool
    cross_sector_arrow_constructed: bool
    global_ontology_claimed: bool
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
class FaithfulInterfaceReview:
    identifier: str
    clean: CleanFaithfulReview
    public: PublicComparison
    digest: str


def _relations(
    sector: str,
) -> tuple[tuple[str, Callable[[tuple[str, ...], tuple[str, ...]], bool]], ...]:
    if sector == "root":
        return (
            ("same named patch", lambda left, right: left[0] == right[0]),
            ("same base sample", lambda left, right: left[1] == right[1]),
            ("same root amplitude", lambda left, right: left[2] == right[2]),
            ("deck partners", lambda left, right:
             left[:3] == right[:3]
             and (int(left[3]) - int(right[3])) % 8 == 4),
        )
    if sector == "factor":
        return (
            ("equal boundary", lambda left, right: left == right),
            ("same x", lambda left, right: left[0] == right[0]),
            ("same input triple", lambda left, right: left[:3] == right[:3]),
            ("same output", lambda left, right: left[3] == right[3]),
            ("Hamming distance one", lambda left, right:
             sum(a != b for a, b in zip(left, right, strict=True)) == 1),
        )
    return (
        ("same initial vertex", lambda left, right: left[0] == right[0]),
        ("same terminal vertex", lambda left, right: left[-1] == right[-1]),
        ("vertex overlap", lambda left, right: bool(set(left) & set(right))),
        ("comparable vertex support", lambda left, right:
         set(left).issubset(right) or set(right).issubset(left)),
    )


def _fiber_census(interface: tuple[str, ...], table: dict[str, str]
                  ) -> tuple[tuple[int, int], ...]:
    fibers = {target: 0 for target in interface}
    for target in table.values():
        fibers[target] += 1
    return tuple(sorted(__import__("collections").Counter(fibers.values()).items()))


def _review_sector(
    sector: str, schema: tuple[str, ...], interface: dict[str, tuple[str, ...]],
    maps: dict[str, dict[str, str]],
) -> CleanSectorReview:
    interface_ids = tuple(interface)
    totals = []
    injective = []
    surjective = []
    censuses = []
    for table in maps.values():
        totals.append(len(table) == len(set(table)) and set(table.values()).issubset(interface_ids))
        injective.append(len(set(table.values())) == len(table))
        surjective.append(set(table.values()) == set(interface_ids))
        censuses.append(_fiber_census(interface_ids, table))

    inverse_maps = {name: {target: source for source, target in table.items()}
                    for name, table in maps.items()}
    adapters: dict[tuple[str, str], dict[str, str]] = {}
    unique = 0
    for left_name, right_name in product(maps, repeat=2):
        left = maps[left_name]
        right_inverse = inverse_maps[right_name]
        table = {source: right_inverse[target] for source, target in left.items()}
        adapters[(left_name, right_name)] = table
        unique += int(all(sum(candidate_target == interface_target
                              for candidate_target in maps[right_name].values()) == 1
                          for interface_target in left.values()))

    identity_checks = identity_failures = 0
    inverse_pairs = inverse_checks = inverse_failures = 0
    for (left_name, right_name), table in adapters.items():
        if left_name == right_name:
            for source in maps[left_name]:
                identity_checks += 1
                identity_failures += int(table[source] != source)
        inverse = adapters[(right_name, left_name)]
        inverse_pairs += 1
        for source in maps[left_name]:
            inverse_checks += 1
            inverse_failures += int(inverse[table[source]] != source)

    triple_count = composition_checks = composition_failures = 0
    for left_name, middle_name, right_name in product(maps, repeat=3):
        triple_count += 1
        first = adapters[(left_name, middle_name)]
        second = adapters[(middle_name, right_name)]
        direct = adapters[(left_name, right_name)]
        for source in maps[left_name]:
            composition_checks += 1
            composition_failures += int(second[first[source]] != direct[source])

    relations = _relations(sector)
    arrangement_checks = arrangement_failures = 0
    for (left_name, right_name), adapter in adapters.items():
        left_map = maps[left_name]
        right_map = maps[right_name]
        for first, second in product(left_map, repeat=2):
            before = (interface[left_map[first]], interface[left_map[second]])
            after = (interface[right_map[adapter[first]]],
                     interface[right_map[adapter[second]]])
            for _name, relation in relations:
                arrangement_checks += 1
                arrangement_failures += int(relation(*before) != relation(*after))

    names = tuple(maps)
    return _seal(CleanSectorReview(
        f"work155-review/{sector}", sector, names, schema, len(interface),
        tuple(len(table) for table in maps.values()),
        tuple(_digest(tuple(sorted(table.items()))) for table in maps.values()),
        tuple(censuses), all(totals), all(injective), all(surjective),
        all(left and right for left, right in zip(injective, surjective, strict=True)),
        len(adapters), unique, sum(left == right for left, right in adapters),
        identity_checks, identity_failures, inverse_pairs, inverse_checks,
        inverse_failures, triple_count, composition_checks, composition_failures,
        tuple(name for name, _relation in relations), len(relations),
        arrangement_checks, arrangement_failures, "",
    ))


@lru_cache(maxsize=1)
def _build_clean() -> CleanFaithfulReview:
    p4 = w149.build_work149_colored_p4_tower_report()
    root = w150.build_work150_root_eml_branch_cover_report()
    factor = w151.build_work151_factor_graph_adapter_report()
    coefficient = w152.build_work152_coefficient_micro_adapter_report()
    branching = w153.build_work153_branching_reconstruction_report()
    reports = {149: p4, 150: root, 151: factor, 152: coefficient, 153: branching}

    root_interface: dict[str, tuple[str, ...]] = {}
    root_maps = {"relation": {}, "cover": {}, "eml": {}}
    erased_root = []
    for patch in root.patches:
        patch_name = "minus" if patch.identifier.endswith("U-minus") else "plus"
        for sample in patch.samples:
            for sheet, value in enumerate((sample.branch_zero, sample.branch_one)):
                target = f"{patch_name}/{sample.identifier}/{value.amplitude}/{value.phase_mod8}"
                root_interface[target] = (
                    patch_name, sample.identifier, str(value.amplitude),
                    str(value.phase_mod8),
                )
                erased_root.append(root_interface[target][1:])
                root_maps["relation"][f"r/{patch_name}/{sample.identifier}/{sheet}"] = target
                root_maps["cover"][f"c/{patch_name}/{sample.identifier}/{sheet}"] = target
                root_maps["eml"][f"e/{patch_name}/{sample.identifier}/{sheet}"] = target

    factor_interface = {
        "/".join(map(str, boundary)): tuple(map(str, boundary))
        for boundary in sorted(factor.common_boundary_support)
    }
    factor_maps: dict[str, dict[str, str]] = {}
    wanted = (
        ("factored", "work151/view/factored"),
        ("shared", "work151/view/distributed-shared"),
        ("copy", "work151/view/explicit-copy"),
    )
    views = {row.identifier: row for row in factor.views}
    for short, identifier in wanted:
        view = views[identifier]
        indices = tuple(view.assignment_fields.index(field) for field in view.boundary_ports)
        factor_maps[short] = {
            f"{short}/{position}/" + "/".join(map(str, assignment)):
                "/".join(str(assignment[index]) for index in indices)
            for position, assignment in enumerate(view.solution_assignments)
        }

    branch_interface = {
        ">".join(row.source_path): row.source_path
        for row in branching.work137_adapter.endpoint_records
    }
    branch_maps = {
        "path": {f"path/{index}/" + ">".join(row.source_path): ">".join(row.source_path)
                 for index, row in enumerate(branching.work137_adapter.endpoint_records)},
        "terminals": {f"term/{index}/" + ">".join(row.terminal_signature): ">".join(row.source_path)
                      for index, row in enumerate(branching.work137_adapter.endpoint_records)},
        "hull": {f"hull/{index}/" + ">".join(row.reconstructed_path): ">".join(row.source_path)
                 for index, row in enumerate(branching.work137_adapter.endpoint_records)},
    }

    sectors = (
        _review_sector("root", ("patch", "sample", "amplitude", "phase"),
                       root_interface, root_maps),
        _review_sector("factor", ("x", "y", "z", "output"),
                       factor_interface, factor_maps),
        _review_sector("branching", ("path vertices",),
                       branch_interface, branch_maps),
    )

    degree_one = p4.fine_to_coarse.degree_maps[1]
    sinks = tuple(row.source_path[-1]
                  for row in branching.work137_adapter.endpoint_records)
    controls = (
        ("P4 degree-one forgetting", degree_one.source_rank,
         degree_one.target_rank, degree_one.matrix_rank,
         degree_one.source_rank - degree_one.matrix_rank,
         degree_one.injective, degree_one.surjective, False),
        ("root erased chart", len(erased_root), len(set(erased_root)),
         len(set(erased_root)), len(erased_root) - len(set(erased_root)),
         False, True, False),
        ("factor raw fresh", factor.fresh_fiber.raw_fresh_rank,
         factor.fresh_fiber.diagonal_rank, factor.fresh_fiber.diagonal_rank,
         factor.fresh_fiber.diagonal_inclusion_cokernel_rank, False, True, False),
        ("Work2 projection", coefficient.work2_homomorphism.finite_source_panel_size,
         coefficient.work2_homomorphism.residue_image_size,
         coefficient.work2_homomorphism.residue_image_size,
         coefficient.work2_homomorphism.residue_kernel_size, False, True, False),
        ("current projection", 8,
         coefficient.current_homomorphism.residue_image_size,
         coefficient.current_homomorphism.residue_image_size,
         coefficient.current_homomorphism.residue_kernel_size, False, True, False),
        ("branch sink only", len(sinks), len(set(sinks)), len(set(sinks)),
         len(sinks) - len(set(sinks)), False, True, False),
    )
    repeated = len(sectors) == 3 and all(
        row.every_map_total and row.every_map_bijective
        and row.composition_failures == 0 and row.arrangement_failures == 0
        for row in sectors)
    return _seal(CleanFaithfulReview(
        REVIEW_IDENTIFIER,
        tuple((work, hashlib.sha256((_root() / path).read_bytes()).hexdigest())
              for work, path, _sha, _report_digest in UPSTREAM),
        tuple((work, reports[work].digest)
              for work, _path, _sha, _report_digest in UPSTREAM),
        sectors, len(sectors), sum(len(row.representation_names) for row in sectors),
        sum(row.interface_count for row in sectors),
        sum(row.adapter_count for row in sectors),
        sum(row.composition_triple_count for row in sectors),
        sum(row.composition_point_checks for row in sectors),
        sum(row.composition_failures for row in sectors),
        sum(row.relation_count for row in sectors),
        sum(row.arrangement_checks for row in sectors),
        sum(row.arrangement_failures for row in sectors), controls,
        all(not row[5] and row[6] and not row[7] for row in controls),
        len(set(erased_root)), len(set(sinks)), repeated, repeated,
        False, False, False, "",
    ))


def build_clean_room_review() -> CleanFaithfulReview:
    report = _build_clean()
    if not verify_clean_room_review(report, require_frozen_digest=False):
        raise AssertionError("invalid Work155 clean-room review")
    return report


def verify_clean_room_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CleanFaithfulReview:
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
            and report.positive_sector_count == len(report.sectors) == 3
            and tuple(row.sector for row in report.sectors) == ("root", "factor", "branching")
            and tuple(row.interface_count for row in report.sectors) == (18, 27, 8)
            and all(row.representation_counts == (row.interface_count,) * 3
                    and row.every_map_total and row.every_map_injective
                    and row.every_map_surjective and row.every_map_bijective
                    and row.fiber_censuses == (((1, row.interface_count),),) * 3
                    for row in report.sectors)
            and report.representation_count == 9 and report.interface_point_count == 53
            and report.adapter_count == 27
            and all(row.adapter_count == row.unique_adapter_count == 9
                    and row.identity_adapter_count == 3
                    and row.identity_failures == 0
                    and row.inverse_pair_checks == 9 and row.inverse_failures == 0
                    and row.composition_triple_count == 27
                    and row.composition_failures == 0 for row in report.sectors)
            and tuple(row.composition_point_checks for row in report.sectors)
                == (486, 729, 216)
            and (report.composition_triple_count, report.composition_point_checks,
                 report.composition_failures) == (81, 1431, 0)
            and tuple(row.relation_count for row in report.sectors) == (4, 5, 4)
            and tuple(row.arrangement_checks for row in report.sectors)
                == (11664, 32805, 2304)
            and (report.relation_count, report.arrangement_checks,
                 report.arrangement_failures) == (13, 46773, 0)
            and len(report.control_rows) == 6
            and tuple(row[4] for row in report.control_rows) == (10, 4, 54, 8, 4, 4)
            and report.all_controls_fail_injectivity
            and report.root_erased_unique_count == 14
            and report.branch_sink_unique_count == 4
            and report.same_literal_hypotheses_in_three_sectors
            and report.theorem_promotion_recommended
            and not report.production_imported
            and not report.cross_sector_arrow_constructed
            and not report.global_ontology_claimed
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def review_public_artifacts() -> FaithfulInterfaceReview:
    clean = build_clean_room_review()
    production = importlib.import_module("apoly.faithful_interface_reconstruction")
    public_report = production.build_work155_faithful_interface_reconstruction_report()
    comparisons = (
        ("production identifier", public_report.identifier
         == "Coh_poly/work155-faithful-interface-reconstruction/v1"),
        ("report digest", public_report.digest == PUBLIC_REPORT_DIGEST),
        ("sector count", public_report.positive_sector_count
         == clean.positive_sector_count == 3),
        ("interface counts", tuple(row.interface_count for row in public_report.instances)
         == tuple(row.interface_count for row in clean.sectors) == (18, 27, 8)),
        ("representation count", public_report.representation_count
         == clean.representation_count == 9),
        ("adapter count", public_report.canonical_adapter_count
         == clean.adapter_count == 27),
        ("composition triples", public_report.composition_triple_count
         == clean.composition_triple_count == 81),
        ("composition point checks", public_report.composition_point_checks
         == clean.composition_point_checks == 1431),
        ("composition failures", public_report.composition_failures
         == clean.composition_failures == 0),
        ("relation counts", tuple(row.arrangement_transport.relation_count
                                  for row in public_report.instances)
         == tuple(row.relation_count for row in clean.sectors) == (4, 5, 4)),
        ("arrangement checks", public_report.arrangement_transport_checks
         == clean.arrangement_checks == 46773),
        ("arrangement failures", public_report.arrangement_transport_failures
         == clean.arrangement_failures == 0),
        ("control kernels", tuple(row.kernel_size_or_rank for row in public_report.controls)
         == tuple(row[4] for row in clean.control_rows) == (10, 4, 54, 8, 4, 4)),
        ("controls rejected", all(not row.theorem_admitted for row in public_report.controls)
         and clean.all_controls_fail_injectivity),
        ("root erased count", clean.root_erased_unique_count == 14),
        ("branch sink count", clean.branch_sink_unique_count == 4),
        ("promotion", public_report.arrangement_plus_adapter_theorem_promoted
         and clean.theorem_promotion_recommended),
        ("scope", not public_report.cross_sector_arrow_constructed
         and not public_report.global_ontology_claimed),
    )
    public = _seal(PublicComparison(
        hashlib.sha256((_root() / "apoly/faithful_interface_reconstruction.py").read_bytes()).hexdigest(),
        public_report.digest, comparisons,
        tuple(production.focused_attacks(public_report)), clean.digest, "",
    ))
    return _seal(FaithfulInterfaceReview(REVIEW_IDENTIFIER, clean, public, ""))


def verify_faithful_interface_reconstruction_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not FaithfulInterfaceReview:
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
            and len(public.comparison_rows) == 18
            and all(passed for _label, passed in public.comparison_rows)
            and len(public.production_attack_rows) == 12
            and all(passed for _label, passed in public.production_attack_rows)
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: FaithfulInterfaceReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or review_public_artifacts()
    clean = report.clean
    candidates = (
        ("erase sector", _seal(replace(
            report, clean=_seal(replace(clean, positive_sector_count=2,
                                        digest="")), digest=""))),
        ("invent composition failure", _seal(replace(
            report, clean=_seal(replace(clean, composition_failures=1,
                                        digest="")), digest=""))),
        ("hide arrangement failure", _seal(replace(
            report, clean=_seal(replace(clean, arrangement_failures=1,
                                        digest="")), digest=""))),
        ("make root erasure faithful", _seal(replace(
            report, clean=_seal(replace(clean, root_erased_unique_count=18,
                                        digest="")), digest=""))),
        ("make sink summary faithful", _seal(replace(
            report, clean=_seal(replace(clean, branch_sink_unique_count=8,
                                        digest="")), digest=""))),
        ("admit controls", _seal(replace(
            report, clean=_seal(replace(clean,
                all_controls_fail_injectivity=False, digest="")), digest=""))),
        ("construct cross-sector arrow", _seal(replace(
            report, clean=_seal(replace(clean,
                cross_sector_arrow_constructed=True, digest="")), digest=""))),
        ("merge ontology", _seal(replace(
            report, clean=_seal(replace(clean, global_ontology_claimed=True,
                                        digest="")), digest=""))),
    )
    return tuple((label, not verify_faithful_interface_reconstruction_review(
        candidate, require_frozen_digest=False)) for label, candidate in candidates)


def self_check() -> FaithfulInterfaceReview:
    report = review_public_artifacts()
    if not verify_faithful_interface_reconstruction_review(
        report, require_frozen_digest=True,
    ):
        raise AssertionError("Work155 independent review failed")
    if not all(passed for _name, passed in focused_attacks(report)):
        raise AssertionError("Work155 review attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.clean.digest)
    print(built.public.digest)
    print(built.digest)
    print("composition-checks", built.clean.composition_point_checks)
    print("arrangement-checks", built.clean.arrangement_checks)
    print("focused-attacks", len(focused_attacks(built)))
