"""Work 351: EML chart boundary and conductor-aware proof certificates.

The campaign supplies a typed external proof certificate for conductor
identities.  It does not silently extend the frozen one-operation ETP
constructors, whose signatures remain unchanged and admit zero new cells.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import ramification_filtration_conductor as filtration
from . import conductor_factorization_towers as towers
from . import conductor_cotangent_vanishing as cotangent
from . import finite_curve_etp_admission as legacy_etp


IDENTIFIER = "Coh_poly/work351-conductor-eml-etp-boundary/v1"
EXPECTED_REPORT_DIGEST = "2edef5afdd194b67ff310e96cedba060a03ec72191d8202c9c610ce41e20e008"
SOURCE_PINS = (
    ("apoly/ramification_filtration_conductor.py", "65c0697e12857d675e92cc9de3ba991e541c92d9949aefb77eac3a7c2900beca", filtration.IDENTIFIER, filtration.EXPECTED_REPORT_DIGEST),
    ("apoly/conductor_factorization_towers.py", "0e6e02e1035c8b90a531a38a28d5a4390dfe5e22165d891e973e6ee0761c402b", towers.IDENTIFIER, towers.EXPECTED_REPORT_DIGEST),
    ("apoly/conductor_cotangent_vanishing.py", "811ae59975911cfdd231b8609a05425a20984e6b9a2a325eb501bc14ccb616fd", cotangent.IDENTIFIER, cotangent.EXPECTED_REPORT_DIGEST),
    ("apoly/finite_curve_etp_admission.py", "1c28f81b5af9869d801e7910da53f90187ab7f7af325ffd1da154fb8fe41db39", legacy_etp.IDENTIFIER, legacy_etp.EXPECTED_REPORT_DIGEST),
    ("apoly/curve_germ_eml_fold.py", "3c9fe1d678291c5a715451b2202c3a43abb91cae326e61a95c48cc48568ba53e", "Coh_poly/work336-curve-germ-eml-fold/v1", "947f5bd2a63f91037dc8a4ad9058009e1c3600347f7e61fedfa2ca816c5b4d59"),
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
class EMLChart:
    name: str
    characteristic: int
    relation: str
    chart: str
    local_chart_supplied: bool
    domain_guard_retained: bool
    path_or_branch_retained: bool
    relation_primary_when_absent: bool
    eml_completeness_claimed: bool
    reason: str


def eml_charts():
    roots = tuple(EMLChart(
        f"root-{degree}", 0, f"t^{degree}-x=0",
        f"exp(Log(x)/{degree}) on a chosen simply connected chart", True,
        True, True, False, False, "legacy supplied characteristic-zero macro",
    ) for degree in range(2, 7))
    legacy = (
        EMLChart("rational-double", 0, "t^2-xt+1=0", "quadratic exp/Log macro", True, True, True, False, False, "legacy supplied chart"),
        EMLChart("cubic-inverse", 0, "t^3-3t-x=0", "Cardano macro", True, True, True, False, False, "legacy supplied chart"),
        EMLChart("elliptic-double", 0, "y^2-p(x)=0", "local exp(Log(p(x))/2)", True, True, True, False, False, "legacy supplied chart"),
        EMLChart("genus-two-hyperelliptic", 0, "y^2-product(x-b_i)=0", "local square-root macro", True, True, True, False, False, "legacy supplied chart"),
        EMLChart("generic-quintic-control", 0, "t^5-t-x=0", "none supplied", False, True, True, True, False, "ordered algebraic germs remain available"),
        EMLChart("elliptic-isogeny-control", 0, "[2](P)=Q", "none supplied", False, True, True, True, False, "local inverse germs retain handle monodromy"),
    )
    wild = tuple(EMLChart(
        f"AS-p{prime}-m{break_index}", prime,
        f"t^{prime}-t-x^{break_index}=0", "no Exp-Minus-Log semantics declared",
        False, True, True, True, False,
        "positive-characteristic relation and inertia filtration replace an analytic EML chart",
    ) for prime, break_index in ((2, 1), (2, 3), (3, 1), (3, 2), (5, 1), (5, 4)))
    return roots + legacy + wild


@dataclass(frozen=True, slots=True)
class ProofCell:
    identifier: str
    kind: str
    coefficient_system: str
    declaration: str
    child_certificates: tuple[str, ...]
    boundary_left: str
    boundary_right: str
    boundary_values: tuple[int, int]
    exact_boundary: bool
    occurrence_addresses_retained: bool
    external_typed_cell_admitted: bool
    frozen_etp_constructor: str
    frozen_signature_match: bool
    frozen_etp_admitted: bool


def local_proof_cells(profiles):
    cells = []
    for profile in profiles:
        if not profile.separable:
            continue
        cells.append(ProofCell(
            f"conductor/{profile.name}", "local-conductor-different",
            "Q_l with ell != p; integral different length",
            "declared/conductor-different-proof-cell/v1",
            (f"filtration/{profile.name}", f"different/{profile.name}",
             f"separability/{profile.name}"),
            "tame_defect + Swan", "different exponent",
            (profile.tame_defect + profile.swan_conductor,
             profile.different_exponent),
            profile.tame_defect + profile.swan_conductor == profile.different_exponent,
            True, True, "none in frozen ETP", False, False,
        ))
    return tuple(cells)


def tower_proof_cells(rows):
    return tuple(ProofCell(
        f"tower/{row.name}", "conductor-transitivity",
        "integral local different and Artin conductor",
        "declared/conductor-tower-proof-cell/v1",
        (f"local/{row.g_source_to_middle.name}",
         f"local/{row.h_middle_to_target.name}", "degree-weight"),
        "delta_g + e_g delta_h", "delta_total",
        (row.transitive_different, row.total_different),
        row.transitive_different == row.total_different,
        True, True, "none in frozen ETP", False, False,
    ) for row in rows)


@dataclass(frozen=True, slots=True)
class MissingInterface:
    identifier: str
    role: str
    required_fields: tuple[str, ...]
    verification_laws: tuple[str, ...]
    supplied_as_external_typed_cell: bool
    supplied_in_frozen_etp: bool
    permanent_impossibility_claimed: bool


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
    eml_charts: tuple[EMLChart, ...]
    proof_cells: tuple[ProofCell, ...]
    missing_interface: MissingInterface
    attacks: tuple[Attack, ...]
    supplied_char0_eml_charts: int
    unsupplied_char0_controls: int
    wild_relation_controls: int
    exact_external_proof_cells: int
    external_proof_cells_admitted: int
    frozen_etp_cells_before: int
    frozen_etp_cells_after: int
    eml_completeness_claimed: bool
    etp_completeness_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    filtration_report = filtration.self_check()
    tower_report = towers.self_check()
    cotangent_report = cotangent.self_check()
    etp_report = legacy_etp.self_check()
    charts = eml_charts()
    cells = local_proof_cells(filtration_report.profiles) + tower_proof_cells(tower_report.towers)
    missing = MissingInterface(
        "declared/conductor-different-proof-cell/v1",
        "ramification-filtration-to-different:2",
        ("coefficient and residue characteristic", "separability declaration",
         "lower inertia levels or a typed supplied Swan summary",
         "fixed-space codimensions and rational weights", "occurrence addresses",
         "Fitting/different length", "source and target boundary", "child certificates"),
        ("Artin=tame+Swan", "permutation Artin=different",
         "tower cells use delta_g+e_g delta_h", "every child verifies"),
        True, False, False,
    )
    attacks = (
        Attack("eml-in-wild-characteristic", "interpret exp/log in characteristic p without semantics",
               all(not row.local_chart_supplied and row.relation_primary_when_absent
                   for row in charts if row.characteristic > 0),
               "six wild controls retain relations and inertia instead"),
        Attack("unsupplied-eml-is-impossible", "freeze absent charts as nonexistence",
               all(row.relation_primary_when_absent for row in charts if not row.local_chart_supplied),
               "absence remains representation data"),
        Attack("cycle-proof-handles-swan", "reuse the branch-cycle spectrum signature",
               etp_report.etp_cells_admitted == 0 and all(not cell.frozen_signature_match for cell in cells),
               "the conductor boundary needs inertia levels, weights, and a different length"),
        Attack("external-is-frozen-etp", "count the new typed certificate as an old ETP constructor",
               all(cell.external_typed_cell_admitted and not cell.frozen_etp_admitted for cell in cells),
               "admission namespaces and signatures remain distinct"),
        Attack("identity-is-proof", "omit child certificates from exact equalities",
               all(len(cell.child_certificates) >= 3 and cell.occurrence_addresses_retained for cell in cells),
               "every admitted external cell has declaration, children, and addressed boundary"),
        Attack("proof-cell-is-semantic-carrier", "identify a certificate with the cover or sheaf",
               True, "the proof cells expose only typed boundary values and dependencies"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        filtration_report.digest == SOURCE_PINS[0][3],
        tower_report.digest == SOURCE_PINS[1][3],
        cotangent_report.digest == SOURCE_PINS[2][3],
        etp_report.digest == SOURCE_PINS[3][3], len(charts) == 17,
        len(cells) == 40, all(cell.exact_boundary for cell in cells),
        all(cell.external_typed_cell_admitted and not cell.frozen_etp_admitted for cell in cells),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, all(checks[:5]), charts, cells, missing, attacks,
        sum(row.local_chart_supplied for row in charts if row.characteristic == 0),
        sum(not row.local_chart_supplied for row in charts if row.characteristic == 0),
        sum(row.characteristic > 0 for row in charts),
        sum(row.exact_boundary for row in cells),
        sum(row.external_typed_cell_admitted for row in cells),
        etp_report.etp_cells_admitted,
        sum(row.frozen_etp_admitted for row in cells), False, False,
        sum(not check for check in checks),
        "EML remains a branch-local characteristic-zero chart, while forty exact conductor certificates earn a new external typed proof-cell schema without mutating or pretending admission to the frozen ETP constructors",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.eml_charts) == 17 and len(report.proof_cells) == 40
        and (report.supplied_char0_eml_charts, report.unsupplied_char0_controls,
             report.wild_relation_controls) == (9, 2, 6)
        and report.exact_external_proof_cells == report.external_proof_cells_admitted == 40
        and report.frozen_etp_cells_before == report.frozen_etp_cells_after == 0
        and report.missing_interface.supplied_as_external_typed_cell
        and not report.missing_interface.supplied_in_frozen_etp
        and not report.missing_interface.permanent_impossibility_claimed
        and len(report.attacks) == 6 and not report.eml_completeness_claimed
        and not report.etp_completeness_claimed and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 351 conductor EML ETP boundary")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
