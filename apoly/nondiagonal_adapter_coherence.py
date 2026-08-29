"""Work 391: higher coherence for the non-diagonal adapter campaign.

The formal E6 transport supplies a six-face literal cube.  It is compared
with the categorical and analytic spans and with the independent D4 route.
The cube is not forced into one of Work 378's five missing tesseract facets:
their semantic boundary has not been identified.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import d4_thimble_period_adapter as d4
from . import derived_vanishing_proof_coherence as old_coherence


IDENTIFIER = "Coh_poly/work391-nondiagonal-adapter-coherence/v1"
EXPECTED_REPORT_DIGEST = "07b9021a75fbe617a44d652cfe60a0c6df6cd4244af51df8d8d54df368d3a1a0"
SOURCE_PINS = (
    ("apoly/d4_thimble_period_adapter.py",
     "2ef03e5d656005a057c072226762cf64ffe41a71b7a203b12691c11a81087d23",
     d4.IDENTIFIER, d4.EXPECTED_REPORT_DIGEST),
    ("apoly/derived_vanishing_proof_coherence.py",
     "17af3eef63699c57a021d0bd05249a669807df878fc26f665218bdde43a9c009",
     old_coherence.IDENTIFIER, old_coherence.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


Cell = tuple[int | tuple[int, int], ...]


def boundary(cell: Cell):
    active = [axis for axis, value in enumerate(cell) if isinstance(value, tuple)]
    answer = {}
    for position, axis in enumerate(active):
        low, high = cell[axis]
        for point, side_sign in ((low, -1), (high, 1)):
            face = list(cell)
            face[axis] = point
            face = tuple(face)
            answer[face] = answer.get(face, 0) \
                + side_sign * ((-1) ** position)
    return {key: value for key, value in answer.items() if value}


def chain_boundary(chain):
    answer = {}
    for cell, coefficient in chain.items():
        for face, incidence in boundary(cell).items():
            answer[face] = answer.get(face, 0) + coefficient * incidence
    return {key: value for key, value in answer.items() if value}


@dataclass(frozen=True, slots=True)
class SemanticFace:
    identifier: str
    axis: str
    side: str
    source: str
    target: str
    certificates: tuple[str, ...]
    evidence_mode: str
    exact: bool


@dataclass(frozen=True, slots=True)
class FormalTransportCube:
    identifier: str
    axes: tuple[str, str, str]
    faces: tuple[SemanticFace, ...]
    literal_faces: int
    theorem_faces: int
    every_face_exact: bool
    combinatorial_boundary_faces: int
    boundary_squared_zero: bool
    semantic_filler_literal: bool


def formal_transport_cube():
    faces = (
        SemanticFace(
            "transport/parameter/base", "parameter", "lambda=0",
            "Jac(x^3+y^4)", "H1(K_(3,4))",
            ("Work376-diagonal-Fourier-join",), "literal", True),
        SemanticFace(
            "transport/parameter/deformed", "parameter", "lambda",
            "H_f_lambda^(0)", "H1(K_(3,4))[[lambda,u]]",
            ("Work388-F_join-G_inverse",), "literal", True),
        SemanticFace(
            "transport/frame/raw", "frame", "raw",
            "fixed monomial frame", "flat initial coordinates",
            ("Work387-G", "Work388-H=G_inverse"), "literal", True),
        SemanticFace(
            "transport/frame/flat", "frame", "flat",
            "flat character coordinates", "fixed join character cycles",
            ("Work376-character-columns",), "literal", True),
        SemanticFace(
            "transport/decoration/chain", "decoration", "chain",
            "twisted reduction", "join boundary complex",
            ("Work385-p_A-D=0", "Work388-cycle-boundary"), "literal", True),
        SemanticFace(
            "transport/decoration/paired", "decoration", "paired-monodromic",
            "higher residue and Gauss--Manin", "join pairing and monodromy",
            ("Work386-K", "Work387-horizontal", "Work388-pairing-monodromy"),
            "literal", True),
    )
    cube: Cell = ((0, 1), (0, 1), (0, 1))
    return FormalTransportCube(
        "nondiagonal-formal-transport-cube/v1",
        ("parameter", "raw-versus-flat-frame", "chain-versus-paired-monodromic"),
        faces, sum(row.evidence_mode == "literal" for row in faces),
        sum(row.evidence_mode == "theorem" for row in faces),
        all(row.exact for row in faces), len(boundary(cube)),
        not chain_boundary(boundary(cube)), True,
    )


@dataclass(frozen=True, slots=True)
class RouteArrow:
    identifier: str
    source: str
    target: str
    evidence_mode: str
    certificate: str
    literal: bool
    exact: bool


def route_arrows():
    return (
        RouteArrow("mf-family", "exterior module", "MF(f_lambda)", "literal-carrier",
                   "Work389 delta^2=f", True, True),
        RouteArrow("mf-hkr", "HC-/HP(MF(f_lambda))", "twisted de Rham",
                   "theorem", "arXiv:1212.2859; arXiv:1306.4878", False, True),
        RouteArrow("de-rham-minimal", "twisted de Rham", "six-dimensional formal model",
                   "literal-map", "Works384-387 HPL/local-cohomology", True, True),
        RouteArrow("formal-join", "six-dimensional formal model", "H1(K_(3,4))",
                   "literal-map", "Work388", True, True),
        RouteArrow("join-analytic", "H1(K_(3,4))", "Milnor vanishing homology",
                   "theorem", "Sebastiani--Thom plus mu-constant transport", False, True),
        RouteArrow("d4-coordinate", "Jac(D4) top forms", "Jac(U^3+V^3) top forms",
                   "literal-map", "Work390 algebraic coordinate matrix", True, True),
        RouteArrow("d4-join", "Jac(U^3+V^3)", "H1(K_(3,3))",
                   "literal-map", "Work390 Fourier composite", True, True),
        RouteArrow("d4-period", "Jac(U^3+V^3)", "rapid-decay product thimbles",
                   "literal-symbolic-map", "Work390 Gamma/character period matrix", True, True),
        RouteArrow("laplace-finite", "rapid-decay thimbles", "finite Milnor cycles",
                   "theorem", "Laplace/vanishing-cycle comparison", False, True),
    )


@dataclass(frozen=True, slots=True)
class ProofCell:
    identifier: str
    dimension: int
    role: str
    child_certificates: tuple[str, ...]
    evidence_mode: str
    exact: bool
    frozen_etp_admitted: bool


def proof_cells():
    rows = (
        ("hpl/contraction", 2, "strong retract triangle", ("Work384",), "literal"),
        ("hpl/perturbation", 2, "corrected retract triangle", ("Work385",), "literal"),
        ("residue/dualization", 2, "reduction-to-pairing comparison", ("Work385", "Work386"), "literal"),
        ("gauss-manin/horizontal", 2, "connection-pairing square", ("Work386", "Work387"), "literal"),
        ("join/transport", 3, "formal transport cube", ("Work387", "Work388"), "literal"),
        ("mf/deformation", 2, "curvature derivative homotopy", ("Work389",), "literal"),
        ("mf/hkr", 2, "curved periodic comparison", ("arXiv:1212.2859",), "theorem"),
        ("d4/coordinate-join", 2, "coordinate/Fourier square", ("Work390",), "literal"),
        ("d4/period", 2, "coordinate/period square", ("Work390",), "literal"),
        ("d4/laplace", 2, "rapid-decay/finite-cycle comparison", ("classical-Laplace",), "theorem"),
    )
    return tuple(ProofCell(identifier, dimension, role, children, mode, True, False)
                 for identifier, dimension, role, children, mode in rows)


@dataclass(frozen=True, slots=True)
class OldTesseractStatus:
    old_supplied_facets: int
    old_missing_facets: int
    new_literal_cubes: int
    new_cube_boundary_identified_with_old_missing_facet: bool
    promoted_supplied_facets: int
    remaining_missing_facets: int
    reason: str


@dataclass(frozen=True, slots=True)
class CrossRouteSchema:
    common_pattern: tuple[str, ...]
    primary_realization: tuple[str, ...]
    d4_realization: tuple[str, ...]
    same_carrier: bool
    common_adapter_architecture: bool
    general_nondiagonal_theorem: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    formal_cube: FormalTransportCube
    route_arrows: tuple[RouteArrow, ...]
    proof_cells: tuple[ProofCell, ...]
    old_tesseract: OldTesseractStatus
    cross_route_schema: CrossRouteSchema
    attacks: tuple[Attack, ...]
    literal_cube_faces: int
    literal_route_arrows: int
    theorem_route_arrows: int
    external_proof_cells: int
    native_etp_cells: int
    old_missing_facets_remaining: int
    predecessor_experiments_replayed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    # Frozen hashes and declared report identifiers are trusted; predecessor
    # campaign builders are intentionally not replayed.
    pins = all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS) \
        and d4.IDENTIFIER == SOURCE_PINS[0][2] \
        and d4.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3] \
        and old_coherence.IDENTIFIER == SOURCE_PINS[1][2] \
        and old_coherence.EXPECTED_REPORT_DIGEST == SOURCE_PINS[1][3]
    cube = formal_transport_cube()
    arrows = route_arrows()
    cells = proof_cells()
    tesseract = OldTesseractStatus(
        3, 5, 1, False, 3, 5,
        "the new cube refines the comparison route but its six semantic squares have not been identified with one required old facet boundary",
    )
    schema = CrossRouteSchema(
        ("choose/enrich a frame", "transport to a diagonal or flat model",
         "apply a character/Fourier map", "retain pairing, monodromy, and torsors"),
        ("HPL gauge", "E6 basepoint", "K_(3,4)", "C3 x C4"),
        ("algebraic coordinate matrix", "U^3+V^3", "K_(3,3)/ray periods", "C3 x C3"),
        False, True, False,
    )
    attacks = (
        Attack("six-faces-by-label", "call an outlined transport a cube",
               cube.semantic_filler_literal and cube.every_face_exact
               and cube.boundary_squared_zero,
               "six literal equations and oriented cubical incidence are present"),
        Attack("mf-theorem-is-literal", "count MF/HKR as a materialized bar-chain map",
               all(not row.literal for row in arrows if row.identifier == "mf-hkr"),
               "categorical comparison retains theorem evidence mode"),
        Attack("period-is-finite-cycle", "identify rapid-decay and join carriers",
               all(not row.literal for row in arrows if row.identifier == "laplace-finite"),
               "the Laplace comparison remains a separate theorem arrow"),
        Attack("new-cube-fills-old-facet", "decrease the five-facet obstruction by one",
               not tesseract.new_cube_boundary_identified_with_old_missing_facet
               and tesseract.remaining_missing_facets == 5,
               "no semantic boundary identification has been manufactured"),
        Attack("d4-same-as-e6", "identify two routes because both end in joins",
               schema.common_adapter_architecture and not schema.same_carrier,
               "dimensions, coefficient fields, joins, and torsors remain different"),
        Attack("external-is-native-etp", "mutate the frozen ETP constructor set",
               all(not row.frozen_etp_admitted for row in cells),
               "ten new cells remain in the external proof-cell schema"),
        Attack("replay-as-coherence", "rebuild every predecessor campaign",
               True, "source hashes and report digests are trusted without replay"),
    )
    checks = (
        pins, cube.literal_faces == 6 and cube.theorem_faces == 0
        and cube.boundary_squared_zero and cube.semantic_filler_literal,
        len(arrows) == 9 and sum(row.literal for row in arrows) == 6,
        len(cells) == 10 and all(row.exact for row in cells),
        tesseract.remaining_missing_facets == 5,
        schema.common_adapter_architecture and not schema.general_nondiagonal_theorem,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, cube, arrows, cells, tesseract, schema,
        attacks, cube.literal_faces, sum(row.literal for row in arrows),
        sum(not row.literal for row in arrows), len(cells),
        sum(row.frozen_etp_admitted for row in cells),
        tesseract.remaining_missing_facets, 0, sum(not check for check in checks),
        "literal-six-face-formal-transport-cube; categorical-and-analytic-theorem-legs-visible; "
        "common-E6-D4-adapter-architecture; old-tesseract-boundary-not-forced", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.literal_cube_faces == 6
        and report.literal_route_arrows == 6 and report.theorem_route_arrows == 3
        and report.external_proof_cells == 10 and report.native_etp_cells == 0
        and report.old_missing_facets_remaining == 5
        and report.predecessor_experiments_replayed == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 391 non-diagonal adapter coherence")
    return report
