"""Work 125: an exhaustive, explicitly bounded equational micro-atlas.

The executable cut is deliberately small.  It enumerates every labelled
magma of cardinality one, two, or three, quotients those tables independently
by carrier relabelling, and classifies a frozen panel of eight ETP laws.  A
second enumeration studies the literal nondegenerate globular panel

    |A0| = 1, |A1| = 2, |A2| = 3,

whose two maps A2 -> A1 are distinct surjective homomorphisms.  Conclusions
from either census remain bounded observations.  Static upstream ETP rows
are retained as a cross-check, not fetched or trusted at runtime.

Nothing here claims that testing sizes at most three decides an arbitrary
finite or general magma implication.  In particular, the coordinate and
diagonal towers below are equality controls, while the 1-2-3 tower panel is
an explicitly restricted model class.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from itertools import permutations, product
import json
from pathlib import Path
from typing import Callable, Iterable, Iterator


__all__ = [
    "ETP_LAW_ORDER",
    "EvidenceScope",
    "EvidenceVerdict",
    "TowerRank",
    "MagmaTerm",
    "MagmaLaw",
    "MagmaTable",
    "MagmaCountermodel",
    "ImplicationEvidence",
    "GraphReduction",
    "MagmaCensusCertificate",
    "Work124LawAdapterRow",
    "Work124AdapterCertificate",
    "OfficialETPCommitment",
    "LocalAtlasCertificate",
    "FiniteTower123",
    "TowerCounterexample",
    "TowerImplicationEvidence",
    "VerticalDescentEvidence",
    "NondegenerateTowerCertificate",
    "UnrestrictedTowerControl",
    "CoordinateTowerControl",
    "Work125MicroAtlasReport",
    "curated_laws",
    "enumerate_labeled_magmas",
    "relabel_magma",
    "magma_orbit",
    "canonical_magma",
    "law_satisfied",
    "first_law_failure",
    "is_magma_homomorphism",
    "enumerate_nondegenerate_towers_123",
    "canonical_tower_123",
    "tower_orbit_123",
    "build_magma_census",
    "build_work124_adapter",
    "build_official_etp_commitment",
    "build_local_atlas",
    "build_nondegenerate_tower_certificate",
    "build_unrestricted_tower_control",
    "build_coordinate_tower_control",
    "build_equational_micro_atlas_report",
]


WORK125_IDENTIFIER = "work125/equational-micro-atlas/v1"
IMMUTABLE_CAMPAIGN_ROOT = "94f3f619047176746d0155f31ec6dce429e13dbd"
WORK124_COMMIT = "1d4eca08281b330a146ad95cfb87a5836c946d5a"
WORK125_PHASE2_ENABLED = True
WORK125_LEAN_SOURCE_PATH = "env-lean/EnvLean/EquationalMicroAtlas.lean"
WORK125_LEAN_SOURCE_SHA256 = (
    "b5ddbbff799f8fe4dbf879de3287ecffb50d4afc602910323b05cc9cf6192a0e"
)
EXPECTED_SELECTED_CHILD_DIGESTS = (
    "35033afbfeb4c8b754e861d647e7c405b205adea513549d3b68b537d5b849582",
    "0c6b814aa3d2f302bf6af246e57f14edf4e2b2a0a5133be721f0e20f883a66ac",
    "5ba2f962e3de8b00a8b5f136df66877a2c5bac165bd6a690a236c63dfbf348a6",
    "c5e8a72a97bbddddf4bd6baf73d656ff83b717fd6c07bb852404443afe34474e",
    "af4f270dfd92402138aa1bebeae255fbc26bf07925443613ebd75a8aa05f7ca1",
    "8da2d7e3bc69b08fdf1a476a8fac6c653a84c426a131d82565a7ec2ff9d80421",
    "1cdcc0c1070ee5330e42ca78e072c8d6a055cb99f653e37b6cfcbf3453618666",
)
EXPECTED_REPORT_DIGEST = (
    "cb98af8061cd366d7036e75bb923341b3013f8e21dc0ea1c13dd6ad0048f56f3"
)

FROZEN_PREDECESSOR_PINS: tuple[tuple[str, str], ...] = (
    (
        "magma-per-dimension.md",
        "45c7c30693b89effb06554f93ed06037387140211865e60c7b63125676a5dc87",
    ),
    (
        "work-124.md",
        "1b162143e20632d93c5bb6656b0efc53cc71640d4a39e6e80d66483ec30b5821",
    ),
    (
        "apoly/dimensional_equational.py",
        "265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf",
    ),
)
FROZEN_SOURCE_PINS: tuple[tuple[str, str], ...] = (
    FROZEN_PREDECESSOR_PINS
    + (((WORK125_LEAN_SOURCE_PATH, WORK125_LEAN_SOURCE_SHA256),)
       if WORK125_PHASE2_ENABLED else ())
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _typed(value: object) -> object:
    if value is None:
        return ["none"]
    if type(value) is bool:
        return ["bool", value]
    if type(value) is int:
        return ["int", str(value)]
    if type(value) is str:
        return ["str", value]
    if isinstance(value, Enum):
        return [
            "enum",
            f"{type(value).__module__}.{type(value).__qualname__}",
            _typed(value.value),
        ]
    if is_dataclass(value):
        return [
            "dataclass",
            f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))]
             for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    if type(value) is dict:
        rows = [[_typed(key), _typed(item)] for key, item in value.items()]
        rows.sort(key=lambda row: json.dumps(row[0], sort_keys=True))
        return ["dict", rows]
    raise TypeError(f"unsupported canonical payload type: {type(value)!r}")


def _sha256(payload: object) -> str:
    encoded = json.dumps(
        _typed(payload), sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _exact(left: object, right: object) -> bool:
    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact(getattr(left, field.name), getattr(right, field.name))
            for field in fields(left)
        )
    if isinstance(left, Enum):
        return left is right
    if type(left) in (tuple, list):
        return len(left) == len(right) and all(
            _exact(a, b) for a, b in zip(left, right)
        )
    if type(left) is dict:
        if len(left) != len(right):
            return False
        return all(
            key in right and _exact(value, right[key])
            for key, value in left.items()
        )
    return bool(left == right)


def _exact_str_fields(value: object, names: tuple[str, ...]) -> bool:
    """Reject string subclasses (notably ``str``-valued enums) at seals."""

    return all(type(getattr(value, name)) is str for name in names)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError,
        AssertionError,
        AttributeError,
        IndexError,
        KeyError,
        OSError,
        TypeError,
        ValueError,
        ZeroDivisionError,
    ):
        return False


def _pins_verify() -> bool:
    try:
        return all(
            type(row) is tuple
            and len(row) == 2
            and type(row[0]) is str
            and _is_sha256(row[1])
            and (_root() / row[0]).is_file()
            and hashlib.sha256((_root() / row[0]).read_bytes()).hexdigest()
                == row[1]
            for row in FROZEN_SOURCE_PINS
        )
    except OSError:
        return False


def _release_boundary_verify() -> bool:
    return (
        type(IMMUTABLE_CAMPAIGN_ROOT) is str
        and IMMUTABLE_CAMPAIGN_ROOT
            == "94f3f619047176746d0155f31ec6dce429e13dbd"
        and type(WORK124_COMMIT) is str
        and WORK124_COMMIT
            == "1d4eca08281b330a146ad95cfb87a5836c946d5a"
        and type(WORK125_IDENTIFIER) is str
        and type(WORK125_PHASE2_ENABLED) is bool
        and type(WORK125_LEAN_SOURCE_PATH) is str
        and WORK125_LEAN_SOURCE_PATH
            == "env-lean/EnvLean/EquationalMicroAtlas.lean"
        and (
            (
                WORK125_PHASE2_ENABLED is False
                and WORK125_LEAN_SOURCE_SHA256
                    == "__WORK125_LEAN_SOURCE_SHA256__"
            )
            or (
                WORK125_PHASE2_ENABLED is True
                and _is_sha256(WORK125_LEAN_SOURCE_SHA256)
                and WORK125_LEAN_SOURCE_SHA256
                    == "b5ddbbff799f8fe4dbf879de3287ecffb50d4afc602910323b05cc9cf6192a0e"
                and FROZEN_SOURCE_PINS[-1]
                    == (WORK125_LEAN_SOURCE_PATH, WORK125_LEAN_SOURCE_SHA256)
            )
        )
        and (
            FROZEN_SOURCE_PINS == FROZEN_PREDECESSOR_PINS
            if WORK125_PHASE2_ENABLED is False
            else FROZEN_SOURCE_PINS
                == FROZEN_PREDECESSOR_PINS
                + ((WORK125_LEAN_SOURCE_PATH, WORK125_LEAN_SOURCE_SHA256),)
        )
        and _pins_verify()
    )


class EvidenceScope(str, Enum):
    GENERAL = "all-models"
    FINITE = "all-finite-models"
    BOUNDED_LOCAL = "bounded-local-cardinality-at-most-three"
    BOUNDED_TOWER_123 = "bounded-nondegenerate-tower-1-2-3"


class EvidenceVerdict(str, Enum):
    PROVED = "proved"
    REFUTED = "refuted"
    BOUNDED_OBSERVED = "bounded-observed"
    BOUNDED_ONLY = "bounded-tower-only"


class TowerRank(str, Enum):
    LOWER = "geometric-rank-1"
    UPPER = "geometric-rank-2"


_VARIABLES = ("x", "y", "z", "w")


@dataclass(frozen=True, slots=True)
class MagmaTerm:
    variable: str | None
    children: tuple["MagmaTerm", ...]

    @staticmethod
    def var(identifier: str) -> "MagmaTerm":
        return MagmaTerm(identifier, ())

    @staticmethod
    def mul(left: "MagmaTerm", right: "MagmaTerm") -> "MagmaTerm":
        return MagmaTerm(None, (left, right))

    def verifies(self) -> bool:
        return (
            type(self) is MagmaTerm
            and (
                (
                    type(self.variable) is str
                    and self.variable in _VARIABLES
                    and type(self.children) is tuple
                    and len(self.children) == 0
                )
                or (
                    self.variable is None
                    and type(self.children) is tuple
                    and len(self.children) == 2
                    and all(
                        type(child) is MagmaTerm and child.verifies()
                        for child in self.children
                    )
                )
            )
        )

    def variables(self) -> tuple[str, ...]:
        if self.variable is not None:
            return (self.variable,)
        return tuple(sorted(set(
            self.children[0].variables() + self.children[1].variables()
        )))

    def operation_nodes(self) -> int:
        if self.variable is not None:
            return 0
        return 1 + sum(child.operation_nodes() for child in self.children)


@dataclass(frozen=True, slots=True)
class MagmaLaw:
    identifier: str
    etp_number: int
    variables: tuple[str, ...]
    left: MagmaTerm
    right: MagmaTerm

    def verifies(self) -> bool:
        return (
            type(self) is MagmaLaw
            and type(self.identifier) is str
            and self.identifier == f"E{self.etp_number}"
            and type(self.etp_number) is int
            and not isinstance(self.etp_number, bool)
            and type(self.variables) is tuple
            and _exact(self.variables, tuple(
                variable for variable in _VARIABLES
                if variable in set(
                    self.left.variables() + self.right.variables()
                )
            ))
            and type(self.left) is MagmaTerm
            and type(self.right) is MagmaTerm
            and self.left.verifies()
            and self.right.verifies()
        )


def _v(identifier: str) -> MagmaTerm:
    return MagmaTerm.var(identifier)


def _m(left: MagmaTerm, right: MagmaTerm) -> MagmaTerm:
    return MagmaTerm.mul(left, right)


ETP_LAW_ORDER = ("E3", "E4", "E5", "E40", "E43", "E46", "E3722", "E4512")


def curated_laws() -> tuple[MagmaLaw, ...]:
    x, y, z, w = (_v(identifier) for identifier in _VARIABLES)
    rows = (
        MagmaLaw("E3", 3, ("x",), x, _m(x, x)),
        MagmaLaw("E4", 4, ("x", "y"), x, _m(x, y)),
        MagmaLaw("E5", 5, ("x", "y"), x, _m(y, x)),
        MagmaLaw("E40", 40, ("x", "y"), _m(x, x), _m(y, y)),
        MagmaLaw("E43", 43, ("x", "y"), _m(x, y), _m(y, x)),
        MagmaLaw("E46", 46, ("x", "y", "z", "w"), _m(x, y), _m(z, w)),
        MagmaLaw(
            "E3722", 3722, ("x", "y"),
            _m(x, y), _m(_m(x, y), _m(x, y)),
        ),
        MagmaLaw(
            "E4512", 4512, ("x", "y", "z"),
            _m(x, _m(y, z)), _m(_m(x, y), z),
        ),
    )
    if tuple(law.identifier for law in rows) != ETP_LAW_ORDER:
        raise AssertionError("curated law order drift")
    if not all(law.verifies() for law in rows):
        raise AssertionError("invalid curated law")
    return rows


@dataclass(frozen=True, slots=True)
class MagmaTable:
    order: int
    outputs: tuple[int, ...]

    def verifies(self) -> bool:
        return (
            type(self) is MagmaTable
            and type(self.order) is int
            and not isinstance(self.order, bool)
            and self.order > 0
            and type(self.outputs) is tuple
            and len(self.outputs) == self.order * self.order
            and all(
                type(value) is int
                and not isinstance(value, bool)
                and 0 <= value < self.order
                for value in self.outputs
            )
        )

    def mul(self, left: int, right: int) -> int:
        if not self.verifies():
            raise ValueError("invalid magma")
        if type(left) is not int or type(right) is not int:
            raise TypeError("magma inputs must be exact integers")
        if not (0 <= left < self.order and 0 <= right < self.order):
            raise ValueError("magma input out of range")
        return self.outputs[self.order * left + right]


def enumerate_labeled_magmas(order: int) -> Iterator[MagmaTable]:
    if type(order) is not int or isinstance(order, bool) or order <= 0:
        raise ValueError("order must be one positive exact integer")
    for outputs in product(range(order), repeat=order * order):
        yield MagmaTable(order, outputs)


def _permutations(order: int) -> tuple[tuple[int, ...], ...]:
    return tuple(permutations(range(order)))


def relabel_magma(
    magma: MagmaTable, permutation: tuple[int, ...]
) -> MagmaTable:
    if type(magma) is not MagmaTable or not magma.verifies():
        raise TypeError("relabel needs one valid exact magma")
    if (
        type(permutation) is not tuple
        or permutation not in _permutations(magma.order)
    ):
        raise ValueError("invalid carrier permutation")
    outputs = [0] * (magma.order * magma.order)
    for left in range(magma.order):
        for right in range(magma.order):
            outputs[
                magma.order * permutation[left] + permutation[right]
            ] = permutation[
                magma.outputs[magma.order * left + right]
            ]
    return MagmaTable(magma.order, tuple(outputs))


def magma_orbit(magma: MagmaTable) -> tuple[MagmaTable, ...]:
    return tuple(sorted(
        {relabel_magma(magma, permutation)
         for permutation in _permutations(magma.order)},
        key=lambda row: row.outputs,
    ))


def canonical_magma(magma: MagmaTable) -> MagmaTable:
    return magma_orbit(magma)[0]


@lru_cache(maxsize=3)
def _labeled_magmas(order: int) -> tuple[MagmaTable, ...]:
    if order not in (1, 2, 3):
        raise ValueError("cached Work-125 census only covers orders 1, 2, 3")
    return tuple(enumerate_labeled_magmas(order))


@lru_cache(maxsize=3)
def _canonical_magmas(order: int) -> tuple[MagmaTable, ...]:
    return tuple(sorted(
        {canonical_magma(magma) for magma in _labeled_magmas(order)},
        key=lambda row: row.outputs,
    ))


def _evaluate_term(
    term: MagmaTerm,
    magma: MagmaTable,
    valuation: tuple[int, ...],
    variables: tuple[str, ...],
) -> int:
    if term.variable is not None:
        return valuation[variables.index(term.variable)]
    left = _evaluate_term(term.children[0], magma, valuation, variables)
    right = _evaluate_term(term.children[1], magma, valuation, variables)
    return magma.outputs[magma.order * left + right]


def first_law_failure(
    magma: MagmaTable, law: MagmaLaw
) -> tuple[tuple[int, ...], int, int] | None:
    if type(magma) is not MagmaTable or not magma.verifies():
        raise TypeError("law evaluation needs one valid exact magma")
    if type(law) is not MagmaLaw or not law.verifies():
        raise TypeError("law evaluation needs one valid exact law")
    for valuation in product(range(magma.order), repeat=len(law.variables)):
        left = _evaluate_term(law.left, magma, valuation, law.variables)
        right = _evaluate_term(law.right, magma, valuation, law.variables)
        if left != right:
            return (valuation, left, right)
    return None


def law_satisfied(magma: MagmaTable, law: MagmaLaw) -> bool:
    return first_law_failure(magma, law) is None


def _theory_mask(magma: MagmaTable, laws: tuple[MagmaLaw, ...]) -> int:
    mask = 0
    for index, law in enumerate(laws):
        if law_satisfied(magma, law):
            mask |= 1 << index
    return mask


@lru_cache(maxsize=None)
def _curated_theory_mask(magma: MagmaTable) -> int:
    return _theory_mask(magma, curated_laws())


@dataclass(frozen=True, slots=True)
class MagmaCensusCertificate:
    identifier: str
    orders: tuple[int, ...]
    labeled_counts: tuple[tuple[int, int], ...]
    canonical_counts: tuple[tuple[int, int], ...]
    orbit_histograms: tuple[tuple[int, tuple[tuple[int, int], ...]], ...]
    labeled_total: int
    canonical_total: int
    digest: str

    def verifies(self) -> bool:
        return _fails_closed(lambda: (
            type(self) is MagmaCensusCertificate
            and _exact_str_fields(self, ("identifier", "digest"))
            and self.identifier == "work125/magma-census/1-2-3/v1"
            and _exact(self.orders, (1, 2, 3))
            and _exact(self.labeled_counts, ((1, 1), (2, 16), (3, 19683)))
            and _exact(self.canonical_counts, ((1, 1), (2, 10), (3, 3330)))
            and _exact(self.orbit_histograms, (
                (1, ((1, 1),)),
                (2, ((1, 4), (2, 6))),
                (3, ((1, 3), (2, 12), (3, 78), (6, 3237))),
            ))
            and _exact(self.labeled_total, 19700)
            and _exact(self.canonical_total, 3341)
            and sum(count for _, count in self.labeled_counts)
                == self.labeled_total == 19700
            and sum(count for _, count in self.canonical_counts)
                == self.canonical_total == 3341
            and type(self.orbit_histograms) is tuple
            and all(
                type(order) is int
                and type(rows) is tuple
                and sum(size * count for size, count in rows)
                    == dict(self.labeled_counts)[order]
                and sum(count for _, count in rows)
                    == dict(self.canonical_counts)[order]
                for order, rows in self.orbit_histograms
            )
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
            and _release_boundary_verify()
        ))


def build_magma_census() -> MagmaCensusCertificate:
    labeled_counts: list[tuple[int, int]] = []
    canonical_counts: list[tuple[int, int]] = []
    histograms: list[tuple[int, tuple[tuple[int, int], ...]]] = []
    for order in (1, 2, 3):
        labeled = _labeled_magmas(order)
        canonical = _canonical_magmas(order)
        histogram: dict[int, int] = {}
        for representative in canonical:
            orbit_size = len(magma_orbit(representative))
            histogram[orbit_size] = histogram.get(orbit_size, 0) + 1
        labeled_counts.append((order, len(labeled)))
        canonical_counts.append((order, len(canonical)))
        histograms.append((order, tuple(sorted(histogram.items()))))
    provisional = MagmaCensusCertificate(
        "work125/magma-census/1-2-3/v1",
        (1, 2, 3),
        tuple(labeled_counts),
        tuple(canonical_counts),
        tuple(histograms),
        sum(count for _, count in labeled_counts),
        sum(count for _, count in canonical_counts),
        "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid magma census")
    return sealed


def _to_work124_term(term: MagmaTerm, signature: object) -> object:
    from . import dimensional_equational as de

    if term.variable is not None:
        return de.Term.variable(term.variable, "U")
    return de.Term.application(
        signature,
        "mul",
        (
            _to_work124_term(term.children[0], signature),
            _to_work124_term(term.children[1], signature),
        ),
    )


@dataclass(frozen=True, slots=True)
class Work124LawAdapterRow:
    source_identifier: str
    translated_law: object
    syntactic_key_digest: str

    def verifies(self, source: MagmaLaw, signature: object) -> bool:
        from . import dimensional_equational as de

        expected_context = tuple(
            de.VariableDecl(variable, "U") for variable in source.variables
        )
        expected = de.Law(
            f"work125-adapter-{source.identifier}",
            expected_context,
            _to_work124_term(source.left, signature),
            _to_work124_term(source.right, signature),
            de.LawScope.BOUNDED_PANEL,
        )
        return (
            type(self) is Work124LawAdapterRow
            and _exact_str_fields(
                self, ("source_identifier", "syntactic_key_digest")
            )
            and self.source_identifier == source.identifier
            and type(self.translated_law) is de.Law
            and self.translated_law.verifies(signature)
            and _exact(self.translated_law, expected)
            and _is_sha256(self.syntactic_key_digest)
            and self.syntactic_key_digest
                == _sha256(self.translated_law.syntactic_key)
            and self.translated_law.left.operation_node_count()
                == source.left.operation_nodes()
            and self.translated_law.right.operation_node_count()
                == source.right.operation_nodes()
        )


@dataclass(frozen=True, slots=True)
class Work124AdapterCertificate:
    identifier: str
    signature: object
    rows: tuple[Work124LawAdapterRow, ...]
    source_module_sha256: str
    digest: str

    def verifies(self) -> bool:
        from . import dimensional_equational as de

        laws = curated_laws()
        expected_signature = de.magma_signature()
        return _fails_closed(lambda: (
            type(self) is Work124AdapterCertificate
            and _exact_str_fields(
                self, ("identifier", "source_module_sha256", "digest")
            )
            and self.identifier == "work125/work124-law-adapter/v1"
            and type(self.signature) is de.FiniteSignature
            and self.signature.verifies()
            and _exact(self.signature, expected_signature)
            and type(self.rows) is tuple
            and len(self.rows) == len(laws) == 8
            and all(
                type(row) is Work124LawAdapterRow
                and row.verifies(law, self.signature)
                for row, law in zip(self.rows, laws)
            )
            and self.source_module_sha256
                == dict(FROZEN_SOURCE_PINS)["apoly/dimensional_equational.py"]
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
            and _release_boundary_verify()
        ))


def build_work124_adapter() -> Work124AdapterCertificate:
    from . import dimensional_equational as de

    signature = de.magma_signature()
    rows = []
    for law in curated_laws():
        translated = de.Law(
            f"work125-adapter-{law.identifier}",
            tuple(de.VariableDecl(variable, "U") for variable in law.variables),
            _to_work124_term(law.left, signature),
            _to_work124_term(law.right, signature),
            de.LawScope.BOUNDED_PANEL,
        )
        rows.append(Work124LawAdapterRow(
            law.identifier,
            translated,
            _sha256(translated.syntactic_key),
        ))
    provisional = Work124AdapterCertificate(
        "work125/work124-law-adapter/v1",
        signature,
        tuple(rows),
        dict(FROZEN_SOURCE_PINS)["apoly/dimensional_equational.py"],
        "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid Work-124 adapter")
    return sealed


_OFFICIAL_MATRIX: tuple[tuple[bool, ...], ...] = (
    (True, False, False, False, False, False, True, False),
    (True, True, False, False, False, False, True, True),
    (True, False, True, False, False, False, True, True),
    (False, False, False, True, False, False, False, False),
    (False, False, False, False, True, False, False, False),
    (False, False, False, True, True, True, True, True),
    (False, False, False, False, False, False, True, False),
    (False, False, False, False, False, False, False, True),
)

_CARDINALITY_TWO_MATRIX: tuple[tuple[bool, ...], ...] = (
    (True, False, False, False, False, False, True, True),
    (True, True, False, False, False, False, True, True),
    (True, False, True, False, False, False, True, True),
    (False, False, False, True, False, False, False, False),
    (False, False, False, False, True, False, False, False),
    (False, False, False, True, True, True, True, True),
    (False, False, False, False, False, False, True, True),
    (False, False, False, False, False, False, False, True),
)

_LOCAL_LABELED_DISTRIBUTION = (
    (1, 255, 1),
    (2, 0, 2), (2, 8, 4), (2, 16, 2), (2, 152, 2),
    (2, 195, 1), (2, 197, 1), (2, 209, 2), (2, 248, 2),
    (3, 0, 15798), (3, 8, 2106), (3, 16, 546), (3, 24, 66),
    (3, 64, 324), (3, 65, 676), (3, 80, 36), (3, 81, 18),
    (3, 128, 12), (3, 144, 27), (3, 152, 12), (3, 192, 12),
    (3, 193, 24), (3, 195, 1), (3, 197, 1), (3, 208, 12),
    (3, 209, 9), (3, 248, 3),
)

_LOCAL_CANONICAL_DISTRIBUTION = (
    (1, 255, 1),
    (2, 0, 2), (2, 8, 2), (2, 16, 1), (2, 152, 1),
    (2, 195, 1), (2, 197, 1), (2, 209, 1), (2, 248, 1),
    (3, 0, 2649), (3, 8, 363), (3, 16, 94), (3, 24, 12),
    (3, 64, 54), (3, 65, 123), (3, 80, 6), (3, 81, 5),
    (3, 128, 2), (3, 144, 5), (3, 152, 2), (3, 192, 2),
    (3, 193, 6), (3, 195, 1), (3, 197, 1), (3, 208, 2),
    (3, 209, 2), (3, 248, 1),
)


@dataclass(frozen=True, slots=True)
class OfficialETPCommitment:
    identifier: str
    release_tag: str
    commit: str
    queried_main_commit: str
    queried_snapshot_label: str
    equations_url: str
    equations_sha256: str
    basic_lean_url: str
    basic_lean_sha256: str
    general_outcomes_url: str
    general_outcomes_sha256: str
    finite_outcomes_url: str
    finite_outcomes_sha256: str
    deployed_explorer_commit: str
    deployed_general_url: str
    deployed_general_sha256: str
    deployed_finite_url: str
    deployed_finite_sha256: str
    law_order: tuple[str, ...]
    basic_schema_lines: tuple[tuple[str, int], ...]
    general_matrix: tuple[tuple[bool, ...], ...]
    finite_matrix: tuple[tuple[bool, ...], ...]
    runtime_network_used: bool
    digest: str

    def verifies(self) -> bool:
        return _fails_closed(lambda: (
            type(self) is OfficialETPCommitment
            and _exact_str_fields(self, (
                "identifier", "release_tag", "commit",
                "queried_main_commit", "queried_snapshot_label",
                "equations_url", "equations_sha256", "basic_lean_url",
                "basic_lean_sha256", "general_outcomes_url",
                "general_outcomes_sha256", "finite_outcomes_url",
                "finite_outcomes_sha256", "deployed_explorer_commit",
                "deployed_general_url", "deployed_general_sha256",
                "deployed_finite_url", "deployed_finite_sha256", "digest",
            ))
            and self.identifier == "work125/official-etp-static-crosscheck/v1"
            and self.release_tag == "arxiv_v2"
            and self.commit == "14cf5e235384d0aea262b8580892a783100b3daf"
            and self.queried_main_commit
                == "e5a88a1479011ece4aad8e3c2e7e5c0ebc0a5b2a"
            and self.queried_snapshot_label == "earlier-queried-snapshot"
            and self.equations_url
                == "https://raw.githubusercontent.com/teorth/equational_theories/arxiv_v2/data/equations.txt"
            and self.equations_sha256
                == "e30e1a6735011ff36fdb228d37b232eb7cda9d4a836cbbefc69c07e6871c8010"
            and self.basic_lean_url
                == "https://raw.githubusercontent.com/teorth/equational_theories/arxiv_v2/equational_theories/Equations/Basic.lean"
            and self.basic_lean_sha256
                == "ae433a070f66bed42fb1239979b9d5b2d3a9aa7594b58e825c13bdb6113cb196"
            and self.general_outcomes_url
                == "https://teorth.github.io/equational_theories/raw_data/general_outcomes.json.gz"
            and self.general_outcomes_sha256
                == "5ce9485eea934a13e481a6d8179a45d542820e3ac9b75086afb11ada5ab0d6e5"
            and self.finite_outcomes_url
                == "https://teorth.github.io/equational_theories/raw_data/finite_outcomes.json.gz"
            and self.finite_outcomes_sha256
                == "257f9e97bac460e3dcdb74469d95783a640c797d8d3423b8e9dbef95e5db52d5"
            and self.deployed_explorer_commit
                == "730c20724c9f076eec1c1a98eec232a0ea8f4c5c"
            and self.deployed_general_url
                == "https://teorth.github.io/equational_theories/implications/graph.json"
            and self.deployed_general_sha256
                == "9b6a7858e2922d00a090f8a96c2edc5f93523a785c8c60eae020ab00c0716751"
            and self.deployed_finite_url
                == "https://teorth.github.io/equational_theories/implications/finite_graph.json"
            and self.deployed_finite_sha256
                == "d609274eeb8289cf28596463626c1e6e3af21c24f76a5bb06167ef6a88a2f679"
            and _exact(self.law_order, ETP_LAW_ORDER)
            and _exact(self.basic_schema_lines, (
                ("E3", 21), ("E4", 24), ("E5", 27), ("E40", 55),
                ("E43", 63), ("E46", 69), ("E3722", 126),
                ("E4512", 143),
            ))
            and _exact(self.general_matrix, _OFFICIAL_MATRIX)
            and _exact(self.finite_matrix, _OFFICIAL_MATRIX)
            and self.runtime_network_used is False
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
        ))


def build_official_etp_commitment() -> OfficialETPCommitment:
    provisional = OfficialETPCommitment(
        "work125/official-etp-static-crosscheck/v1",
        "arxiv_v2",
        "14cf5e235384d0aea262b8580892a783100b3daf",
        "e5a88a1479011ece4aad8e3c2e7e5c0ebc0a5b2a",
        "earlier-queried-snapshot",
        "https://raw.githubusercontent.com/teorth/equational_theories/arxiv_v2/data/equations.txt",
        "e30e1a6735011ff36fdb228d37b232eb7cda9d4a836cbbefc69c07e6871c8010",
        "https://raw.githubusercontent.com/teorth/equational_theories/arxiv_v2/equational_theories/Equations/Basic.lean",
        "ae433a070f66bed42fb1239979b9d5b2d3a9aa7594b58e825c13bdb6113cb196",
        "https://teorth.github.io/equational_theories/raw_data/general_outcomes.json.gz",
        "5ce9485eea934a13e481a6d8179a45d542820e3ac9b75086afb11ada5ab0d6e5",
        "https://teorth.github.io/equational_theories/raw_data/finite_outcomes.json.gz",
        "257f9e97bac460e3dcdb74469d95783a640c797d8d3423b8e9dbef95e5db52d5",
        "730c20724c9f076eec1c1a98eec232a0ea8f4c5c",
        "https://teorth.github.io/equational_theories/implications/graph.json",
        "9b6a7858e2922d00a090f8a96c2edc5f93523a785c8c60eae020ab00c0716751",
        "https://teorth.github.io/equational_theories/implications/finite_graph.json",
        "d609274eeb8289cf28596463626c1e6e3af21c24f76a5bb06167ef6a88a2f679",
        ETP_LAW_ORDER,
        (
            ("E3", 21), ("E4", 24), ("E5", 27), ("E40", 55),
            ("E43", 63), ("E46", 69), ("E3722", 126),
            ("E4512", 143),
        ),
        _OFFICIAL_MATRIX,
        _OFFICIAL_MATRIX,
        False,
        "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid static ETP commitment")
    return sealed


@dataclass(frozen=True, slots=True)
class MagmaCountermodel:
    source_identifier: str
    target_identifier: str
    magma: MagmaTable
    failing_valuation: tuple[int, ...]
    left_value: int
    right_value: int

    def verifies(self, source: MagmaLaw, target: MagmaLaw) -> bool:
        failure = first_law_failure(self.magma, target)
        return (
            type(self) is MagmaCountermodel
            and _exact_str_fields(
                self, ("source_identifier", "target_identifier")
            )
            and self.source_identifier == source.identifier
            and self.target_identifier == target.identifier
            and type(self.magma) is MagmaTable
            and self.magma.verifies()
            and law_satisfied(self.magma, source)
            and failure is not None
            and _exact(
                (self.failing_valuation, self.left_value, self.right_value),
                failure,
            )
        )


@dataclass(frozen=True, slots=True)
class ImplicationEvidence:
    source_identifier: str
    target_identifier: str
    bounded_local_holds: bool
    official_general_holds: bool
    official_finite_holds: bool
    strongest_scope: EvidenceScope
    verdict: EvidenceVerdict
    premise_support_labeled: int
    premise_support_canonical: int
    countermodel: MagmaCountermodel | None

    def verifies(
        self,
        source: MagmaLaw,
        target: MagmaLaw,
        expected_bounded: bool,
        expected_general: bool,
        expected_finite: bool,
    ) -> bool:
        positive = expected_bounded
        return (
            type(self) is ImplicationEvidence
            and _exact_str_fields(
                self, ("source_identifier", "target_identifier")
            )
            and self.source_identifier == source.identifier
            and self.target_identifier == target.identifier
            and type(self.bounded_local_holds) is bool
            and self.bounded_local_holds is expected_bounded
            and type(self.official_general_holds) is bool
            and self.official_general_holds is expected_general
            and type(self.official_finite_holds) is bool
            and self.official_finite_holds is expected_finite
            and self.strongest_scope is EvidenceScope.GENERAL
            and self.verdict
                is (EvidenceVerdict.PROVED if positive
                    else EvidenceVerdict.REFUTED)
            and type(self.premise_support_labeled) is int
            and not isinstance(self.premise_support_labeled, bool)
            and self.premise_support_labeled > 0
            and type(self.premise_support_canonical) is int
            and not isinstance(self.premise_support_canonical, bool)
            and self.premise_support_canonical > 0
            and (
                self.countermodel is None if positive
                else type(self.countermodel) is MagmaCountermodel
                and self.countermodel.verifies(source, target)
            )
        )


@dataclass(frozen=True, slots=True)
class GraphReduction:
    identifier: str
    law_order: tuple[str, ...]
    equivalence_classes: tuple[tuple[str, ...], ...]
    cover_edges: tuple[tuple[str, str], ...]
    strict_quotient_edges: int
    digest: str

    def verifies_against(
        self, matrix: tuple[tuple[bool, ...], ...], identifier: str
    ) -> bool:
        expected = _build_graph_reduction(identifier, matrix)
        return (
            type(self) is GraphReduction
            and type(identifier) is str
            and _exact_str_fields(self, ("identifier", "digest"))
            and self.identifier == identifier
            and _exact(self, expected)
            and _is_sha256(self.digest)
        )


def _build_graph_reduction(
    identifier: str, matrix: tuple[tuple[bool, ...], ...]
) -> GraphReduction:
    if (
        type(matrix) is not tuple
        or len(matrix) != 8
        or any(type(row) is not tuple or len(row) != 8 for row in matrix)
        or any(type(value) is not bool for row in matrix for value in row)
    ):
        raise TypeError("graph reduction needs one exact 8 by 8 Boolean matrix")
    unseen = set(range(8))
    classes: list[tuple[int, ...]] = []
    while unseen:
        first = min(unseen)
        component = tuple(
            index for index in sorted(unseen)
            if matrix[first][index] and matrix[index][first]
        )
        if not component:
            raise AssertionError("implication matrix is not reflexive")
        classes.append(component)
        unseen.difference_update(component)
    strict = {
        (left, right)
        for left in range(len(classes))
        for right in range(len(classes))
        if left != right and matrix[classes[left][0]][classes[right][0]]
    }
    covers = tuple(sorted(
        (ETP_LAW_ORDER[classes[left][0]], ETP_LAW_ORDER[classes[right][0]])
        for left, right in strict
        if not any(
            middle not in (left, right)
            and (left, middle) in strict
            and (middle, right) in strict
            for middle in range(len(classes))
        )
    ))
    provisional = GraphReduction(
        identifier,
        ETP_LAW_ORDER,
        tuple(tuple(ETP_LAW_ORDER[index] for index in row) for row in classes),
        covers,
        len(strict),
        "",
    )
    return replace(provisional, digest=_sha256(provisional))


@dataclass(frozen=True, slots=True)
class LocalAtlasCertificate:
    identifier: str
    law_order: tuple[str, ...]
    bounded_matrix: tuple[tuple[bool, ...], ...]
    cardinality_two_matrix: tuple[tuple[bool, ...], ...]
    exact_size_two_matrix: tuple[tuple[bool, ...], ...]
    exact_size_three_matrix: tuple[tuple[bool, ...], ...]
    official_general_matrix: tuple[tuple[bool, ...], ...]
    official_finite_matrix: tuple[tuple[bool, ...], ...]
    premise_support_labeled: tuple[int, ...]
    premise_support_canonical: tuple[int, ...]
    cardinality_two_premise_support_labeled: tuple[int, ...]
    labeled_theory_distribution: tuple[tuple[int, int, int], ...]
    canonical_theory_distribution: tuple[tuple[int, int, int], ...]
    evidence: tuple[ImplicationEvidence, ...]
    bounded_only_edges: tuple[tuple[str, str], ...]
    size_three_repairs: tuple[MagmaCountermodel, ...]
    general_reduction: GraphReduction
    cardinality_two_reduction: GraphReduction
    digest: str

    def verifies(self) -> bool:
        laws = curated_laws()
        official = build_official_etp_commitment()
        return _fails_closed(lambda: (
            type(self) is LocalAtlasCertificate
            and _exact_str_fields(self, ("identifier", "digest"))
            and self.identifier == "work125/local-magma-atlas/cardinality-1-2-3/v1"
            and _exact(self.law_order, ETP_LAW_ORDER)
            and _exact(self.bounded_matrix, _OFFICIAL_MATRIX)
            and _exact(self.cardinality_two_matrix, _CARDINALITY_TWO_MATRIX)
            and _exact(self.exact_size_two_matrix, _CARDINALITY_TWO_MATRIX)
            and _exact(self.exact_size_three_matrix, _OFFICIAL_MATRIX)
            and _exact(self.official_general_matrix, official.general_matrix)
            and _exact(self.official_finite_matrix, official.finite_matrix)
            and _exact(
                self.premise_support_labeled,
                (734, 3, 3, 2196, 738, 6, 1123, 122),
            )
            and _exact(
                self.premise_support_canonical,
                (142, 3, 3, 383, 134, 3, 208, 30),
            )
            and _exact(
                self.cardinality_two_premise_support_labeled,
                (5, 2, 2, 9, 9, 3, 7, 9),
            )
            and _exact(
                self.labeled_theory_distribution,
                _LOCAL_LABELED_DISTRIBUTION,
            )
            and _exact(
                self.canonical_theory_distribution,
                _LOCAL_CANONICAL_DISTRIBUTION,
            )
            and type(self.evidence) is tuple
            and len(self.evidence) == 64
            and all(
                evidence.verifies(
                    laws[index // 8],
                    laws[index % 8],
                    self.bounded_matrix[index // 8][index % 8],
                    self.official_general_matrix[index // 8][index % 8],
                    self.official_finite_matrix[index // 8][index % 8],
                )
                and evidence.premise_support_labeled
                    == self.premise_support_labeled[index // 8]
                and evidence.premise_support_canonical
                    == self.premise_support_canonical[index // 8]
                for index, evidence in enumerate(self.evidence)
            )
            and _exact(
                self.bounded_only_edges,
                (("E3", "E4512"), ("E3722", "E4512")),
            )
            and type(self.size_three_repairs) is tuple
            and len(self.size_three_repairs) == 2
            and all(
                countermodel.verifies(
                    laws[ETP_LAW_ORDER.index(source)],
                    laws[ETP_LAW_ORDER.index(target)],
                )
                and countermodel.magma.order == 3
                for countermodel, (source, target) in zip(
                    self.size_three_repairs, self.bounded_only_edges
                )
            )
            and self.general_reduction.verifies_against(
                self.official_general_matrix,
                "work125/reduction/general/v1",
            )
            and self.cardinality_two_reduction.verifies_against(
                self.cardinality_two_matrix,
                "work125/reduction/cardinality-at-most-two/v1",
            )
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
            and _release_boundary_verify()
        ))


def _matrix_from_masks(masks: Iterable[int]) -> tuple[tuple[bool, ...], ...]:
    materialized = tuple(masks)
    return tuple(
        tuple(
            all(not (mask & (1 << source)) or bool(mask & (1 << target))
                for mask in materialized)
            for target in range(8)
        )
        for source in range(8)
    )


def build_local_atlas() -> LocalAtlasCertificate:
    laws = curated_laws()
    labeled_rows: list[tuple[int, MagmaTable, int]] = []
    canonical_rows: list[tuple[int, MagmaTable, int]] = []
    for order in (1, 2, 3):
        labeled = _labeled_magmas(order)
        labeled_rows.extend(
            (order, magma, _curated_theory_mask(magma)) for magma in labeled
        )
        canonical_rows.extend(
            (order, magma, _curated_theory_mask(magma))
            for magma in _canonical_magmas(order)
        )
    bounded_matrix = _matrix_from_masks(mask for _, _, mask in labeled_rows)
    if bounded_matrix != _OFFICIAL_MATRIX:
        raise AssertionError("bounded atlas no longer matches frozen ETP rows")
    supports_labeled = tuple(
        sum(bool(mask & (1 << index)) for _, _, mask in labeled_rows)
        for index in range(8)
    )
    supports_canonical = tuple(
        sum(bool(mask & (1 << index)) for _, _, mask in canonical_rows)
        for index in range(8)
    )
    cardinality_two_rows = tuple(
        row for row in labeled_rows if row[0] <= 2
    )
    cardinality_two_matrix = _matrix_from_masks(
        mask for _, _, mask in cardinality_two_rows
    )
    if cardinality_two_matrix != _CARDINALITY_TWO_MATRIX:
        raise AssertionError("cardinality-two atlas drift")
    exact_size_two_matrix = _matrix_from_masks(
        mask for order, _, mask in labeled_rows if order == 2
    )
    exact_size_three_matrix = _matrix_from_masks(
        mask for order, _, mask in labeled_rows if order == 3
    )
    if (
        exact_size_two_matrix != _CARDINALITY_TWO_MATRIX
        or exact_size_three_matrix != _OFFICIAL_MATRIX
    ):
        raise AssertionError("exact-size local controls drift")
    cardinality_two_supports = tuple(
        sum(bool(mask & (1 << index))
            for _, _, mask in cardinality_two_rows)
        for index in range(8)
    )
    def distribution(
        rows: Iterable[tuple[int, MagmaTable, int]]
    ) -> tuple[tuple[int, int, int], ...]:
        counts: dict[tuple[int, int], int] = {}
        for order, _, mask in rows:
            counts[(order, mask)] = counts.get((order, mask), 0) + 1
        return tuple(
            (order, mask, count)
            for (order, mask), count in sorted(counts.items())
        )
    evidence: list[ImplicationEvidence] = []
    for source_index, source in enumerate(laws):
        for target_index, target in enumerate(laws):
            positive = bounded_matrix[source_index][target_index]
            countermodel = None
            if not positive:
                for _, magma, mask in labeled_rows:
                    if (
                        mask & (1 << source_index)
                        and not mask & (1 << target_index)
                    ):
                        failure = first_law_failure(magma, target)
                        if failure is None:
                            raise AssertionError("missing target failure")
                        countermodel = MagmaCountermodel(
                            source.identifier,
                            target.identifier,
                            magma,
                            failure[0],
                            failure[1],
                            failure[2],
                        )
                        break
                if countermodel is None:
                    raise AssertionError("missing local countermodel")
            evidence.append(ImplicationEvidence(
                source.identifier,
                target.identifier,
                positive,
                _OFFICIAL_MATRIX[source_index][target_index],
                _OFFICIAL_MATRIX[source_index][target_index],
                EvidenceScope.GENERAL,
                EvidenceVerdict.PROVED if positive else EvidenceVerdict.REFUTED,
                supports_labeled[source_index],
                supports_canonical[source_index],
                countermodel,
            ))
    bounded_only_edges = tuple(
        (ETP_LAW_ORDER[source], ETP_LAW_ORDER[target])
        for source in range(8)
        for target in range(8)
        if cardinality_two_matrix[source][target]
        and not bounded_matrix[source][target]
    )
    size_three_repairs = []
    for source_identifier, target_identifier in bounded_only_edges:
        source_index = ETP_LAW_ORDER.index(source_identifier)
        target_index = ETP_LAW_ORDER.index(target_identifier)
        for order, magma, mask in labeled_rows:
            if (
                order == 3
                and mask & (1 << source_index)
                and not mask & (1 << target_index)
            ):
                failure = first_law_failure(magma, laws[target_index])
                if failure is None:
                    raise AssertionError("missing size-three repair")
                size_three_repairs.append(MagmaCountermodel(
                    source_identifier,
                    target_identifier,
                    magma,
                    failure[0], failure[1], failure[2],
                ))
                break
    provisional = LocalAtlasCertificate(
        "work125/local-magma-atlas/cardinality-1-2-3/v1",
        ETP_LAW_ORDER,
        bounded_matrix,
        cardinality_two_matrix,
        exact_size_two_matrix,
        exact_size_three_matrix,
        _OFFICIAL_MATRIX,
        _OFFICIAL_MATRIX,
        supports_labeled,
        supports_canonical,
        cardinality_two_supports,
        distribution(labeled_rows),
        distribution(canonical_rows),
        tuple(evidence),
        bounded_only_edges,
        tuple(size_three_repairs),
        _build_graph_reduction(
            "work125/reduction/general/v1", _OFFICIAL_MATRIX
        ),
        _build_graph_reduction(
            "work125/reduction/cardinality-at-most-two/v1",
            cardinality_two_matrix,
        ),
        "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid local atlas")
    return sealed


def is_magma_homomorphism(
    source: MagmaTable,
    target: MagmaTable,
    mapping: tuple[int, ...],
) -> bool:
    if (
        type(source) is not MagmaTable
        or type(target) is not MagmaTable
        or not source.verifies()
        or not target.verifies()
        or type(mapping) is not tuple
        or len(mapping) != source.order
        or any(
            type(value) is not int
            or isinstance(value, bool)
            or not 0 <= value < target.order
            for value in mapping
        )
    ):
        return False
    return all(
        mapping[source.outputs[source.order * left + right]]
            == target.outputs[
                target.order * mapping[left] + mapping[right]
            ]
        for left in range(source.order)
        for right in range(source.order)
    )


@dataclass(frozen=True, slots=True)
class FiniteTower123:
    lower: MagmaTable
    upper: MagmaTable
    source: tuple[int, ...]
    target: tuple[int, ...]

    def verifies(self) -> bool:
        return (
            type(self) is FiniteTower123
            and type(self.lower) is MagmaTable
            and self.lower.verifies()
            and self.lower.order == 2
            and type(self.upper) is MagmaTable
            and self.upper.verifies()
            and self.upper.order == 3
            and type(self.source) is tuple
            and type(self.target) is tuple
            and len(self.source) == len(self.target) == 3
            and all(
                type(value) is int
                for value in self.source + self.target
            )
            and set(self.source) == set(self.target) == {0, 1}
            and self.source != self.target
            and is_magma_homomorphism(
                self.upper, self.lower, self.source
            )
            and is_magma_homomorphism(
                self.upper, self.lower, self.target
            )
        )


@lru_cache(maxsize=1)
def _labeled_towers_123() -> tuple[FiniteTower123, ...]:
    """Enumerate the exact labelled 1-2-3 panel.

    Rank zero is the unique one-element magma and its two maps from rank one
    are unique.  Thus globularity is literal.  Nondegeneracy is imposed at
    the only possible place in this carrier cut: the two rank-two boundaries
    are distinct and individually surjective.
    """

    surjections = tuple(
        mapping for mapping in product(range(2), repeat=3)
        if set(mapping) == {0, 1}
    )
    lowers = _labeled_magmas(2)
    rows: list[FiniteTower123] = []
    for upper in _labeled_magmas(3):
        for lower in lowers:
            compatible = tuple(
                mapping for mapping in surjections
                if all(
                    mapping[upper.outputs[3 * left + right]]
                        == lower.outputs[
                            2 * mapping[left] + mapping[right]
                        ]
                    for left in range(3)
                    for right in range(3)
                )
            )
            for source in compatible:
                for target in compatible:
                    if source != target:
                        rows.append(FiniteTower123(
                            lower, upper, source, target
                        ))
    return tuple(rows)


def enumerate_nondegenerate_towers_123() -> Iterator[FiniteTower123]:
    """Yield the cached exact labelled nondegenerate 1-2-3 panel."""

    yield from _labeled_towers_123()


def _relabel_map(
    mapping: tuple[int, ...],
    source_permutation: tuple[int, ...],
    target_permutation: tuple[int, ...],
) -> tuple[int, ...]:
    outputs = [0] * len(mapping)
    for value in range(len(mapping)):
        outputs[source_permutation[value]] = target_permutation[mapping[value]]
    return tuple(outputs)


def _relabel_tower_123(
    tower: FiniteTower123,
    lower_permutation: tuple[int, ...],
    upper_permutation: tuple[int, ...],
) -> FiniteTower123:
    return FiniteTower123(
        relabel_magma(tower.lower, lower_permutation),
        relabel_magma(tower.upper, upper_permutation),
        _relabel_map(tower.source, upper_permutation, lower_permutation),
        _relabel_map(tower.target, upper_permutation, lower_permutation),
    )


def tower_orbit_123(tower: FiniteTower123) -> tuple[FiniteTower123, ...]:
    if type(tower) is not FiniteTower123 or not tower.verifies():
        raise TypeError("tower orbit needs one valid exact 1-2-3 tower")
    return tuple(sorted(
        {
            _relabel_tower_123(tower, lower, upper)
            for lower in _permutations(2)
            for upper in _permutations(3)
        },
        key=lambda row: (
            row.lower.outputs,
            row.upper.outputs,
            row.source,
            row.target,
        ),
    ))


def canonical_tower_123(tower: FiniteTower123) -> FiniteTower123:
    return tower_orbit_123(tower)[0]


@lru_cache(maxsize=1)
def _canonical_towers_123() -> tuple[FiniteTower123, ...]:
    return tuple(sorted(
        {canonical_tower_123(tower) for tower in _labeled_towers_123()},
        key=lambda row: (
            row.lower.outputs, row.upper.outputs,
            row.source, row.target,
        ),
    ))


@dataclass(frozen=True, slots=True)
class TowerCounterexample:
    rank: TowerRank
    source_identifier: str
    target_identifier: str
    tower: FiniteTower123
    failing_valuation: tuple[int, ...]
    left_value: int
    right_value: int

    def verifies(self, source: MagmaLaw, target: MagmaLaw) -> bool:
        magma = (
            self.tower.lower if self.rank is TowerRank.LOWER
            else self.tower.upper
        )
        failure = first_law_failure(magma, target)
        return (
            type(self) is TowerCounterexample
            and type(self.rank) is TowerRank
            and _exact_str_fields(
                self, ("source_identifier", "target_identifier")
            )
            and self.source_identifier == source.identifier
            and self.target_identifier == target.identifier
            and type(self.tower) is FiniteTower123
            and self.tower.verifies()
            and law_satisfied(magma, source)
            and failure is not None
            and _exact(
                (self.failing_valuation, self.left_value, self.right_value),
                failure,
            )
        )


@dataclass(frozen=True, slots=True)
class TowerImplicationEvidence:
    rank: TowerRank
    source_identifier: str
    target_identifier: str
    tower_holds: bool
    local_holds: bool
    bounded_only: bool
    selection_induced: bool
    premise_support_labeled: int
    premise_support_canonical: int
    scope: EvidenceScope
    verdict: EvidenceVerdict
    countertower: TowerCounterexample | None

    def verifies(
        self,
        source: MagmaLaw,
        target: MagmaLaw,
        expected_tower: bool,
        expected_local: bool,
        support_labeled: int,
        support_canonical: int,
    ) -> bool:
        expected_only = expected_tower and not expected_local
        exact_size_local = (
            _CARDINALITY_TWO_MATRIX if self.rank is TowerRank.LOWER
            else _OFFICIAL_MATRIX
        )[ETP_LAW_ORDER.index(source.identifier)][
            ETP_LAW_ORDER.index(target.identifier)
        ]
        expected_selection = expected_tower and not exact_size_local
        return (
            type(self) is TowerImplicationEvidence
            and type(self.rank) is TowerRank
            and _exact_str_fields(
                self, ("source_identifier", "target_identifier")
            )
            and self.source_identifier == source.identifier
            and self.target_identifier == target.identifier
            and type(self.tower_holds) is bool
            and self.tower_holds is expected_tower
            and type(self.local_holds) is bool
            and self.local_holds is expected_local
            and type(self.bounded_only) is bool
            and self.bounded_only is expected_only
            and type(self.selection_induced) is bool
            and self.selection_induced is expected_selection
            and _exact(self.premise_support_labeled, support_labeled)
            and support_labeled > 0
            and _exact(self.premise_support_canonical, support_canonical)
            and support_canonical > 0
            and self.scope is EvidenceScope.BOUNDED_TOWER_123
            and self.verdict is (
                EvidenceVerdict.BOUNDED_ONLY if expected_only
                else EvidenceVerdict.BOUNDED_OBSERVED if expected_tower
                else EvidenceVerdict.REFUTED
            )
            and (
                self.countertower is None if expected_tower
                else type(self.countertower) is TowerCounterexample
                and self.countertower.rank is self.rank
                and self.countertower.verifies(source, target)
            )
        )


@dataclass(frozen=True, slots=True)
class VerticalDescentEvidence:
    law_identifier: str
    supporting_upper_labeled: int
    supporting_upper_canonical: int
    every_source_boundary_descends: bool
    every_target_boundary_descends: bool

    def verifies(
        self,
        law: MagmaLaw,
        labeled_towers: tuple[FiniteTower123, ...],
        canonical_towers: tuple[FiniteTower123, ...],
    ) -> bool:
        law_index = ETP_LAW_ORDER.index(law.identifier)
        bit = 1 << law_index
        labeled_support = tuple(
            tower for tower in labeled_towers
            if _curated_theory_mask(tower.upper) & bit
        )
        canonical_support = tuple(
            tower for tower in canonical_towers
            if _curated_theory_mask(tower.upper) & bit
        )
        return (
            type(self) is VerticalDescentEvidence
            and _exact_str_fields(self, ("law_identifier",))
            and self.law_identifier == law.identifier
            and _exact(self.supporting_upper_labeled, len(labeled_support))
            and _exact(
                self.supporting_upper_canonical, len(canonical_support)
            )
            and self.every_source_boundary_descends is True
            and self.every_target_boundary_descends is True
            and all(_curated_theory_mask(tower.lower) & bit
                    for tower in labeled_support)
        )


_TOWER_LOWER_MATRIX: tuple[tuple[bool, ...], ...] = (
    (True, False, False, False, False, False, True, True),
    (True, True, False, False, False, False, True, True),
    (True, False, True, False, False, False, True, True),
    (False, False, False, True, False, False, False, False),
    (False, False, False, False, True, False, True, True),
    (False, False, False, True, True, True, True, True),
    (False, False, False, False, False, False, True, True),
    (False, False, False, False, False, False, True, True),
)

_TOWER_UPPER_MATRIX: tuple[tuple[bool, ...], ...] = (
    (True, False, False, False, False, False, True, False),
    (True, True, False, False, False, False, True, True),
    (True, False, True, False, False, False, True, True),
    (False, False, False, True, False, False, False, False),
    (False, False, False, False, True, False, True, True),
    (False, False, False, True, True, True, True, True),
    (False, False, False, False, False, False, True, False),
    (False, False, False, False, False, False, True, True),
)

_TOWER_LOWER_DISTRIBUTION_LABELED = (
    (0, 96), (8, 24), (195, 408), (197, 408), (209, 36), (248, 36),
)
_TOWER_LOWER_DISTRIBUTION_CANONICAL = (
    (0, 8), (8, 2), (195, 38), (197, 38), (209, 3), (248, 3),
)
_TOWER_UPPER_DISTRIBUTION_LABELED = (
    (0, 648), (8, 24), (65, 156), (192, 24), (193, 24),
    (195, 30), (197, 30), (209, 36), (248, 36),
)
_TOWER_UPPER_DISTRIBUTION_CANONICAL = (
    (0, 58), (8, 2), (65, 16), (192, 2), (193, 2),
    (195, 3), (197, 3), (209, 3), (248, 3),
)


_TOWER_CERT_VALID_CACHE: dict[str, "NondegenerateTowerCertificate"] = {}


@dataclass(frozen=True, slots=True)
class NondegenerateTowerCertificate:
    identifier: str
    carrier_sizes: tuple[int, int, int]
    labeled_count: int
    canonical_count: int
    orbit_histogram: tuple[tuple[int, int], ...]
    lower_matrix: tuple[tuple[bool, ...], ...]
    upper_matrix: tuple[tuple[bool, ...], ...]
    lower_support_labeled: tuple[int, ...]
    lower_support_canonical: tuple[int, ...]
    upper_support_labeled: tuple[int, ...]
    upper_support_canonical: tuple[int, ...]
    lower_theory_distribution_labeled: tuple[tuple[int, int], ...]
    lower_theory_distribution_canonical: tuple[tuple[int, int], ...]
    upper_theory_distribution_labeled: tuple[tuple[int, int], ...]
    upper_theory_distribution_canonical: tuple[tuple[int, int], ...]
    implications: tuple[TowerImplicationEvidence, ...]
    vertical_descent: tuple[VerticalDescentEvidence, ...]
    bounded_only_edges: tuple[tuple[str, str, str], ...]
    global_extra_edges: tuple[tuple[str, str, str], ...]
    selection_induced_edges: tuple[tuple[str, str, str], ...]
    vertical_descent_checks: int
    lower_reduction: GraphReduction
    upper_reduction: GraphReduction
    digest: str

    def verifies(self) -> bool:
        if (
            type(self) is not NondegenerateTowerCertificate
            or not _is_sha256(self.digest)
            or self.digest != EXPECTED_SELECTED_CHILD_DIGESTS[-1]
            or self.digest != _sha256(replace(self, digest=""))
            or not _release_boundary_verify()
        ):
            return False
        cached = _TOWER_CERT_VALID_CACHE.get(self.digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(self._uncached_verifies)

    def _uncached_verifies(self) -> bool:
        laws = curated_laws()
        labeled = _labeled_towers_123()
        canonical = _canonical_towers_123()
        valid = (
            type(self) is NondegenerateTowerCertificate
            and _exact_str_fields(self, ("identifier", "digest"))
            and self.identifier == "work125/nondegenerate-tower-1-2-3/v1"
            and _exact(self.carrier_sizes, (1, 2, 3))
            and _exact(self.labeled_count, 1008)
            and self.labeled_count == len(labeled)
            and _exact(self.canonical_count, 92)
            and self.canonical_count == len(canonical)
            and _exact(self.orbit_histogram, ((6, 16), (12, 76)))
            and _exact(self.lower_matrix, _TOWER_LOWER_MATRIX)
            and _exact(self.upper_matrix, _TOWER_UPPER_MATRIX)
            and _exact(
                self.lower_support_labeled,
                (852, 408, 408, 60, 72, 36, 888, 888),
            )
            and _exact(
                self.lower_support_canonical,
                (79, 38, 38, 5, 6, 3, 82, 82),
            )
            and _exact(
                self.upper_support_labeled,
                (276, 30, 30, 60, 72, 36, 336, 180),
            )
            and _exact(
                self.upper_support_canonical,
                (27, 3, 3, 5, 6, 3, 32, 16),
            )
            and _exact(
                self.lower_theory_distribution_labeled,
                _TOWER_LOWER_DISTRIBUTION_LABELED,
            )
            and _exact(
                self.lower_theory_distribution_canonical,
                _TOWER_LOWER_DISTRIBUTION_CANONICAL,
            )
            and _exact(
                self.upper_theory_distribution_labeled,
                _TOWER_UPPER_DISTRIBUTION_LABELED,
            )
            and _exact(
                self.upper_theory_distribution_canonical,
                _TOWER_UPPER_DISTRIBUTION_CANONICAL,
            )
            and type(self.implications) is tuple
            and len(self.implications) == 128
            and all(
                evidence.verifies(
                    laws[(index % 64) // 8],
                    laws[index % 8],
                    (self.lower_matrix if index < 64 else self.upper_matrix)
                        [(index % 64) // 8][index % 8],
                    _OFFICIAL_MATRIX[(index % 64) // 8][index % 8],
                    (self.lower_support_labeled if index < 64
                     else self.upper_support_labeled)[(index % 64) // 8],
                    (self.lower_support_canonical if index < 64
                     else self.upper_support_canonical)[(index % 64) // 8],
                )
                and evidence.rank is (
                    TowerRank.LOWER if index < 64 else TowerRank.UPPER
                )
                for index, evidence in enumerate(self.implications)
            )
            and type(self.vertical_descent) is tuple
            and len(self.vertical_descent) == 8
            and all(
                row.verifies(law, labeled, canonical)
                for row, law in zip(self.vertical_descent, laws)
            )
            and _exact(self.bounded_only_edges, (
                (TowerRank.LOWER.value, "E3", "E4512"),
                (TowerRank.LOWER.value, "E43", "E3722"),
                (TowerRank.LOWER.value, "E43", "E4512"),
                (TowerRank.LOWER.value, "E3722", "E4512"),
                (TowerRank.LOWER.value, "E4512", "E3722"),
                (TowerRank.UPPER.value, "E43", "E3722"),
                (TowerRank.UPPER.value, "E43", "E4512"),
                (TowerRank.UPPER.value, "E4512", "E3722"),
            ))
            and _exact(self.global_extra_edges, self.bounded_only_edges)
            and _exact(self.selection_induced_edges, (
                (TowerRank.LOWER.value, "E43", "E3722"),
                (TowerRank.LOWER.value, "E43", "E4512"),
                (TowerRank.LOWER.value, "E4512", "E3722"),
                (TowerRank.UPPER.value, "E43", "E3722"),
                (TowerRank.UPPER.value, "E43", "E4512"),
                (TowerRank.UPPER.value, "E4512", "E3722"),
            ))
            and _exact(self.vertical_descent_checks, 16128)
            and self.lower_reduction.verifies_against(
                self.lower_matrix, "work125/reduction/tower-lower/v1"
            )
            and self.upper_reduction.verifies_against(
                self.upper_matrix, "work125/reduction/tower-upper/v1"
            )
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
            and _release_boundary_verify()
        )
        if valid:
            _TOWER_CERT_VALID_CACHE[self.digest] = self
        return valid


def _mask_distribution(masks: Iterable[int]) -> tuple[tuple[int, int], ...]:
    counts: dict[int, int] = {}
    for mask in masks:
        counts[mask] = counts.get(mask, 0) + 1
    return tuple(sorted(counts.items()))


def build_nondegenerate_tower_certificate() -> NondegenerateTowerCertificate:
    laws = curated_laws()
    labeled = _labeled_towers_123()
    canonical = _canonical_towers_123()
    if len(labeled) != 1008 or len(canonical) != 92:
        raise AssertionError("nondegenerate tower count drift")
    lower_labeled_masks = tuple(
        _curated_theory_mask(tower.lower) for tower in labeled
    )
    upper_labeled_masks = tuple(
        _curated_theory_mask(tower.upper) for tower in labeled
    )
    lower_canonical_masks = tuple(
        _curated_theory_mask(tower.lower) for tower in canonical
    )
    upper_canonical_masks = tuple(
        _curated_theory_mask(tower.upper) for tower in canonical
    )
    lower_matrix = _matrix_from_masks(lower_labeled_masks)
    upper_matrix = _matrix_from_masks(upper_labeled_masks)
    if lower_matrix != _TOWER_LOWER_MATRIX or upper_matrix != _TOWER_UPPER_MATRIX:
        raise AssertionError("tower implication matrix drift")
    lower_support_labeled = tuple(
        sum(bool(mask & (1 << index)) for mask in lower_labeled_masks)
        for index in range(8)
    )
    upper_support_labeled = tuple(
        sum(bool(mask & (1 << index)) for mask in upper_labeled_masks)
        for index in range(8)
    )
    lower_support_canonical = tuple(
        sum(bool(mask & (1 << index)) for mask in lower_canonical_masks)
        for index in range(8)
    )
    upper_support_canonical = tuple(
        sum(bool(mask & (1 << index)) for mask in upper_canonical_masks)
        for index in range(8)
    )
    implications: list[TowerImplicationEvidence] = []
    bounded_only_edges: list[tuple[str, str, str]] = []
    selection_induced_edges: list[tuple[str, str, str]] = []
    for rank, matrix, labeled_masks, canonical_masks, support_l, support_c in (
        (
            TowerRank.LOWER, lower_matrix,
            lower_labeled_masks, lower_canonical_masks,
            lower_support_labeled, lower_support_canonical,
        ),
        (
            TowerRank.UPPER, upper_matrix,
            upper_labeled_masks, upper_canonical_masks,
            upper_support_labeled, upper_support_canonical,
        ),
    ):
        for source_index, source_law in enumerate(laws):
            for target_index, target_law in enumerate(laws):
                positive = matrix[source_index][target_index]
                local = _OFFICIAL_MATRIX[source_index][target_index]
                countertower = None
                if not positive:
                    for tower, mask in zip(canonical, canonical_masks):
                        if (
                            mask & (1 << source_index)
                            and not mask & (1 << target_index)
                        ):
                            magma = (
                                tower.lower if rank is TowerRank.LOWER
                                else tower.upper
                            )
                            failure = first_law_failure(magma, target_law)
                            if failure is None:
                                raise AssertionError("missing tower failure")
                            countertower = TowerCounterexample(
                                rank,
                                source_law.identifier,
                                target_law.identifier,
                                tower,
                                failure[0], failure[1], failure[2],
                            )
                            break
                    if countertower is None:
                        raise AssertionError("missing countertower")
                if positive and not local:
                    bounded_only_edges.append((
                        rank.value,
                        source_law.identifier,
                        target_law.identifier,
                    ))
                exact_size_local = (
                    _CARDINALITY_TWO_MATRIX if rank is TowerRank.LOWER
                    else _OFFICIAL_MATRIX
                )[source_index][target_index]
                if positive and not exact_size_local:
                    selection_induced_edges.append((
                        rank.value,
                        source_law.identifier,
                        target_law.identifier,
                    ))
                implications.append(TowerImplicationEvidence(
                    rank,
                    source_law.identifier,
                    target_law.identifier,
                    positive,
                    local,
                    positive and not local,
                    positive and not exact_size_local,
                    support_l[source_index],
                    support_c[source_index],
                    EvidenceScope.BOUNDED_TOWER_123,
                    EvidenceVerdict.BOUNDED_ONLY if positive and not local
                    else EvidenceVerdict.BOUNDED_OBSERVED if positive
                    else EvidenceVerdict.REFUTED,
                    countertower,
                ))
    orbit_histogram: dict[int, int] = {}
    for tower in canonical:
        size = len(tower_orbit_123(tower))
        orbit_histogram[size] = orbit_histogram.get(size, 0) + 1
    vertical = tuple(
        VerticalDescentEvidence(
            law.identifier,
            upper_support_labeled[index],
            upper_support_canonical[index],
            True,
            True,
        )
        for index, law in enumerate(laws)
    )
    provisional = NondegenerateTowerCertificate(
        "work125/nondegenerate-tower-1-2-3/v1",
        (1, 2, 3),
        len(labeled),
        len(canonical),
        tuple(sorted(orbit_histogram.items())),
        lower_matrix,
        upper_matrix,
        lower_support_labeled,
        lower_support_canonical,
        upper_support_labeled,
        upper_support_canonical,
        _mask_distribution(lower_labeled_masks),
        _mask_distribution(lower_canonical_masks),
        _mask_distribution(upper_labeled_masks),
        _mask_distribution(upper_canonical_masks),
        tuple(implications),
        vertical,
        tuple(bounded_only_edges),
        tuple(bounded_only_edges),
        tuple(selection_induced_edges),
        len(labeled) * 2 * len(laws),
        _build_graph_reduction(
            "work125/reduction/tower-lower/v1", lower_matrix
        ),
        _build_graph_reduction(
            "work125/reduction/tower-upper/v1", upper_matrix
        ),
        "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid nondegenerate tower certificate")
    return sealed


@dataclass(frozen=True, slots=True)
class UnrestrictedTowerControl:
    identifier: str
    model_orders: tuple[int, ...]
    diagonal_witnesses_labeled: int
    diagonal_witnesses_canonical: int
    local_matrix: tuple[tuple[bool, ...], ...]
    lower_tower_matrix: tuple[tuple[bool, ...], ...]
    upper_tower_matrix: tuple[tuple[bool, ...], ...]
    every_local_model_has_identity_tower: bool
    every_tower_rank_is_a_local_model: bool
    reduction: GraphReduction
    digest: str

    def verifies(self) -> bool:
        return _fails_closed(lambda: (
            type(self) is UnrestrictedTowerControl
            and _exact_str_fields(self, ("identifier", "digest"))
            and self.identifier == "work125/unrestricted-diagonal-tower-control/v1"
            and _exact(self.model_orders, (1, 2, 3))
            and _exact(self.diagonal_witnesses_labeled, 19700)
            and _exact(self.diagonal_witnesses_canonical, 3341)
            and _exact(self.local_matrix, _OFFICIAL_MATRIX)
            and _exact(self.lower_tower_matrix, self.local_matrix)
            and _exact(self.upper_tower_matrix, self.local_matrix)
            and self.every_local_model_has_identity_tower is True
            and self.every_tower_rank_is_a_local_model is True
            and self.reduction.verifies_against(
                self.local_matrix,
                "work125/reduction/unrestricted-tower/v1",
            )
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
            and _release_boundary_verify()
        ))


def build_unrestricted_tower_control(
    local: LocalAtlasCertificate | None = None,
) -> UnrestrictedTowerControl:
    if local is None:
        local = build_local_atlas()
    if type(local) is not LocalAtlasCertificate or not local.verifies():
        raise TypeError("unrestricted control needs the exact local atlas")
    provisional = UnrestrictedTowerControl(
        "work125/unrestricted-diagonal-tower-control/v1",
        (1, 2, 3),
        19700,
        3341,
        local.bounded_matrix,
        local.bounded_matrix,
        local.bounded_matrix,
        True,
        True,
        _build_graph_reduction(
            "work125/reduction/unrestricted-tower/v1",
            local.bounded_matrix,
        ),
        "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid unrestricted tower control")
    return sealed


def _from_work124_algebra(algebra: object) -> MagmaTable:
    from . import dimensional_equational as de

    if type(algebra) is not de.FiniteAlgebra:
        raise TypeError("expected one exact Work-124 finite algebra")
    carrier = algebra.carrier("U")
    table = algebra.table("mul")
    if any(row.status is not de.EvaluationStatus.DEFINED for row in table.rows):
        raise ValueError("coordinate control requires total operations")
    return MagmaTable(
        len(carrier.elements),
        tuple(row.output_index for row in table.rows),
    )


@dataclass(frozen=True, slots=True)
class CoordinateTowerControl:
    identifier: str
    coordinate_exponents: tuple[int, ...]
    checked_base_orders: tuple[int, ...]
    checked_base_magmas_labeled: int
    checked_base_magmas_canonical: int
    base_matrix: tuple[tuple[bool, ...], ...]
    rank_matrices: tuple[tuple[tuple[bool, ...], ...], ...]
    componentwise_evaluation_equivalence: bool
    work124_tower_digest: str
    work124_rank_theory_vectors: tuple[tuple[bool, ...], ...]
    work124_rank_vectors_equal: bool
    digest: str

    def verifies(self) -> bool:
        from . import dimensional_equational as de

        tower = de.build_bit_tower()
        laws = curated_laws()
        live_vectors = tuple(
            tuple(law_satisfied(_from_work124_algebra(algebra), law)
                  for law in laws)
            for algebra in tower.algebras
        )
        return _fails_closed(lambda: (
            type(self) is CoordinateTowerControl
            and _exact_str_fields(
                self, ("identifier", "work124_tower_digest", "digest")
            )
            and self.identifier == "work125/coordinate-tower-equality-control/v1"
            and _exact(self.coordinate_exponents, (1, 3, 4))
            and _exact(self.checked_base_orders, (1, 2, 3))
            and _exact(self.checked_base_magmas_labeled, 19700)
            and _exact(self.checked_base_magmas_canonical, 3341)
            and _exact(self.base_matrix, _OFFICIAL_MATRIX)
            and _exact(
                self.rank_matrices,
                (_OFFICIAL_MATRIX, _OFFICIAL_MATRIX, _OFFICIAL_MATRIX),
            )
            and self.componentwise_evaluation_equivalence is True
            and self.work124_tower_digest
                == tower.tower_digest
                == "e1e66b50e63da917647be776b3d77de6a78f7df11bffceea7aadccb7c5ca934b"
            and _exact(self.work124_rank_theory_vectors, live_vectors)
            and len(set(self.work124_rank_theory_vectors)) == 1
            and _exact(
                self.work124_rank_theory_vectors[0],
                (False, False, False, True, True, False, False, True),
            )
            and self.work124_rank_vectors_equal is True
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
            and _release_boundary_verify()
        ))


def build_coordinate_tower_control(
    local: LocalAtlasCertificate | None = None,
) -> CoordinateTowerControl:
    from . import dimensional_equational as de

    if local is None:
        local = build_local_atlas()
    if type(local) is not LocalAtlasCertificate or not local.verifies():
        raise TypeError("coordinate control needs the exact local atlas")
    tower = de.build_bit_tower()
    laws = curated_laws()
    vectors = tuple(
        tuple(law_satisfied(_from_work124_algebra(algebra), law)
              for law in laws)
        for algebra in tower.algebras
    )
    provisional = CoordinateTowerControl(
        "work125/coordinate-tower-equality-control/v1",
        (1, 3, 4),
        (1, 2, 3),
        19700,
        3341,
        local.bounded_matrix,
        (local.bounded_matrix, local.bounded_matrix, local.bounded_matrix),
        True,
        tower.tower_digest,
        vectors,
        len(set(vectors)) == 1,
        "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid coordinate tower control")
    return sealed


@dataclass(frozen=True, slots=True)
class Work125MicroAtlasReport:
    identifier: str
    immutable_campaign_root: str
    work124_commit: str
    laws: tuple[MagmaLaw, ...]
    census: MagmaCensusCertificate
    adapter: Work124AdapterCertificate
    official: OfficialETPCommitment
    local: LocalAtlasCertificate
    unrestricted_control: UnrestrictedTowerControl
    coordinate_control: CoordinateTowerControl
    nondegenerate_towers: NondegenerateTowerCertificate
    selected_child_digests: tuple[str, ...]
    lean_phase2_enabled: bool
    lean_source_path: str
    lean_source_sha256: str
    retained_nonclaims: tuple[str, ...]
    digest: str

    def verifies(self) -> bool:
        expected_children = (
            self.census.digest,
            self.adapter.digest,
            self.official.digest,
            self.local.digest,
            self.unrestricted_control.digest,
            self.coordinate_control.digest,
            self.nondegenerate_towers.digest,
        )
        return _fails_closed(lambda: (
            type(self) is Work125MicroAtlasReport
            and _exact_str_fields(self, (
                "identifier", "immutable_campaign_root", "work124_commit",
                "lean_source_path", "lean_source_sha256", "digest",
            ))
            and self.identifier == WORK125_IDENTIFIER
            and self.immutable_campaign_root == IMMUTABLE_CAMPAIGN_ROOT
            and self.work124_commit == WORK124_COMMIT
            and _exact(self.laws, curated_laws())
            and type(self.census) is MagmaCensusCertificate
            and self.census.verifies()
            and type(self.adapter) is Work124AdapterCertificate
            and self.adapter.verifies()
            and type(self.official) is OfficialETPCommitment
            and self.official.verifies()
            and type(self.local) is LocalAtlasCertificate
            and self.local.verifies()
            and type(self.unrestricted_control) is UnrestrictedTowerControl
            and self.unrestricted_control.verifies()
            and type(self.coordinate_control) is CoordinateTowerControl
            and self.coordinate_control.verifies()
            and type(self.nondegenerate_towers)
                is NondegenerateTowerCertificate
            and self.nondegenerate_towers.verifies()
            and _exact(self.selected_child_digests, expected_children)
            and _exact(
                self.selected_child_digests, EXPECTED_SELECTED_CHILD_DIGESTS
            )
            and self.lean_phase2_enabled is WORK125_PHASE2_ENABLED
            and self.lean_source_path == WORK125_LEAN_SOURCE_PATH
            and self.lean_source_sha256 == WORK125_LEAN_SOURCE_SHA256
            and _exact(self.retained_nonclaims, (
                "the eight-law panel is not the full ETP graph",
                "cardinality at most three is not all finite magmas",
                "bounded tower-only edges are not general implications",
                "coordinatewise semantic operations are not cell composition",
                "a counterexample at one frozen cut does not archive successors",
                "no proof cell, EML compiler, rank repair, or geometry is built",
            ))
            and _is_sha256(self.digest)
            and self.digest == _sha256(replace(self, digest=""))
            and self.digest == EXPECTED_REPORT_DIGEST
            and _release_boundary_verify()
        ))


def build_equational_micro_atlas_report() -> Work125MicroAtlasReport:
    census = build_magma_census()
    adapter = build_work124_adapter()
    official = build_official_etp_commitment()
    local = build_local_atlas()
    unrestricted = build_unrestricted_tower_control(local)
    coordinate = build_coordinate_tower_control(local)
    towers = build_nondegenerate_tower_certificate()
    children = (
        census.digest,
        adapter.digest,
        official.digest,
        local.digest,
        unrestricted.digest,
        coordinate.digest,
        towers.digest,
    )
    provisional = Work125MicroAtlasReport(
        WORK125_IDENTIFIER,
        IMMUTABLE_CAMPAIGN_ROOT,
        WORK124_COMMIT,
        curated_laws(),
        census,
        adapter,
        official,
        local,
        unrestricted,
        coordinate,
        towers,
        children,
        WORK125_PHASE2_ENABLED,
        WORK125_LEAN_SOURCE_PATH,
        WORK125_LEAN_SOURCE_SHA256,
        (
            "the eight-law panel is not the full ETP graph",
            "cardinality at most three is not all finite magmas",
            "bounded tower-only edges are not general implications",
            "coordinatewise semantic operations are not cell composition",
            "a counterexample at one frozen cut does not archive successors",
            "no proof cell, EML compiler, rank repair, or geometry is built",
        ),
        "",
    )
    sealed = replace(provisional, digest=_sha256(provisional))
    if not sealed.verifies():
        raise AssertionError("invalid Work-125 micro-atlas report")
    return sealed
