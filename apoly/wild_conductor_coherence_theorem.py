"""Work 353b: the Wild Conductor Coherence Theorem.

The theorem promotes the classical conductor--different--GOS spine together
with the bounded adapters actually constructed in Works 342--352.  Its
negative clauses are part of the statement: a scalar coincidence is not a
derived equivalence, a grading is not a boundary, and one cube is not a
universal bicategory.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import ramification_filtration_conductor as filtration
from . import conductor_different_adapter as different
from . import wild_permutation_sheaf as sheaf
from . import wild_gos_euler as gos
from . import tame_fox_conductor_specialization as fox
from . import conductor_factorization_towers as towers
from . import wild_artin_schreier_base_change as base_change
from . import conductor_cotangent_vanishing as cotangent
from . import conductor_fold_dimension as fold
from . import conductor_eml_etp_boundary as charts
from . import symbolic_conductor_coherence as symbolic
from . import wild_conductor_tournament as tournament


IDENTIFIER = "Coh_poly/work353-wild-conductor-coherence-theorem/v1"
THEOREM_IDENTIFIER = "wild-conductor-coherence"
EXPECTED_REPORT_DIGEST = "5eaa31ac572407ce63eb02169a29a29180c709f5ed6fdfedb41ce7881ab382d3"
TOURNAMENT_PIN = (
    tournament.IDENTIFIER,
    tournament.EXPECTED_REPORT_DIGEST,
    "filtered-conductor-adapter-cube",
    71,
)
SOURCE_PINS = (
    ("apoly/ramification_filtration_conductor.py", "65c0697e12857d675e92cc9de3ba991e541c92d9949aefb77eac3a7c2900beca"),
    ("apoly/conductor_different_adapter.py", "3780e78d49b6398528363067b28b08cbedec8b45de67669dae465fdf48f1bb3e"),
    ("apoly/wild_permutation_sheaf.py", "bec3bbeaae8fc3771c564194acb89eacfa996f060527fa2c3acd9e1a4543cd5e"),
    ("apoly/wild_gos_euler.py", "678ceffe39fcfbdd0278e3a1759c409815bddf8ea3714512d554f6491e7e4dda"),
    ("apoly/tame_fox_conductor_specialization.py", "38a0023e83f2741d31af05d8ffacaf0176bcb3fe40e11a9081f35108c5ee58d7"),
    ("apoly/conductor_factorization_towers.py", "0e6e02e1035c8b90a531a38a28d5a4390dfe5e22165d891e973e6ee0761c402b"),
    ("apoly/wild_artin_schreier_base_change.py", "fa8a05693603f8d7d2848a1a9d472b74ce66fa63e0dfaaf07556981771773db3"),
    ("apoly/conductor_cotangent_vanishing.py", "811ae59975911cfdd231b8609a05425a20984e6b9a2a325eb501bc14ccb616fd"),
    ("apoly/conductor_fold_dimension.py", "1691350df9e07e36b7e4319aa66eeec38f8e019b237013cf08dd54a856ca7784"),
    ("apoly/conductor_eml_etp_boundary.py", "0db3d4d5d5e308938ea335579708c5275bd50df1bc435e26718342ed8c86b52d"),
    ("apoly/symbolic_conductor_coherence.py", "72afb716aa5a094d93e72cd5325428ab05de27177bc95b4ec2f9b53599134916"),
    ("apoly/wild_conductor_tournament.py", "c0e537a3c20d912f95ca3208ffdd25969f2d4d23dc52563e5701a17d355086f0"),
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
    local_clauses: tuple[str, ...]
    global_clauses: tuple[str, ...]
    adapter_clauses: tuple[str, ...]
    bounded_corollaries: tuple[str, ...]
    retained_boundaries: tuple[str, ...]
    strongest_consequence: str
    classical_spine_general: bool
    bounded_extensions_generalized: bool
    examples_used_as_general_proof: bool
    universal_carrier_claimed: bool
    digest: str


def theorem_statement():
    return _seal(TheoremStatement(
        THEOREM_IDENTIFIER,
        (
            "k is algebraically closed and perfect of characteristic p>=0",
            "f:X->Y is a finite generically separable map of smooth projective connected curves of degree d",
            "U is the maximal etale locus, j:U->Y, and V=(f|_U)_* Q_l with l distinct from p",
            "at y, I_r denotes the lower ramification filtration on the local permutation representation",
            "tower, base-change, cotangent, fold, chart, and coherence assertions use only the supplied bounded fixtures",
        ),
        (
            "a_y(V)=codim(V^I)+Swan_y(V), with Swan_y(V)=sum_{r>=1} codim(V^{I_r})/[I_0:I_r]",
            "a_y(V)=sum_{x over y} delta_x=coeff_y(f_* R_f), the conductor-discriminant identity",
            "in the tame face Swan_y(V)=0 and a_y(V)=d-dim(V^I)",
            "for a generically etale map of smooth curves, delta_x is the torsion length of the local relative cotangent presentation",
        ),
        (
            "chi_c(U,V)=d chi_c(U,Q_l)-sum_y Swan_y(V)",
            "chi(X)=chi_c(U,V)+sum_y dim(V^{I_y})",
            "therefore chi(X)=d chi(Y)-sum_y a_y(V)=d chi(Y)-deg(R_f)",
            "the tame Swan-zero specialization is exactly the previously constructed punctured-surface/Fox Euler face",
        ),
        (
            "different transitivity, conductor induction, and Swan weighting are one asymmetric tower adapter retaining the intermediate degree",
            "the ramification-depth fold followed by branch pushforward lands in the intrinsic ramification/conductor divisor",
            "ordinary permutation-sheaf restriction data and Swan filtration are complementary rather than interchangeable",
            "the supplied oriented cube coheres carrier, scale, and factorization adapters and has cubical boundary squared zero",
            "forty external conductor proof cells witness the bounded equations without mutating frozen ETP constructors",
        ),
        (
            "Artin-Schreier monomial pullback uses p-reduced exponents and is functorial under the tested successive changes",
            "seven affine residue families represent seven trillion exact members without materialization",
            "ramification depth gives a weighted object-per-level grading, including fractional contributions",
            "EML can chart supplied characteristic-zero branches but is not the positive-characteristic wild carrier",
        ),
        (
            "inseparable Frobenius is outside the permutation-cover theorem",
            "no general Herbrand or wild base-change theorem is inferred from the monomial pilot",
            "cotangent and vanishing numbers are not declared derived-equivalent without a chain map",
            "a weighted grading without a differential is not a cellular object-per-dimension ontology",
            "one supplied coherence cube is not a universal adapter bicategory",
            "Euler identities do not determine individual cohomology groups",
            "EML and ETP completeness are not claimed",
        ),
        "wild ramification is the missing filtered correction that makes the intrinsic divisor, constructible pushforward sheaf, global Euler law, factorization fold, and higher proof cell different views of one conserved defect",
        True, False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class FormulaPanel:
    characteristic: int
    break_index: int
    degree: int
    invariant_rank: int
    tame_defect: int
    swan: int
    artin: int
    different: int
    target_euler: int
    source_euler: int
    gos_constructible_euler: int
    local_exact: bool
    global_exact: bool


def formula_panels():
    panels = []
    for prime in (2, 3, 5, 7):
        for break_index in range(1, 9):
            if break_index % prime == 0:
                continue
            degree = prime
            invariant_rank = 1
            tame_defect = degree - invariant_rank
            swan_value = break_index * (prime - 1)
            artin = tame_defect + swan_value
            different_value = (break_index + 1) * (prime - 1)
            target_euler = 2
            source_euler = prime * target_euler - different_value
            open_euler = target_euler - 1
            gos_euler = degree * open_euler - swan_value
            constructible = gos_euler + invariant_rank
            panels.append(FormulaPanel(
                prime, break_index, degree, invariant_rank, tame_defect,
                swan_value, artin, different_value, target_euler,
                source_euler, constructible,
                artin == different_value,
                source_euler == constructible == degree * target_euler - artin,
            ))
    return tuple(panels)


@dataclass(frozen=True, slots=True)
class EvidenceCertificate:
    exact_filtration_different_profiles: int
    exact_local_adapter_panels: int
    genuine_sheaf_diagrams: int
    ordinary_wild_twins: int
    exact_global_rows: int
    exact_tame_fox_rows: int
    exact_tower_rows: int
    exact_base_change_rows: int
    naive_base_change_failures: int
    exact_cotangent_numeric_rows: int
    cotangent_chain_maps: int
    exact_folds: int
    canonical_depth_boundaries: int
    external_proof_cells: int
    virtual_members: int
    semantic_cube_faces: int
    cube_boundary_squared_zero: bool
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
    formulas: tuple[FormulaPanel, ...]
    evidence: EvidenceCertificate
    attacks: tuple[Attack, ...]
    exact_formula_panels: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    reports = (
        filtration.self_check(), different.self_check(), sheaf.self_check(),
        gos.self_check(), fox.self_check(), towers.self_check(),
        base_change.self_check(), cotangent.self_check(), fold.self_check(),
        charts.self_check(), symbolic.self_check(), tournament.self_check(),
    )
    f, d, s, g, x, t, b, c, o, h, y, q = reports
    formulas = formula_panels()
    evidence = EvidenceCertificate(
        f.exact_conductor_different_count, d.exact_panel_count,
        s.genuine_finite_sheaf_count, s.ordinary_twin_count,
        g.exact_master_rows, x.exact_fox_rows, t.exact_tower_count,
        b.exact_panel_count, b.naive_swan_failures + b.naive_artin_failures,
        c.exact_numeric_comparison_count, c.literal_vanishing_chain_maps,
        o.exact_fold_count, o.canonical_boundaries_supplied,
        h.exact_external_proof_cells, y.virtual_member_count,
        len(y.cube.semantic_faces), y.cube.boundary_squared_zero,
        q.selected_score, all(report.failures == 0 for report in reports[:-1]),
    )
    attacks = (
        Attack("orbit-determines-wild", "ordinary inertia orbits reconstruct Swan",
               not s.swan_reconstructed_from_restrictions,
               "two ordinary-identical sheaf diagrams have different Swan depth"),
        Attack("naive-base-scaling", "every wild pullback multiplies Swan by degree",
               b.naive_swan_failures == 30,
               "p-power reduction changes thirty monomial breaks"),
        Attack("number-implies-derived", "equal cotangent and vanishing lengths give a chain equivalence",
               c.literal_vanishing_chain_maps == c.derived_equivalences_claimed == 0,
               "eleven exact numbers come with no chain map"),
        Attack("grading-implies-cells", "filtration level is automatically cell dimension",
               o.canonical_boundaries_supplied == o.cellular_complexes_claimed == 0,
               "one carrier has fractional level contributions and none has a differential"),
        Attack("cube-implies-universe", "one exact cube presents every adapter coherence",
               not y.cube.universal_adapter_bicategory_claimed,
               "the literal cube is confined to conductor/GOS/factorization"),
        Attack("examples-prove-general", "finite fixtures alone establish the classical theorem",
               not theorem_statement().examples_used_as_general_proof,
               "the general spine is the named classical conductor-discriminant, GOS, and RH chain"),
    )
    checks = (
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        q.identifier == TOURNAMENT_PIN[0] and q.digest == TOURNAMENT_PIN[1]
        and q.selected_identifier == TOURNAMENT_PIN[2] and q.selected_score == TOURNAMENT_PIN[3],
        len(formulas) == 24 and all(row.local_exact and row.global_exact for row in formulas),
        evidence.exact_filtration_different_profiles == 26,
        evidence.exact_local_adapter_panels == 14,
        evidence.exact_global_rows == 19,
        evidence.exact_base_change_rows == 96,
        evidence.cotangent_chain_maps == evidence.canonical_depth_boundaries == 0,
        evidence.virtual_members == 7 * 10**12,
        evidence.semantic_cube_faces == 6 and evidence.cube_boundary_squared_zero,
        evidence.all_reports_exact and all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, theorem_statement(), TOURNAMENT_PIN, SOURCE_PINS, checks[0],
        formulas, evidence, attacks, sum(row.local_exact and row.global_exact for row in formulas),
        sum(not check for check in checks),
        "the Wild Conductor Coherence Theorem promotes a general classical local/global spine and exactly delimits the bounded tower, base-change, cotangent, fold, proof-chart, and cubical extensions built by this campaign",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.theorem.identifier == THEOREM_IDENTIFIER
        and report.source_pins_ok and report.tournament_pin == TOURNAMENT_PIN
        and len(report.formulas) == report.exact_formula_panels == 24
        and report.evidence.selected_score == 71 and report.evidence.all_reports_exact
        and len(report.attacks) == 6 and all(attack.rejected for attack in report.attacks)
        and report.theorem.classical_spine_general
        and not report.theorem.bounded_extensions_generalized
        and not report.theorem.examples_used_as_general_proof
        and not report.theorem.universal_carrier_claimed and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 353 wild conductor coherence theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
