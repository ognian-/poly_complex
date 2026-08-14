"""Pinned Regina bridge and explicit recognition trust boundary.

Audit-3 Work 60 does *not* prove a new recognition theorem.  It makes the
external dependency reproducible, gives abstract simplicial inputs a stable
serialization, replays their face gluings locally, and labels Regina's
``isSphere()``/``isBall()`` answers as opaque trusted computations.

The advertised project input class frozen here consists of nonempty finite
connected abstract simplicial tetrahedral complexes that pass Work 46's exact
local combinatorial-manifold gate.  Generalised Regina triangulations are
useful backend fixtures, but they are not silently identified with that
project input class.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, field
from importlib import metadata
import json
from typing import Any, Iterable, Mapping, Sequence

from .certification import Simplicial3Certificate, certify_simplicial_3complex


PINNED_REGINA_DISTRIBUTION = "regina"
PINNED_REGINA_VERSION = "7.4.1"
PINNED_REGINA_ENGINE_VERSION = "7.4"
SERIALIZATION_FORMAT = "apoly.abstract-simplicial-3"
SERIALIZATION_VERSION = 1

ADVERTISED_INPUT_CLASS = (
    "nonempty finite connected abstract simplicial tetrahedral complexes "
    "whose triangle incidences and every vertex/edge link pass the Work-46 "
    "combinatorial 3-manifold gate; integer vertex names are presentation "
    "data, and ideal or self-identified generalised triangulations are outside "
    "this advertised project class"
)

TRUST_STATEMENT = (
    "For pinned Regina 7.4.1, Triangulation3.isSphere() and isBall() are "
    "trusted external total decisions on valid compact connected backend "
    "triangulations.  The project replays serialization, abstract face "
    "gluings, local manifold certificates, and isoSig reconstruction, but the "
    "Python Boolean APIs expose no normal-surface/crushing proof trace to "
    "replay locally."
)


class RecognitionBackendUnavailable(RuntimeError):
    """The pinned recognition backend cannot be imported."""


class RecognitionBackendVersionMismatch(RuntimeError):
    """The imported Regina distribution is not the repository pin."""


class InvalidTriangulationSerialization(ValueError):
    """A stable simplicial or isoSig serialization is malformed."""


@dataclass(frozen=True)
class BackendIdentity:
    """Exact package identity captured at the external trust boundary."""

    distribution: str
    distribution_version: str
    engine_version: str
    build_info: str


@dataclass(frozen=True)
class CertificateCapability:
    """One fact and whether Work 60 can replay its evidence locally."""

    fact: str
    producer: str
    locally_replayable: bool
    evidence: str


CERTIFICATE_CAPABILITIES = (
    CertificateCapability(
        "abstract simplicial syntax and canonical ordering",
        "apoly JSON parser",
        True,
        "strict decode followed by byte-stable canonical re-encoding",
    ),
    CertificateCapability(
        "local combinatorial 3-manifold gate",
        "Work-46 apoly.certification",
        True,
        "triangle incidences and all vertex/edge link certificates",
    ),
    CertificateCapability(
        "abstract-face to Regina-facet gluing",
        "apoly Regina bridge",
        True,
        "every shared triangle and its Perm4 vertex map are stored, replayed, "
        "and rebound to the rebuilt backend isoSig",
    ),
    CertificateCapability(
        "canonical backend reconstruction up to combinatorial isomorphism",
        "Regina isoSig/fromIsoSig",
        True,
        "canonical default isoSig reparsing plus a fresh isIsomorphicTo check",
    ),
    CertificateCapability(
        "3-sphere decision",
        "Regina Triangulation3.isSphere",
        False,
        "trusted Boolean; no Python normal/almost-normal crushing trace is returned",
    ),
    CertificateCapability(
        "3-ball decision",
        "Regina Triangulation3.isBall",
        False,
        "trusted Boolean based on isSphere; no Python proof trace is returned",
    ),
)


def _regina_module():
    try:
        import regina  # type: ignore
    except (ImportError, OSError) as exc:  # pragma: no cover - environment gate
        raise RecognitionBackendUnavailable(
            f"install {PINNED_REGINA_DISTRIBUTION}=={PINNED_REGINA_VERSION}"
        ) from exc
    return regina


def backend_identity(*, require_pin: bool = True) -> BackendIdentity:
    """Return Regina's distribution and engine identities.

    The wheel's distribution version is authoritative for the patch release:
    the installed Regina 7.4.1 wheel reports ``versionString() == '7.4'``.
    """

    if type(require_pin) is not bool:
        raise TypeError("require_pin must be a literal Boolean")
    regina = _regina_module()
    try:
        distribution_version = metadata.version(PINNED_REGINA_DISTRIBUTION)
    except metadata.PackageNotFoundError as exc:  # pragma: no cover
        raise RecognitionBackendUnavailable(
            "Regina imported without matching Python distribution metadata"
        ) from exc
    identity = BackendIdentity(
        PINNED_REGINA_DISTRIBUTION,
        distribution_version,
        str(regina.versionString()),
        str(regina.buildInfo()),
    )
    if require_pin and (
        identity.distribution_version != PINNED_REGINA_VERSION
        or identity.engine_version != PINNED_REGINA_ENGINE_VERSION
    ):
        raise RecognitionBackendVersionMismatch(
            "expected Regina distribution/engine versions "
            f"{PINNED_REGINA_VERSION}/{PINNED_REGINA_ENGINE_VERSION}, found "
            f"{identity.distribution_version}/{identity.engine_version}"
        )
    return identity


def _strict_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise InvalidTriangulationSerialization(
                f"duplicate JSON object key: {key!r}"
            )
        result[key] = value
    return result


def _reject_json_constant(token: str):
    raise InvalidTriangulationSerialization(f"non-finite JSON number: {token}")


def _normalize_tetrahedra(
    tetrahedra: Iterable[Sequence[int]],
) -> tuple[tuple[int, int, int, int], ...]:
    try:
        raw = tuple(tetrahedra)
    except TypeError as exc:
        raise InvalidTriangulationSerialization(
            "tetrahedra must be a finite iterable"
        ) from exc
    normalized = []
    for index, tetrahedron in enumerate(raw):
        if isinstance(tetrahedron, (str, bytes)):
            raise InvalidTriangulationSerialization(
                f"tetrahedron {index} is not a vertex sequence"
            )
        try:
            vertices = tuple(tetrahedron)
        except TypeError as exc:
            raise InvalidTriangulationSerialization(
                f"tetrahedron {index} is not iterable"
            ) from exc
        if len(vertices) != 4:
            raise InvalidTriangulationSerialization(
                f"tetrahedron {index} must have exactly four vertices"
            )
        if any(type(vertex) is not int for vertex in vertices):
            raise InvalidTriangulationSerialization(
                "vertex names must be exact JSON/Python integers (not booleans)"
            )
        if len(set(vertices)) != 4:
            raise InvalidTriangulationSerialization(
                f"tetrahedron {index} repeats a vertex"
            )
        normalized.append(tuple(sorted(vertices)))
    if len(set(normalized)) != len(normalized):
        raise InvalidTriangulationSerialization("duplicate tetrahedral facet")
    return tuple(sorted(normalized))


@dataclass(frozen=True)
class AbstractSimplicial3:
    """Canonical finite abstract simplicial tetrahedral presentation."""

    tetrahedra: tuple[tuple[int, int, int, int], ...]

    def __post_init__(self) -> None:
        object.__setattr__(
            self, "tetrahedra", _normalize_tetrahedra(self.tetrahedra)
        )

    @classmethod
    def from_tetrahedra(
        cls, tetrahedra: Iterable[Sequence[int]]
    ) -> "AbstractSimplicial3":
        return cls(_normalize_tetrahedra(tetrahedra))

    @property
    def vertices(self) -> tuple[int, ...]:
        return tuple(sorted({v for tet in self.tetrahedra for v in tet}))

    @property
    def triangle_incidence(self) -> Mapping[tuple[int, int, int], int]:
        counts = Counter(
            tuple(vertex for vertex in tet if vertex != tet[opposite])
            for tet in self.tetrahedra
            for opposite in range(4)
        )
        return dict(sorted(counts.items()))

    def serialize(self) -> str:
        payload = {
            "format": SERIALIZATION_FORMAT,
            "tetrahedra": [list(tet) for tet in self.tetrahedra],
            "version": SERIALIZATION_VERSION,
        }
        return json.dumps(payload, sort_keys=True, separators=(",", ":"))

    def local_certificate(self) -> Simplicial3Certificate:
        return certify_simplicial_3complex(self.tetrahedra)

    def advertised_input_certificate(self) -> Simplicial3Certificate:
        certificate = self.local_certificate()
        if not self.tetrahedra:
            raise ValueError("the advertised input class excludes the empty complex")
        if not certificate.valid or not certificate.connected:
            detail = "; ".join(certificate.issues) or certificate.kind
            raise ValueError(
                "input does not pass the Work-46 combinatorial-manifold gate: "
                + detail
            )
        return certificate


def deserialize_simplicial3(text: str) -> AbstractSimplicial3:
    """Strictly decode the versioned project serialization."""

    if type(text) is not str:
        raise InvalidTriangulationSerialization("serialization must be text")
    try:
        payload = json.loads(
            text,
            object_pairs_hook=_strict_object,
            parse_constant=_reject_json_constant,
        )
    except InvalidTriangulationSerialization:
        raise
    except (json.JSONDecodeError, TypeError, ValueError) as exc:
        raise InvalidTriangulationSerialization("malformed JSON serialization") from exc
    if type(payload) is not dict:
        raise InvalidTriangulationSerialization("top-level JSON value must be an object")
    required = {"format", "version", "tetrahedra"}
    if set(payload) != required:
        raise InvalidTriangulationSerialization(
            f"serialization keys must be exactly {sorted(required)}"
        )
    if payload["format"] != SERIALIZATION_FORMAT:
        raise InvalidTriangulationSerialization("unknown serialization format")
    if type(payload["version"]) is not int or payload["version"] != SERIALIZATION_VERSION:
        raise InvalidTriangulationSerialization("unsupported serialization version")
    if type(payload["tetrahedra"]) is not list:
        raise InvalidTriangulationSerialization("tetrahedra must be a JSON array")
    return AbstractSimplicial3.from_tetrahedra(payload["tetrahedra"])


@dataclass(frozen=True)
class FaceGluing:
    """One deterministic pairing of two abstract tetrahedral facets."""

    triangle: tuple[int, int, int]
    source_tetrahedron: int
    source_facet: int
    target_tetrahedron: int
    target_facet: int
    source_to_target_vertices: tuple[int, int, int, int]


def face_gluings(complex_: AbstractSimplicial3) -> tuple[FaceGluing, ...]:
    """List all interior face pairings, rejecting non-pseudomanifold input."""

    if not isinstance(complex_, AbstractSimplicial3):
        raise TypeError("an AbstractSimplicial3 value is required")
    incidents: dict[tuple[int, int, int], list[tuple[int, int]]] = defaultdict(list)
    for tetrahedron_index, tetrahedron in enumerate(complex_.tetrahedra):
        for opposite in range(4):
            triangle = tuple(
                tetrahedron[position] for position in range(4) if position != opposite
            )
            incidents[triangle].append((tetrahedron_index, opposite))
    if any(len(entries) > 2 for entries in incidents.values()):
        raise ValueError("an abstract triangle has more than two incident tetrahedra")

    records = []
    for triangle, entries in sorted(incidents.items()):
        if len(entries) != 2:
            continue
        (source_index, source_facet), (target_index, target_facet) = entries
        source = complex_.tetrahedra[source_index]
        target = complex_.tetrahedra[target_index]
        permutation = tuple(
            target.index(vertex) if vertex in triangle else target_facet
            for vertex in source
        )
        if sorted(permutation) != [0, 1, 2, 3]:
            raise AssertionError("internal face permutation is not bijective")
        if permutation[source_facet] != target_facet:
            raise AssertionError("internal face permutation misses opposite facet")
        records.append(
            FaceGluing(
                triangle,
                source_index,
                source_facet,
                target_index,
                target_facet,
                permutation,
            )
        )
    return tuple(records)


def simplicial_to_regina(
    complex_: AbstractSimplicial3,
    *,
    require_advertised_input: bool = True,
):
    """Replay every abstract shared face as a Regina ``Perm4`` gluing."""

    if not isinstance(complex_, AbstractSimplicial3):
        raise TypeError("an AbstractSimplicial3 value is required")
    if type(require_advertised_input) is not bool:
        raise TypeError("require_advertised_input must be a literal Boolean")
    if require_advertised_input:
        complex_.advertised_input_certificate()
    records = face_gluings(complex_)
    backend_identity()
    regina = _regina_module()
    triangulation = regina.Triangulation3()
    tetrahedra = [triangulation.newTetrahedron() for _ in complex_.tetrahedra]
    for record in records:
        tetrahedra[record.source_tetrahedron].join(
            record.source_facet,
            tetrahedra[record.target_tetrahedron],
            regina.Perm4(record.source_to_target_vertices),
        )
    return triangulation


def validate_regina_input(triangulation, *, require_closed: bool | None = None) -> None:
    """Validate a finite compact connected backend triangulation fail-closed."""

    if require_closed is not None and type(require_closed) is not bool:
        raise TypeError("require_closed must be a literal Boolean or None")
    regina = _regina_module()
    if not isinstance(triangulation, regina.Triangulation3):
        raise TypeError("a Regina Triangulation3 is required")
    if triangulation.size() == 0:
        raise ValueError("the empty triangulation is outside the backend input class")
    if not triangulation.isValid():
        raise ValueError("Regina triangulation is invalid")
    if not triangulation.isConnected():
        raise ValueError("Regina triangulation is disconnected")
    if triangulation.isIdeal():
        raise ValueError("ideal triangulations are outside the compact input class")
    if require_closed is True and not triangulation.isClosed():
        raise ValueError("a closed triangulation is required")
    if require_closed is False and triangulation.isClosed():
        raise ValueError("a real-boundary triangulation is required")


@dataclass(frozen=True)
class IsoSigRoundTrip:
    """Locally replayable reconstruction data, not a recognition proof.

    ``verifies()`` reparses the signature and recomputes all reconstruction
    fields.  The producer's ``isomorphic`` flag only records its direct check
    against the original triangulation; a :class:`SimplicialBridgeCertificate`
    separately rebuilds that original from project data and binds this entire
    record to it.
    """

    iso_sig: str
    reconstructed_iso_sig: str
    tetrahedra: int
    boundary_triangles: int
    valid: bool
    connected: bool
    compact: bool
    isomorphic: bool

    def verifies(self) -> bool:
        if (
            type(self.iso_sig) is not str
            or type(self.reconstructed_iso_sig) is not str
            or type(self.tetrahedra) is not int
            or type(self.boundary_triangles) is not int
            or any(
                type(flag) is not bool
                for flag in (self.valid, self.connected, self.compact, self.isomorphic)
            )
            or self.tetrahedra <= 0
            or self.boundary_triangles < 0
        ):
            return False
        try:
            reconstructed = regina_from_canonical_isosig(self.iso_sig)
        except InvalidTriangulationSerialization:
            return False
        return (
            self.iso_sig == self.reconstructed_iso_sig
            and str(reconstructed.isoSig()) == self.reconstructed_iso_sig
            and int(reconstructed.size()) == self.tetrahedra
            and int(reconstructed.countBoundaryTriangles())
            == self.boundary_triangles
            and bool(reconstructed.isValid()) is self.valid is True
            and bool(reconstructed.isConnected()) is self.connected is True
            and (not bool(reconstructed.isIdeal())) is self.compact is True
            and self.isomorphic is True
        )


def isosig_round_trip(triangulation) -> IsoSigRoundTrip:
    """Reconstruct the default isoSig and check combinatorial isomorphism."""

    backend_identity()
    validate_regina_input(triangulation)
    regina = _regina_module()
    signature = str(triangulation.isoSig())
    reconstructed = regina.Triangulation3.fromIsoSig(signature)
    if reconstructed is None:  # defensive against future binding changes
        raise InvalidTriangulationSerialization("Regina rejected its own isoSig")
    return IsoSigRoundTrip(
        signature,
        str(reconstructed.isoSig()),
        int(reconstructed.size()),
        int(reconstructed.countBoundaryTriangles()),
        bool(reconstructed.isValid()),
        bool(reconstructed.isConnected()),
        not bool(reconstructed.isIdeal()),
        triangulation.isIsomorphicTo(reconstructed) is not None,
    )


def regina_from_canonical_isosig(signature: str):
    """Strictly parse a canonical default Regina 3-dimensional isoSig."""

    if (
        type(signature) is not str
        or not signature
        or not signature.isascii()
        or any(character.isspace() or not character.isprintable()
               for character in signature)
    ):
        raise InvalidTriangulationSerialization(
            "isoSig must be nonempty whitespace-free printable ASCII text"
        )
    backend_identity()
    regina = _regina_module()
    try:
        triangulation = regina.Triangulation3.fromIsoSig(signature)
    except (ValueError, RuntimeError) as exc:
        raise InvalidTriangulationSerialization("Regina rejected the isoSig") from exc
    if triangulation is None:
        raise InvalidTriangulationSerialization("Regina rejected the isoSig")
    try:
        validate_regina_input(triangulation)
    except (TypeError, ValueError) as exc:
        raise InvalidTriangulationSerialization(
            "isoSig is outside the valid compact connected backend class"
        ) from exc
    if str(triangulation.isoSig()) != signature:
        raise InvalidTriangulationSerialization(
            "isoSig is not the canonical default encoding"
        )
    return triangulation


@dataclass(frozen=True)
class SimplicialBridgeCertificate:
    """Checkable facts at the abstract-simplicial/backend boundary."""

    serialization: str
    local_kind: str
    tetrahedra: int
    vertices: int
    boundary_triangles: int
    interior_face_gluings: int
    face_gluing_records: tuple[FaceGluing, ...]
    regina_iso_sig: str
    regina_tetrahedra: int
    regina_vertices: int
    regina_boundary_triangles: int
    regina_valid: bool
    iso_round_trip: IsoSigRoundTrip

    def verifies(self) -> bool:
        integer_fields = (
            self.tetrahedra,
            self.vertices,
            self.boundary_triangles,
            self.interior_face_gluings,
            self.regina_tetrahedra,
            self.regina_vertices,
            self.regina_boundary_triangles,
        )
        if (
            type(self.serialization) is not str
            or type(self.local_kind) is not str
            or type(self.regina_iso_sig) is not str
            or any(type(value) is not int or value < 0 for value in integer_fields)
            or type(self.face_gluing_records) is not tuple
            or any(type(record) is not FaceGluing for record in self.face_gluing_records)
            or type(self.regina_valid) is not bool
            or type(self.iso_round_trip) is not IsoSigRoundTrip
        ):
            return False
        try:
            complex_ = deserialize_simplicial3(self.serialization)
            local = complex_.advertised_input_certificate()
            records = face_gluings(complex_)
            triangulation = simplicial_to_regina(complex_)
            rebuilt_round_trip = isosig_round_trip(triangulation)
        except (InvalidTriangulationSerialization, TypeError, ValueError):
            return False
        incidence = complex_.triangle_incidence
        expected_gluings = sum(count == 2 for count in incidence.values())
        return (
            complex_.serialize() == self.serialization
            and local.kind == self.local_kind
            and self.local_kind in {"closed_3_manifold", "3_manifold_with_boundary"}
            and self.tetrahedra == len(complex_.tetrahedra) == self.regina_tetrahedra
            and self.vertices == len(complex_.vertices) == self.regina_vertices
            and self.boundary_triangles
            == sum(count == 1 for count in incidence.values())
            == self.regina_boundary_triangles
            and self.interior_face_gluings == expected_gluings == len(records)
            and self.face_gluing_records == records
            and self.regina_tetrahedra == int(triangulation.size())
            and self.regina_vertices == int(triangulation.countVertices())
            and self.regina_boundary_triangles
            == int(triangulation.countBoundaryTriangles())
            and self.regina_valid is bool(triangulation.isValid()) is True
            and self.regina_iso_sig
            == str(triangulation.isoSig())
            == self.iso_round_trip.iso_sig
            and self.iso_round_trip == rebuilt_round_trip
            and self.iso_round_trip.verifies()
        )


def simplicial_bridge_certificate(
    complex_: AbstractSimplicial3,
) -> SimplicialBridgeCertificate:
    """Build and record the complete locally replayable bridge certificate."""

    local = complex_.advertised_input_certificate()
    records = face_gluings(complex_)
    triangulation = simplicial_to_regina(complex_)
    round_trip = isosig_round_trip(triangulation)
    incidence = complex_.triangle_incidence
    return SimplicialBridgeCertificate(
        complex_.serialize(),
        local.kind,
        len(complex_.tetrahedra),
        len(complex_.vertices),
        sum(count == 1 for count in incidence.values()),
        len(records),
        records,
        str(triangulation.isoSig()),
        int(triangulation.size()),
        int(triangulation.countVertices()),
        int(triangulation.countBoundaryTriangles()),
        bool(triangulation.isValid()),
        round_trip,
    )


@dataclass(frozen=True)
class OpaqueBackendDecision:
    """A trusted backend Boolean, explicitly carrying no replayable proof."""

    problem: str
    result: bool
    iso_sig: str
    backend: BackendIdentity
    trust_kind: str = field(default="trusted_external_boolean", init=False)
    locally_replayable_trace: bool = field(default=False, init=False)
    trace: None = field(default=None, init=False)

    def __post_init__(self) -> None:
        if type(self.problem) is not str or self.problem not in {"S3", "B3"}:
            raise ValueError("problem must be exactly 'S3' or 'B3'")
        if type(self.result) is not bool:
            raise TypeError("an opaque backend result must be a literal Boolean")
        if type(self.iso_sig) is not str or not self.iso_sig:
            raise TypeError("an opaque backend result must carry a nonempty isoSig")
        if type(self.backend) is not BackendIdentity:
            raise TypeError("an opaque backend result must carry BackendIdentity")


def opaque_backend_decision(triangulation, problem: str) -> OpaqueBackendDecision:
    """Call the pinned total backend while retaining its opaque trust label."""

    if type(problem) is not str:
        raise TypeError("problem must be text")
    if problem not in {"S3", "B3"}:
        raise ValueError("problem must be exactly 'S3' or 'B3'")
    identity = backend_identity()
    validate_regina_input(triangulation)
    result = triangulation.isSphere() if problem == "S3" else triangulation.isBall()
    return OpaqueBackendDecision(
        problem,
        bool(result),
        str(triangulation.isoSig()),
        identity,
    )


@dataclass(frozen=True)
class BackendFixture:
    """One version-frozen Regina fixture used at the Work-60 trust gate."""

    name: str
    iso_sig: str
    tetrahedra: int
    expected_sphere: bool
    expected_ball: bool
    role: str


BACKEND_FIXTURE_PANEL = (
    BackendFixture(
        "one-tetrahedron generalised S3",
        "bkaagj",
        1,
        True,
        False,
        "small positive S3",
    ),
    BackendFixture(
        "two-tetrahedron S3",
        "cPcbbbaaa",
        2,
        True,
        False,
        "second positive S3 presentation",
    ),
    BackendFixture(
        "boundary of the 4-simplex",
        "fvPQccdedeegovcfb",
        5,
        True,
        False,
        "abstract-simplicial S3 bridge",
    ),
    BackendFixture(
        "Poincare homology sphere",
        "fvPQcdecedekrsnrs",
        5,
        False,
        False,
        "homology-sphere negative control",
    ),
    BackendFixture(
        "S2 times S1",
        "cMcabbjaj",
        2,
        False,
        False,
        "closed orientable negative control",
    ),
    BackendFixture(
        "three-torus",
        "gvLQQedfedffrwawrhh",
        6,
        False,
        False,
        "larger closed negative control",
    ),
    BackendFixture(
        "single tetrahedral B3",
        "baa",
        1,
        False,
        True,
        "positive B3 with real boundary",
    ),
    BackendFixture(
        "one-tetrahedron solid torus",
        "bGaj",
        1,
        False,
        False,
        "real-boundary non-ball control",
    ),
)


WORK61_REQUIRED_FIXTURES = (
    "boundary of the 4-simplex",
    "a deterministic stellar subdivision and an independent relabeling",
    "Poincare homology sphere and its one-tetrahedron puncture",
    "single tetrahedral ball",
    "solid torus",
    "closed S2 times S1 and three-torus controls",
    "a triangle of incidence three",
    "a disconnected pair of tetrahedra",
)


def load_backend_fixture(fixture: BackendFixture):
    """Load one frozen fixture and reject any version/signature drift."""

    if type(fixture) is not BackendFixture:
        raise TypeError("a BackendFixture is required")
    if (
        type(fixture.name) is not str
        or type(fixture.iso_sig) is not str
        or type(fixture.role) is not str
        or type(fixture.tetrahedra) is not int
        or type(fixture.expected_sphere) is not bool
        or type(fixture.expected_ball) is not bool
    ):
        raise TypeError("backend fixture fields have incorrect literal types")
    if (
        not fixture.name
        or not fixture.iso_sig
        or not fixture.role
        or fixture.tetrahedra <= 0
    ):
        raise ValueError("backend fixture fields must be nonempty and positive")
    triangulation = regina_from_canonical_isosig(fixture.iso_sig)
    if int(triangulation.size()) != fixture.tetrahedra:
        raise AssertionError(f"fixture tetrahedron count drift: {fixture.name}")
    return triangulation


__all__ = [
    "PINNED_REGINA_DISTRIBUTION",
    "PINNED_REGINA_VERSION",
    "PINNED_REGINA_ENGINE_VERSION",
    "SERIALIZATION_FORMAT",
    "SERIALIZATION_VERSION",
    "ADVERTISED_INPUT_CLASS",
    "TRUST_STATEMENT",
    "RecognitionBackendUnavailable",
    "RecognitionBackendVersionMismatch",
    "InvalidTriangulationSerialization",
    "BackendIdentity",
    "CertificateCapability",
    "CERTIFICATE_CAPABILITIES",
    "backend_identity",
    "AbstractSimplicial3",
    "deserialize_simplicial3",
    "FaceGluing",
    "face_gluings",
    "simplicial_to_regina",
    "validate_regina_input",
    "IsoSigRoundTrip",
    "isosig_round_trip",
    "regina_from_canonical_isosig",
    "SimplicialBridgeCertificate",
    "simplicial_bridge_certificate",
    "OpaqueBackendDecision",
    "opaque_backend_decision",
    "BackendFixture",
    "BACKEND_FIXTURE_PANEL",
    "WORK61_REQUIRED_FIXTURES",
    "load_backend_fixture",
]
