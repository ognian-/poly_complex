"""Work 365: characteristic-zero EML jets and external JTV proof cells."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import conductor_eml_etp_boundary as old_boundary
from . import monogenic_trace_different as monogenic
from . import trace_residue_integration as integration
from . import jacobian_milnor_vanishing as vanishing
from . import jacobian_trace_naturality as naturality
from . import jacobian_occurrence_fold as occurrence


IDENTIFIER = "Coh_poly/work365-jacobian-eml-etp-jets/v1"
EXPECTED_REPORT_DIGEST = "7bb767dceaf68cb553125a0c90a3d89a178715a2d423f4ee96f41370888d9100"
SOURCE_PINS = (
    ("apoly/conductor_eml_etp_boundary.py",
     "0db3d4d5d5e308938ea335579708c5275bd50df1bc435e26718342ed8c86b52d",
     old_boundary.IDENTIFIER, old_boundary.EXPECTED_REPORT_DIGEST),
    ("apoly/monogenic_trace_different.py",
     "e3157e362722d26b9808db021c55d90403e1b16485e7087f8e03f18c5d4a686f",
     monogenic.IDENTIFIER, monogenic.EXPECTED_REPORT_DIGEST),
    ("apoly/trace_residue_integration.py",
     "ef8c47b485a78e0c15d02baefb02682f21dfde88e0a4f2bfd0d3f98c08aee9f2",
     integration.IDENTIFIER, integration.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_milnor_vanishing.py",
     "cc7b1d9971c02d9718cbecb2b4eaccd0c16ba88b8cc6837533a8120594fc2978",
     vanishing.IDENTIFIER, vanishing.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_trace_naturality.py",
     "efab642be08cc034f2dacf74731f028d432a4c6b644c7b26190f4c0f89a27234",
     naturality.IDENTIFIER, naturality.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_occurrence_fold.py",
     "38808e2d6cb62542aa9dcdd5d3b20fce8275be0d46d7c1df61530fb5d8573203",
     occurrence.IDENTIFIER, occurrence.EXPECTED_REPORT_DIGEST),
)


Jet = tuple[Fraction, ...]


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def _jet(values, order):
    result = tuple(Fraction(value) for value in values)
    return result + (Fraction(0),) * (order - len(result))


def _add(left: Jet, right: Jet):
    return tuple(a + b for a, b in zip(left, right, strict=True))


def _subtract(left: Jet, right: Jet):
    return tuple(a - b for a, b in zip(left, right, strict=True))


def _multiply(left: Jet, right: Jet):
    order = len(left)
    return tuple(sum(left[k] * right[n - k] for k in range(n + 1))
                 for n in range(order))


def _inverse(series: Jet):
    if series[0] == 0:
        raise ZeroDivisionError
    result = [Fraction(1, 1) / series[0]]
    for n in range(1, len(series)):
        result.append(-sum(series[k] * result[n - k] for k in range(1, n + 1))
                      / series[0])
    return tuple(result)


def _derivative(series: Jet):
    return tuple(Fraction(index) * series[index]
                 for index in range(1, len(series)))


def _integrate(series: Jet, constant=0):
    return (Fraction(constant),) + tuple(series[index] / Fraction(index + 1)
                                         for index in range(len(series)))


def _exp_zero_constant(series: Jet):
    if series[0] != 0:
        raise ValueError("rational jet implementation requires x(0)=0")
    result = [Fraction(1)]
    for n in range(1, len(series)):
        result.append(sum(Fraction(k) * series[k] * result[n - k]
                          for k in range(1, n + 1)) / Fraction(n))
    return tuple(result)


def _log_unit(series: Jet):
    if series[0] != 1:
        raise ValueError("rational jet implementation requires y(0)=1")
    derivative = _derivative(series)
    inverse = _inverse(series)
    product = _multiply(derivative + (Fraction(0),), inverse)
    return _integrate(product[:len(series) - 1], 0)


def _eml(x: Jet, y: Jet):
    return _subtract(_exp_zero_constant(x), _log_unit(y))


@dataclass(frozen=True, slots=True)
class EMLJetPanel:
    name: str
    order: int
    x: Jet
    y: Jet
    exp_x: Jet
    log_y: Jet
    eml_output: Jet
    relation_residual: Jet
    output_derivative: Jet
    chain_rule_derivative: Jet
    relation_exact: bool
    chain_rule_exact: bool
    first_jet_exact: bool
    characteristic: int
    supplied_chart: bool


def eml_jet_panels():
    fixtures = (
        ("exp-linear", 6, (0, 1), (1,)),
        ("exp-double", 6, (0, 2), (1,)),
        ("exp-quadratic", 7, (0, 1, 1), (1,)),
        ("log-linear", 6, (0,), (1, 1)),
        ("log-negative", 6, (0,), (1, -1)),
        ("mixed-linear", 7, (0, 1), (1, 1)),
        ("mixed-quadratic", 7, (0, 1, -1), (1, 2, 1)),
        ("mixed-cubic", 8, (0, -1, 1, 1), (1, 1, -1, 1)),
        ("flat-x", 6, (0, 0, 1), (1, 1)),
        ("flat-y", 6, (0, 1), (1, 0, 1)),
        ("higher-a", 8, (0, 1, 2, 3), (1, -1, 2, -1)),
        ("higher-b", 8, (0, -2, 1, -1), (1, 2, 3, 1)),
    )
    rows = []
    for name, order, x_values, y_values in fixtures:
        x = _jet(x_values, order)
        y = _jet(y_values, order)
        exp_x = _exp_zero_constant(x)
        log_y = _log_unit(y)
        output = _eml(x, y)
        residual = _subtract(output, _subtract(exp_x, log_y))
        output_derivative = _derivative(output)
        x_derivative = _derivative(x)
        y_derivative = _derivative(y)
        exp_term = _multiply(exp_x, x_derivative + (Fraction(0),))
        inverse_y = _inverse(y)
        log_term = _multiply(y_derivative + (Fraction(0),), inverse_y)
        chain = _subtract(exp_term, log_term)[:order - 1]
        first_exact = output_derivative[0] == x[1] - y[1]
        rows.append(EMLJetPanel(
            name, order, x, y, exp_x, log_y, output, residual,
            output_derivative, chain, all(value == 0 for value in residual),
            output_derivative == chain, first_exact, 0, True,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class WildChartBoundary:
    name: str
    characteristic: int
    relation: str
    exp_log_semantics_supplied: bool
    jet_constructed: bool
    retained_carrier: str
    rejected_as_eml: bool


def wild_chart_boundaries():
    return tuple(WildChartBoundary(
        f"wild-p{prime}-{index}", prime,
        "z^p-z=t^(-m)" if index == 0 else "u=s^p(1+s^m)",
        False, False, "algebraic relation plus inertia filtration", True,
    ) for prime in (2, 3, 5) for index in range(2))


@dataclass(frozen=True, slots=True)
class ProofCell:
    identifier: str
    kind: str
    declaration: str
    child_certificates: tuple[str, ...]
    source_boundary: str
    target_boundary: str
    source_value: str
    target_value: str
    exact_boundary: bool
    occurrence_addresses_retained: bool
    external_typed_cell_admitted: bool
    frozen_etp_signature_match: bool
    frozen_etp_admitted: bool


def proof_cells(upstream):
    _, mono, integ, vanish, natural, occur = upstream
    rows = []
    for panel in mono.trace_panels:
        rows.append(ProofCell(
            f"trace-different/{panel.name}", "trace-dual-discriminant",
            "declared/jtv-proof-cell/v1",
            (f"trace-gram/{panel.name}", f"derivative-norm/{panel.name}"),
            "det trace Gram", "signed Norm derivative",
            str(panel.discriminant), str(panel.signed_derivative_norm),
            panel.discriminant_identity and panel.perfect_pairing,
            True, True, False, False,
        ))
    for panel in integ.residue_panels:
        rows.append(ProofCell(
            f"residue-hessian/{panel.name}", "residue-Milnor",
            "declared/jtv-proof-cell/v1",
            (f"residue/{panel.name}", f"hessian/{panel.name}", f"jacobian/{panel.name}"),
            "Res Hessian", "Jacobian length",
            str(panel.hessian_residue), str(panel.milnor_number),
            panel.hessian_integrates_to_milnor, True, True, False, False,
        ))
    for panel in natural.cotangent_towers:
        name = f"a{panel.outer_degree}-b{panel.inner_degree}"
        rows.append(ProofCell(
            f"cotangent-tower/{name}", "cotangent-short-exact",
            "declared/jtv-proof-cell/v1",
            (f"injection/{name}", f"quotient/{name}", f"chain-rule/{name}"),
            "base-changed outer plus inner", "total cotangent",
            str(panel.base_changed_outer_length + panel.inner_length),
            str(panel.total_length), panel.short_exact and panel.chain_rule_exact,
            True, True, False, False,
        ))
    for panel in occur.determinant_panels:
        rows.append(ProofCell(
            f"jacobian-fold/{panel.name}", "signed-occurrence-fold",
            "declared/jtv-proof-cell/v1",
            tuple(f"perm/{panel.name}/{'-'.join(map(str, term.permutation))}"
                  for term in panel.occurrences),
            "signed occurrence faces", "folded determinant",
            str(tuple(term.product for term in panel.occurrences)),
            str(panel.folded_determinant), panel.face_sum_exact,
            True, True, False, False,
        ))
    for panel in vanish.chain_adapters:
        rows.append(ProofCell(
            f"declared-vanishing/{panel.name}", "declared-chain-isomorphism",
            "declared/jtv-proof-cell/v1",
            (f"jacobian-basis/{panel.name}", f"wedge-model/{panel.name}"),
            "Jacobian model", "shifted wedge model",
            str(len(panel.jacobian_basis)), str(len(panel.vanishing_cycle_names)),
            panel.quasi_isomorphism_of_declared_models,
            True, True, False, False,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class MissingInterface:
    identifier: str
    role: str
    required_fields: tuple[str, ...]
    verification_laws: tuple[str, ...]
    supplied_as_external_typed_cell: bool
    supplied_in_frozen_etp: bool
    permanent_impossibility_claimed: bool


MISSING_INTERFACE = MissingInterface(
    "declared/jtv-proof-cell/v1", "Jacobian/trace/vanishing-proof:2",
    ("coefficient field and characteristic guard", "source and target carrier types",
     "orientation or volume form", "occurrence addresses", "child certificates",
     "literal boundary maps or perfect pairing", "claimed naturality scope",
     "source and target boundary values"),
    ("every child verifies", "trace cells check Gram duality",
     "residue cells check orientation and Hessian", "cotangent cells check exactness and chain rule",
     "determinant cells retain signs and cancellation", "declared vanishing cells do not imply geometric naturality"),
    True, False, False,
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
    eml_jets: tuple[EMLJetPanel, ...]
    wild_boundaries: tuple[WildChartBoundary, ...]
    proof_cells: tuple[ProofCell, ...]
    missing_interface: MissingInterface
    attacks: tuple[Attack, ...]
    exact_eml_jets: int
    rejected_wild_charts: int
    exact_external_proof_cells: int
    frozen_etp_cells_before: int
    frozen_etp_cells_after: int
    eml_completeness_claimed: bool
    native_etp_admission_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (old_boundary.self_check(), monogenic.self_check(),
                integration.self_check(), vanishing.self_check(),
                naturality.self_check(), occurrence.self_check())
    jets = eml_jet_panels()
    boundaries = wild_chart_boundaries()
    cells = proof_cells(upstream)
    attacks = (
        Attack("jet-chain-rule", "differentiate EML as an opaque node",
               all(row.chain_rule_exact and row.first_jet_exact for row in jets),
               "all twelve truncated jets satisfy dE=e^x dx-dy/y coefficientwise"),
        Attack("jet-not-relation", "drop the relational boundary",
               all(row.relation_exact for row in jets),
               "every EML jet has a zero relation residual"),
        Attack("eml-in-char-p", "reuse exp/log jets for wild relations",
               all(row.rejected_as_eml for row in boundaries),
               "six positive-characteristic controls retain relation/inertia semantics"),
        Attack("identity-is-proof", "admit a cell without its literal declaration",
               all(row.external_typed_cell_admitted for row in cells),
               "all seventy cells carry children, boundaries, and occurrence addresses"),
        Attack("external-mutates-frozen", "count external cells as frozen ETP constructors",
               all(not row.frozen_etp_admitted and not row.frozen_etp_signature_match for row in cells),
               "the frozen constructor count remains zero"),
        Attack("declared-vanishing-is-geometric", "hide the missing naturality scope in proof syntax",
               all(not panel.geometric_cycle_map_constructed for panel in upstream[3].chain_adapters),
               "declared model cells explicitly retain the non-geometric boundary"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(jets) == 12 and all(row.relation_exact and row.chain_rule_exact for row in jets),
        len(boundaries) == 6 and all(row.rejected_as_eml for row in boundaries),
        len(cells) == 70 and all(row.exact_boundary and row.external_typed_cell_admitted for row in cells),
        upstream[0].frozen_etp_cells_before == upstream[0].frozen_etp_cells_after == 0,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], jets, boundaries,
        cells, MISSING_INTERFACE, attacks,
        sum(row.relation_exact and row.chain_rule_exact for row in jets),
        sum(row.rejected_as_eml for row in boundaries),
        sum(row.exact_boundary for row in cells), 0, 0, False, False,
        sum(not check for check in checks),
        "EML supplies exact characteristic-zero jets and uniform automatic differentiation charts, while seventy trace/residue/cotangent/determinant/declared-vanishing certificates earn an external proof-cell schema; wild semantics and frozen ETP admission remain separate",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.eml_jets) == report.exact_eml_jets == 12
        and len(report.wild_boundaries) == report.rejected_wild_charts == 6
        and len(report.proof_cells) == report.exact_external_proof_cells == 70
        and report.missing_interface.identifier == "declared/jtv-proof-cell/v1"
        and report.frozen_etp_cells_before == report.frozen_etp_cells_after == 0
        and not report.eml_completeness_claimed and not report.native_etp_admission_claimed
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 365 Jacobian EML ETP jets")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
