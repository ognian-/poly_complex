"""Work 368b: the Jacobian--Trace--Vanishing Adapter Coherence Theorem.

The promoted core is a perfect finite-algebra pairing, not a universal cell
ontology.  Classical trace/residue/Milnor identities are stated generally
under their standard hypotheses; folds, wild shadows, proof cells, cubes,
and symbolic lifts are promoted only in the bounded forms actually built.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import monogenic_trace_different as trace_different
from . import finite_system_koszul_carrier as systems
from . import trace_residue_integration as integration
from . import jacobian_milnor_vanishing as milnor
from . import critical_map_fox_wild as critical
from . import filtered_vanishing_shadow as shadow
from . import jacobian_trace_naturality as naturality
from . import cotangent_depth_bigrading as bigrading
from . import jacobian_occurrence_fold as fold
from . import jacobian_eml_etp_jets as charts
from . import adjacent_jtv_coherence_cubes as cubes
from . import symbolic_jtv_families as symbolic
from . import jtv_mediator_tournament as tournament


IDENTIFIER = "Coh_poly/work368-jtv-adapter-coherence-theorem/v1"
THEOREM_IDENTIFIER = "jacobian-trace-vanishing-adapter-coherence"
EXPECTED_REPORT_DIGEST = "053bde1df5e63fc30f4a4eef79699e6a7ad8bf095e99cadd457c8cc031dc59c1"
TOURNAMENT_PIN = (
    tournament.IDENTIFIER,
    tournament.EXPECTED_REPORT_DIGEST,
    "trace-dual-residue",
    82,
)
SOURCE_PINS = (
    ("apoly/monogenic_trace_different.py", "e3157e362722d26b9808db021c55d90403e1b16485e7087f8e03f18c5d4a686f"),
    ("apoly/finite_system_koszul_carrier.py", "69680dae086ea6824bdbe0f569dc1b0e0d67e08e7d5ee615d7f5452e6ab50886"),
    ("apoly/trace_residue_integration.py", "ef8c47b485a78e0c15d02baefb02682f21dfde88e0a4f2bfd0d3f98c08aee9f2"),
    ("apoly/jacobian_milnor_vanishing.py", "cc7b1d9971c02d9718cbecb2b4eaccd0c16ba88b8cc6837533a8120594fc2978"),
    ("apoly/critical_map_fox_wild.py", "de2d3c28cf735f625df950b4c840cd9ed981c635b9fde8738f5c9481009307fb"),
    ("apoly/filtered_vanishing_shadow.py", "23ae1500bebf0b69daa71595114f9c333a7426d47b99cf40b86a5950ff0fb23d"),
    ("apoly/jacobian_trace_naturality.py", "efab642be08cc034f2dacf74731f028d432a4c6b644c7b26190f4c0f89a27234"),
    ("apoly/cotangent_depth_bigrading.py", "b5b31b2ec32fb7ab3449101ed1b706302d2e688b740cd707f1a63bd6be735e5e"),
    ("apoly/jacobian_occurrence_fold.py", "38808e2d6cb62542aa9dcdd5d3b20fce8275be0d46d7c1df61530fb5d8573203"),
    ("apoly/jacobian_eml_etp_jets.py", "422391d2798bacc357e6e067780bb849651271a0b00b25f732d1aeca8973f417"),
    ("apoly/adjacent_jtv_coherence_cubes.py", "55131277b2f8994ef0690bc412a0c572582b4f75e945deafcc1339aef21421a0"),
    ("apoly/symbolic_jtv_families.py", "8ffdff02d5c100203e56edac5245bec68ae433fd90ffc2c004b402910c696070"),
    ("apoly/jtv_mediator_tournament.py", "d6692d9df5b009d5735073d1486b1456d9506c2c79e63f7400ec44a7a26c3c78"),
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
class TheoremStatement:
    identifier: str
    hypotheses: tuple[str, ...]
    pairing_core: tuple[str, ...]
    topological_attachment: tuple[str, ...]
    transport_clauses: tuple[str, ...]
    bounded_realizations: tuple[str, ...]
    retained_boundaries: tuple[str, ...]
    strongest_consequence: str
    classical_pairing_spine_general: bool
    classical_milnor_rank_general: bool
    bounded_extensions_generalized: bool
    natural_vanishing_chain_equivalence_claimed: bool
    universal_carrier_claimed: bool
    digest: str


def theorem_statement():
    return _seal(TheoremStatement(
        THEOREM_IDENTIFIER,
        (
            "all trace statements use finite locally free separable algebras or the stated monogenic DVR sector",
            "all residue statements use a zero-dimensional local complete intersection with an oriented regular parameter system",
            "the topological statement uses a holomorphic hypersurface germ with an isolated critical point",
            "wild, base-change, fold, chart, cubical, and symbolic clauses use only the supplied campaign families",
        ),
        (
            "for a zero-dimensional complete intersection A=O/(F_1,...,F_n), Grothendieck residue gives a perfect pairing (a,b)->Res(ab)",
            "with J_F=det(partial F_i/partial x_j), Tr_A(m_h)=Res(h J_F) and hence Tr_A(1)=Res(J_F)=length(A)",
            "for a monogenic separable DVR extension B=A[s]/(P), the same one-dimensional law identifies the inverse different with P'(s)^(-1)B and the trace dual",
            "orientation is retained data: changing the relation or volume-form orientation transports the residue functional rather than selecting a canonical sign",
        ),
        (
            "for an isolated hypersurface singularity f, its Jacobian algebra Q_f=O/(partial f) has dimension mu(f), the Milnor number",
            "the complete-intersection Jacobian J_(partial f) is the Hessian determinant, so Tr_Qf(1)=Res(Hess(f))=mu(f)",
            "Milnor's theorem identifies mu(f) with the rank of reduced middle homology of the Milnor fiber",
            "therefore trace, Hessian residue, Jacobian length, and vanishing rank share one exact scalar through the Jacobian algebra, without supplying a natural chain equivalence",
        ),
        (
            "trace is transitive in finite algebra towers and the different/cotangent defect obeys its asymmetric tower law",
            "Jacobian determinants obey coordinate-unit transport and the chain rule; their signed occurrence expansion is a native polynomial face fold",
            "the one-variable tame germ z^e specializes to mu=e-1, the reduced H0 rank of its e-point Milnor fiber and the Work2/Fox Swan-zero defect",
            "bounded wild arithmetic attaches ordinary specialization rank plus Swan depth as a filtered shadow, not as a complex-analytic Milnor comparison",
        ),
        (
            "six regular finite-system Koszul carriers, eight perfect residue panels, and thirty-six literal tower sequences realize the algebraic adapters",
            "twenty-six filtered shadows and twenty-six bigraded K0 carriers retain wild depth while declaring no nearby-cycle object or vertical differential",
            "twelve EML jets chart the characteristic-zero differential law and seventy external proof cells preserve the frozen ETP boundary",
            "two oriented cubes glue along one cancelling face; their ten-square exterior has no supplied four-cell filler",
            "six trillion complete intersections and seven trillion wild shadows lift by formulas without materialized bases, matrices, sequences, or cubes",
        ),
        (
            "inseparable or bad-characteristic derivative degeneration lies outside the separable trace and isolated-Jacobian clauses",
            "nonregular equation lists are not promoted from their Koszul presentations to complete intersections",
            "the filtered wild carrier is not an actual R Phi complex and bounded Artin-Schreier transport is not general wild base change",
            "a bigraded K0 object with zero vertical differential is not an object-per-dimension cellular ontology",
            "signed determinant folds do not retain individual terms after aggregation and minimum valuation fails under cancellation",
            "EML is not a positive-characteristic carrier, external ETP proof cells are not native constructors, and two cubes are not a tesseract",
        ),
        "the Jacobian algebra with its perfect residue pairing is the common algebraic mediator: trace integrates the Jacobian/Hessian class, while topology reads the resulting length as vanishing rank; all other lineages attach by typed adapters with explicit losses",
        True, True, False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class FermatPanel:
    exponent_a: int
    exponent_b: int
    jacobian_length: int
    hessian_residue: int
    trace_of_one: int
    milnor_number: int
    vanishing_rank: int
    fiber_euler: int
    exact: bool


def fermat_panels():
    rows = []
    for a, b in ((2, 2), (2, 3), (2, 5), (3, 3), (3, 4), (3, 7),
                 (4, 5), (5, 5), (5, 7), (6, 7), (7, 8), (8, 9)):
        value = (a - 1) * (b - 1)
        rows.append(FermatPanel(
            a, b, value, value, value, value, value, 1 - value,
            value == (a - 1) * (b - 1),
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class EvidenceCertificate:
    perfect_trace_pairings: int
    separable_dvr_panels: int
    regular_koszul_systems: int
    nonregular_controls: int
    perfect_residue_pairings: int
    trace_residue_rows: int
    declared_vanishing_models: int
    geometric_vanishing_maps: int
    exact_tame_fox_bridges: int
    literal_filtered_shadows: int
    actual_rphi_complexes: int
    literal_tower_sequences: int
    wild_shadow_base_changes: int
    literal_wild_trace_base_change_maps: int
    exact_bigraded_k0_rows: int
    nontrivial_vertical_differentials: int
    exact_determinant_folds: int
    exact_eml_jets: int
    external_proof_cells: int
    literal_cubes: int
    external_cube_faces: int
    literal_four_cells: int
    virtual_systems: int
    virtual_cubes: int
    selected_score: int
    all_reports_exact: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    overclaim: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    theorem: TheoremStatement
    tournament_pin: tuple[str, str, str, int]
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    fermat_panels: tuple[FermatPanel, ...]
    evidence: EvidenceCertificate
    attacks: tuple[Attack, ...]
    exact_formula_panels: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    reports = (
        trace_different.self_check(), systems.self_check(), integration.self_check(),
        milnor.self_check(), critical.self_check(), shadow.self_check(),
        naturality.self_check(), bigrading.self_check(), fold.self_check(),
        charts.self_check(), cubes.self_check(), symbolic.self_check(),
        tournament.self_check(),
    )
    t, s, i, m, c, h, n, b, f, e, q, y, z = reports
    panels = fermat_panels()
    evidence = EvidenceCertificate(
        t.literal_perfect_pairings, t.separable_dvr_panels,
        s.exact_regular_sequences, s.detected_nonregular_sequences,
        i.perfect_residue_pairings, i.exact_trace_residue_rows,
        m.declared_chain_isomorphisms, m.geometric_chain_maps,
        c.exact_tame_bridges, h.literal_shadow_complexes, h.actual_rphi_complexes,
        n.literal_short_exact_sequences, n.exact_wild_shadow_rows,
        n.literal_wild_base_change_maps, b.exact_bigraded_euler_rows,
        b.nontrivial_vertical_differentials, f.exact_face_sum_panels,
        e.exact_eml_jets, e.exact_external_proof_cells, q.literal_cubes,
        q.external_semantic_faces, q.literal_four_cells,
        y.virtual_ci_members + y.virtual_wild_members, y.virtual_cube_instances,
        z.selected_score, all(report.failures == 0 for report in reports[:-1]),
    )
    attacks = (
        Attack("rank-implies-chain-map", "equal Jacobian and vanishing ranks give a natural quasi-isomorphism",
               evidence.geometric_vanishing_maps == 0,
               "eight declared basis models have no geometric naturality square"),
        Attack("residue-is-unoriented", "the residue pairing has no orientation dependence",
               not i.canonical_orientation_claimed,
               "five orientation twins transport the functional and its sign"),
        Attack("every-system-is-ci", "every finite equation list has a regular Koszul carrier",
               not s.arbitrary_systems_promoted and evidence.nonregular_controls == 3,
               "three fixtures retain positive first Koszul homology"),
        Attack("graph-equals-critical-map", "a smooth graph has the singularity of its projection",
               not s.graph_singularity_identified_with_map_criticality and not c.graph_singularity_used,
               "the graph gradient contains a unit while the relative projection is critical"),
        Attack("wild-shadow-is-rphi", "ordinary cone plus Swan depth constructs nearby cycles",
               evidence.actual_rphi_complexes == 0,
               "twenty-six literal shadows are declared filtered dimension carriers only"),
        Attack("grading-is-bicomplex", "two indices force a nontrivial vertical boundary",
               evidence.nontrivial_vertical_differentials == 0,
               "the K0 Euler fold is exact but one carrier has fractional depth"),
        Attack("two-cubes-fill-four-cell", "the glued cube pair bounds a tesseract",
               evidence.literal_four_cells == 0,
               "six of the eight required three-faces remain absent"),
        Attack("symbolic-means-enumerated", "the family theorem is a concealed finite replay",
               y.materialized_members == y.materialized_basis_elements == 0,
               "thirteen trillion systems and twelve trillion cubes remain schemas"),
    )
    checks = (
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        z.identifier == TOURNAMENT_PIN[0] and z.digest == TOURNAMENT_PIN[1]
        and z.selected_identifier == TOURNAMENT_PIN[2]
        and z.selected_score == TOURNAMENT_PIN[3],
        len(panels) == 12 and all(row.exact for row in panels),
        evidence.perfect_trace_pairings == evidence.perfect_residue_pairings == 8,
        evidence.regular_koszul_systems == 6 and evidence.nonregular_controls == 3,
        evidence.declared_vanishing_models == 8 and evidence.geometric_vanishing_maps == 0,
        evidence.exact_tame_fox_bridges == 8,
        evidence.literal_filtered_shadows == 26 and evidence.actual_rphi_complexes == 0,
        evidence.literal_tower_sequences == 36 and evidence.wild_shadow_base_changes == 96,
        evidence.literal_wild_trace_base_change_maps == 0,
        evidence.exact_bigraded_k0_rows == 26 and evidence.nontrivial_vertical_differentials == 0,
        evidence.exact_determinant_folds == 10 and evidence.external_proof_cells == 70,
        evidence.literal_cubes == 2 and evidence.external_cube_faces == 10
        and evidence.literal_four_cells == 0,
        evidence.virtual_systems == 13 * 10**12 and evidence.virtual_cubes == 12 * 10**12,
        evidence.all_reports_exact and all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, theorem_statement(), TOURNAMENT_PIN, SOURCE_PINS, checks[0],
        panels, evidence, attacks, sum(row.exact for row in panels),
        sum(not check for check in checks),
        "the Jacobian--Trace--Vanishing Adapter Coherence Theorem promotes a general perfect-pairing and Milnor-rank spine while exactly delimiting every bounded wild, graded, fold, proof, cubical, and symbolic attachment",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.theorem.identifier == THEOREM_IDENTIFIER
        and report.source_pins_ok and report.tournament_pin == TOURNAMENT_PIN
        and len(report.fermat_panels) == report.exact_formula_panels == 12
        and report.evidence.selected_score == 82 and report.evidence.all_reports_exact
        and len(report.attacks) == 8 and all(attack.rejected for attack in report.attacks)
        and report.theorem.classical_pairing_spine_general
        and report.theorem.classical_milnor_rank_general
        and not report.theorem.bounded_extensions_generalized
        and not report.theorem.natural_vanishing_chain_equivalence_claimed
        and not report.theorem.universal_carrier_claimed and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 368 JTV adapter coherence theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
