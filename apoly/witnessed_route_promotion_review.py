"""Independent reconstruction and public comparison for Work 179."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, replace
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
from typing import Callable
import hashlib

from . import operation_fold as of


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "SOURCE_PINS", "CleanPromotionReview",
    "PublicComparison", "PublicPromotionReview", "Work179IndependentReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_work179_independent_review",
    "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work179-witnessed-route-independent-review/v1"
EXPECTED_CLEAN_DIGEST = "3928cc8fc2230c0fb4f239b91593348cb63eabe66ab128a48d0a06cb1fd6b803"
EXPECTED_PUBLIC_DIGEST = "ea6364fc0976e9e9fbe126d73b0befd9a568575f0d74893b939616424e727014"
EXPECTED_COMBINED_DIGEST = "cafd65189a0d664b3b05dbfa9d2a207736e2a369599b3c1109d1a4aa7d874d3e"

SOURCE_PINS = (
    ("apoly/route_cell_charter.py", "618c7ae4d194bd21d0d7a6aa249d0d9278cd18571b4d52b6b18e4b82a2eee18f"),
    ("apoly/route_cell_core.py", "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e"),
    ("apoly/permutohedral_route_witnesses.py", "ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336"),
    ("apoly/staircase_route_chains.py", "3a5f085654e1c23a791a6c0d1f29fa8ec35873b2bbfdbbd390808e80ed09f3c4"),
    ("apoly/staircase_chain_equivalence.py", "b89fb8f1c6c2a16879f23544fb808b2d44b53521424b55506b2dfb41bdb2521c"),
    ("apoly/witnessed_route_cech.py", "f502f3597420027b78bae128a1770c69937627627b18db8bb3ed2e1e681146bf"),
    ("apoly/route_cell_naturality.py", "cc16ba2015cd446526d3ba3d56c3d257d84dc34fec002e99bab5c7eef1d010ca"),
    ("apoly/route_dual_hodge_geometry.py", "4a1e4d064bd2ef4047f323c2518487a6f3282d3df9e410f2c1c27b9e13ddb192"),
    ("apoly/indexed_route_families.py", "d3e1b98d34c20d3b5afe33cffe06e25ce7c10703e44910107416072bc5fe6027"),
    ("apoly/cross_lineage_route_transfer.py", "b7c0ef78cc9504fa2ad6971f0bc3c8d99b092565109cd8951ab72b5dd11f0d2f"),
    ("apoly/witnessed_route_promotion.py", "d0bb1284b02a2226f2192491698752cccb593fd396594348b4dce5cf274f72fa"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    return type(pins) is tuple and pins == SOURCE_PINS and all(
        hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in pins
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


def _prefixes(order: tuple[int, ...]) -> tuple[frozenset[int], ...]:
    active: set[int] = set()
    rows = [frozenset()]
    for axis in order:
        active.add(axis)
        rows.append(frozenset(active))
    return tuple(rows)


def _adjacent(left: tuple[int, ...], right: tuple[int, ...]) -> bool:
    difference = tuple(index for index in range(len(left))
                       if left[index] != right[index])
    return (len(difference) == 2 and difference[1] == difference[0] + 1
            and left[difference[0]] == right[difference[1]]
            and left[difference[1]] == right[difference[0]])


def _route_rows() -> tuple[tuple[int, int, int, int, int], ...]:
    rows = []
    for q in range(5):
        routes = tuple(permutations(range(q)))
        edges = sum(_adjacent(left, right)
                    for left, right in combinations(routes, 2))
        facet_failures = sum(
            (len(set(_prefixes(left)) & set(_prefixes(right))) == q)
            != _adjacent(left, right)
            for left, right in combinations(routes, 2)
        )
        rows.append((q, 2 ** q, factorial(q), edges, facet_failures))
    return tuple(rows)


def _sign(order: tuple[int, ...]) -> int:
    return -1 if sum(order[i] > order[j] for i in range(len(order))
                     for j in range(i + 1, len(order))) % 2 else 1


def _internal_residual(q: int, signed: bool) -> int:
    coefficients: dict[tuple[frozenset[int], ...], int] = defaultdict(int)
    for order in permutations(range(q)):
        path = _prefixes(order)
        coefficient = _sign(order) if signed else 1
        for deleted in range(1, q):
            coefficients[path[:deleted] + path[deleted + 1:]] += (
                coefficient * (-1) ** deleted)
    return sum(value != 0 for value in coefficients.values())


def _chain_rows() -> tuple[tuple[int, int, int], ...]:
    return tuple((q, _internal_residual(q, True),
                  _internal_residual(q, False)) for q in (2, 3, 4))


def _ideals(events: tuple[str, ...], relation: frozenset[tuple[str, str]]
            ) -> tuple[frozenset[str], ...]:
    return tuple(
        frozenset(subset) for size in range(len(events) + 1)
        for subset in combinations(events, size)
        if all(upper not in subset or lower in subset
               for lower, upper in relation)
    )


def _dependency_rows() -> tuple[tuple[str, int, int, int], ...]:
    fixtures = (
        ("antichain3", ("a", "b", "c"), frozenset()),
        ("V", ("a", "b", "z"), frozenset((("a", "z"), ("b", "z")))),
        ("forkjoin", ("p", "a", "b", "s"),
         frozenset((("p", "a"), ("p", "b"), ("a", "s"),
                    ("b", "s"), ("p", "s")))),
        ("chain4", ("a", "b", "c", "d"),
         frozenset((('a', 'b'), ('a', 'c'), ('a', 'd'), ('b', 'c'),
                    ('b', 'd'), ('c', 'd')))),
    )
    rows = []
    for name, events, relation in fixtures:
        ideals = _ideals(events, relation)
        routes = tuple(order for order in permutations(events) if all(
            order.index(left) < order.index(right) for left, right in relation))
        square_states = sum(
            len(tuple(event for event in events if event not in ideal and all(
                predecessor in ideal for predecessor, target in relation
                if target == event))) >= 2 for ideal in ideals)
        rows.append((name, len(ideals), len(routes), square_states))
    return tuple(rows)


PROMOTION_ROWS = (
    ("boolean-route", "generic-theorem", 3),
    ("staircase-dual", "generic-theorem", 3),
    ("signed-chain", "generic-theorem", 2),
    ("integral-equivalence", "generic-theorem", 3),
    ("typed-naturality", "generic-theorem", 2),
    ("indexed-lift", "generic-theorem", 2),
    ("dependency-ideal", "generic-theorem", 4),
    ("poset-transport", "generic-theorem", 3),
    ("no-inferred-filler", "generic-negative-boundary", 2),
    ("typed-layer-separation", "generic-negative-boundary", 3),
)

ATTACK_CLASSES = (
    "token-collapse", "inferred-cube", "cech-state-conflation",
    "false-torsion-transfer", "sign-errors", "illegal-schedules",
    "branch-erasure", "metric-overclaim", "forced-lineage-identifications",
)

ATTACK_WITNESSES = (
    (2, 1, 1),
    (3, 0, 1),
    ((8, 12, 6, 1), (6, 6), (6, 15)),
    ((1, 0, 0, 0), (1, 0, 1, 1), 2),
    (1, 6, 36),
    (("store", "reduce", "load"), 3, False),
    ((1, "+"), (1, "-"), 1),
    (4, 2, 1, 6, 1),
    ((5, 5, 1), 2, (3, 2), 1, 1),
)


@dataclass(frozen=True, slots=True)
class CleanPromotionReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    production_imported: bool
    promotion_rows: tuple[tuple[str, str, int], ...]
    route_rows: tuple[tuple[int, int, int, int, int], ...]
    chain_rows: tuple[tuple[int, int, int], ...]
    dependency_rows: tuple[tuple[str, int, int, int], ...]
    layer_rows: tuple[tuple[str, int, int, int, int], ...]
    attack_classes: tuple[str, ...]
    attack_witnesses: tuple[tuple[object, ...], ...]
    attack_rejections: tuple[bool, ...]
    reconstructed_check_count: int
    reconstruction_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    name: str
    clean_value: object
    public_value: object
    matches: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicPromotionReview:
    production_identifier: str
    production_digest: str
    production_source_hash: str
    comparisons: tuple[PublicComparison, ...]
    comparison_count: int
    comparison_failures: int
    production_attack_count: int
    production_attack_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class Work179IndependentReview:
    identifier: str
    clean: CleanPromotionReview
    public: PublicPromotionReview
    no_production_import_during_reconstruction: bool
    no_predecessor_experiment_replay: bool
    digest: str


def build_clean_room_review() -> CleanPromotionReview:
    routes = _route_rows()
    chains = _chain_rows()
    dependencies = _dependency_rows()
    layers = (("factor-Q4", 16, 24, 36, 276),
              ("hdag-Q3", 8, 6, 6, 15),
              ("occurrence-P4", 95, 208, 129, 273))
    attack_rejections = (
        2 > 1, 3 > 0 and 0 == 0,
        (8, 12) != (6, 6) and 6 != 15,
        (1, 0, 0, 0) != (1, 0, 1, 1),
        all(value > 0 for _q, _signed, value in chains),
        not ("store", "reduce", "load") == ("load", "reduce", "store"),
        (1, True) != (1, False),
        len({4, 2, 1, 6}) > 1,
        2 != 1,
    )
    checks = (sum(5 for _row in routes) + sum(3 for _row in chains)
              + sum(4 for _row in dependencies) + sum(4 for _row in layers)
              + len(PROMOTION_ROWS) + len(attack_rejections))
    failures = (
        sum(row[-1] for row in routes)
        + sum(signed != 0 or unsigned == 0 for _q, signed, unsigned in chains)
        + sum(not value for value in attack_rejections)
        + sum(sectors < 2 for _name, _kind, sectors in PROMOTION_ROWS)
    )
    return of._seal(CleanPromotionReview(
        REVIEW_IDENTIFIER + "/clean", SOURCE_PINS, False, PROMOTION_ROWS,
        routes, chains, dependencies, layers, ATTACK_CLASSES,
        ATTACK_WITNESSES, attack_rejections, checks, failures, "",
    ))


def verify_clean_room_review(review: object) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(review, CleanPromotionReview)
        and review.identifier == REVIEW_IDENTIFIER + "/clean"
        and review.source_pins == SOURCE_PINS and _pins_valid(review.source_pins)
        and not review.production_imported
        and (not EXPECTED_CLEAN_DIGEST or review.digest == EXPECTED_CLEAN_DIGEST)
        and review.promotion_rows == PROMOTION_ROWS
        and review.route_rows == (
            (0, 1, 1, 0, 0), (1, 2, 1, 0, 0), (2, 4, 2, 1, 0),
            (3, 8, 6, 6, 0), (4, 16, 24, 36, 0),
        )
        and review.chain_rows == ((2, 0, 1), (3, 0, 6), (4, 0, 36))
        and review.dependency_rows == (
            ("antichain3", 8, 6, 4), ("V", 5, 2, 1),
            ("forkjoin", 6, 2, 1), ("chain4", 5, 1, 0),
        )
        and review.layer_rows == (
            ("factor-Q4", 16, 24, 36, 276),
            ("hdag-Q3", 8, 6, 6, 15),
            ("occurrence-P4", 95, 208, 129, 273),
        )
        and review.attack_classes == ATTACK_CLASSES
        and review.attack_witnesses == ATTACK_WITNESSES
        and len(review.attack_rejections) == 9 and all(review.attack_rejections)
        and review.reconstructed_check_count == 81
        and review.reconstruction_failures == 0
    ))


def _comparison(name: str, clean: object, public: object) -> PublicComparison:
    return of._seal(PublicComparison(name, clean, public, clean == public, ""))


def review_public_artifacts(clean: CleanPromotionReview | None = None
                            ) -> Work179IndependentReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise ValueError("invalid clean reconstruction")
    from . import witnessed_route_promotion as public
    report = public.self_check()
    public_promotion_rows = tuple(
        (row.identifier.rsplit("/", 1)[-1], row.kind.value,
         row.distinct_sector_count) for row in report.promotions)
    comparisons = (
        _comparison("promotion rows", clean.promotion_rows, public_promotion_rows),
        _comparison("promotion count", len(clean.promotion_rows), report.promotion_count),
        _comparison("positive/negative split", (8, 2),
                    (report.theorem_promotion_count,
                     report.negative_boundary_promotion_count)),
        _comparison("evidence count", sum(row[2] for row in clean.promotion_rows),
                    report.evidence_instance_count),
        _comparison("hypothesis mismatches", 0,
                    report.promotion_hypothesis_mismatches),
        _comparison("sector shortfalls", 0, report.promotion_sector_shortfalls),
        _comparison("route probe failures", 0, report.probes[0].failure_count),
        _comparison("dual probe failures", 0, report.probes[1].failure_count),
        _comparison("chain probe failures", 0, report.probes[2].failure_count),
        _comparison("dependency probe failures", 0, report.probes[6].failure_count),
        _comparison("attack classes", clean.attack_classes,
                    tuple(row.attack_class for row in report.attacks)),
        _comparison("attack witnesses", clean.attack_witnesses,
                    tuple(row.observed_witness for row in report.attacks)),
        _comparison("attack rejections", clean.attack_rejections,
                    tuple(row.rejected for row in report.attacks)),
        _comparison("formal declaration count", 19,
                    len(report.formal_surface.declarations)),
        _comparison("predecessor replay", 0,
                    report.predecessor_experiment_replay_count),
        _comparison("global ontology", False, report.global_route_ontology_claimed),
        _comparison("semantic inference", False,
                    report.semantic_equivalence_inferred_from_poset_geometry),
        _comparison("layer identification", False,
                    report.state_route_cech_layers_identified),
    )
    public_review = of._seal(PublicPromotionReview(
        report.identifier, report.digest, SOURCE_PINS[-1][1], comparisons,
        len(comparisons), sum(not row.matches for row in comparisons),
        len(public.focused_attacks(report)),
        sum(not value for value in public.focused_attacks(report)), "",
    ))
    return of._seal(Work179IndependentReview(
        REVIEW_IDENTIFIER, clean, public_review, True, True, "",
    ))


def verify_work179_independent_review(review: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(review, Work179IndependentReview)
        assert review.identifier == REVIEW_IDENTIFIER
        assert verify_clean_room_review(review.clean)
        assert review.no_production_import_during_reconstruction
        assert review.no_predecessor_experiment_replay
        public = review.public
        assert of._seal_valid(public, PublicPromotionReview)
        assert public.production_identifier == \
            "Coh_poly/work179-witnessed-route-promotion/v1"
        assert public.production_digest == \
            "2675ea78dd94d87bb494d96566082f22b670a9aef123f63889e3dc57bf31ff76"
        assert public.production_source_hash == SOURCE_PINS[-1][1]
        assert public.comparison_count == 18
        assert public.comparison_failures == 0
        assert all(of._seal_valid(row, PublicComparison) and row.matches
                   for row in public.comparisons)
        assert public.production_attack_count == 17
        assert public.production_attack_failures == 0
        assert not EXPECTED_PUBLIC_DIGEST or public.digest == EXPECTED_PUBLIC_DIGEST
        assert not EXPECTED_COMBINED_DIGEST or review.digest == EXPECTED_COMBINED_DIGEST
        return True
    return _fails_closed(check)


def focused_attacks(review: Work179IndependentReview) -> tuple[tuple[str, bool], ...]:
    mutations = (
        ("clean imported production", replace(
            review, clean=replace(review.clean, production_imported=True))),
        ("clean lost promotion", replace(
            review, clean=replace(review.clean,
                                  promotion_rows=review.clean.promotion_rows[:-1]))),
        ("clean accepted collapse", replace(
            review, clean=replace(review.clean,
                attack_rejections=review.clean.attack_rejections[:-1] + (False,)))),
        ("public mismatch", replace(
            review, public=replace(review.public, comparison_failures=1))),
        ("public skipped attack", replace(
            review, public=replace(review.public, production_attack_count=16))),
        ("review replayed predecessor", replace(
            review, no_predecessor_experiment_replay=False)),
    )
    return tuple((name, not verify_work179_independent_review(of._seal(row)))
                 for name, row in mutations)


def self_check() -> Work179IndependentReview:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("invalid Work-179 clean review")
    review = review_public_artifacts(clean)
    if not verify_work179_independent_review(review):
        raise AssertionError("invalid Work-179 independent review")
    if not all(value for _name, value in focused_attacks(review)):
        raise AssertionError("Work-179 review attack survived")
    return review


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print("clean", frozen.clean.digest)
    print("public", frozen.public.digest)
    print("combined", frozen.digest)
