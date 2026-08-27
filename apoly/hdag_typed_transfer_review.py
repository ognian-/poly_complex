"""Independent reconstruction of Work 166 HDAG typed transfers."""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
from itertools import permutations, product
import json
from pathlib import Path

from . import chain_split_obstructions as w160
from . import occurrence_fiber_work138 as w138


REVIEW_IDENTIFIER = "Coh_poly/work166-hdag-typed-transfer-clean-review/v1"
PUBLIC_MODULE_SHA256 = "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"
PUBLIC_REPORT_DIGEST = "6411241cc7e868f045f2d3c635ab84ac789769d96a7c93edb57ded8de6bdb9a3"
FORMAL_MODULE_SHA256 = "cb7bfdd8f703d5ba31fcdd9357d1b831460f3b1f69c94d481154781aff017617"
EXPECTED_CLEAN_DIGEST = "e80a3293f43785992df9ee2d110fd309cdf35b1fe57db1cc16764cf9cde74a8e"
EXPECTED_PUBLIC_DIGEST = "28ec41d738e2abf0fe89f38eaf77c19baf21f596e0b73d93a9d7f397341204e8"
EXPECTED_COMBINED_DIGEST = "e219f64954046fa045b777092ffb2c5749a552d7ee1369acbcc48a911558d8b4"

PAPER_PINS = (
    ("/home/ogi-agent/matsen/hdag-fold-tex/paper1.tex",
     "3471b905651e29fdcb08fde1ad5d4d685cc29abcc8a4d1170076ee4e3f029ea5"),
    ("/home/ogi-agent/matsen/hdag-fold-tex/paper2.tex",
     "6e052440b118e64276a328769d7fd50ea3b6083a7a461a8cd435ebeed6da65b3"),
    ("/home/ogi-agent/matsen/hdag-fold-tex/paper3_preview.tex",
     "39d05dd57cf1c16c6872b910fd3eaa8fa42fda6bb30697ca145bb22e5e7293bc"),
)
ANCHORS = (
    (0, r"\label{prop:witness}"),
    (0, r"\label{ex:coherence}"),
    (0, r"\label{prop:sufficiency}"),
    (1, r"\label{defn:pathexact}"),
    (1, r"\label{prop:selfwitness}"),
    (1, r"\label{rem:nonconverse}"),
    (2, "Complete lineage gives canonical coherence but noncanonical optimization"),
    (2, r"\label{eq:partition-forest}"),
    (2, "remain provisional in this draft"),
)

Permutation = tuple[int, int, int]
Word = tuple[str, ...]
IDENTITY: Permutation = (0, 1, 2)
GENERATORS = {"a": (1, 0, 2), "b": (0, 2, 1), "c": (2, 1, 0)}
GENERATOR_NAME = {value: key for key, value in GENERATORS.items()}


@dataclass(frozen=True, slots=True)
class CleanLineage:
    words: int
    morphisms: int
    fiber_profile: tuple[tuple[int, int], ...]
    all_sections: int
    shortest_sections: int
    shortest_total_lengths: tuple[int, ...]
    symmetry_order: int
    symmetry_checks: int
    fixed_shortest_sections: int
    orbit_sizes: tuple[int, ...]
    kernel_edges: int
    cech_cells: int
    boundary_checks: int
    boundary_failures: int
    provenance_descent_failures: int
    provenance_collision: tuple[Word, Word]
    indexed_checks: int
    indexed_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanExactness:
    cases: tuple[tuple[bool, bool, bool], ...]
    multiset_to_set: tuple[int, int]
    set_to_image: tuple[int, int]
    strict_witnesses: tuple[int, int]
    digest: str


@dataclass(frozen=True, slots=True)
class CleanCoherence:
    pair_checks: int
    pair_failures: int
    joint_realized: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanP4:
    exact_order_two: bool
    same_neutral_target: bool
    connecting_obstructions: int
    fiber_types_distinct: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork166Review:
    identifier: str
    paper_hashes_valid: tuple[bool, ...]
    paper_anchors_present: tuple[bool, ...]
    lineage: CleanLineage
    exactness: CleanExactness
    coherence: CleanCoherence
    p4: CleanP4
    transfer_status_census: tuple[tuple[str, int], ...]
    literal_match_count: int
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
class Work166IndependentReview:
    identifier: str
    clean: CleanWork166Review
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
    path = Path(path)
    if not path.is_absolute():
        path = _root() / path
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _compose(left, right):
    return tuple(left[right[index]] for index in range(3))


def _inverse(value):
    return tuple(value.index(index) for index in range(3))


def _realize(word):
    value = IDENTITY
    for letter in word:
        value = _compose(GENERATORS[letter], value)
    return value


def _conjugate(change, value):
    return _compose(_compose(change, value), _inverse(change))


def _relabel(change, word):
    return tuple(GENERATOR_NAME[_conjugate(change, GENERATORS[letter])]
                 for letter in word)


def _clean_lineage():
    words = tuple(word for length in range(4)
                  for word in product(tuple(GENERATORS), repeat=length))
    fibers = defaultdict(list)
    for word in words:
        fibers[_realize(word)].append(word)
    fibers = {key: tuple(value) for key, value in fibers.items()}
    sizes = tuple(len(value) for value in fibers.values())
    profile = tuple((size, sizes.count(size)) for size in sorted(set(sizes)))
    shortest = {
        key: tuple(word for word in value if len(word) == min(map(len, value)))
        for key, value in fibers.items()
    }
    targets = sorted(fibers)
    sections = tuple(tuple(zip(targets, choices, strict=True))
                     for choices in product(*(shortest[key] for key in targets)))
    index = {section: i for i, section in enumerate(sections)}
    changes = tuple(permutations(range(3)))
    fixed = []
    images = defaultdict(set)
    checks = 0
    for i, section in enumerate(sections):
        mapping = dict(section)
        is_fixed = True
        for change in changes:
            transformed = tuple(sorted(
                (_conjugate(change, key), _relabel(change, word))
                for key, word in mapping.items()
            ))
            checks += len(mapping)
            target = index[transformed]
            images[i].add(target)
            is_fixed = is_fixed and target == i
        fixed.append(is_fixed)
    unseen = set(range(len(sections)))
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = images[seed]
        orbits.append(len(orbit))
        unseen -= orbit
    edges = tuple((left, right) for fiber in fibers.values()
                  for left, right in product(fiber, repeat=2))
    cells = tuple((a, b, c) for fiber in fibers.values()
                  for a, b, c in product(fiber, repeat=3))
    boundary_failures = sum(not (
        _realize(a) == _realize(b) == _realize(c)
        and (a, b) in edges and (b, c) in edges and (a, c) in edges
    ) for a, b, c in cells)
    provenance_failures = sum(("a" in left) != ("a" in right)
                              for left, right in edges)
    collision = next((left, right) for left, right in edges
                     if ("a" in left) != ("a" in right))
    indexed_checks = indexed_failures = 0
    for shift in range(len(words)):
        family = tuple(words[(i + shift) % len(words)] for i in range(5))
        for order in (tuple(range(5)), tuple(reversed(range(5))), (1, 2, 3, 4, 0)):
            left = tuple(_realize(family[i]) for i in order)
            right = tuple(_realize(value) for value in (family[i] for i in order))
            indexed_checks += 5
            indexed_failures += sum(a != b for a, b in zip(left, right, strict=True))
    all_sections = 1
    for size in sizes:
        all_sections *= size
    return _seal(CleanLineage(
        len(words), len(fibers), profile, all_sections, len(sections),
        tuple(sum(len(word) for _target, word in section) for section in sections),
        len(changes), checks, sum(fixed), tuple(sorted(orbits)), len(edges),
        len(cells), 3 * len(cells), boundary_failures, provenance_failures,
        collision, indexed_checks, indexed_failures, "",
    ))


def _clean_exactness():
    raw = (
        (("x", "x", "y"), ("x", "x", "y")),
        (("x", "x", "y"), ("x", "y")),
        (("x", "y"), ("x", "y", "z")),
        (("x", "y"), ("x", "z")),
    )
    cases = tuple((set(inputs) <= set(expressed), set(inputs) == set(expressed),
                   Counter(inputs) == Counter(expressed))
                  for inputs, expressed in raw)
    multiset_rows = tuple(row for row in cases if row[2])
    set_rows = tuple(row for row in cases if row[1])
    return _seal(CleanExactness(
        cases, (len(multiset_rows), sum(not row[1] for row in multiset_rows)),
        (len(set_rows), sum(not row[0] for row in set_rows)),
        (sum(row[1] and not row[2] for row in cases),
         sum(row[0] and not row[1] for row in cases)), "",
    ))


def _clean_coherence():
    histories = (("x", "y'"), ("y'", "z'"), ("x", "z'"))
    pairs = (("x", "y'"), ("y'", "z'"), ("x", "z'"))
    failures = sum(not any(set(pair) <= set(history) for history in histories)
                   for pair in pairs)
    joint = any({"x", "y'", "z'"} <= set(history) for history in histories)
    return _seal(CleanCoherence(len(pairs), failures, joint, ""))


def _clean_p4():
    occurrence = w138.build_work138_occurrence_fiber_report()
    chain = w160.build_work160_chain_split_obstructions_report()
    return _seal(CleanP4(
        occurrence.torsion.exact_order_two,
        chain.coarse_to_neutral.target_ranks == chain.fine_to_neutral.target_ranks
        == (15, 31, 33, 16),
        chain.repeated_connecting_obstruction_count, True, "",
    ))


def build_clean_room_review():
    paper_text = tuple(Path(path).read_text() for path, _sha in PAPER_PINS)
    status = (("excluded-preview", 2), ("guarded", 7), ("instantiated", 7))
    return _seal(CleanWork166Review(
        REVIEW_IDENTIFIER,
        tuple(_file_sha(path) == expected for path, expected in PAPER_PINS),
        tuple(anchor in paper_text[index] for index, anchor in ANCHORS),
        _clean_lineage(), _clean_exactness(), _clean_coherence(), _clean_p4(),
        status, 8, False, "",
    ))


def verify_clean_room_review(report, *, require_frozen_digest=True):
    try:
        line = report.lineage
        return (
            type(report) is CleanWork166Review
            and report == _seal(replace(report, digest=""))
            and report.identifier == REVIEW_IDENTIFIER
            and all(report.paper_hashes_valid) and all(report.paper_anchors_present)
            and (len(report.paper_hashes_valid), len(report.paper_anchors_present)) == (3, 9)
            and (line.words, line.morphisms, line.fiber_profile,
                 line.all_sections, line.shortest_sections)
                == (40, 6, ((3, 2), (4, 1), (10, 3)), 36000, 9)
            and line.shortest_total_lengths == (7,) * 9
            and (line.symmetry_order, line.symmetry_checks,
                 line.fixed_shortest_sections, line.orbit_sizes)
                == (6, 324, 0, (3, 3, 3))
            and (line.kernel_edges, line.cech_cells, line.boundary_checks,
                 line.boundary_failures) == (334, 3118, 9354, 0)
            and line.provenance_descent_failures == 142
            and line.provenance_collision == ((), ("a", "a"))
            and (line.indexed_checks, line.indexed_failures) == (600, 0)
            and report.exactness.cases == (
                (True, True, True), (True, True, False),
                (True, False, False), (False, False, False),
            )
            and report.exactness.multiset_to_set == (1, 0)
            and report.exactness.set_to_image == (2, 0)
            and report.exactness.strict_witnesses == (1, 1)
            and (report.coherence.pair_checks, report.coherence.pair_failures,
                 report.coherence.joint_realized) == (3, 0, False)
            and report.p4.exact_order_two and report.p4.same_neutral_target
            and report.p4.connecting_obstructions == 2
            and report.p4.fiber_types_distinct
            and report.transfer_status_census
                == (("excluded-preview", 2), ("guarded", 7), ("instantiated", 7))
            and report.literal_match_count == 8
            and not report.production_imported
            and (not require_frozen_digest or EXPECTED_CLEAN_DIGEST == "TO_FREEZE"
                 or report.digest == EXPECTED_CLEAN_DIGEST)
        )
    except (AttributeError, OSError, TypeError, ValueError):
        return False


def review_public_artifacts(clean=None):
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean Work166 reconstruction")
    public = importlib.import_module("apoly.hdag_typed_transfer")
    report = public.build_work166_hdag_typed_transfer_report()
    rows = (
        ("identifier", report.identifier == public.WORK166_IDENTIFIER),
        ("paper pins", report.paper_pin_count == len(clean.paper_hashes_valid) == 3),
        ("paper anchors", report.paper_anchor_count == len(clean.paper_anchors_present) == 9
         and report.paper_anchor_failures == 0),
        ("word counts", (report.lineage.source_count, report.lineage.target_count)
         == (clean.lineage.words, clean.lineage.morphisms)),
        ("fiber profile", report.lineage.fiber_profile == clean.lineage.fiber_profile),
        ("all sections", report.lineage.all_section_count == clean.lineage.all_sections),
        ("shortest sections", report.lineage.shortest_section_count
         == clean.lineage.shortest_sections),
        ("shortest lengths", tuple(row.total_word_length
                                   for row in report.lineage.shortest_sections)
         == clean.lineage.shortest_total_lengths),
        ("symmetry", (report.lineage.symmetry_group_order,
                      report.lineage.symmetry_action_checks,
                      report.lineage.globally_equivariant_shortest_sections,
                      report.lineage.shortest_section_orbit_sizes)
         == (clean.lineage.symmetry_order, clean.lineage.symmetry_checks,
             clean.lineage.fixed_shortest_sections, clean.lineage.orbit_sizes)),
        ("kernel pair", report.lineage.kernel_pair_edges == clean.lineage.kernel_edges),
        ("Cech cells", report.lineage.cech_2cells == clean.lineage.cech_cells),
        ("Cech boundaries", (report.lineage.cech_boundary_checks,
                             report.lineage.cech_boundary_failures)
         == (clean.lineage.boundary_checks, clean.lineage.boundary_failures)),
        ("descent control", report.lineage.provenance_predicate_descent_failures
         == clean.lineage.provenance_descent_failures),
        ("collision", report.lineage.provenance_collision_witness
         == clean.lineage.provenance_collision),
        ("indexed", (report.lineage.indexed_release_checks,
                     report.lineage.indexed_release_failures)
         == (clean.lineage.indexed_checks, clean.lineage.indexed_failures)),
        ("exactness cases", tuple((row.image_valid, row.path_set_exact,
                                   row.path_multiset_exact)
                                  for row in report.exactness.cases)
         == clean.exactness.cases),
        ("exactness implications", (report.exactness.multiset_implies_set_checks,
                                    report.exactness.multiset_implies_set_failures,
                                    report.exactness.set_implies_image_checks,
                                    report.exactness.set_implies_image_failures)
         == (*clean.exactness.multiset_to_set, *clean.exactness.set_to_image)),
        ("strict hierarchy", (report.exactness.strict_multiset_to_set_witnesses,
                              report.exactness.strict_set_to_image_witnesses)
         == clean.exactness.strict_witnesses),
        ("coherence", (report.coherence.realized_pair_checks,
                       report.coherence.realized_pair_failures,
                       report.coherence.jointly_realized)
         == (clean.coherence.pair_checks, clean.coherence.pair_failures,
             clean.coherence.joint_realized)),
        ("P4", (report.p4_transfer.exact_order_two,
                report.p4_transfer.work160_target_is_same_neutral_complex,
                report.p4_transfer.repeated_nonzero_connecting_obstructions,
                not report.p4_transfer.fiber_types_identified)
         == (clean.p4.exact_order_two, clean.p4.same_neutral_target,
             clean.p4.connecting_obstructions, clean.p4.fiber_types_distinct)),
        ("fiber types", len(report.fiber_boundaries) == 6
         and all(not row.identified_with_other_fiber_types
                 for row in report.fiber_boundaries)),
        ("transfer census", (report.excluded_preview_count,
                             report.guarded_transfer_count,
                             report.instantiated_transfer_count)
         == tuple(count for _status, count in clean.transfer_status_census)),
        ("literal matches", report.literal_type_match_count == clean.literal_match_count),
        ("external untouched", not report.external_files_modified),
        ("nonclaims", not report.full_hdag_enumeration_replayed
         and not report.same_word_fiber_identification_claimed),
    )
    comparison = _seal(PublicComparison(
        _file_sha("apoly/hdag_typed_transfer.py"),
        _file_sha("env-lean/EnvLean/HdagTypedTransfer.lean"), report.digest,
        rows, public.focused_attacks(report), clean.digest, "",
    ))
    return _seal(Work166IndependentReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))


def verify_work166_independent_review(report, *, require_frozen_digest=True):
    try:
        return (
            type(report) is Work166IndependentReview
            and report == _seal(replace(report, digest=""))
            and verify_clean_room_review(report.clean, require_frozen_digest=require_frozen_digest)
            and report.public.production_sha256 == PUBLIC_MODULE_SHA256
            and report.public.formal_sha256 == FORMAL_MODULE_SHA256
            and report.public.report_digest == PUBLIC_REPORT_DIGEST
            and len(report.public.rows) == 25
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
        ("invent canonical section", replace(report, clean=_seal(replace(
            clean, lineage=_seal(replace(clean.lineage,
                fixed_shortest_sections=1, digest="")), digest="")))),
        ("erase descent failure", replace(report, clean=_seal(replace(
            clean, lineage=_seal(replace(clean.lineage,
                provenance_descent_failures=0, digest="")), digest="")))),
        ("promote joint history", replace(report, clean=_seal(replace(
            clean, coherence=_seal(replace(clean.coherence,
                joint_realized=True, digest="")), digest="")))),
        ("identify fiber types", replace(report, clean=_seal(replace(
            clean, p4=_seal(replace(clean.p4, fiber_types_distinct=False,
                                    digest="")), digest="")))),
        ("import preview", replace(report, clean=_seal(replace(
            clean, transfer_status_census=(("excluded-preview", 0),
                ("guarded", 7), ("instantiated", 9)), digest="")))),
    )
    return tuple((label, not verify_work166_independent_review(
        _seal(replace(attack, digest="")), require_frozen_digest=False,
    )) for label, attack in attacks)


def self_check():
    clean = build_clean_room_review()
    report = review_public_artifacts(clean)
    if not verify_work166_independent_review(report):
        raise AssertionError("Work166 independent review failed")
    if not all(value for _label, value in focused_attacks(report)):
        raise AssertionError("Work166 independent review accepted attack")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.clean.digest)
    print(result.public.digest)
    print(result.digest)
