"""Work 96 -- typed detector and rescue sieve.

The fifteen Work-79 research units are replayed against their actual source
objects.  A unit is not a prose disposition: it contains the smallest typed
map, exact computation, or first failed type boundary used to decide it, plus
one executable adversarial attack.  Static predecessor modules are byte
pinned.  Work 95 is bound by its independently reviewed source, certificate,
and aggregate digests.

SageMath is required because the associahedral and represented-matroid lanes
reuse exact integral matrices and polynomial ideals from Works 69, 70, 77,
and 83.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, replace
from enum import Enum
from functools import lru_cache
from hashlib import sha256
import inspect
from pathlib import Path
from typing import Iterable

import sympy as sp


__all__ = [
    "DetectorDisposition", "DetectorPanel", "WitnessKind",
    "FrozenIntegerMatrix", "NamedMatrix", "DetectorSourcePin",
    "CreativeRegisterRow", "CreativeRegisterContract",
    "Work95ReviewedBinding", "DetectorWitness", "DetectorUnitResult",
    "FiberDetectorSieve", "build_creative_register_contract",
    "build_work95_reviewed_binding",
    "build_detector_unit", "build_fiber_detector_sieve",
]


FROZEN_SOURCE_HASHES = {
    "work79-contract": "5857bcad016164baba7837f48f911bc302f0cb4555d0da044a2e702fa62a9b74",
    "work69-associahedron": "68e63e98dbacbf6e4f1e77232ddfad95fa366fcd269f9c15b5577a7cd5d33a3b",
    "work70-polygons": "ee58b412dec10eb192a7dc8f3ec07066e86d04e2851c429cf4f2719a75b0783d",
    "work74-circuits": "392c584a8dabeca797a28f838a1866cbc49bcb58eb098975609371a5f5fc31b7",
    "work91-circuit-geometry": "aeb8a55e6c220710b5387fff05b3522b680fbdc99cebb321de78d588787cef5f",
    "work90-path-bounds": "faafc924c397cc1099491523f7d8e4eeb2ad49d503e370a716c86614d1621b04",
    "work72-squier-loop": "e2a52a0af86a18f346b555e3a0ad4b3ddbcbf2164abe7effa2dce6eed6c606e5",
    "work75-typed-fibres": "c9d833f276a65ea6ce7eb988d9c612ff134448b33cc37add36818473f5abe286",
    "work65-monodromy": "b6b58c0b7a8ea93903b4210df5be6661a6efedd77ed370e4c16bb8c3aa1fed02",
    "work71-cluster-moduli": "b1018d6eaf7d7d0f0ae2aaee54cab319541608f00428c032949ce6e4b80351b6",
    "work76-rank-two": "31155c64b7a3b3cdba420e022b6d573bffa664c3c67bb9c30aecd32731065205",
    "work77-matroid": "dfefd2d51a352847ed2bf4cf22c1697d5d63cad91a2bb8b641d955a2f0e3a7e1",
    "work80-macroball": "cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12",
    "work83-gap": "073700c359cc93e23780b83018fcb59cf7d6e4cf073d7029e7127df4ae233edc",
    "work87-kernel-falsifier": "fb4398b21cdf67d4828e2b97754c5ee24df7e1774b701994be378e5a77b174c9",
}

FROZEN_AUDIT4_SHA256 = (
    "b851826b80380658d2fbffed14778ffc40223e4a802b5d644791c8a4bed5fbae"
)

FROZEN_WORK95_POLYGRAPHIC_SHA256 = (
    "e4124778c061b0193ecece13bab3e86b49151bd3eaf767e04861228fa0446343"
)
FROZEN_WORK95_LABELLED_SHA256 = (
    "96979d812be06c8304919d126c7f119f09073346bb7e6dff08400921a711c3e6"
)
FROZEN_WORK95_PAC_CERTIFICATE_DIGEST = (
    "198767fcf1a5fee21a93366d444f859e57c37b68b1f3538fbf4f564ac3ccf4f7"
)
FROZEN_WORK95_GEOMETRIC_CERTIFICATE_DIGEST = (
    "d7e855c9284af572a3a84939c57232c0c2a3442f4ddb3866a9466bd6aab48aae"
)
FROZEN_WORK95_LABELLED_AGGREGATE_DIGEST = (
    "26c4637acc7e6bae328acf8adf9bc9b921a9b5d29b6421e77aca203f0cd8b7a4"
)
FROZEN_WORK95_REVIEW_STATUS = "independently-reviewed-and-promoted-work95"
_WORK95_CONSUMED_EXPORTS = (
    "build_pac_occurrence_linearization",
    "build_geometric_occurrence_linearization",
    "build_labelled_fi_star_campaign",
    "build_labelled_chain_map",
)

_SOURCE_PIN_METADATA = (
    ("work79-contract", "apoly.audit4_contracts", "apoly/audit4_contracts.py",
     "frozen fifteen-unit registry"),
    ("work69-associahedron", "apoly.associahedral_gap", "apoly/associahedral_gap.py",
     "hexagon cellular-to-defect maps"),
    ("work70-polygons", "apoly.polygon_gap", "apoly/polygon_gap.py",
     "chosen-ear adjacent-polygon maps"),
    ("work74-circuits", "apoly.circuit_polyhedra", "apoly/circuit_polyhedra.py",
     "sharing and scalar-PIT reductions"),
    ("work91-circuit-geometry", "apoly.circuit_geometry", "apoly/circuit_geometry.py",
     "flat encoder boundary and exact expansion"),
    ("work90-path-bounds", "apoly.kernel_bounds", "apoly/kernel_bounds.py",
     "Newton/support potential disposition"),
    ("work72-squier-loop", "apoly.coherence_modulo", "apoly/coherence_modulo.py",
     "primitive loop and attached ground repair"),
    ("work75-typed-fibres", "apoly.phi_fiber_types", "apoly/phi_fiber_types.py",
     "typed realization and spatial screen"),
    ("work65-monodromy", "apoly.realization_monodromy", "apoly/realization_monodromy.py",
     "framed projective-homology local system"),
    ("work71-cluster-moduli", "apoly.cluster_moduli_bridge", "apoly/cluster_moduli_bridge.py",
     "forgetful-map/intertwiner obstruction"),
    ("work76-rank-two", "apoly.rank2_bridge", "apoly/rank2_bridge.py",
     "Legendre, KZ, and Hochschild comparisons"),
    ("work77-matroid", "apoly.matroid_hodge_bridge", "apoly/matroid_hodge_bridge.py",
     "represented-matroid rigidity panel"),
    ("work80-macroball", "apoly.arithmetic_macroball", "apoly/arithmetic_macroball.py",
     "certified flat macroball source type"),
    ("work83-gap", "apoly.kernel_gap", "apoly/kernel_gap.py",
     "typed interface-local gap coordinates"),
    ("work87-kernel-falsifier", "apoly.kernel_falsifier", "apoly/kernel_falsifier.py",
     "frozen-path profile theorem and K0/G(empty) endpoints"),
)


def _digest(payload: object) -> str:
    return sha256(repr(payload).encode("utf-8")).hexdigest()


def _is_digest(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _module_digest(module: object) -> str:
    path = inspect.getsourcefile(module)
    if path is None:
        raise ValueError("a detector source must be filesystem backed")
    return sha256(Path(path).read_bytes()).hexdigest()


class DetectorDisposition(str, Enum):
    PROVED_MAP = "proved-map"
    COMPUTED_MAP = "computed-map"
    FINITE_EVIDENCE = "finite-evidence"
    CONDITIONAL_BRIDGE = "conditional-bridge"
    EXACT_OBSTRUCTION = "exact-obstruction"
    REJECTED_TYPE_MISMATCH = "rejected-type-mismatch"


class DetectorPanel(str, Enum):
    HIGHER_ASSOCIAHEDRAL = "higher-rewrite/associahedral"
    POTENTIAL_SHARING_PIT = "Newton-tropical-support/sharing/PIT"
    MATROID_RIGIDITY = "represented-matroid/rigidity"
    MONODROMY = "realization-space-monodromy"
    DEFORMATION = "Hochschild/Poisson-deformation"
    CATEGORICAL_SPATIAL_KZ = "categorical/spatial/KZ-hypergeometric"


class WitnessKind(str, Enum):
    TYPED_MAP = "typed-map"
    EXACT_COMPUTATION = "exact-computation"
    TYPE_FAILURE = "type-failure"


@dataclass(frozen=True)
class FrozenIntegerMatrix:
    nrows: int
    ncols: int
    entries: tuple[tuple[int, ...], ...]

    def __post_init__(self) -> None:
        if type(self.nrows) is not int or type(self.ncols) is not int \
                or self.nrows < 0 or self.ncols < 0:
            raise TypeError("matrix dimensions must be exact nonnegative integers")
        if type(self.entries) is not tuple or len(self.entries) != self.nrows:
            raise TypeError("matrix rows must be one immutable exact tuple")
        if any(
            type(row) is not tuple or len(row) != self.ncols
            or any(type(value) is not int for value in row)
            for row in self.entries
        ):
            raise TypeError("matrix entries must be exact immutable integers")

    def verifies_shape(self) -> bool:
        return (
            type(self) is FrozenIntegerMatrix
            and type(self.nrows) is int and self.nrows >= 0
            and type(self.ncols) is int and self.ncols >= 0
            and type(self.entries) is tuple and len(self.entries) == self.nrows
            and all(
                type(row) is tuple and len(row) == self.ncols
                and all(type(value) is int for value in row)
                for row in self.entries
            )
        )

    @classmethod
    def zero(cls, nrows: int, ncols: int) -> "FrozenIntegerMatrix":
        return cls(nrows, ncols, tuple((0,) * ncols for _ in range(nrows)))

    @property
    def rank_over_qq(self) -> int:
        if not self.nrows or not self.ncols:
            return 0
        return int(sp.Matrix(self.entries).rank())

    @property
    def matrix_digest(self) -> str:
        return _digest((self.nrows, self.ncols, self.entries))


def _matrix(value: object) -> FrozenIntegerMatrix:
    if type(value) is FrozenIntegerMatrix:
        return value
    rows = getattr(value, "nrows", None)
    columns = getattr(value, "ncols", None)
    if rows is None:
        rows = getattr(value, "rows", None)
    if columns is None:
        columns = getattr(value, "cols", None)
    rows = rows() if callable(rows) else rows
    columns = columns() if callable(columns) else columns
    entries = getattr(value, "entries", None)
    if type(rows) is int and type(columns) is int and type(entries) is tuple:
        return FrozenIntegerMatrix(
            rows, columns,
            tuple(tuple(int(item) for item in row) for row in entries),
        )
    if type(rows) is int and type(columns) is int:
        return FrozenIntegerMatrix(
            rows, columns,
            tuple(tuple(int(value[row, column]) for column in range(columns))
                  for row in range(rows)),
        )
    if type(value) is tuple and value and all(type(row) is tuple for row in value):
        return FrozenIntegerMatrix(
            len(value), len(value[0]),
            tuple(tuple(int(item) for item in row) for row in value),
        )
    raise TypeError("cannot freeze the supplied integer matrix")


@dataclass(frozen=True)
class NamedMatrix:
    name: str
    matrix: FrozenIntegerMatrix

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name:
            raise ValueError("a named matrix needs a stable name")
        if type(self.matrix) is not FrozenIntegerMatrix:
            raise TypeError("a named matrix needs an exact frozen matrix")


@dataclass(frozen=True)
class DetectorSourcePin:
    identifier: str
    module: str
    artifact: str
    source_sha256: str
    role: str

    def verifies(self) -> bool:
        if type(self) is not DetectorSourcePin or not all(
            type(value) is str and value for value in (
            self.identifier, self.module, self.artifact, self.role,
        )) or not _is_digest(self.source_sha256):
            return False
        try:
            metadata = next(
                row for row in _SOURCE_PIN_METADATA
                if row[0] == self.identifier
            )
            if (
                self.identifier, self.module, self.artifact, self.role,
            ) != metadata:
                return False
            imported = __import__(metadata[1], fromlist=("__name__",))
            imported_path = inspect.getsourcefile(imported)
            expected_path = Path(__file__).resolve().parents[1] / metadata[2]
            return (
                imported_path is not None
                and Path(imported_path).resolve() == expected_path.resolve()
                and _module_digest(imported) == self.source_sha256
                and FROZEN_SOURCE_HASHES.get(self.identifier) == self.source_sha256
            )
        except (ImportError, OSError, StopIteration, TypeError, ValueError):
            return False


def _source_registry() -> tuple[DetectorSourcePin, ...]:
    return tuple(DetectorSourcePin(
        identifier, module, artifact, FROZEN_SOURCE_HASHES[identifier], role,
    ) for identifier, module, artifact, role in _SOURCE_PIN_METADATA)


_CREATIVE_REGISTER_DATA = (
    (
        "associahedron / defect syzygies", ("assoc-1", "assoc-2"),
        "do higher polygon cell boundaries predict primitive local-kernel gaps?",
        "cellular occurrence module to Gap_(b,I)",
        "a natural nonzero primitive class at consecutive bounds",
        "chain square fails or image is identically zero for structural reasons",
    ),
    (
        "sharing / extension formulations", ("share-1",),
        "can proof-DAG or circuit sharing bound path certificates?",
        "explicit size-preserving expansion/projection",
        "checked upper or lower inequality under one size convention",
        "vertex/facet/operation counts have no compatible encoder",
    ),
    (
        "PIT shadow", ("pit-1", "pit-2"),
        "does circuit equality reduce to succinct geometric connectivity?",
        "polynomial-size circuit-to-geometry encoder",
        "evaluator commutation and move completeness",
        "flat active-face lower bound blocks polynomial output",
    ),
    (
        "Squier pi1 obstruction", ("squier-1", "squier-2"),
        "does one mixed loop persist schematically?",
        "raw occurrence inclusion over labels/contexts",
        "natural family of primitive classes independent relative to all admitted fillers",
        "a finite mixed schema fills the transported class",
    ),
    (
        "FI_* stability", ("fi-1",),
        "do occurrence-labelled chain complexes admit basepoint-injection maps?",
        "finite-pointed-set relabelling functor",
        "generic identity/composition/chain squares all pass",
        "the first nontrivial transposition or injection fails",
    ),
    (
        "fibre monodromy", ("mono-1", "mono-2"),
        "can a local system obstruct geometric move paths?",
        "realization functor natural on every generator",
        "endpoint holonomy differs while generator squares commute",
        "no common realization object or one generator breaks naturality",
    ),
    (
        "spatial refinement", ("spatial-1",),
        "can proof-path data refine scalar Phi?",
        "framed flow/Burnside attaching object",
        "a functorial operation invisible to homology and scalar value",
        "only chain ranks/homology profiles exist",
    ),
    (
        "rank-two KZ/hypergeometric", ("kz-1",),
        "can a connection realize a rewrite representation?",
        "connection plus horizontal-section monodromy functor",
        "checked generator matrices and tensor compatibility",
        "only numerical matrix resemblance survives",
    ),
    (
        "Hochschild/Poisson", ("hh-1",),
        "do deformation classes obstruct deforming M_total?",
        "cochain map from presentation deformations",
        "nonzero cohomology obstruction natural under generators",
        "cochain is exact, square is a coboundary, or endpoints mismatch",
    ),
    (
        "matroid-Hodge rigidity", ("matroid-1", "matroid-2"),
        "can incidence rigidity supply a move invariant?",
        "macroball-to-represented-matroid encoder",
        "all-schema conservation and a separated equal-Phi family",
        "representation dependence or no natural encoder",
    ),
)


@dataclass(frozen=True)
class CreativeRegisterRow:
    relation: str
    owner_unit_ids: tuple[str, ...]
    repaired_question: str
    first_required_map: str
    success_signal: str
    early_kill_signal: str
    row_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work96-creative-register-row-v1", self.relation,
            self.owner_unit_ids, self.repaired_question,
            self.first_required_map, self.success_signal,
            self.early_kill_signal,
        )

    def verifies(self) -> bool:
        return (
            type(self) is CreativeRegisterRow
            and type(self.relation) is str and bool(self.relation)
            and type(self.owner_unit_ids) is tuple
            and bool(self.owner_unit_ids)
            and all(type(value) is str and value
                    for value in self.owner_unit_ids)
            and type(self.repaired_question) is str
            and bool(self.repaired_question)
            and type(self.first_required_map) is str
            and bool(self.first_required_map)
            and type(self.success_signal) is str and bool(self.success_signal)
            and type(self.early_kill_signal) is str
            and bool(self.early_kill_signal)
            and _is_digest(self.row_digest)
            and (
                self.relation, self.owner_unit_ids, self.repaired_question,
                self.first_required_map, self.success_signal,
                self.early_kill_signal,
            ) in _CREATIVE_REGISTER_DATA
            and self.row_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True)
class CreativeRegisterContract:
    source_artifact: str
    source_sha256: str
    rows: tuple[CreativeRegisterRow, ...]
    contract_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work96-creative-register-contract-v1", self.source_artifact,
            self.source_sha256, tuple(row.row_digest for row in self.rows),
        )

    def verifies(self) -> bool:
        if (
            type(self) is not CreativeRegisterContract
            or type(self.source_artifact) is not str
            or self.source_artifact != "audit-4.md"
            or type(self.source_sha256) is not str
            or self.source_sha256 != FROZEN_AUDIT4_SHA256
            or type(self.rows) is not tuple
            or any(type(row) is not CreativeRegisterRow for row in self.rows)
            or not _is_digest(self.contract_digest)
        ):
            return False
        path = Path(__file__).resolve().parents[1] / self.source_artifact
        return (
            path.is_file()
            and sha256(path.read_bytes()).hexdigest() == self.source_sha256
            and len(self.rows) == 10
            and all(row.verifies() for row in self.rows)
            and tuple(
                (
                    row.relation, row.owner_unit_ids, row.repaired_question,
                    row.first_required_map, row.success_signal,
                    row.early_kill_signal,
                )
                for row in self.rows
            ) == _CREATIVE_REGISTER_DATA
            and tuple(
                identifier for row in self.rows
                for identifier in row.owner_unit_ids
            ) == (
                "assoc-1", "assoc-2", "share-1", "pit-1", "pit-2",
                "squier-1", "squier-2", "fi-1", "mono-1", "mono-2",
                "spatial-1", "kz-1", "hh-1", "matroid-1", "matroid-2",
            )
            and self.contract_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_creative_register_contract() -> CreativeRegisterContract:
    rows = tuple(
        replace(
            CreativeRegisterRow(*data, ""),
            row_digest=_digest(CreativeRegisterRow(*data, "").canonical_payload),
        )
        for data in _CREATIVE_REGISTER_DATA
    )
    provisional = CreativeRegisterContract(
        "audit-4.md", FROZEN_AUDIT4_SHA256, rows, "",
    )
    result = replace(
        provisional, contract_digest=_digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the exact Audit-4 Section-8 register failed replay")
    return result


@dataclass(frozen=True)
class Work95ReviewedBinding:
    polygraphic_source_sha256: str
    labelled_source_sha256: str
    pac_certificate_digest: str
    geometric_certificate_digest: str
    labelled_aggregate_digest: str
    consumed_exports: tuple[str, ...]
    freeze_status: str
    binding_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work96-reviewed-work95-binding-v1",
            self.polygraphic_source_sha256, self.labelled_source_sha256,
            self.pac_certificate_digest, self.geometric_certificate_digest,
            self.labelled_aggregate_digest, self.consumed_exports,
            self.freeze_status,
        )

    def verifies(self) -> bool:
        if type(self) is not Work95ReviewedBinding:
            return False
        try:
            from . import labelled_rewrite_functor as labelled
            from . import polygraphic_resolution as resolution
            resolution_path = inspect.getsourcefile(resolution)
            labelled_path = inspect.getsourcefile(labelled)
            project_root = Path(__file__).resolve().parents[1]
            pac = resolution.build_pac_occurrence_linearization()
            geometric = resolution.build_geometric_occurrence_linearization()
            campaign = labelled.build_labelled_fi_star_campaign()
            return (
                resolution_path is not None
                and labelled_path is not None
                and Path(resolution_path).resolve()
                == (project_root / "apoly/polygraphic_resolution.py").resolve()
                and Path(labelled_path).resolve()
                == (project_root / "apoly/labelled_rewrite_functor.py").resolve()
                and self.polygraphic_source_sha256
                == FROZEN_WORK95_POLYGRAPHIC_SHA256
                and self.labelled_source_sha256
                == FROZEN_WORK95_LABELLED_SHA256
                and self.pac_certificate_digest
                == FROZEN_WORK95_PAC_CERTIFICATE_DIGEST
                and self.geometric_certificate_digest
                == FROZEN_WORK95_GEOMETRIC_CERTIFICATE_DIGEST
                and self.labelled_aggregate_digest
                == FROZEN_WORK95_LABELLED_AGGREGATE_DIGEST
                and _module_digest(resolution) == self.polygraphic_source_sha256
                and all(_is_digest(value) for value in (
                    self.polygraphic_source_sha256,
                    self.labelled_source_sha256,
                    self.pac_certificate_digest,
                    self.geometric_certificate_digest,
                    self.labelled_aggregate_digest,
                    self.binding_digest,
                ))
                and type(self.consumed_exports) is tuple
                and all(type(value) is str and value
                        for value in self.consumed_exports)
                and type(self.freeze_status) is str and bool(self.freeze_status)
                and _module_digest(labelled) == self.labelled_source_sha256
                and pac.verifies() and geometric.verifies() and campaign.verifies()
                and self.pac_certificate_digest == pac.certificate_digest
                and self.geometric_certificate_digest == geometric.certificate_digest
                and self.labelled_aggregate_digest == campaign.aggregate_digest
                and self.consumed_exports == _WORK95_CONSUMED_EXPORTS
                and all(callable(getattr(
                    resolution if name.startswith(("build_pac", "build_geometric"))
                    else labelled,
                    name, None,
                )) for name in self.consumed_exports)
                and self.freeze_status == FROZEN_WORK95_REVIEW_STATUS
                and self.binding_digest == _digest(self.canonical_payload)
            )
        except (ImportError, OSError, ArithmeticError, TypeError, ValueError,
                AssertionError):
            return False


@lru_cache(maxsize=1)
def build_work95_reviewed_binding() -> Work95ReviewedBinding:
    provisional = Work95ReviewedBinding(
        FROZEN_WORK95_POLYGRAPHIC_SHA256,
        FROZEN_WORK95_LABELLED_SHA256,
        FROZEN_WORK95_PAC_CERTIFICATE_DIGEST,
        FROZEN_WORK95_GEOMETRIC_CERTIFICATE_DIGEST,
        FROZEN_WORK95_LABELLED_AGGREGATE_DIGEST,
        _WORK95_CONSUMED_EXPORTS,
        FROZEN_WORK95_REVIEW_STATUS,
        "",
    )
    result = replace(
        provisional, binding_digest=_digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the reviewed Work-95 detector binding failed replay")
    return result


@dataclass(frozen=True)
class DetectorWitness:
    kind: WitnessKind
    identifier: str
    source_type: str
    target_type: str
    smallest_fixture: str
    matrices: tuple[NamedMatrix, ...]
    exact_facts: tuple[tuple[str, str], ...]
    proposed_map_constructed: bool
    required_law_checked: bool
    nonzero_output_observed: bool
    first_missing_map: str | None
    adversarial_attack: str
    attack_rejected: bool
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work96-detector-witness-v1", self.kind.value, self.identifier,
            self.source_type, self.target_type, self.smallest_fixture,
            self.matrices, self.exact_facts, self.proposed_map_constructed,
            self.required_law_checked, self.nonzero_output_observed,
            self.first_missing_map, self.adversarial_attack,
            self.attack_rejected,
        )

    def verifies_shape(self) -> bool:
        if (
            type(self) is not DetectorWitness
            or type(self.matrices) is not tuple
            or type(self.exact_facts) is not tuple
            or any(type(row) is not NamedMatrix for row in self.matrices)
            or any(
                type(row) is not tuple or len(row) != 2
                or type(row[0]) is not str or type(row[1]) is not str
                for row in self.exact_facts
            )
        ):
            return False
        matrix_names = tuple(row.name for row in self.matrices)
        fact_names = tuple(name for name, _ in self.exact_facts)
        return (
            type(self.kind) is WitnessKind
            and all(type(value) is str and value for value in (
                self.identifier, self.source_type, self.target_type,
                self.smallest_fixture, self.adversarial_attack,
            ))
            and all(
                type(row) is NamedMatrix
                and type(row.name) is str and bool(row.name)
                and type(row.matrix) is FrozenIntegerMatrix
                and row.matrix.verifies_shape()
                for row in self.matrices
            )
            and len(set(matrix_names)) == len(matrix_names)
            and type(self.exact_facts) is tuple and self.exact_facts
            and all(type(name) is str and name and type(value) is str and value
                    for name, value in self.exact_facts)
            and len(set(fact_names)) == len(fact_names)
            and all(type(value) is bool for value in (
                self.proposed_map_constructed, self.required_law_checked,
                self.nonzero_output_observed, self.attack_rejected,
            ))
            and (
                self.first_missing_map is None
                or type(self.first_missing_map) is str and self.first_missing_map
            )
            and (
                self.kind is not WitnessKind.TYPE_FAILURE
                or not self.proposed_map_constructed
                and self.first_missing_map is not None
            )
            and (
                self.kind is not WitnessKind.TYPED_MAP
                or self.proposed_map_constructed
                and self.first_missing_map is None
            )
            and self.attack_rejected
            and self.witness_digest == _digest(self.canonical_payload)
        )


def _witness(
    kind: WitnessKind, identifier: str, source_type: str, target_type: str,
    fixture: str, *, matrices: Iterable[tuple[str, object]] = (),
    facts: Iterable[tuple[str, object]], map_constructed: bool,
    law_checked: bool, nonzero: bool, first_missing: str | None,
    attack: str, attack_rejected: bool,
) -> DetectorWitness:
    frozen_facts = tuple((name, str(value)) for name, value in facts)
    frozen_matrices = tuple(NamedMatrix(name, _matrix(value))
                            for name, value in matrices)
    provisional = DetectorWitness(
        kind, identifier, source_type, target_type, fixture,
        frozen_matrices, frozen_facts, map_constructed, law_checked,
        nonzero, first_missing, attack, bool(attack_rejected), "",
    )
    result = replace(
        provisional, witness_digest=_digest(provisional.canonical_payload),
    )
    if not result.verifies_shape():
        raise AssertionError(f"detector witness {identifier} failed its shape gate")
    return result


_UNIT_SOURCES = {
    "assoc-1": ("work69-associahedron", "work83-gap"),
    "assoc-2": ("work70-polygons", "work83-gap"),
    "share-1": ("work91-circuit-geometry", "work90-path-bounds"),
    "pit-1": ("work91-circuit-geometry", "work74-circuits"),
    "pit-2": ("work91-circuit-geometry", "work74-circuits"),
    "squier-1": ("work72-squier-loop",),
    "squier-2": ("work72-squier-loop", "work95-reviewed"),
    "fi-1": ("work95-reviewed",),
    "mono-1": ("work65-monodromy", "work75-typed-fibres", "work76-rank-two"),
    "mono-2": ("work71-cluster-moduli", "work95-reviewed"),
    "spatial-1": ("work75-typed-fibres",),
    "kz-1": ("work76-rank-two",),
    "hh-1": ("work76-rank-two",),
    "matroid-1": ("work77-matroid", "work69-associahedron"),
    "matroid-2": ("work87-kernel-falsifier", "work80-macroball"),
}


_UNIT_PANELS = {
    "assoc-1": DetectorPanel.HIGHER_ASSOCIAHEDRAL,
    "assoc-2": DetectorPanel.HIGHER_ASSOCIAHEDRAL,
    "squier-1": DetectorPanel.HIGHER_ASSOCIAHEDRAL,
    "squier-2": DetectorPanel.HIGHER_ASSOCIAHEDRAL,
    "fi-1": DetectorPanel.HIGHER_ASSOCIAHEDRAL,
    "share-1": DetectorPanel.POTENTIAL_SHARING_PIT,
    "pit-1": DetectorPanel.POTENTIAL_SHARING_PIT,
    "pit-2": DetectorPanel.POTENTIAL_SHARING_PIT,
    "matroid-1": DetectorPanel.MATROID_RIGIDITY,
    "matroid-2": DetectorPanel.MATROID_RIGIDITY,
    "mono-1": DetectorPanel.MONODROMY,
    "mono-2": DetectorPanel.MONODROMY,
    "hh-1": DetectorPanel.DEFORMATION,
    "spatial-1": DetectorPanel.CATEGORICAL_SPATIAL_KZ,
    "kz-1": DetectorPanel.CATEGORICAL_SPATIAL_KZ,
}


_UNIT_REGISTER_OUTCOMES = {
    "assoc-1": (
        "modified-rescue: Work69 cellular cycles map to defect-syzygy coordinates, not Gap_(b,I)",
        "partial: raw and compressed images are nonzero, but the minimal coordinate and local-Gap target are missed",
        "triggered: the minimal Koszul image is zero and no interface-local encoder exists",
    ),
    "assoc-2": (
        "modified-rescue: a chosen-root/site polygon complex maps cellularly to its adjacent polygon, not Gap_(b,I)",
        "partial: cellularity and defect naturality hold for the chosen site, but no consecutive-bound primitive Gap class is produced",
        "triggered: the original Gap encoder is absent and erasing root/site conflates distinct maps",
    ),
    "share-1": (
        "modified-rescue: the exact charged CircuitMacroball-to-flat-Macroball expansion is total but not size-preserving",
        "partial: exact size values are compared under named conventions, but no proof-path inequality follows",
        "triggered: proof-DAG, EF, operation, face, and move-distance sizes have no common encoder and naive fanout loses vertices",
    ),
    "pit-1": (
        "refuted: a polynomial-output encoder into the unchanged flat target cannot exist under the declared measures",
        "not-met: evaluator commutation cannot coexist with polynomial flat output on the p_n family",
        "triggered: the all-n active-face lower bound is exponential in the linear source encoding",
    ),
    "pit-2": (
        "modified-rescue: CircuitMacroball is a succinct typed encoder with exact evaluation and charged forgetful expansion",
        "conditional: evaluator commutation is exact, but move completeness and polynomial path certificates remain premises",
        "triggered: no local circuit moves, sound geometric lifts, kernel-completeness theorem, or certificate bound exists",
    ),
    "squier-1": (
        "not-constructed: only the exact ground occurrence loop is available, not a label/context-natural inclusion",
        "partial: the ground loop is a primitive integral H1 class before its admitted repair",
        "not-triggered: the base fixture omits the filler, so this unit remains finite evidence only",
    ),
    "squier-2": (
        "not-constructed: no raw occurrence inclusion is natural in labels and contexts relative to every filler",
        "not-met: the proposed persistent family already fails on the repaired ground fixture",
        "triggered: the exact Gamma_AZ_comm filler kills the primitive ground class",
    ),
    "fi-1": (
        "constructed: finite-pointed-set relabelling gives exact degreewise maps",
        "met: generic identity, composition, and both chain-naturality squares pass",
        "not-triggered: constructor-invalid noninjective label maps are rejected at the type boundary",
    ),
    "mono-1": (
        "modified-rescue: the ordered realization fibre carries a nontrivial local system, without an M_total generator functor",
        "partial: fixed-Phi endpoint holonomy changes and the Legendre intertwiner is exact, but generator squares are absent",
        "triggered: naturality on every frozen geometric generator is not supplied",
    ),
    "mono-2": (
        "not-constructed: there is no common realization object or G_total-to-realization functor",
        "not-met: no endpoint separator has commuting squares for all geometric generators",
        "triggered: all 210 chart/potential factorization trials fail to supply a genuine intertwiner",
    ),
    "spatial-1": (
        "not-constructed: no framed flow-category or Burnside attaching object is present",
        "not-met: no functorial spectrum-level operation is defined",
        "triggered: current data stop at chain ranks, filtered complexes, and homology profiles",
    ),
    "kz-1": (
        "modified-rescue: the Legendre connection realizes the Work65 local system, not KZ conformal blocks",
        "partial: exact generator matrices intertwine, but tensor compatibility is not defined",
        "triggered: the KZ connection, conformal-block spaces, and monodromy tensor functor are absent",
    ),
    "hh-1": (
        "not-constructed: no degree-preserving cochain map starts at M_total presentation deformations",
        "not-met: the candidate HH3 obstruction class is zero and is not natural on move generators",
        "triggered: the square cochain is a coboundary in cohomology and the presentation endpoints mismatch",
    ),
    "matroid-1": (
        "not-constructed: Work77 rigidity coordinates have no natural map from macroballs or to Work69 flip cycles",
        "not-met: no all-schema invariant or equal-Phi separation is obtained from embedded rigidity kernels",
        "triggered: representation dependence and the absent incidence encoder kill the proposed rigidity bridge",
    ),
    "matroid-2": (
        "constructed: each semantic face maps to the rational column (1,#ONE vertices) through the Work87 profile",
        "met: all frozen schemas conserve the represented matroid up to relabelling and K0/G(empty) have equal Phi but ranks 1/2",
        "not-triggered: a face-label mutation changes the columns and is detected rather than silently transported",
    ),
}


def _register_row_for_unit(identifier: str) -> CreativeRegisterRow:
    matches = tuple(
        row for row in build_creative_register_contract().rows
        if identifier in row.owner_unit_ids
    )
    if len(matches) != 1:
        raise AssertionError("a detector unit must have exactly one Section-8 row")
    return matches[0]


def _central_effect(identifier: str) -> str:
    if identifier == "matroid-2":
        return (
            "successful detector: a new central invariant shadow is constructed; "
            "it does not change M_total, discharge (GK), or reopen an earlier verdict"
        )
    return (
        "none: the unit does not change M_total, discharge (GK), "
        "or reopen an earlier verdict"
    )


@lru_cache(maxsize=1)
def _detector_specs() -> tuple[object, ...]:
    from . import audit4_contracts as contracts
    manifest = contracts.build_contract_manifest()
    audit = contracts.audit_contract_manifest(manifest)
    if not audit.valid:
        raise AssertionError("the frozen Work-79 contract failed before Work 96")
    rows = tuple(row for row in manifest.research_units if row.work == 96)
    if tuple(row.identifier for row in rows) != tuple(_UNIT_SOURCES):
        raise AssertionError("the Work-96 unit order changed")
    return rows


def _spec(identifier: str) -> object:
    try:
        return next(row for row in _detector_specs()
                    if row.identifier == identifier)
    except StopIteration as error:
        raise KeyError(identifier) from error


@dataclass(frozen=True)
class DetectorUnitResult:
    unit_id: str
    objective_id: str
    objective: str
    candidate_relation: str
    maximum_work: str
    required_attack: str
    panel: DetectorPanel
    source_ids: tuple[str, ...]
    witness: DetectorWitness
    disposition: DetectorDisposition
    exact_scope: str
    exact_nonclaim: str
    creative_register_row_digest: str
    first_required_map_result: str
    success_signal_result: str
    early_kill_signal_result: str
    central_effect: str
    unit_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work96-detector-unit-v1", self.unit_id, self.objective_id,
            self.objective, self.candidate_relation, self.maximum_work,
            self.required_attack, self.panel.value, self.source_ids,
            self.witness.witness_digest, self.disposition.value,
            self.exact_scope, self.exact_nonclaim,
            self.creative_register_row_digest,
            self.first_required_map_result, self.success_signal_result,
            self.early_kill_signal_result, self.central_effect,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not DetectorUnitResult
            or type(self.unit_id) is not str
            or type(self.objective_id) is not str
            or type(self.objective) is not str
            or type(self.candidate_relation) is not str
            or type(self.maximum_work) is not str
            or type(self.required_attack) is not str
            or type(self.panel) is not DetectorPanel
            or type(self.source_ids) is not tuple
            or any(type(value) is not str for value in self.source_ids)
            or type(self.witness) is not DetectorWitness
            or type(self.disposition) is not DetectorDisposition
            or type(self.exact_scope) is not str or not self.exact_scope
            or type(self.exact_nonclaim) is not str or not self.exact_nonclaim
            or not _is_digest(self.creative_register_row_digest)
            or type(self.first_required_map_result) is not str
            or not self.first_required_map_result
            or type(self.success_signal_result) is not str
            or not self.success_signal_result
            or type(self.early_kill_signal_result) is not str
            or not self.early_kill_signal_result
            or type(self.central_effect) is not str or not self.central_effect
            or not _is_digest(self.unit_digest)
        ):
            return False
        try:
            spec = _spec(self.unit_id)
            expected = _expected_detector_unit(self.unit_id)
            register = _register_row_for_unit(self.unit_id)
            return (
                self.objective_id == spec.objective_id
                and self.objective == spec.objective
                and self.candidate_relation == spec.candidate_relation
                and self.maximum_work == spec.maximum_work
                and self.required_attack == spec.required_attack
                and self.panel == _UNIT_PANELS[self.unit_id]
                and self.source_ids == _UNIT_SOURCES[self.unit_id]
                and self.witness.verifies_shape()
                and self.candidate_relation == register.relation
                and self.creative_register_row_digest == register.row_digest
                and (
                    self.first_required_map_result,
                    self.success_signal_result,
                    self.early_kill_signal_result,
                ) == _UNIT_REGISTER_OUTCOMES[self.unit_id]
                and self.first_required_map_result.startswith((
                    "constructed:", "modified-rescue:",
                    "not-constructed:", "refuted:",
                ))
                and self.success_signal_result.startswith((
                    "met:", "partial:", "not-met:", "conditional:",
                ))
                and self.early_kill_signal_result.startswith((
                    "triggered:", "not-triggered:",
                ))
                and self == expected
                and self.unit_digest == _digest(self.canonical_payload)
            )
        except (AttributeError, ImportError, KeyError, TypeError, ValueError,
                AssertionError):
            return False


def _unit(
    identifier: str, witness: DetectorWitness,
    disposition: DetectorDisposition, scope: str, nonclaim: str,
) -> DetectorUnitResult:
    spec = _spec(identifier)
    register = _register_row_for_unit(identifier)
    register_outcome = _UNIT_REGISTER_OUTCOMES[identifier]
    provisional = DetectorUnitResult(
        identifier, spec.objective_id, spec.objective,
        spec.candidate_relation, spec.maximum_work, spec.required_attack,
        _UNIT_PANELS[identifier], _UNIT_SOURCES[identifier], witness,
        disposition, scope, nonclaim, register.row_digest,
        *register_outcome,
        _central_effect(identifier),
        "",
    )
    return replace(
        provisional, unit_digest=_digest(provisional.canonical_payload),
    )


def _caught(thunk: object, exception: type[BaseException] = Exception) -> bool:
    try:
        thunk()  # type: ignore[operator]
    except exception:
        return True
    return False


def _face_one_count_matrix(sphere: object) -> FrozenIntegerMatrix:
    """Represent each semantic face by ``(1, number of ONE vertices)``."""

    from . import arithmetic_macroball as macroball
    if type(sphere) is not macroball.SemanticSphere:
        raise TypeError("face-composition coordinates need one SemanticSphere")
    labels = sphere.label_map
    columns = tuple(
        (1, sum(labels[vertex].kind is macroball.LabelKind.ONE
                for vertex in face.cycle))
        for face in sphere.faces
    )
    return FrozenIntegerMatrix(
        2, len(columns),
        (
            tuple(column[0] for column in columns),
            tuple(column[1] for column in columns),
        ),
    )


def _profile_one_count_multiset(profile: object) -> tuple[int, ...]:
    cycles = getattr(profile, "oriented_face_label_cycles", None)
    if type(cycles) is not tuple:
        raise TypeError("face-composition factorization needs a Work87 profile")
    return tuple(sorted(
        sum(kind == "one" and atom is None for kind, atom in cycle)
        for cycle in cycles
    ))


def _assoc_1() -> DetectorUnitResult:
    from . import kernel_gap as gap
    row = gap.hexagon_koszul_regression()
    if not row.verifies():
        raise AssertionError("the typed associahedral regression failed")
    malformed = gap.TypedIntegerMap(
        row.graph_cycles, row.raw_occurrence_syzygies,
        gap.IntegerMatrixSnapshot.zero(19, row.graph_cycles.rank),
    )
    witness = _witness(
        WitnessKind.TYPED_MAP, "assoc-cell-map",
        "Work69 integral hexagon graph-cycle lattice",
        "Work69 raw/compressed/minimal defect-syzygy coordinates",
        "the labelled oriented hexagon with 14 triangulations and 21 flips",
        matrices=(
            ("cycles-to-raw", row.cycles_to_raw.matrix),
            ("cycles-to-compressed", row.cycles_to_compressed.matrix),
            ("cycles-to-minimal", row.cycles_to_minimal.matrix),
        ),
        facts=(
            ("facet-count", row.facet_count),
            ("map-ranks", "8,3,0"),
            ("missed-minimal-generator", row.missed_koszul_representative),
            ("local-Gap-map", "not supplied"),
        ),
        map_constructed=True, law_checked=True, nonzero=True,
        first_missing=None,
        attack="replace the 20-by-8 raw target matrix by a 19-by-8 matrix",
        attack_rejected=not malformed.verifies(),
    )
    return _unit(
        "assoc-1", witness, DetectorDisposition.COMPUTED_MAP,
        "the exact Work-69 hexagon maps reach raw and compressed syzygies, with zero minimal image",
        "this computed map is not a map into any interface-local Gap_(b,I)",
    )


def _assoc_2() -> DetectorUnitResult:
    from . import kernel_gap as gap
    from . import polygon_gap as polygon
    ear = polygon.ear_insertion_certificate(
        5, polygon.ROOTED_TWO_PARAMETER, 2, root_edge=(0, 1),
    )
    other_site = polygon.ear_insertion_certificate(
        5, polygon.ROOTED_TWO_PARAMETER, 3, root_edge=(0, 1),
    )
    default_root = polygon.ear_insertion_certificate(
        5, polygon.ROOTED_TWO_PARAMETER, 2,
    )
    panel = gap.build_kernel_gap_fixture_panel()
    if not ear.verifies() or not panel.verifies():
        raise AssertionError("the polygon/gap source fixtures failed")
    erased_site = _caught(lambda: polygon.ear_insertion_certificate(
        5, polygon.ROOTED_TWO_PARAMETER, root_edge=(0, 1),
    ), TypeError)
    witness = _witness(
        WitnessKind.TYPED_MAP, "assoc-chosen-root-site-rescue",
        "the rooted pentagon cellular/defect complex with insertion site 2",
        "the rooted hexagon fixed-diagonal facet cellular/defect complex",
        "the 5-to-6 ear embedding with root (0,1) and insertion site 2",
        matrices=(("ear-f0", ear.f0), ("ear-f1", ear.f1), ("ear-f2", ear.f2)),
        facts=(
            ("source-root-edge", ear.source_root_edge),
            ("target-root-edge", ear.target_root_edge),
            ("insertion-site", ear.inserted_after),
            ("fixed-diagonal", ear.fixed_diagonal),
            ("ear-cellular-map", ear.cellular_map_constructed),
            ("ear-potential-natural", ear.potential_natural_up_to_ear),
            ("ear-defects-natural", ear.defects_natural),
            ("seed-gap-signatures", tuple(row.basis_independent_signature
                                           for row in panel.seed_gaps)),
            ("map-into-interface-Gap", False),
        ),
        map_constructed=True, law_checked=True, nonzero=True,
        first_missing=None,
        attack="erase the chosen root/site and identify the maps at sites 2 and 3",
        attack_rejected=(
            erased_site
            and ear.fixed_diagonal != other_site.fixed_diagonal
            and ear.vertex_relabelling != other_site.vertex_relabelling
            and ear.source_root_edge != default_root.source_root_edge
            and ear.source_word != default_root.source_word
        ),
    )
    return _unit(
        "assoc-2", witness, DetectorDisposition.COMPUTED_MAP,
        "a chosen root and insertion site give an exact nonzero adjacent-polygon cellular map with natural defect coordinates",
        "the root/site cannot be erased, and no map into a local Gap_(b,I), unchosen natural family, or gap predictor is inferred",
    )


def _share_1() -> DetectorUnitResult:
    from . import circuit_geometry as geometry
    from . import kernel_bounds as bounds
    row = geometry.cube_encoding_row(3)
    expansion = geometry.forget_to_macroball(row.circuit_macroball)
    sharing = geometry.sharing_map_boundary(3)
    newton = next(row for row in bounds.potential_campaign()
                   if row.family is bounds.CandidateFamily.NEWTON_SUPPORT)
    if not expansion.verify() or not sharing.verify() or not newton.verifies_shape():
        raise AssertionError("the sharing/potential fixtures failed")
    witness = _witness(
        WitnessKind.TYPED_MAP, "charged-forgetful-expansion",
        "every validated Work91 CircuitMacroball shared semantic DAG",
        "its coefficient-expanded ordinary Work80 Macroball",
        "p_3=(1+x0)(1+x1)(1+x2) plus the nonpoint fanout control",
        facts=(
            ("map-identifier", expansion.map_identifier),
            ("source-node-records", expansion.source_encoded_size),
            ("circuit-operations", sharing.circuit_operations),
            ("charged-expansion-active-faces", expansion.expansion_active_faces),
            ("evaluator-commutes", expansion.evaluator_commutes),
            ("occurrence-section-commutes", expansion.occurrence_section_commutes),
            ("recursive-EF-inequalities", sharing.recursive_ef_inequalities),
            ("recursive-EF-equations", sharing.recursive_ef_equations),
            ("lost-naively-shared-Newton-vertices", sharing.lost_newton_vertices),
            ("Newton-support-one-step-constant", newton.uniform_change_constant),
            ("Newton-support-path-bound", newton.promoted_to_path_length_bound),
        ),
        map_constructed=True, law_checked=True, nonzero=True,
        first_missing=None,
        attack="identify a nonpoint fanout lift literally; four Newton vertices disappear",
        attack_rejected=(
            not sharing.naive_shared_minkowski_projection_exact
            and sharing.lost_newton_vertices == 4
        ),
    )
    return _unit(
        "share-1", witness, DetectorDisposition.PROVED_MAP,
        "the general typed forgetful map expands every coefficient occurrence, charges its full output, and commutes with Phi and U; the EF map remains separately typed",
        "proof-DAG, EF, operation, face, and move-distance sizes are not equal, and Newton/support remains conserved-only for path length",
    )


def _pit_1() -> DetectorUnitResult:
    from . import circuit_geometry as geometry
    from . import circuit_polyhedra as circuits
    source = circuits.CircuitPITInstance(
        circuits.add(circuits.var("x"), circuits.neg(circuits.var("x"))),
        ("x",),
    )
    target, forward = circuits.pit_to_scalar_kernel(source)
    returned, backward = circuits.scalar_kernel_to_pit(target)
    flat = geometry.flat_encoder_boundary()
    row = geometry.cube_encoding_row(3)
    forged = replace(flat, polynomial_output_encoder_exists=True)
    unknown = geometry.search_growth_witness(
        geometry.PolynomialSizeContract(1000, 10), 2,
    )
    if not (forward.verify() and backward.verify() and flat.verify()
            and row.verify()):
        raise AssertionError("the flat PIT encoder obstruction failed")
    witness = _witness(
        WitnessKind.TYPE_FAILURE, "pit-flat-encoder",
        "validated arithmetic circuits measured by reachable typed node records",
        "unchanged Work80 flat Macroballs measured by active semantic faces",
        "p_3 as the smallest strict row, backed by the all-n coefficient-l1 theorem",
        facts=(
            ("source-node-records-at-3", row.circuit_node_records.value),
            ("flat-active-faces-at-3", row.flat_active_faces.value),
            ("all-n-source-formula", flat.source_encoding_formula),
            ("all-n-target-lower-bound", flat.target_lower_formula),
            ("asymptotic-theorem", flat.asymptotic_theorem),
            ("polynomial-flat-output-encoder", flat.polynomial_output_encoder_exists),
            ("scalar-PIT-positive-control", source.answer == target.answer == returned.answer),
            ("scalar-overheads", (forward.additive_node_overhead,
                                  backward.additive_node_overhead)),
        ),
        map_constructed=False, law_checked=True, nonzero=False,
        first_missing=(
            "polynomial output size already fails for any circuit-to-unchanged-"
            "flat-Macroball encoder satisfying evaluator commutation"
        ),
        attack="replace the all-n theorem by a finite cutoff or assert a polynomial-output encoder",
        attack_rejected=(
            isinstance(unknown, geometry.GrowthSearchUnknown)
            and not forged.verify()
        ),
    )
    return _unit(
        "pit-1", witness, DetectorDisposition.EXACT_OBSTRUCTION,
        "the p_n family gives an exact all-n obstruction to polynomial output in the unchanged flat geometric syntax",
        "the obstruction is not a general circuit lower bound; scalar PIT interreductions do not supply geometry, moves, or connectivity",
    )


def _pit_2() -> DetectorUnitResult:
    from . import circuit_polyhedra as circuits
    from . import circuit_geometry as geometry
    enriched = geometry.enriched_syntax_boundary()
    evidence = geometry.PITConnectivityEvidence(
        True, True, False, False, True, False,
    )
    conditional = geometry.pit_connectivity_boundary(evidence)
    assumed_evidence = geometry.PITConnectivityEvidence(
        True, True, True, True, True, True,
    )
    assumed_conditional = geometry.pit_connectivity_boundary(assumed_evidence)
    circuit = circuits.add(circuits.var("x"), circuits.neg(circuits.var("x")))
    succinct = geometry.circuit_macroball(
        circuit, ("x",), (0,), geometry.CircuitDomain.INTEGER_PIT,
    )
    expansion = geometry.forget_to_macroball(succinct)
    source = circuits.CircuitPITInstance(circuit, ("x",))
    target, forward = circuits.pit_to_scalar_kernel(source)
    returned, backward = circuits.scalar_kernel_to_pit(target)
    one_missing = geometry.pit_connectivity_boundary(replace(
        assumed_evidence, evaluator_commutation=False,
    ))
    if not (enriched.verify() and conditional.verify() and expansion.verify()
            and forward.verify() and backward.verify()):
        raise AssertionError("the succinct PIT bridge failed")
    witness = _witness(
        WitnessKind.TYPE_FAILURE, "pit-succinct-circuit-macroball",
        "Work91 integer-PIT CircuitMacroball",
        "a local-move connectivity problem on the same succinct syntax",
        "the cancellation circuit x+(-x) and its charged exact forgetful expansion",
        facts=(
            ("succinct-encoded-size", succinct.encoded_size),
            ("succinct-operation-size", succinct.operation_size),
            ("exact-evaluator", enriched.exact_evaluator),
            ("exact-forgetful-expansion", enriched.exact_forgetful_expansion),
            ("expansion-size-charged", enriched.expansion_size_charged),
            ("expanded-active-faces", expansion.expansion_active_faces),
            ("conditional-premises", tuple(zip(
                conditional.premises,
                tuple(getattr(evidence, field.name)
                      for field in fields(evidence)),
            ))),
            ("enriched-local-moves", enriched.declared_local_circuit_moves),
            ("sound-geometric-lifts", enriched.sound_geometric_lifts),
            ("conditional-active", conditional.implication_active),
            ("all-six-assumed-active", assumed_conditional.implication_active),
            ("scalar-PIT-positive-control", source.answer == target.answer == returned.answer),
        ),
        map_constructed=False, law_checked=False, nonzero=False,
        first_missing=(
            "sound local circuit moves and geometric lifts, kernel completeness, "
            "and a polynomial connectivity-certificate bound"
        ),
        attack="drop one of the six named premises while retaining the conditional conclusion",
        attack_rejected=(
            not conditional.implication_active
            and assumed_conditional.implication_active
            and not one_missing.implication_active
            and not conditional.unconditional_reduction_claimed
        ),
    )
    return _unit(
        "pit-2", witness, DetectorDisposition.CONDITIONAL_BRIDGE,
        "CircuitMacroball supplies succinct typed syntax, exact evaluation, and a charged forgetful map; PIT-to-connectivity is recorded under six explicit premises",
        "no local circuit moves, sound lifts, kernel completeness, polynomial path certificates, unconditional reduction, or PIT hardness claim is supplied",
    )


def _squier_1() -> DetectorUnitResult:
    from . import coherence_modulo as coherence
    data = coherence.build_coherence_modulo_data()
    d1, d2 = coherence.boundary_matrices(data.current_fixture)
    zero_coefficients = (0,) * len(data.separator.coefficients)
    zero_pairing = sum(a * b for a, b in zip(
        zero_coefficients, data.current_fixture.cycle_basis[0],
    ))
    if not (
        data.current_homology == coherence.integral_homology(data.current_fixture)
        and data.repaired_homology == coherence.integral_homology(data.repaired_fixture)
        and data.current_homology.h1_rank == 1
        and data.repaired_homology.h1_rank == 0
        and abs(data.separator.candidate_pairing) == 1
    ):
        raise AssertionError("the bounded primitive Squier loop failed")
    witness = _witness(
        WitnessKind.EXACT_COMPUTATION, "squier-primitive-loop",
        "Work72 zero-two-cell raw proof-path complex",
        "its integral H1 and fundamental group",
        "the x+0 / ADD-commutativity loop",
        matrices=(("current-d1", d1), ("current-d2", d2)),
        facts=(
            ("current-H1-rank", data.current_homology.h1_rank),
            ("separator-pairing", data.separator.candidate_pairing),
            ("current-pi1", data.current_pi1.simplified_group),
            ("repaired-H1-rank", data.repaired_homology.h1_rank),
        ),
        map_constructed=False, law_checked=True, nonzero=True,
        first_missing=None,
        attack="erase every equation-edge coefficient from the separating cochain",
        attack_rejected=(zero_pairing == 0),
    )
    return _unit(
        "squier-1", witness, DetectorDisposition.FINITE_EVIDENCE,
        "the selected bounded loop is a primitive nonzero integral H1 class before repair",
        "one ground loop is not a schematic labelled family or an unrestricted pi1 theorem",
    )


def _squier_2() -> DetectorUnitResult:
    from . import coherence_modulo as coherence
    from . import polygraphic_resolution as resolution
    data = coherence.build_coherence_modulo_data()
    pac = resolution.build_pac_occurrence_linearization()
    attached = tuple(row for row in pac.relations
                     if row.status is resolution.RelationStatus.ATTACHED_FILLER)
    if not pac.verifies() or len(attached) != 1:
        raise AssertionError("the Work95 attached Squier fixture failed")
    witness = _witness(
        WitnessKind.TYPE_FAILURE, "squier-tower-variant",
        "the Work72 primitive loop transported as a Work95 occurrence shell",
        "a context/label-natural family modulo every admitted filler",
        "the same ground shell after attaching Gamma_AZ_comm",
        facts=(
            ("attached-relation", attached[0].key),
            ("attached-filler-digest", attached[0].filler_digest),
            ("before-H1-rank", data.current_homology.h1_rank),
            ("after-H1-rank", data.repaired_homology.h1_rank),
            ("PAC-candidate-nullity", pac.dependencies.candidate_relation_nullity_over_qq),
            ("PAC-actual-higher-relations", pac.dependencies.actual_higher_relation_constructed),
        ),
        map_constructed=False, law_checked=False, nonzero=False,
        first_missing="a raw occurrence inclusion natural in labels and contexts and independent relative to all admitted fillers",
        attack="claim persistence after the exact admitted ground filler is attached",
        attack_rejected=(
            data.current_homology.h1_rank == 1
            and data.repaired_homology.h1_rank == 0
        ),
    )
    return _unit(
        "squier-2", witness, DetectorDisposition.EXACT_OBSTRUCTION,
        "the base primitive class is killed by the one exact admitted filler; no tower transport map exists",
        "candidate-boundary nullity is not a persistent Squier class or a four-cell family",
    )


def _fi_1() -> DetectorUnitResult:
    from . import labelled_rewrite_functor as labelled
    campaign = labelled.build_labelled_fi_star_campaign()
    source = labelled.finite_pointed_set(("a",))
    target = labelled.finite_pointed_set(("a", "b"))
    arrow = labelled.pointed_injection(source, target, ("b",))
    map_ = labelled.build_labelled_chain_map(arrow)
    noninjective = _caught(lambda: labelled.pointed_injection(
        target, target, ("a", "a"),
    ), ValueError)
    if not campaign.verifies() or not map_.verifies():
        raise AssertionError("the Work95 FI_*^str functor failed")
    witness = _witness(
        WitnessKind.TYPED_MAP, "fi-generic-map",
        "finite pointed string sets and basepoint-preserving injections",
        "three-term labelled Work72 chain complexes over ZZ",
        "the injection {*,a}->{*,a,b} sending a to b",
        matrices=(("F0", map_.f0), ("F1", map_.f1), ("F2", map_.f2)),
        facts=(
            ("identity-law", campaign.generic_laws.identity_law_executable),
            ("composition-law", campaign.generic_laws.composition_law_executable),
            ("chain-naturality", campaign.generic_laws.chain_naturality_executable),
            ("work95-labelled-aggregate", campaign.aggregate_digest),
            ("representation-stability", campaign.stability.representation_stability_claimed),
        ),
        map_constructed=True, law_checked=True, nonzero=True,
        first_missing=None,
        attack="identify two active labels in a purported pointed injection",
        attack_rejected=noninjective,
    )
    return _unit(
        "fi-1", witness, DetectorDisposition.PROVED_MAP,
        "generic identity, composition, and both chain squares hold on the exact FI_*^str category",
        "the unlabelled Work73 tower and representation stability are not recovered",
    )


def _mono_1() -> DetectorUnitResult:
    from . import phi_fiber_types as fibres
    from . import rank2_bridge as rank2
    from . import realization_monodromy as monodromy
    fibre = fibres.build_realization_fiber_certificate()
    legendre = rank2.build_legendre_bridge_certificate()
    separator = monodromy.equal_phi_separator()
    state = monodromy.RefinedState(
        ("a", "b", "c", "d"), monodromy.PrimitiveSlope(0, 1),
    )
    unframed_rejected = _caught(lambda: monodromy.braid_on_refined_state(
        ((0, 1),), state, require_ordered=True,
    ), ValueError)
    if not (fibre.verifies() and legendre.verifies() and separator.verifies()):
        raise AssertionError("the realization local system failed")
    witness = _witness(
        WitnessKind.TYPED_MAP, "monodromy-local-system",
        "based loops of the ordered realization fibre M_(0,4)",
        "rank-two projective integral homology and Legendre Gauss-Manin local systems",
        "gamma_0,gamma_1,gamma_infinity at lambda=2",
        matrices=tuple(
            (f"Work65-{name}", value) for name, value in fibre.monodromy
        ) + (("Legendre-intertwiner", legendre.monodromy.intertwiner),),
        facts=(
            ("local-system-rank", fibre.local_system_rank),
            ("scalar-fixed", separator.scalar_fixed),
            ("colors-fixed", separator.colors_fixed),
            ("refinement-changed", separator.refinement_changed),
            ("projective-intertwining", legendre.monodromy.projective_intertwining),
        ),
        map_constructed=True, law_checked=True, nonzero=True,
        first_missing=None,
        attack="use an unframed half twist as a loop fixing ordered color labels",
        attack_rejected=unframed_rejected,
    )
    return _unit(
        "mono-1", witness, DetectorDisposition.COMPUTED_MAP,
        "the fixed-Phi realization loop groupoid carries a nontrivial rank-two local system with an exact Legendre intertwiner",
        "this is not yet a functor on Work95 geometric move generators",
    )


def _mono_2() -> DetectorUnitResult:
    from . import cluster_moduli_bridge as cluster
    from . import polygraphic_resolution as resolution
    obstruction = cluster.intertwining_obstruction_certificate()
    geometric = resolution.build_geometric_occurrence_linearization()
    forged = replace(obstruction, genuine_intertwiners=("forged",))
    if not obstruction.verifies() or not geometric.verifies():
        raise AssertionError("the monodromy/geometric comparison sources failed")
    witness = _witness(
        WitnessKind.TYPE_FAILURE, "monodromy-fibre-variant",
        "Work95 G_total object/generator occurrences",
        "Work65 based realization local system",
        "six geometric generators versus all 210 Work71 chart/potential trials",
        facts=(
            ("geometric-generators", len(geometric.generators)),
            ("chart-potential-failures", len(obstruction.factorization_failures)),
            ("genuine-intertwiners", obstruction.genuine_intertwiners),
            ("selected-real-chamber-pi1-rank", obstruction.selected_real_chamber_pi1_rank),
            ("Work65-generator-nontrivial", obstruction.work65_generator_nontrivial),
        ),
        map_constructed=False, law_checked=False, nonzero=False,
        first_missing="a common realization object and a naturality square for every G_total generator",
        attack="insert a prose intertwiner without changing any of the 210 failed factorization tests",
        attack_rejected=not forged.verifies(),
    )
    return _unit(
        "mono-2", witness, DetectorDisposition.REJECTED_TYPE_MISMATCH,
        "the local system is nontrivial, but no G_total-to-realization functor reaches it",
        "equal Phi and a contractible real chamber do not provide geometric-generator naturality",
    )


def _spatial_1() -> DetectorUnitResult:
    from . import phi_fiber_types as fibres
    screen = fibres.build_spatial_refinement_screen()
    forged = replace(screen, spectrum_constructed=True)
    if not screen.verifies():
        raise AssertionError("the spatial refinement screen failed")
    witness = _witness(
        WitnessKind.TYPE_FAILURE, "spatial-refinement",
        "finite filtered integral chain data in M0",
        "a framed flow-category or Burnside attaching object and its spectrum",
        "the first Work75 filtered-chain object",
        facts=(
            ("missing-data-count", len(screen.missing_data)),
            ("chain-ranks", screen.chain_profile.chain_ranks),
            ("homology-free-ranks", screen.chain_profile.homology_free_ranks),
            ("spectrum-constructed", screen.spectrum_constructed),
        ),
        map_constructed=False, law_checked=False, nonzero=False,
        first_missing=screen.minimal_missing_structure,
        attack="toggle the spectrum flag while supplying no framed attaching data",
        attack_rejected=not forged.verifies(),
    )
    return _unit(
        "spatial-1", witness, DetectorDisposition.EXACT_OBSTRUCTION,
        "the complete Work75 input audit exhibits the exact attaching-data debt that blocks constructing the proposed spectrum from current data",
        "this is an input-debt obstruction, not a theorem that no spatial refinement or Steenrod operation can exist",
    )


def _kz_1() -> DetectorUnitResult:
    from . import rank2_bridge as rank2
    rejected = rank2.build_rejected_correspondence_certificate()
    legendre = rank2.build_legendre_bridge_certificate()
    forged = replace(rejected, equivalence_or_functor_claimed=True)
    if not rejected.verifies() or not legendre.verifies():
        raise AssertionError("the rank-two/KZ source screen failed")
    witness = _witness(
        WitnessKind.TYPED_MAP, "legendre-hypergeometric-rescue",
        "the Legendre Gauss-Manin local system on P1-{0,1,infinity}",
        "the Work65 rank-two projective integral-homology local system",
        "three based puncture generators at lambda=2 in the pinned integral bases",
        matrices=(
            ("intersection-form", legendre.monodromy.intersection_form),
            ("nonidentity-intertwiner", legendre.monodromy.intertwiner),
        ) + tuple(
            (f"Legendre-{name}", value)
            for name, value in legendre.monodromy.legendre_monodromy
        ) + tuple(
            (f"Work65-{name}", value)
            for name, value in legendre.monodromy.work65_monodromy
        ),
        facts=(
            ("promoted-rescue", legendre.promoted_name),
            ("local-system-rank", legendre.monodromy.local_system_rank),
            ("exact-Picard-Fuchs-identity", legendre.picard_fuchs.exact_symbolic_identity),
            ("explicit-intertwiner", legendre.explicit_intertwiner_supplied),
            ("projective-intertwining", legendre.monodromy.projective_intertwining),
            ("puncture-product", legendre.monodromy.work65_product),
            ("required-KZ-constructions", len(rejected.required_constructions)),
            ("supplied-KZ-constructions", len(rejected.supplied_constructions)),
            ("missing-KZ-constructions", rejected.missing_constructions),
        ),
        map_constructed=True, law_checked=True, nonzero=True,
        first_missing=None,
        attack="promote numerical package resemblance to a KZ tensor functor",
        attack_rejected=not forged.verifies(),
    )
    return _unit(
        "kz-1", witness, DetectorDisposition.COMPUTED_MAP,
        "the exact Legendre Picard-Fuchs system and a nonidentity integral conjugacy realize the Work65 rank-two local system",
        "the rescue targets the hypergeometric local system only: no KZ connection, conformal-block identification, tensor compatibility, or categorical functor is claimed",
    )


def _hh_1() -> DetectorUnitResult:
    from . import rank2_bridge as rank2
    obstruction = rank2.build_deformation_obstruction_certificate()
    forged = replace(obstruction, hh3_obstruction_zero=False)
    if not obstruction.verifies():
        raise AssertionError("the Hochschild obstruction source failed")
    witness = _witness(
        WitnessKind.TYPE_FAILURE, "hh-poisson-map",
        "relative Hochschild cochains of the quantum-plane presentation",
        "deformations of the frozen geometric move presentation M_total",
        "the first-order log-canonical class and its Gerstenhaber square",
        facts=(
            ("HH2-class-nonzero", obstruction.hh2_nonzero),
            ("square-cochain-nonzero", obstruction.square_cochain_nonzero),
            ("obstruction-identity", obstruction.obstruction_identity),
            ("HH3-obstruction-zero", obstruction.hh3_obstruction_zero),
        ),
        map_constructed=False, law_checked=False, nonzero=False,
        first_missing="a degree-preserving cochain map from M_total presentation deformations to the quantum-plane Hochschild complex",
        attack="mistake the nonzero square cochain for a nonzero HH3 cohomology class",
        attack_rejected=(not forged.verifies() and obstruction.hh3_obstruction_zero),
    )
    return _unit(
        "hh-1", witness, DetectorDisposition.REJECTED_TYPE_MISMATCH,
        "the required degree-preserving map from M_total presentation deformations to the Hochschild complex is absent, while the candidate HH3 class vanishes",
        "the nonzero HH2 class and square cochain do not obstruct deforming M_total",
    )


def _matroid_1() -> DetectorUnitResult:
    from . import matroid_hodge_bridge as matroid
    panel = matroid.build_matroid_hodge_panel()
    attempt = panel.gap_attempt
    forged = replace(attempt, constructed_natural_map=True)
    if not panel.verifies() or not attempt.verifies(panel.representations):
        raise AssertionError("the matroid rigidity panel failed")
    witness = _witness(
        WitnessKind.TYPE_FAILURE, "matroid-rigidity-map",
        "represented rank-two matroid rigidity kernels",
        "Work69 flip-cycle lattice and minimal Koszul coordinate",
        "five represented rank-two matroids versus the labelled hexagon",
        facts=(
            ("Work69-map-profile", attempt.work69_map_profile),
            ("rigidity-kernel-ranks", tuple(row[4]
                                             for row in attempt.rigidity_profiles)),
            ("rigidity-cokernel-ranks", tuple(row[5]
                                               for row in attempt.rigidity_profiles)),
            ("groundset-to-cycle-map", attempt.groundset_to_cycle_map_supplied),
        ),
        map_constructed=False, law_checked=False, nonzero=False,
        first_missing="a ground-set-to-flip-cycle map natural in represented-matroid morphisms",
        attack="infer the missing rank-one Koszul direction from unrelated endpoint ranks",
        attack_rejected=not forged.verifies(panel.representations),
    )
    return _unit(
        "matroid-1", witness, DetectorDisposition.REJECTED_TYPE_MISMATCH,
        "the existing rigidity source has no typed map to the labelled flip-cycle source",
        "rank coincidence does not predict the missing Koszul generator",
    )


def _matroid_2() -> DetectorUnitResult:
    from . import arithmetic_macroball as macroball
    from . import kernel_falsifier as falsifier
    separation = falsifier.k0_g0_separation()
    theorem = separation.invariant
    source_sphere = separation.source.gball.semantic_macroball.rebuild().semantic
    target_sphere = separation.target.gball.semantic_macroball.rebuild().semantic
    source_matrix = _face_one_count_matrix(source_sphere)
    target_matrix = _face_one_count_matrix(target_sphere)
    source_profile_counts = _profile_one_count_multiset(
        separation.source.gball.profile
    )
    target_profile_counts = _profile_one_count_multiset(
        separation.target.gball.profile
    )
    target_one_vertex = next(
        vertex.identifier for vertex in target_sphere.vertices
        if vertex.label.kind is macroball.LabelKind.ONE
    )
    mutated_sphere = macroball.SemanticSphere(
        tuple(
            macroball.SemanticVertex(
                vertex.identifier,
                macroball.AtomicLabel.zero()
                if vertex.identifier == target_one_vertex else vertex.label,
            )
            for vertex in target_sphere.vertices
        ),
        target_sphere.faces,
        "work96-face-label-mutation-attack",
    )
    mutated_matrix = _face_one_count_matrix(mutated_sphere)
    factors_through_profiles = (
        tuple(sorted(source_matrix.entries[1])) == source_profile_counts
        and tuple(sorted(target_matrix.entries[1])) == target_profile_counts
    )
    vertical_factor = all(
        row.semantic_action
        == "every verified occurrence has source.base = target.base; rebuild_semantic is therefore literal"
        for row in theorem.vertical_proofs
    )
    structural_factor = all(
        row.source_profile == row.target_profile and row.face_bijection
        for row in theorem.structural_proofs
    )
    if not (
        separation.verifies() and theorem.verifies()
        and source_matrix.entries == ((1, 1, 1, 1), (0, 0, 0, 0))
        and target_matrix.rank_over_qq == 2
        and target_profile_counts == (1, 1, 2, 2)
        and factors_through_profiles and vertical_factor and structural_factor
    ):
        raise AssertionError("the Work87 face-composition shadow failed")
    witness = _witness(
        WitnessKind.TYPED_MAP, "face-composition-represented-matroid",
        "Work87 certified G-ball semantic spheres with their oriented face-label profiles",
        "rational represented matroids on semantic faces, up to ground-set relabelling",
        "K0 and G(empty), with each face f mapped to (1,#ONE vertices on f)",
        matrices=(
            ("K0-face-columns", source_matrix),
            ("Gempty-face-columns", target_matrix),
            ("mutated-Gempty-face-columns", mutated_matrix),
        ),
        facts=(
            ("K0-column-multiset", tuple(zip(*source_matrix.entries))),
            ("Gempty-column-multiset", tuple(zip(*target_matrix.entries))),
            ("K0-rank-over-QQ", source_matrix.rank_over_qq),
            ("Gempty-rank-over-QQ", target_matrix.rank_over_qq),
            ("factors-through-oriented-face-label-profile", factors_through_profiles),
            ("vertical-schema-count", len(theorem.vertical_proofs)),
            ("vertical-literal-boundary-factor", vertical_factor),
            ("structural-equation-count", len(theorem.structural_proofs)),
            ("structural-total-face-label-factor", structural_factor),
            ("conserved-up-to-ground-set-relabeling", True),
            ("full-Work87-profile-separates-endpoints", separation.no_frozen_total_path),
        ),
        map_constructed=True, law_checked=True, nonzero=True,
        first_missing=None,
        attack="change one ONE-labelled endpoint vertex to ZERO while retaining the old represented-matroid columns",
        attack_rejected=(
            mutated_matrix != target_matrix
            and tuple(sorted(mutated_matrix.entries[1])) != target_profile_counts
        ),
    )
    return _unit(
        "matroid-2", witness, DetectorDisposition.COMPUTED_MAP,
        "the face-composition columns give an exact represented-matroid shadow of the Work87 invariant, conserved by every frozen schema and separating K0 from G(empty) by ranks 1 and 2",
        "this is a computed shadow of the Work87 separator, not the Work77 rigidity/Hodge bridge or a new represented-matroid classification theorem",
    )


_UNIT_BUILDERS = {
    "assoc-1": _assoc_1,
    "assoc-2": _assoc_2,
    "share-1": _share_1,
    "pit-1": _pit_1,
    "pit-2": _pit_2,
    "squier-1": _squier_1,
    "squier-2": _squier_2,
    "fi-1": _fi_1,
    "mono-1": _mono_1,
    "mono-2": _mono_2,
    "spatial-1": _spatial_1,
    "kz-1": _kz_1,
    "hh-1": _hh_1,
    "matroid-1": _matroid_1,
    "matroid-2": _matroid_2,
}


@lru_cache(maxsize=15)
def _expected_detector_unit(identifier: str) -> DetectorUnitResult:
    try:
        return _UNIT_BUILDERS[identifier]()
    except KeyError as error:
        raise ValueError("unknown Work-96 detector unit") from error


def build_detector_unit(identifier: str) -> DetectorUnitResult:
    if type(identifier) is not str:
        raise TypeError("a detector unit identifier must be an exact string")
    result = _expected_detector_unit(identifier)
    if not result.verifies():
        raise AssertionError(f"detector unit {identifier} failed exact replay")
    return result


def _counts(values: Iterable[Enum]) -> tuple[tuple[str, int], ...]:
    frozen = tuple(values)
    return tuple((kind.value, sum(value is kind for value in frozen))
                 for kind in type(frozen[0])) if frozen else ()


@dataclass(frozen=True)
class FiberDetectorSieve:
    source_pins: tuple[DetectorSourcePin, ...]
    creative_register: CreativeRegisterContract
    work95_binding: Work95ReviewedBinding
    units: tuple[DetectorUnitResult, ...]
    relation_counts: tuple[tuple[str, int], ...]
    panel_counts: tuple[tuple[str, int], ...]
    disposition_counts: tuple[tuple[str, int], ...]
    typed_map_unit_ids: tuple[str, ...]
    successful_central_detector_unit_ids: tuple[str, ...]
    theorem_ledger_promotion_unit_ids: tuple[str, ...]
    prior_verdict_update_unit_ids: tuple[str, ...]
    first_missing_map_unit_ids: tuple[str, ...]
    all_units_within_budget: bool
    earlier_verdict_reopened: bool
    exact_nonclaims: tuple[str, ...]
    aggregate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work96-fiber-detector-sieve-v1",
            tuple((
                pin.identifier, pin.module, pin.artifact,
                pin.source_sha256, pin.role,
            ) for pin in self.source_pins),
            self.creative_register.contract_digest,
            self.work95_binding.binding_digest,
            tuple(row.unit_digest for row in self.units),
            self.relation_counts, self.panel_counts, self.disposition_counts,
            self.typed_map_unit_ids,
            self.successful_central_detector_unit_ids,
            self.theorem_ledger_promotion_unit_ids,
            self.prior_verdict_update_unit_ids,
            self.first_missing_map_unit_ids,
            self.all_units_within_budget, self.earlier_verdict_reopened,
            self.exact_nonclaims,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not FiberDetectorSieve
            or type(self.source_pins) is not tuple
            or any(type(pin) is not DetectorSourcePin for pin in self.source_pins)
            or type(self.creative_register) is not CreativeRegisterContract
            or type(self.work95_binding) is not Work95ReviewedBinding
            or type(self.units) is not tuple
            or any(type(row) is not DetectorUnitResult for row in self.units)
            or any(
                type(table) is not tuple
                or any(
                    type(entry) is not tuple or len(entry) != 2
                    or type(entry[0]) is not str or type(entry[1]) is not int
                    for entry in table
                )
                for table in (
                    self.relation_counts,
                    self.panel_counts,
                    self.disposition_counts,
                )
            )
            or type(self.typed_map_unit_ids) is not tuple
            or any(type(value) is not str for value in self.typed_map_unit_ids)
            or type(self.successful_central_detector_unit_ids) is not tuple
            or any(type(value) is not str
                   for value in self.successful_central_detector_unit_ids)
            or type(self.theorem_ledger_promotion_unit_ids) is not tuple
            or any(type(value) is not str
                   for value in self.theorem_ledger_promotion_unit_ids)
            or type(self.prior_verdict_update_unit_ids) is not tuple
            or any(type(value) is not str
                   for value in self.prior_verdict_update_unit_ids)
            or type(self.first_missing_map_unit_ids) is not tuple
            or any(type(value) is not str
                   for value in self.first_missing_map_unit_ids)
            or type(self.all_units_within_budget) is not bool
            or type(self.earlier_verdict_reopened) is not bool
            or type(self.exact_nonclaims) is not tuple
            or any(type(value) is not str or not value
                   for value in self.exact_nonclaims)
            or not _is_digest(self.aggregate_digest)
        ):
            return False
        try:
            expected_units = tuple(
                _expected_detector_unit(spec.identifier)
                for spec in _detector_specs()
            )
            relations = tuple(row.candidate_relation for row in expected_units)
            expected_relations = tuple(sorted(
                (name, relations.count(name)) for name in set(relations)
            ))
            expected_panels = _counts(row.panel for row in expected_units)
            expected_dispositions = _counts(
                row.disposition for row in expected_units
            )
            expected_typed_maps = tuple(
                row.unit_id for row in expected_units
                if row.disposition in (
                    DetectorDisposition.PROVED_MAP,
                    DetectorDisposition.COMPUTED_MAP,
                )
            )
            expected_first_missing = tuple(
                row.unit_id for row in expected_units
                if row.witness.first_missing_map is not None
            )
            return (
                self.source_pins == _source_registry()
                and len(self.source_pins) == len(FROZEN_SOURCE_HASHES)
                and all(pin.verifies() for pin in self.source_pins)
                and self.creative_register == build_creative_register_contract()
                and self.creative_register.verifies()
                and self.work95_binding == build_work95_reviewed_binding()
                and self.work95_binding.verifies()
                and self.units == expected_units
                and len(self.units) == 15
                and tuple(row.unit_id for row in self.units) == tuple(_UNIT_BUILDERS)
                and all(row.verifies() for row in self.units)
                and len(set(row.unit_id for row in self.units)) == 15
                and self.relation_counts == expected_relations
                and len(self.relation_counts) == 10
                and sorted(count for _, count in self.relation_counts)
                == [1] * 5 + [2] * 5
                and self.panel_counts == expected_panels
                and len(self.panel_counts) == 6
                and self.disposition_counts == expected_dispositions
                and self.typed_map_unit_ids == expected_typed_maps
                and self.successful_central_detector_unit_ids == ("matroid-2",)
                and self.theorem_ledger_promotion_unit_ids == ()
                and self.prior_verdict_update_unit_ids == ()
                and self.first_missing_map_unit_ids == expected_first_missing
                and all(
                    row.central_effect == _central_effect(row.unit_id)
                    for row in self.units
                )
                and tuple(
                    row.creative_register_row_digest for row in self.units
                ) == tuple(
                    _register_row_for_unit(row.unit_id).row_digest
                    for row in self.units
                )
                and self.all_units_within_budget is True
                and self.earlier_verdict_reopened is False
                and self.exact_nonclaims == (
                    "a partial rescue does not prove the proposed global equivalence",
                    "finite evidence does not establish a natural family or stable range",
                    "a failed first map is retained and cannot start a second detour before Work 98",
                    "no detector changes the frozen M_total presentation or reopens an earlier verdict",
                    "typed diagnostic maps are not central promotions; no unit discharges (GK)",
                    "matroid-2 is a successful new detector but changes no prior verdict or ledger theorem",
                    "the Work-95 dependency is frozen to its independently reviewed source and certificate digests",
                )
                and self.aggregate_digest == _digest(self.canonical_payload)
            )
        except (AttributeError, ImportError, ArithmeticError, KeyError,
                TypeError, ValueError, AssertionError):
            return False


@lru_cache(maxsize=1)
def build_fiber_detector_sieve() -> FiberDetectorSieve:
    units = tuple(build_detector_unit(spec.identifier)
                  for spec in _detector_specs())
    relations = tuple(row.candidate_relation for row in units)
    relation_counts = tuple(sorted(
        (name, relations.count(name)) for name in set(relations)
    ))
    panels = _counts(row.panel for row in units)
    dispositions = _counts(row.disposition for row in units)
    typed_maps = tuple(row.unit_id for row in units if row.disposition in (
        DetectorDisposition.PROVED_MAP, DetectorDisposition.COMPUTED_MAP,
    ))
    first_missing = tuple(row.unit_id for row in units
                          if row.witness.first_missing_map is not None)
    provisional = FiberDetectorSieve(
        _source_registry(), build_creative_register_contract(),
        build_work95_reviewed_binding(), units,
        relation_counts, panels, dispositions, typed_maps,
        ("matroid-2",), (), (), first_missing,
        True, False,
        (
            "a partial rescue does not prove the proposed global equivalence",
            "finite evidence does not establish a natural family or stable range",
            "a failed first map is retained and cannot start a second detour before Work 98",
            "no detector changes the frozen M_total presentation or reopens an earlier verdict",
            "typed diagnostic maps are not central promotions; no unit discharges (GK)",
            "matroid-2 is a successful new detector but changes no prior verdict or ledger theorem",
            "the Work-95 dependency is frozen to its independently reviewed source and certificate digests",
        ),
        "",
    )
    result = replace(
        provisional, aggregate_digest=_digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-96 detector sieve failed exact replay")
    return result
