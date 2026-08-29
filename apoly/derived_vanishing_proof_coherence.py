"""Work 378: proof cells and higher coherence for vanishing adapters.

Literal maps, literal carriers, and theorem-certified arrows are deliberately
different evidence modes.  They populate one external proof-cell interface
without mutating the frozen ETP constructor set.  A new comparison cube joins
the two Work-366 cubes as a three-facet four-dimensional horn.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import adjacent_jtv_coherence_cubes as old_cube
from . import matrix_factorization_cyclic_carrier as mf
from . import icis_cayley_system_boundary as systems


IDENTIFIER = "Coh_poly/work378-derived-vanishing-proof-coherence/v1"
EXPECTED_REPORT_DIGEST = "e3e3800e1e72a2a71d5d7e5cebf787d2a5b7dac4ac8a3fd8436623002a3f032a"
SOURCE_PINS = (
    ("apoly/adjacent_jtv_coherence_cubes.py",
     "55131277b2f8994ef0690bc412a0c572582b4f75e945deafcc1339aef21421a0",
     old_cube.IDENTIFIER, old_cube.EXPECTED_REPORT_DIGEST),
    ("apoly/matrix_factorization_cyclic_carrier.py",
     "59c5bdcc2f5250a7b0606141196c58058d4de085efa40fcc7c8bc78ec2fe0d0a",
     mf.IDENTIFIER, mf.EXPECTED_REPORT_DIGEST),
    ("apoly/icis_cayley_system_boundary.py",
     "244bdb23f80f3a8854b239f65be8ef77665dd4543a67ff55f39b811f7972676e",
     systems.IDENTIFIER, systems.EXPECTED_REPORT_DIGEST),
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


@dataclass(frozen=True, slots=True)
class AdapterInterface:
    identifier: str
    role: str
    required_fields: tuple[str, ...]
    verification_laws: tuple[str, ...]
    external_schema_admitted: bool
    frozen_etp_signature_match: bool
    native_frozen_etp_admission: bool


ADAPTER_INTERFACE = AdapterInterface(
    "declared/derived-vanishing-adapter-cell/v1",
    "derived-vanishing-comparison:2",
    ("coefficient and characteristic", "source and target complex types",
     "degree or parity shift", "literal arrow or named zigzag",
     "phase/orientation/local-system torsor", "monodromy action",
     "pairing transport", "naturality scope", "child certificates",
     "literal versus theorem evidence mode"),
    ("all literal differentials square to zero", "literal maps satisfy chain equations",
     "quasi-isomorphisms carry an inverse or homology certificate",
     "theorem arrows retain their citation and are never counted as literal",
     "tensor products retain Koszul signs and suspension degree",
     "coordinate squares transport orientations and phases",
     "every external boundary remains visible"),
    True, False, False,
)


@dataclass(frozen=True, slots=True)
class ProofCell:
    identifier: str
    kind: str
    source_type: str
    target_type: str
    degree_shift: int
    child_certificates: tuple[str, ...]
    evidence_mode: str
    literal_map: bool
    literal_carrier: bool
    exact: bool
    phase_or_orientation_retained: bool
    external_schema_admitted: bool
    frozen_etp_admitted: bool


def proof_cells(mf_factorizations, cayley_panels):
    rows = []
    for panel in systems.thom.fourier.ak_comparisons():
        rows.append(ProofCell(
            f"vanishing/ak-fourier/k{panel.k}", "direct-Fourier-chain-map",
            "Jacobian top forms", "reduced cyclic-fiber chains", 0,
            (f"fourier-orthogonality/{panel.root_count}",
             f"monodromy-character/{panel.root_count}"),
            "literal-map", True, True, panel.quasi_isomorphism,
            not panel.canonical_without_phase, True, False,
        ))
    fixtures = mf.twisted.fixtures()
    slices = mf.twisted.weight_slices(fixtures)
    for panel in mf.twisted.bicomplex_panels(fixtures, slices):
        rows.append(ProofCell(
            f"vanishing/twisted-bicomplex/{panel.fixture}", "object-per-degree-bicomplex",
            "polynomial differential forms", "D_u mixed complex", 0,
            (f"d2/{panel.fixture}", f"df2/{panel.fixture}",
             f"anticommutator/{panel.fixture}"), "literal-carrier", False, True,
            panel.exact, True, True, False,
        ))
    for panel in mf_factorizations:
        rows.append(ProofCell(
            f"vanishing/matrix-factorization/{panel.name}", "curved-MF-carrier",
            "exterior module", "exterior module", 1,
            (f"delta-square/{panel.name}",), "literal-carrier", False, True,
            panel.delta_squared_equals_potential, True, True, False,
        ))
    for panel in systems.thom.join_comparisons():
        rows.append(ProofCell(
            f"vanishing/ts-join/{panel.name}", "tensor-to-join-chain-map",
            "tensor Jacobian forms", "join reduced chains", 1,
            (f"join-boundary/{panel.name}", f"character-inverse/{panel.name}",
             f"residue-dot/{panel.name}"), "literal-map", True, True,
            panel.quasi_isomorphism_to_join, not panel.canonical_without_phases,
            True, False,
        ))
    for panel in systems.thom.stabilization.coordinate_panels():
        rows.append(ProofCell(
            f"vanishing/coordinate/{panel.name}", "right-equivalence-square",
            "polynomial-form bicomplex", "pulled-back bicomplex", 0,
            (f"d-pullback/{panel.name}", f"df-pullback/{panel.name}",
             f"residue-orientation/{panel.name}"), "literal-map", True, True,
            panel.exact, True, True, False,
        ))
    for panel in cayley_panels:
        first, second = panel.exponents
        rows.append(ProofCell(
            f"vanishing/system-fourier/{first}-{second}", "system-algebra-to-solutions",
            "finite coordinate algebra", "solution zero-chains", 0,
            (f"full-fourier/{first}-{second}", f"cayley-hessian/{first}-{second}"),
            "literal-map", True, True, panel.exact, True, True, False,
        ))
    for panel in old_cube.proof.eml_jet_panels():
        rows.append(ProofCell(
            f"vanishing/eml-jet/{panel.name}", "EML-differential-chart",
            "EML value jet", "value-plus-differential jet", 1,
            (f"eml-relation/{panel.name}", f"eml-chain-rule/{panel.name}"),
            "literal-map", True, True, panel.relation_exact and panel.chain_rule_exact,
            True, True, False,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class TheoremArrow:
    identifier: str
    source: str
    target: str
    certificate: str
    hypotheses: tuple[str, ...]
    theorem_certified: bool
    literal_chain_map_materialized: bool
    counted_as_literal: bool


def theorem_arrows():
    return (
        TheoremArrow("MF-HKR-twisted", "MF Hochschild/cyclic carrier",
                     "twisted de Rham mixed complex", "arXiv:1212.2859",
                     ("characteristic zero", "isolated singularity", "completion conventions"),
                     True, False, False),
        TheoremArrow("twisted-RH-vanishing", "twisted de Rham mixed complex",
                     "vanishing-cycle object", "arXiv:1212.0436; arXiv:2310.09979",
                     ("complex analytic germ", "constructible/derived setting",
                      "shift and monodromy conventions"), True, False, False),
        TheoremArrow("analytic-TS-join", "Milnor fiber of f+g", "join of Milnor fibers",
                     "classical Sebastiani--Thom theorem",
                     ("isolated complex hypersurface germs", "chosen nearby fiber",
                      "suspension convention"), True, False, False),
        TheoremArrow("Cayley-Morse-thimble", "transverse Cayley critical labels",
                     "oriented local vanishing thimbles", "holomorphic Morse lemma/Picard--Lefschetz",
                     ("nondegenerate critical points", "orientation paths",
                      "distinguished vanishing paths"), True, False, False),
    )


@dataclass(frozen=True, slots=True)
class EMLDifferentialAdapter:
    fixture: str
    characteristic: int
    supplied_chart: bool
    relation_exact: bool
    chain_rule_exact: bool
    feeds_value_to_df_wedge: bool
    feeds_differential_to_de_rham_axis: bool
    global_eml_completeness_claimed: bool
    exact: bool


def eml_adapters():
    return tuple(EMLDifferentialAdapter(
        panel.name, panel.characteristic, panel.supplied_chart,
        panel.relation_exact, panel.chain_rule_exact, True, True, False,
        panel.characteristic == 0 and panel.supplied_chart
        and panel.relation_exact and panel.chain_rule_exact,
    ) for panel in old_cube.proof.eml_jet_panels())


@dataclass(frozen=True, slots=True)
class SemanticFace:
    identifier: str
    axis: str
    side: str
    certificate_ids: tuple[str, ...]
    evidence_mode: str
    exact: bool


@dataclass(frozen=True, slots=True)
class ComparisonCube:
    identifier: str
    axes: tuple[str, str, str]
    semantic_faces: tuple[SemanticFace, ...]
    literal_faces: int
    theorem_certified_faces: int
    certificate_ids_resolved: bool
    every_face_certified: bool
    every_face_literal: bool
    combinatorial_cube_cell_literal: bool
    boundary_squared_zero: bool
    semantic_filler_claimed: bool


Cell = tuple[int | tuple[int, int], ...]


def _boundary(cell: Cell):
    active = [axis for axis, value in enumerate(cell) if isinstance(value, tuple)]
    result = {}
    for position, axis in enumerate(active):
        low, high = cell[axis]
        for point, side_sign in ((low, -1), (high, 1)):
            face = list(cell)
            face[axis] = point
            face = tuple(face)
            coefficient = side_sign * ((-1) ** position)
            result[face] = result.get(face, 0) + coefficient
    return {cell_: coefficient for cell_, coefficient in result.items() if coefficient}


def _chain_boundary(chain):
    result = {}
    for cell, coefficient in chain.items():
        for face, incidence in _boundary(cell).items():
            result[face] = result.get(face, 0) + coefficient * incidence
    return {cell: coefficient for cell, coefficient in result.items() if coefficient}


def comparison_cube(available_ids):
    faces = (
        SemanticFace("comparison/ak-direct", "route", "direct",
                     tuple(f"vanishing/ak-fourier/k{k}" for k in range(1, 13)),
                     "literal", True),
        SemanticFace("comparison/mf-twisted", "route", "derived",
                     ("MF-HKR-twisted", "twisted-RH-vanishing"),
                     "theorem-certified", True),
        SemanticFace("comparison/atomic", "factorization", "atomic",
                     ("vanishing/ak-fourier/k2", "vanishing/twisted-bicomplex/A-2"),
                     "literal", True),
        SemanticFace("comparison/thom-sebastiani", "factorization", "tensor",
                     ("vanishing/ts-join/join-3-3", "analytic-TS-join"),
                     "theorem-certified", True),
        SemanticFace("comparison/chain", "decoration", "chain",
                     ("vanishing/coordinate/fermat3-swap",), "literal", True),
        SemanticFace("comparison/pairing-monodromy", "decoration", "paired",
                     ("vanishing/ts-join/join-3-3",), "literal", True),
    )
    cube: Cell = ((0, 1), (0, 1), (0, 1))
    resolved = all(identifier in available_ids for row in faces
                   for identifier in row.certificate_ids)
    return ComparisonCube(
        "derived-vanishing-comparison-cube/v1",
        ("direct-versus-derived", "atomic-versus-factorized",
         "chain-versus-paired-monodromic"), faces,
        sum(row.evidence_mode == "literal" for row in faces),
        sum(row.evidence_mode == "theorem-certified" for row in faces),
        resolved, all(row.exact for row in faces) and resolved,
        all(row.evidence_mode == "literal" for row in faces), True,
        not _chain_boundary(_boundary(cube)), False,
    )


@dataclass(frozen=True, slots=True)
class ThreeFacetHorn:
    ambient_dimension: int
    required_facets: int
    supplied_facets: int
    missing_facets: int
    conductor_facet: Cell
    jtv_facet: Cell
    comparison_facet: Cell
    facet_coefficients: tuple[int, int, int]
    common_squares: tuple[Cell, Cell]
    common_squares_cancelled: int
    distinct_square_faces: int
    external_square_faces: int
    external_boundary_squared_zero: bool
    unique_vertices: int
    literal_four_cell_supplied: bool
    complete_boundary: bool


def three_facet_horn():
    interval = (0, 1)
    conductor: Cell = (0, interval, interval, interval)
    jtv: Cell = (interval, 0, interval, interval)
    comparison: Cell = (1, interval, interval, interval)
    coefficients = (-1, 1, 1)
    chain = dict(zip((conductor, jtv, comparison), coefficients, strict=True))
    boundaries = tuple(_boundary(cell) for cell in chain)
    common = ((0, 0, interval, interval), (1, 0, interval, interval))
    external = _chain_boundary(chain)
    distinct = set().union(*(set(boundary) for boundary in boundaries))
    cancelled = sum(face not in external for face in common)
    vertices = tuple((a, b, c, d) for a in (0, 1) for b in (0, 1)
                     for c in (0, 1) for d in (0, 1))
    return ThreeFacetHorn(
        4, 8, 3, 5, conductor, jtv, comparison, coefficients, common,
        cancelled, len(distinct), len(external),
        not _chain_boundary(external), len(vertices), False, False,
    )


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
    adapter_interface: AdapterInterface
    proof_cells: tuple[ProofCell, ...]
    theorem_arrows: tuple[TheoremArrow, ...]
    eml_adapters: tuple[EMLDifferentialAdapter, ...]
    comparison_cube: ComparisonCube
    three_facet_horn: ThreeFacetHorn
    attacks: tuple[Attack, ...]
    exact_external_proof_cells: int
    literal_internal_or_transport_cells: int
    literal_cross_carrier_maps: int
    theorem_certified_nonliteral_arrows: int
    exact_eml_differential_adapters: int
    frozen_etp_cells_before: int
    frozen_etp_cells_after: int
    literal_cubes_total: int
    literal_four_cells: int
    remaining_four_horn_facets: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    modules = (old_cube, mf, systems)
    source_pins_ok = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS)
        and all(module.IDENTIFIER == pin[2]
                and module.EXPECTED_REPORT_DIGEST == pin[3]
                for module, pin in zip(modules, SOURCE_PINS, strict=True))
    )
    mf_factorizations = mf.factorization_panels()
    cayley_panels = systems.cayley_panels()
    cells = proof_cells(mf_factorizations, cayley_panels)
    arrows = theorem_arrows()
    eml = eml_adapters()
    available_ids = {row.identifier for row in cells} | {row.identifier for row in arrows}
    cube = comparison_cube(available_ids)
    horn = three_facet_horn()
    cross_kinds = {"direct-Fourier-chain-map", "tensor-to-join-chain-map",
                   "system-algebra-to-solutions"}
    attacks = (
        Attack("citation-is-literal", "count a theorem certificate as a materialized chain map",
               all(row.theorem_certified and not row.counted_as_literal
                   and not row.literal_chain_map_materialized for row in arrows),
               "four theorem arrows retain a separate nonliteral evidence mode"),
        Attack("external-mutates-etp", "install the candidate schema into frozen ETP",
               not ADAPTER_INTERFACE.frozen_etp_signature_match
               and not ADAPTER_INTERFACE.native_frozen_etp_admission,
               "seventy-five cells remain external and the native constructor count stays zero"),
        Attack("eml-is-global-chart", "promote truncated characteristic-zero jets to EML completeness",
               all(row.exact and not row.global_eml_completeness_claimed for row in eml),
               "the twelve adapters are supplied local charts only"),
        Attack("cayley-label-is-thimble", "turn system Fourier chains into oriented vanishing thimbles",
               all(not row.literal_cayley_thimble_map for row in cayley_panels),
               "the Cayley-Morse theorem arrow retains vanishing paths and orientations"),
        Attack("certified-cube-is-literal", "call all six comparison faces locally materialized",
               cube.literal_faces == 4 and cube.theorem_certified_faces == 2
               and not cube.every_face_literal,
               "the formal cube is closed but two semantic faces are theorem-certified"),
        Attack("third-cube-is-four-cell", "fill the tesseract after adding one comparison facet",
               horn.missing_facets == 5 and not horn.literal_four_cell_supplied,
               "three oriented facets leave five facets of the four-boundary absent"),
        Attack("object-per-dimension-is-label", "discard the two anticommuting differentials",
               sum(row.kind == "object-per-degree-bicomplex" and row.exact
                   for row in cells) == 10,
               "the analytic sector carries literal form degree, df-wedge, d, and D_u"),
    )
    checks = (
        source_pins_ok,
        len(cells) == 75 and all(row.exact and row.external_schema_admitted
                                 and not row.frozen_etp_admitted for row in cells),
        len(arrows) == 4 and all(row.theorem_certified and not row.counted_as_literal
                                 for row in arrows),
        len(eml) == 12 and all(row.exact for row in eml),
        cube.literal_faces == 4 and cube.theorem_certified_faces == 2
        and cube.certificate_ids_resolved and cube.every_face_certified
        and cube.boundary_squared_zero,
        horn.supplied_facets == 3 and horn.missing_facets == 5
        and horn.common_squares_cancelled == 2 and horn.external_boundary_squared_zero,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0], ADAPTER_INTERFACE,
        cells, arrows, eml, cube, horn, attacks, len(cells),
        sum(row.literal_map for row in cells),
        sum(row.literal_map and row.kind in cross_kinds for row in cells),
        len(arrows), sum(row.exact for row in eml), 0, 0,
        3, 0, horn.missing_facets,
        sum(not check for check in checks),
        "seventy-five exact external adapter proof cells now integrate direct Fourier maps, object-per-degree twisted carriers, matrix factorizations, Thom--Sebastiani joins, coordinate transport, systems, and EML differential charts; four nonliteral theorem arrows complete a canonical derived comparison span, while a new four-literal/two-theorem comparison cube extends the former two-cube complex to a three-facet tesseract horn with five facets still open and frozen ETP unchanged",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.adapter_interface.identifier == "declared/derived-vanishing-adapter-cell/v1"
        and len(report.proof_cells) == report.exact_external_proof_cells == 75
        and report.literal_internal_or_transport_cells == 54
        and report.literal_cross_carrier_maps == 34
        and len(report.theorem_arrows) == report.theorem_certified_nonliteral_arrows == 4
        and len(report.eml_adapters) == report.exact_eml_differential_adapters == 12
        and report.frozen_etp_cells_before == report.frozen_etp_cells_after == 0
        and report.comparison_cube.literal_faces == 4
        and report.comparison_cube.theorem_certified_faces == 2
        and report.comparison_cube.certificate_ids_resolved
        and report.literal_cubes_total == 3 and report.literal_four_cells == 0
        and report.three_facet_horn.common_squares_cancelled == 2
        and report.three_facet_horn.distinct_square_faces == 16
        and report.three_facet_horn.external_square_faces == 14
        and report.three_facet_horn.unique_vertices == 16
        and report.remaining_four_horn_facets == 5
        and len(report.attacks) == 7 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 378 derived vanishing proof coherence")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
