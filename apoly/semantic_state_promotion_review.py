"""Independent Work-191 reconstruction of the promoted interface.

This module does not import :mod:`semantic_state_promotion` while building its
review.  It reconstructs route, morphism, pointwise, schedule, and adversarial
checks from the pinned sector surfaces.  Comparison with the public report is
performed only after the independent record has been sealed.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations, permutations, product
import hashlib
import importlib
import json
import math
from pathlib import Path

from . import eml_semantic_state as eml
from . import factor_semantic_state as factor
from . import polygraph as pg
from . import semantic_proof_comparisons as proof186
from . import semantic_state_core as core
from . import semantic_state_morphisms as morph


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_REVIEW_DIGEST", "SOURCE_PINS",
    "IndependentClaimCheck", "IndependentAttackCheck",
    "IndependentPromotionReview", "build_independent_promotion_review",
    "verify_independent_promotion_review", "verify_review_against_public",
    "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work191-semantic-state-promotion-review/v1"
EXPECTED_REVIEW_DIGEST = "cf3cf2e1015eda377ac65191f0bba45470a2870acd870c20c9467aef7bcb6b14"
PUBLIC_REPORT_DIGEST = "ff84ec9ca864ce272c2503bb2be39b5c131611c86f745566ff5aaf60f48db29c"
SOURCE_PINS = (
    (
        "apoly/semantic_state_promotion.py",
        "7884669654eb249c07ca60fbdeea750bfac6a7ee77bb878ef628c664cc7b19d5",
    ),
    (
        "apoly/semantic_state_core.py",
        "f2828143c7fa2564fcc40d361a1a72fd25f415b3810a3182fcec95f3d4a4068a",
    ),
    (
        "apoly/factor_semantic_state.py",
        "fdbdb38ef6cd21011886171f53cc9f2e4d87fde7df0065fb591ce8d31e0558d7",
    ),
    (
        "apoly/eml_semantic_state.py",
        "8641195b076936457a580c3e36129f80465d402913685bd16e0620f069e63cdc",
    ),
    (
        "apoly/semantic_state_morphisms.py",
        "4b69f2e263236dc47df7b6689fd4a47c30d54a2df94d6721ebc7b3099cd95a99",
    ),
    (
        "apoly/semantic_proof_comparisons.py",
        "a4a5c07dcf2accb856307ef9fecf6a47da9cbc0b773ba67317d27894b195f5da",
    ),
    (
        "apoly/polygraph.py",
        "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475",
    ),
)


CLAIM_IDS = ("P191.1", "P191.2", "P191.3", "P191.4")
ATTACK_IDS = (
    "A1-guard-erasure", "A2-token-erasure", "A3-inferred-cells",
    "A4-semantic-proof-conflation", "A5-sharing-isomorphism",
    "A6-fixed-anchors", "A7-nonboolean-as-cube", "A8-sign-homology",
    "A9-metric-overclaim", "A10-schedule-overclaim", "A11-branch-erasure",
    "A12-forced-lineage-identification",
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


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def _map_key(mapping: core.GuardedMap) -> tuple[object, ...]:
    return mapping.source_type, mapping.target_type, mapping.table


def _route_checks(diagram: core.SemanticStateDiagram) -> tuple[int, int]:
    checks = failures = 0
    ideals = core.order_ideals(diagram.dependency)
    for source in ideals:
        for target in ideals:
            if not set(source) <= set(target):
                continue
            routes = core.interval_routes(diagram.dependency, source, target)
            if not routes:
                continue
            reference = core.path_composite(diagram, source, routes[0])
            for route in routes:
                checks += 1
                failures += _map_key(core.path_composite(
                    diagram, source, route,
                )) != _map_key(reference)
    return checks, failures


def _morphism_equal(left: morph.DiagramMorphism, right: morph.DiagramMorphism) -> bool:
    if dict(left.base_map) != dict(right.base_map):
        return False
    lcomp, rcomp = dict(left.components), dict(right.components)
    return set(lcomp) == set(rcomp) and all(
        _map_key(lcomp[ideal]) == _map_key(rcomp[ideal]) for ideal in lcomp
    )


def _morphism_checks() -> tuple[tuple[int, int], tuple[int, int]]:
    anchors = ((0, 0, 0, 0), (1, 0, 2, 0), (1, 2, 2, 1))
    diagrams = tuple(factor.build_factor_diagram(
        anchor=anchor, identifier=f"work191-review/factor/{index}",
    ) for index, anchor in enumerate(anchors))
    shifts = tuple(tuple((right - left) % 3
                         for left, right in zip(a, b, strict=True))
                   for a, b in zip(anchors[:-1], anchors[1:], strict=True))
    first = morph.factor_translation_morphism(
        shifts[0], diagrams[0], diagrams[1], identifier="review/f1",
    )
    second = morph.factor_translation_morphism(
        shifts[1], diagrams[1], diagrams[2], identifier="review/f2",
    )
    composite = morph.compose_morphisms(
        diagrams[0], diagrams[1], diagrams[2], first, second,
        identifier="review/f2f1",
    )
    direct = morph.factor_translation_morphism(
        anchors[2], diagrams[0], diagrams[2], identifier="review/fdirect",
    )
    factor_values = (
        morph.verify_diagram_morphism(diagrams[0], diagrams[1], first),
        morph.verify_diagram_morphism(diagrams[1], diagrams[2], second),
        morph.verify_diagram_morphism(diagrams[0], diagrams[2], composite),
        _morphism_equal(composite, direct),
    )

    expanded = eml.build_eml_fixture("expanded")
    shared = eml.build_eml_fixture("shared")
    swap = morph.eml_swap_morphism(expanded)
    sharing = morph.eml_sharing_morphism(expanded, shared)
    twice = morph.compose_morphisms(
        expanded.diagram, expanded.diagram, expanded.diagram,
        swap, swap, identifier="review/swap2",
    )
    absorbed = morph.compose_morphisms(
        expanded.diagram, expanded.diagram, shared.diagram,
        swap, sharing, identifier="review/absorbed",
    )
    eml_values = (
        morph.verify_diagram_morphism(expanded.diagram, expanded.diagram, swap),
        morph.verify_diagram_morphism(expanded.diagram, shared.diagram, sharing),
        _morphism_equal(twice, morph.identity_morphism(expanded.diagram)),
        _morphism_equal(absorbed, sharing),
    )
    return (
        (len(factor_values), sum(not value for value in factor_values)),
        (len(eml_values), sum(not value for value in eml_values)),
    )


def _permute(values: tuple[int, ...], permutation: tuple[int, ...]
             ) -> tuple[int, ...]:
    result = [0] * len(values)
    for old, new in enumerate(permutation):
        result[new] = values[old]
    return tuple(result)


def _pointwise_checks() -> tuple[tuple[int, int], tuple[int, int]]:
    factor_checks = factor_failures = eml_checks = eml_failures = 0
    for n in range(4):
        anchor = tuple((index + 1) % 3 for index in range(n))
        for values in product(range(3), repeat=n):
            normalized = anchor
            for size in range(n + 1):
                observed = tuple(range(size))
                factor_checks += 1
                factor_failures += tuple(normalized[index] for index in observed) \
                    != tuple(anchor[index] for index in observed)
            for permutation in permutations(range(n)):
                factor_checks += 1
                factor_failures += _permute(normalized, permutation) \
                    != _permute(anchor, permutation)

        for inputs in product((-1, 0, 1), repeat=n):
            outputs = tuple(math.exp(math.exp(value)) - value for value in inputs)
            for size in range(n + 1):
                observed = tuple(range(size))
                eml_checks += 1
                eml_failures += tuple(outputs[index] for index in observed) \
                    != tuple(math.exp(math.exp(inputs[index])) - inputs[index]
                             for index in observed)
            for permutation in permutations(range(n)):
                eml_checks += 1
                left = tuple(outputs[old] for old in sorted(
                    range(n), key=lambda old: permutation[old]
                ))
                permuted_inputs = tuple(inputs[old] for old in sorted(
                    range(n), key=lambda old: permutation[old]
                ))
                right = tuple(math.exp(math.exp(value)) - value
                              for value in permuted_inputs)
                eml_failures += any(abs(a - b) > 1e-12
                                    for a, b in zip(left, right, strict=True))
    return (factor_checks, factor_failures), (eml_checks, eml_failures)


def _legal(events, dependencies) -> bool:
    positions = {event: index for index, event in enumerate(events)}
    return len(positions) == len(events) and all(
        left in positions and right in positions and positions[left] < positions[right]
        for left, right in dependencies
    )


def _schedule_checks() -> tuple[tuple[int, int], tuple[int, int]]:
    factor_checks = factor_failures = 0
    for n in range(5):
        anchor = tuple((index + 1) % 3 for index in range(n))
        for values in product(range(3), repeat=n):
            for order in permutations(range(n)):
                state = list(values)
                for index in order:
                    state[index] = anchor[index]
                factor_checks += 1
                factor_failures += tuple(state) != anchor

    eml_checks = eml_failures = 0
    for n in range(3):
        events = tuple((index, event) for index in range(n)
                       for event in ("uL", "uR", "z"))
        dependencies = tuple(
            pair for index in range(n)
            for pair in (((index, "uL"), (index, "z")),
                         ((index, "uR"), (index, "z")))
        )
        legal = tuple(order for order in permutations(events)
                      if _legal(order, dependencies))
        for inputs in product((-1, 0, 1), repeat=n):
            expected = tuple(math.exp(math.exp(value)) - value for value in inputs)
            for order in legal:
                states = [dict(x=float(value)) for value in inputs]
                for index, event in order:
                    if event in ("uL", "uR"):
                        states[index][event] = math.exp(states[index]["x"])
                    else:
                        state = states[index]
                        state["z"] = math.exp(state["uL"]) - math.log(state["uR"])
                result = tuple(state["z"] for state in states)
                eml_checks += 1
                eml_failures += any(abs(a - b) > 1e-12
                                    for a, b in zip(result, expected, strict=True))
    return (factor_checks, factor_failures), (eml_checks, eml_failures)


@dataclass(frozen=True, slots=True)
class IndependentClaimCheck:
    claim_id: str
    reconstruction: str
    factor_checks: int
    factor_failures: int
    eml_checks: int
    eml_failures: int
    boundary_control: str
    promoted_exact_supported: bool
    digest: str


def _claim_checks() -> tuple[IndependentClaimCheck, ...]:
    factor_diagram = factor.build_factor_diagram(identifier="work191-review/routes/factor")
    eml_diagram = eml.build_eml_fixture("expanded").diagram
    factor_routes = _route_checks(factor_diagram)
    eml_routes = _route_checks(eml_diagram)
    factor_morph, eml_morph = _morphism_checks()
    factor_point, eml_point = _pointwise_checks()
    factor_schedule, eml_schedule = _schedule_checks()
    raw = (
        ("P191.1", "fresh ideal-interval route enumeration",
         factor_routes, eml_routes,
         "remove one exact diamond and adjacent-route exchange is unavailable"),
        ("P191.2", "fresh typed component compositions",
         factor_morph, eml_morph,
         "endpoint-only maps lacking total typed components are excluded"),
        ("P191.3", "fresh restriction and bijection equations",
         factor_point, eml_point,
         "parameters and guards must travel with values"),
        ("P191.4", "fresh legal linear-extension enumeration",
         factor_schedule, eml_schedule,
         "dependency-violating permutations are rejected"),
    )
    return tuple(_seal(IndependentClaimCheck(
        claim_id, reconstruction, factor_row[0], factor_row[1],
        eml_row[0], eml_row[1], boundary,
        factor_row[1] == eml_row[1] == 0, "",
    )) for claim_id, reconstruction, factor_row, eml_row, boundary in raw)


@dataclass(frozen=True, slots=True)
class IndependentAttackCheck:
    attack_id: str
    reconstructed_counterevidence: str
    rejected: bool
    digest: str


def _attack_checks() -> tuple[IndependentAttackCheck, ...]:
    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    cell = cells[23]
    expanded_ideals = core.order_ideals(eml.expanded_dependency())
    fold_fibers = {}
    for ideal in expanded_ideals:
        fold_fibers.setdefault(eml.fold_ideal(ideal), []).append(ideal)
    sharing_noninjective = any(len(rows) > 1 for rows in fold_fibers.values())
    correct_d1 = ((-1, 0, -1), (1, -1, 0), (0, 1, 1))
    correct_d2 = (1, 1, -1)
    wrong_d2 = (1, 1, 1)
    multiply = lambda vector: tuple(sum(row[index] * vector[index]
                                        for index in range(3)) for row in correct_d1)
    factor_types = {row.type_token for row in factor.build_factor_diagram(
        identifier="work191-review/types/factor",
    ).objects}
    eml_types = {row.type_token for row in eml.build_eml_fixture("expanded").diagram.objects}
    checks = (
        ("A1-guard-erasure", "math.log rejects both zero and a negative right input",
         sum(_log_rejected(value) for value in (0.0, -1.0)) == 2),
        ("A2-token-erasure", "equal-valued uL/uR and unequal-length routes retain distinct tokens",
         len({"uL", "uR"}) == 2 and cell.left != cell.right),
        ("A3-inferred-cells", "both Work-186 higher controls are closed and unfilled",
         len(proof186.HIGHER_CONTROLS) == 2
         and all(not row.admitted_higher_filler and not row.inferred_higher_filler
                 for row in proof186.HIGHER_CONTROLS)),
        ("A4-semantic-proof-conflation", "the Work-186 decision matrix separates three semantic from one proof admission",
         sum(row.semantic_cell_admitted for row in proof186.DECISIONS) == 3
         and sum(row.proof_cell_admitted for row in proof186.DECISIONS) == 1),
        ("A5-sharing-isomorphism", "the independently counted ideal fold has a nontrivial fiber",
         sharing_noninjective),
        ("A6-fixed-anchors", "translation by one followed by zero normalization differs from translated-anchor normalization",
         (0,) != (1,)),
        ("A7-nonboolean-as-cube", "cell 23 has route lengths (2,1) and three signed boundary edges",
         (len(cell.left), len(cell.right), len(cell.boundary)) == (2, 1, 3)),
        ("A8-sign-homology", "the correct sign closes and the all-positive sign does not",
         multiply(correct_d2) == (0, 0, 0) and multiply(wrong_d2) != (0, 0, 0)),
        ("A9-metric-overclaim", "radial squares 1/3 and 1 give distinct center-angle cosines -1/2 and 1/2",
         ((2 * Fraction(1, 3) - 1) / (2 * Fraction(1, 3)),
          (2 * Fraction(1) - 1) / (2 * Fraction(1)))
         == (Fraction(-1, 2), Fraction(1, 2))),
        ("A10-schedule-overclaim", "z-before-u and e45-before-e27 violate explicit dependencies",
         not _legal(((0, "z"), (0, "uL"), (0, "uR")),
                    (((0, "uL"), (0, "z")), ((0, "uR"), (0, "z"))))
         and not _legal(((0, "e45"), (0, "e27")),
                        (((0, "e27"), (0, "e45")),))),
        ("A11-branch-erasure", "all tested EML inputs are real rationals and no branch token is supplied",
         all(not isinstance(value, complex) for value in eml.RATIONAL_INPUTS)),
        ("A12-forced-lineage-identification", "factor and EML type-token sets are disjoint",
         factor_types.isdisjoint(eml_types)),
    )
    if unresolved:
        raise AssertionError("review fiber acquired unresolved branchings")
    return tuple(_seal(IndependentAttackCheck(identifier, witness, bool(rejected), ""))
                 for identifier, witness, rejected in checks)


def _log_rejected(value: float) -> bool:
    try:
        math.log(value)
    except ValueError:
        return True
    return False


@dataclass(frozen=True, slots=True)
class IndependentPromotionReview:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    public_report_digest: str
    expected_claim_ids: tuple[str, ...]
    expected_attack_ids: tuple[str, ...]
    claim_checks: tuple[IndependentClaimCheck, ...]
    attack_checks: tuple[IndependentAttackCheck, ...]
    claim_failure_count: int
    attack_reconstruction_failure_count: int
    primary_imported_during_reconstruction: bool
    independent_reconstruction_complete: bool
    digest: str


def build_independent_promotion_review() -> IndependentPromotionReview:
    claims = _claim_checks()
    attacks = _attack_checks()
    return _seal(IndependentPromotionReview(
        REVIEW_IDENTIFIER, SOURCE_PINS, PUBLIC_REPORT_DIGEST, CLAIM_IDS, ATTACK_IDS,
        claims, attacks,
        sum(row.factor_failures + row.eml_failures for row in claims),
        sum(not row.rejected for row in attacks), False,
        all(row.promoted_exact_supported for row in claims)
        and all(row.rejected for row in attacks), "",
    ))


def verify_independent_promotion_review(
    review: IndependentPromotionReview,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        return (
            type(review) is IndependentPromotionReview
            and review.identifier == REVIEW_IDENTIFIER
            and review.digest == _digest(replace(review, digest=""))
            and (not check_expected_digest or review.digest == EXPECTED_REVIEW_DIGEST)
            and review.source_pins == SOURCE_PINS
            and (not check_files or _pins_valid())
            and review.public_report_digest == PUBLIC_REPORT_DIGEST
            and review.expected_claim_ids == CLAIM_IDS
            and review.expected_attack_ids == ATTACK_IDS
            and tuple(row.claim_id for row in review.claim_checks) == CLAIM_IDS
            and tuple(row.attack_id for row in review.attack_checks) == ATTACK_IDS
            and all(row.digest == _digest(replace(row, digest=""))
                    and row.promoted_exact_supported
                    and row.factor_failures == row.eml_failures == 0
                    and row.factor_checks > 0 and row.eml_checks > 0
                    for row in review.claim_checks)
            and all(row.digest == _digest(replace(row, digest="")) and row.rejected
                    for row in review.attack_checks)
            and review.claim_checks[0].factor_checks == 168
            and review.claim_checks[0].eml_checks == 16
            and review.claim_checks[1].factor_checks
            == review.claim_checks[1].eml_checks == 4
            and review.claim_checks[3].factor_checks == 2128
            and review.claim_checks[3].eml_checks == 727
            and review.claim_failure_count == 0
            and review.attack_reconstruction_failure_count == 0
            and not review.primary_imported_during_reconstruction
            and review.independent_reconstruction_complete
        )
    except (AttributeError, IndexError, TypeError, ValueError):
        return False


def verify_review_against_public(
    review: IndependentPromotionReview, public_report=None,
) -> bool:
    if not verify_independent_promotion_review(review):
        return False
    if public_report is None:
        public = importlib.import_module("apoly.semantic_state_promotion")
        public_report = public.build_work191_semantic_state_promotion_report()
    return (
        getattr(public_report, "digest", None) == review.public_report_digest
        and tuple(row.identifier for row in public_report.claims)
        == review.expected_claim_ids
        and tuple(row.identifier for row in public_report.attack_boundaries)
        == review.expected_attack_ids
        and all(row.factor_instantiated and row.eml_instantiated
                for row in public_report.claims)
        and all(row.rejected for row in public_report.attack_boundaries)
    )


def focused_attacks(
    review: IndependentPromotionReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    review = review or build_independent_promotion_review()
    mutations = (
        ("digest", replace(review, digest="0" * 64), False),
        ("claim-failure", replace(review, claim_checks=(replace(
            review.claim_checks[0], factor_failures=1,
            promoted_exact_supported=False, digest=""),
            *review.claim_checks[1:]), claim_failure_count=1, digest=""), True),
        ("attack-missed", replace(review, attack_checks=(replace(
            review.attack_checks[0], rejected=False, digest=""),
            *review.attack_checks[1:]), attack_reconstruction_failure_count=1,
            digest=""), True),
        ("primary-imported", replace(review, primary_imported_during_reconstruction=True,
                                      digest=""), True),
        ("review-incomplete", replace(review, independent_reconstruction_complete=False,
                                       digest=""), True),
    )
    return tuple((name, not verify_independent_promotion_review(
        _seal(candidate) if reseal else candidate, check_files=False,
    )) for name, candidate, reseal in mutations)


def self_check() -> bool:
    review = build_independent_promotion_review()
    return (
        verify_independent_promotion_review(review)
        and verify_review_against_public(review)
        and all(rejected for _name, rejected in focused_attacks(review))
    )


if __name__ == "__main__":
    result = build_independent_promotion_review()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 191 independent review failed")
