"""Independent reconstruction of Work 167 exact-first promotion."""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path


REVIEW_IDENTIFIER = "Coh_poly/work167-exact-first-promotion-clean-review/v1"
PUBLIC_MODULE_SHA256 = "038eecda124e914ac6d08fff4a805794de9cd2cd462b311027d09db5ec53220a"
PUBLIC_REPORT_DIGEST = "9b6da91f5ba49c443fd0e87fac68b7d380a9fd34b95bc1ead17fd61a098eb666"
FORMAL_MODULE_SHA256 = "c0baf68b692465641fbe916e5041cbdd9647217b00d140fcc4a416cbdf95cf06"
EXPECTED_CLEAN_DIGEST = "f5d22a2fe6e194962c49ffa21f81dd5bb4543c3ae5ec1ae85e7c85af244d7c89"
EXPECTED_PUBLIC_DIGEST = "1b9f3884c57a93fac4e1c302832193b4bf5d33245d93e29326fdfd9d55b4837d"
EXPECTED_COMBINED_DIGEST = "2add893d0b93be000e926d0a590cd85ccb3d7b9b8f0a7818701df9130248a1cc"
F2 = (0, 1)
F3 = (0, 1, 2)

SOURCE_HASHES = (
    ("apoly/joint_display_work136.py", "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15"),
    ("apoly/dependent_fiber_cores.py", "af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910"),
    ("apoly/structured_defect_splits.py", "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494"),
    ("apoly/chain_split_obstructions.py", "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75"),
    ("apoly/root_transition_descent.py", "1ee278266c9475ac1af60b24b47c048957f0aeba28ed873dce1c5f132c901f8b"),
    ("apoly/fiber_transport_squares.py", "f3c30321df501b3313c82d25b1f28e9fce31d79ed900c5aa8373ff244b6bd3d5"),
    ("apoly/cech_comparison_cells.py", "0498d2fa58e0eff2510f5bba8bae3824fd4dc4564b7e631b7163b6faa7fb91b0"),
    ("apoly/metric_fiber_geometry.py", "ac903c512f03d8db70e2d4585e8ddfa3045690cf64ff9bf77434489dca201a4c"),
    ("apoly/virtual_indexed_families.py", "7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1"),
    ("apoly/hdag_typed_transfer.py", "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"),
)


@dataclass(frozen=True, slots=True)
class CleanPromotion:
    identifier: str
    hypothesis_signature: tuple[str, ...]
    sectors: tuple[str, ...]
    evidence_count: int
    distinct_sector_count: int
    minimum_two_sectors: bool
    identical_hypotheses: bool
    kind: str
    digest: str


@dataclass(frozen=True, slots=True)
class CleanProbe:
    identifier: str
    checks: int
    failures: int
    positive_witnesses: int
    negative_controls: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork167Review:
    identifier: str
    source_hashes_valid: tuple[bool, ...]
    promotions: tuple[CleanPromotion, ...]
    probes: tuple[CleanProbe, ...]
    boundary_identifiers: tuple[str, ...]
    promotion_count: int
    theorem_count: int
    negative_count: int
    evidence_count: int
    distinct_sector_mentions: int
    check_count: int
    failure_count: int
    boundary_count: int
    predecessor_replays: int
    production_imported: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    formal_sha256: str
    report_digest: str
    rows: tuple[tuple[str, bool], ...]
    production_attacks: tuple[bool, ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work167IndependentReview:
    identifier: str
    clean: CleanWork167Review
    public: PublicComparison
    digest: str


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root():
    return Path(__file__).resolve().parents[1]


def _file_sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _promotion_specs():
    total = ("q-total",)
    section = ("q-total", "section-right-inverse")
    split = ("q-total", "product-equivalence", "release-is-first-projection")
    square = ("two-releases", "source-and-base-maps", "commuting-equation")
    cech = ("q-total", "same-fiber-triple", "declared-comparison-complex")
    metric = ("q-nonexpanding", "section-right-inverse")
    indexed = ("q-total", "indexed-family", "index-equivalence")
    symmetry = ("declared-action-on-sections", "no-fixed-section")
    joint = ("all-pairs-witnessed", "joint-tuple-unwitnessed")
    return (
        ("dependent-fiber", total, ("root-record", "path-word", "HDAG-lineage"), "generic-theorem"),
        ("faithful-core", section, ("root-record", "coefficient", "HDAG-lineage"), "generic-theorem"),
        ("product-coordinate", split, ("factor-occurrence", "coefficient-work2", "coefficient-current"), "generic-theorem"),
        ("fiber-transport", square, ("factor-occurrence", "coefficient", "root-cover"), "generic-theorem"),
        ("cech-two", cech, ("root-record", "path-word", "factor-occurrence", "coefficient", "HDAG-lineage"), "generic-theorem"),
        ("metric-section", metric, ("path-word", "coefficient-work2", "coefficient-current"), "generic-theorem"),
        ("indexed-reindex", indexed, ("factor-occurrence", "HDAG-lineage"), "generic-theorem"),
        ("noncanonical", symmetry, ("root-record", "coefficient", "HDAG-lineage"), "generic-negative-boundary"),
        ("pairwise-joint", joint, ("operation-parity", "HDAG-history"), "generic-negative-boundary"),
    )


def _promotions():
    rows = []
    for identifier, signature, sectors, kind in _promotion_specs():
        copied = tuple(signature for _sector in sectors)
        rows.append(_seal(CleanPromotion(
            identifier, signature, sectors, len(sectors), len(set(sectors)),
            len(set(sectors)) >= 2, all(item == signature for item in copied),
            kind, "",
        )))
    return tuple(rows)


def _probe_counts():
    rows = []

    dependent_checks = dependent_failures = 0
    for source, release in (
        (tuple(product(range(2), F2)), lambda value: value[0]),
        (tuple(range(8)), lambda value: (0, 0, 1, 2, 3, 3, 3, 3)[value]),
        (((), ("a",), ("a", "a"), ("b",)),
         lambda word: (len(word) % 2, word[-1] if word else "e")),
    ):
        for value in source:
            encoded = (release(value), value)
            dependent_checks += 2
            dependent_failures += int(encoded[1] != value)
            dependent_failures += int(encoded[0] != release(value))
    rows.append(("dependent", dependent_checks, dependent_failures, 3, 0))

    core_checks = core_failures = 0
    for section, release in (
        ({0: (0, 0), 1: (1, 0)}, lambda row: row[0]),
        ({0: (0, 0, 0), 1: (1, 0, 0)}, lambda row: row[0]),
        ({"id": (), "swap": ("a",)}, lambda word: "id" if not word else "swap"),
    ):
        core = tuple(section.values())
        for target, value in section.items():
            core_checks += 2
            core_failures += int(release(value) != target)
            core_failures += int(core.count(value) != 1)
    rows.append(("core", core_checks, core_failures, 3, 0))

    split_checks = split_failures = split_objects = 0
    for bases, records in (
        (F3, tuple(product(F3, repeat=2))),
        (F2, tuple(product(F2, product(F2, repeat=3)))),
        (F2, tuple(product(F2, product(F2, repeat=2)))),
    ):
        split_objects += len(records)
        for base, defect in records:
            split_checks += 3
            split_failures += int((base, defect) not in records)
            split_failures += int((base, defect)[0] != base)
            split_failures += int((base, defect)[1] != defect)
        for base in bases:
            fiber = tuple(defect for first, defect in records if first == base)
            split_checks += 1
            split_failures += int(len(fiber) != len(set(fiber)))
    rows.append(("split", split_checks, split_failures, 3, 0))

    transport_checks = transport_failures = 0
    for bases, defects, action in (
        (F3, F3, lambda s, d: (d + 1) % 3),
        (F2, tuple(product(F2, repeat=2)), lambda s, d: tuple(x ^ s for x in d)),
        ((0,), F2, lambda _s, d: d ^ 1),
    ):
        for base, defect in product(bases, defects):
            transport_checks += 1
            transport_failures += int((base, action(base, defect))[0] != base)
        for base in bases:
            images = tuple(action(base, defect) for defect in defects)
            transport_checks += len(defects)
            transport_failures += int(len(images) != len(set(images))) * len(defects)
    rows.append(("transport", transport_checks, transport_failures, 3, 0))

    cech_checks = cech_failures = cech_cells = 0
    for targets in ((0, 0, 1, 1), (0, 1, 1, 2, 2, 2),
                    (0, 0, 0, 1, 1, 1), (0, 0, 1, 1), (0, 0, 0, 1)):
        fibers = {target: tuple(i for i, value in enumerate(targets) if value == target)
                  for target in set(targets)}
        edges = {(a, b) for fiber in fibers.values()
                 for a, b in product(fiber, repeat=2)}
        for fiber in fibers.values():
            for a, b, c in product(fiber, repeat=3):
                cech_cells += 1
                cech_checks += 3
                cech_failures += sum(edge not in edges
                                     for edge in ((a, b), (b, c), (a, c)))
    rows.append(("cech", cech_checks, cech_failures, cech_cells, 0))

    metric_checks = metric_failures = 0
    for source in (tuple(product(F2, repeat=2)),
                   tuple(product(F2, product(F2, repeat=3))),
                   tuple(product(F2, product(F2, repeat=2)))):
        release = lambda row: row[0]
        def flatten(row):
            return (row[0], *(row[1] if type(row[1]) is tuple else (row[1],)))
        section = {target: next(row for row in source
                                if release(row) == target and sum(flatten(row)[1:]) == 0)
                   for target in F2}
        for left, right in product(source, repeat=2):
            metric_checks += 1
            distance = sum(a != b for a, b in zip(flatten(left), flatten(right), strict=True))
            metric_failures += int(abs(release(left) - release(right)) > distance)
        for left, right in product(F2, repeat=2):
            metric_checks += 1
            distance = sum(a != b for a, b in
                           zip(flatten(section[left]), flatten(section[right]), strict=True))
            metric_failures += int(abs(left - right) > distance)
    rows.append(("metric", metric_checks, metric_failures, 3, 0))

    indexed_checks = indexed_failures = 0
    orders = ((0, 1, 2, 3, 4), (4, 3, 2, 1, 0), (1, 2, 3, 4, 0))
    for values, release in (
        (tuple(range(9)), lambda value: value % 3),
        (((), ("a",), ("a", "a"), ("b",), ("b", "b")), lambda word: len(word) % 2),
    ):
        family = tuple(values[i % len(values)] for i in range(5))
        for order in orders:
            left = tuple(release(family[i]) for i in order)
            right = tuple(release(value) for value in (family[i] for i in order))
            indexed_checks += 5
            indexed_failures += sum(a != b for a, b in zip(left, right, strict=True))
    rows.append(("indexed", indexed_checks, indexed_failures, 2, 0))

    symmetry_checks = symmetry_failures = 0
    for _sector in range(3):
        for choice in F2:
            symmetry_checks += 1
            symmetry_failures += int((choice ^ 1) == choice)
    rows.append(("symmetry", symmetry_checks, symmetry_failures, 3, 3))

    even = tuple(row for row in product(F2, repeat=3) if sum(row) % 2 == 0)
    odd = tuple(row for row in product(F2, repeat=3) if sum(row) % 2 == 1)
    joint_checks = joint_failures = 0
    for axes in ((0, 1), (0, 2), (1, 2)):
        joint_checks += 1
        joint_failures += int({(row[axes[0]], row[axes[1]]) for row in even}
                              != {(row[axes[0]], row[axes[1]]) for row in odd})
    histories = (("x", "y"), ("y", "z"), ("x", "z"))
    for pair in histories:
        joint_checks += 1
        joint_failures += int(not any(set(pair) <= set(row) for row in histories))
    joint_checks += 2
    joint_failures += int(set(even) == set(odd))
    joint_failures += int(any({"x", "y", "z"} <= set(row) for row in histories))
    rows.append(("joint", joint_checks, joint_failures, 2, 2))
    return tuple(_seal(CleanProbe(name, checks, failures, positive, negative, ""))
                 for name, checks, failures, positive, negative in rows)


BOUNDARIES = (
    "surjection-split", "canonical-section", "degreewise-chain", "local-global",
    "commuting-cartesian", "equation-cell", "cech-semantic", "metric-canonical",
    "same-output-schedule", "all-fibers-one", "eml-hdag",
)


def build_clean_room_review():
    promotions = _promotions()
    probes = _probe_counts()
    sectors = {sector for row in promotions for sector in row.sectors}
    return _seal(CleanWork167Review(
        REVIEW_IDENTIFIER,
        tuple(_file_sha(path) == expected for path, expected in SOURCE_HASHES),
        promotions, probes, BOUNDARIES, len(promotions),
        sum(row.kind == "generic-theorem" for row in promotions),
        sum(row.kind == "generic-negative-boundary" for row in promotions),
        sum(row.evidence_count for row in promotions), len(sectors),
        sum(row.checks for row in probes), sum(row.failures for row in probes),
        len(BOUNDARIES), 0, False, "",
    ))


def verify_clean_room_review(report, *, require_frozen_digest=True):
    try:
        return (
            type(report) is CleanWork167Review
            and report == _seal(replace(report, digest=""))
            and report.identifier == REVIEW_IDENTIFIER
            and len(report.source_hashes_valid) == 10 and all(report.source_hashes_valid)
            and (report.promotion_count, report.theorem_count, report.negative_count,
                 report.evidence_count, report.distinct_sector_mentions)
                == (9, 7, 2, 27, 10)
            and all(row.minimum_two_sectors and row.identical_hypotheses
                    and row.distinct_sector_count >= 2 for row in report.promotions)
            and tuple((row.identifier, row.checks, row.failures,
                       row.positive_witnesses, row.negative_controls)
                      for row in report.probes) == (
                ("dependent", 32, 0, 3, 0), ("core", 12, 0, 3, 0),
                ("split", 106, 0, 3, 0), ("transport", 38, 0, 3, 0),
                ("cech", 450, 0, 150, 0), ("metric", 348, 0, 3, 0),
                ("indexed", 30, 0, 2, 0), ("symmetry", 6, 0, 3, 3),
                ("joint", 8, 0, 2, 2),
            )
            and (report.check_count, report.failure_count) == (1030, 0)
            and report.boundary_identifiers == BOUNDARIES
            and report.boundary_count == 11 and report.predecessor_replays == 0
            and not report.production_imported
            and (not require_frozen_digest or EXPECTED_CLEAN_DIGEST == "TO_FREEZE"
                 or report.digest == EXPECTED_CLEAN_DIGEST)
        )
    except (AttributeError, OSError, TypeError, ValueError):
        return False


def review_public_artifacts(clean=None):
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean Work167 reconstruction")
    public = importlib.import_module("apoly.exact_first_promotion")
    report = public.build_work167_exact_first_promotion_report()
    rows = (
        ("identifier", report.identifier == public.WORK167_IDENTIFIER),
        ("source pins", len(report.source_pins) == len(clean.source_hashes_valid) == 10),
        ("promotion count", report.promotion_count == clean.promotion_count),
        ("promotion kinds", (report.theorem_promotion_count,
                             report.negative_boundary_promotion_count)
         == (clean.theorem_count, clean.negative_count)),
        ("evidence count", report.evidence_instance_count == clean.evidence_count),
        ("sector mentions", report.distinct_sector_mentions == clean.distinct_sector_mentions),
        ("hypotheses exact", report.promotion_hypothesis_mismatches == 0
         and all(row.identical_hypotheses_across_evidence for row in report.promotions)),
        ("two-sector rule", report.promotion_sector_shortfalls == 0
         and all(row.minimum_two_sectors_met for row in report.promotions)),
        ("promotion ids", tuple(row.identifier.rsplit("/", 1)[-1]
                                for row in report.promotions)
         == tuple(row.identifier for row in clean.promotions)),
        ("promotion sectors", tuple(tuple(item.sector for item in row.evidence)
                                    for row in report.promotions)
         == tuple(row.sectors for row in clean.promotions)),
        ("probe ids", tuple(row.identifier.rsplit("/", 1)[-1] for row in report.probes)
         == tuple(row.identifier for row in clean.probes)),
        ("probe checks", tuple(row.check_count for row in report.probes)
         == tuple(row.checks for row in clean.probes)),
        ("probe failures", tuple(row.failure_count for row in report.probes)
         == tuple(row.failures for row in clean.probes)),
        ("positive witnesses", tuple(row.positive_witness_count for row in report.probes)
         == tuple(row.positive_witnesses for row in clean.probes)),
        ("negative controls", tuple(row.negative_control_count for row in report.probes)
         == tuple(row.negative_controls for row in clean.probes)),
        ("probe totals", (report.constructive_check_count,
                          report.constructive_failure_count)
         == (clean.check_count, clean.failure_count)),
        ("boundary count", report.boundary_count == clean.boundary_count),
        ("boundary ids", tuple(row.identifier.rsplit("/", 1)[-1]
                               for row in report.boundaries)
         == clean.boundary_identifiers),
        ("no false promotions", report.falsely_promoted_boundary_count == 0
         and all(not row.promoted for row in report.boundaries)),
        ("no predecessor replay", report.predecessor_full_replay_count
         == clean.predecessor_replays == 0),
        ("required release", report.kernel.required_field == "typed total release q:R->S"),
        ("optional layers", len(report.kernel.optional_fields) == 9),
        ("separate semantics", report.kernel.semantic_exactness_layer_separate),
        ("separate topology", report.kernel.state_chain_complex_layer_separate),
        ("declared metric", report.kernel.metric_is_declared_data),
        ("no ontology", not report.kernel.global_ontology_claimed),
        ("no canonical section", not report.canonical_section_claimed),
        ("no global split", not report.global_product_split_claimed),
        ("no local-global collapse", not report.local_sections_imply_global_claimed),
        ("no Cartesian collapse", not report.commuting_implies_cartesian_claimed),
        ("no semantic-cell inference", not report.comparison_cells_semantic_claimed),
        ("no metric independence", not report.metric_independence_claimed),
        ("no fiber conflation", not report.hdag_fiber_types_conflated),
    )
    comparison = _seal(PublicComparison(
        _file_sha("apoly/exact_first_promotion.py"),
        _file_sha("env-lean/EnvLean/ExactFirstPromotion.lean"), report.digest,
        rows, public.focused_attacks(report), clean.digest, "",
    ))
    return _seal(Work167IndependentReview(REVIEW_IDENTIFIER, clean, comparison, ""))


def verify_work167_independent_review(report, *, require_frozen_digest=True):
    try:
        return (
            type(report) is Work167IndependentReview
            and report == _seal(replace(report, digest=""))
            and verify_clean_room_review(report.clean,
                                         require_frozen_digest=require_frozen_digest)
            and report.public.production_sha256 == PUBLIC_MODULE_SHA256
            and report.public.formal_sha256 == FORMAL_MODULE_SHA256
            and report.public.report_digest == PUBLIC_REPORT_DIGEST
            and len(report.public.rows) == 33
            and all(value for _label, value in report.public.rows)
            and len(report.public.production_attacks) == 14
            and all(report.public.production_attacks)
            and report.public.clean_digest == report.clean.digest
            and (not require_frozen_digest or EXPECTED_PUBLIC_DIGEST == "TO_FREEZE"
                 or report.public.digest == EXPECTED_PUBLIC_DIGEST)
            and (not require_frozen_digest or EXPECTED_COMBINED_DIGEST == "TO_FREEZE"
                 or report.digest == EXPECTED_COMBINED_DIGEST)
        )
    except (AttributeError, OSError, TypeError, ValueError):
        return False


def focused_attacks(report):
    clean = report.clean
    attacks = (
        ("one-sector promotion", replace(report, clean=_seal(replace(
            clean, promotions=tuple(replace(row, minimum_two_sectors=False)
                if index == 0 else row for index, row in enumerate(clean.promotions)),
            digest="")))),
        ("hypothesis mismatch", replace(report, clean=_seal(replace(
            clean, promotions=tuple(replace(row, identical_hypotheses=False)
                if index == 1 else row for index, row in enumerate(clean.promotions)),
            digest="")))),
        ("probe failure", replace(report, clean=_seal(replace(
            clean, probes=tuple(_seal(replace(row, failures=1, digest=""))
                if index == 2 else row for index, row in enumerate(clean.probes)),
            failure_count=1, digest="")))),
        ("erase boundary", replace(report, clean=_seal(replace(
            clean, boundary_identifiers=clean.boundary_identifiers[:-1],
            boundary_count=10, digest="")))),
        ("invent replay", replace(report, clean=_seal(replace(
            clean, predecessor_replays=10, digest="")))),
    )
    return tuple((label, not verify_work167_independent_review(
        _seal(replace(attack, digest="")), require_frozen_digest=False,
    )) for label, attack in attacks)


def self_check():
    clean = build_clean_room_review()
    report = review_public_artifacts(clean)
    if not verify_work167_independent_review(report):
        raise AssertionError("Work167 independent review failed")
    if not all(value for _label, value in focused_attacks(report)):
        raise AssertionError("Work167 review accepted attack")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.clean.digest)
    print(result.public.digest)
    print(result.digest)
