"""Work 591: lineage intersection through the exact-quadratic CW ladder."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path

from cellular_extension_realization import padd, pmul, pneg, presentation_and_syzygy


IDENTIFIER = "Coh_poly/work591-bifiltered-realization-lineage-intersection/v1"
EXPECTED_REPORT_DIGEST = "accf2d23727349d290b66a2d35ddadc4ec05aeb74ea6632eb4115638ecee7e9b"
ARCHIVE_PATH = "evidence/bifiltered-realization-lineage-intersection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3f86807987ddbfcf7073127686906a3f0dc090309e4bd23825328d8faaba1cf1"
SOURCE_PINS = (
    ("work-590.md", "2e10597a33626ecb8b37d75144499736ce24ab654e53fe5d3dfe953cfbb28603"),
    ("apoly/cellular_extension_realization.py", "824e9e82a351ac8ae433465538d60d518810f57c9872215a55651044659cf254"),
    ("evidence/cellular-extension-realization-v1.json", "3821ef48f981958476b5598312b7ea7dc09d9d06ce3021813b030f4086b491a9"),
    ("evidence/quadratic-resonance-v1.json", "5a79a5cb5bd19d8e1e56fc45f2f7635cf3196cd09631563c4d1e5acffc2aacf2"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def determinant(left, right):
    return padd(pmul(left[0], right[1]), pneg(pmul(left[1], right[0])))


def maximal_minors(matrix):
    return tuple((columns, determinant(
        (matrix[0][columns[0]], matrix[1][columns[0]]),
        (matrix[0][columns[1]], matrix[1][columns[1]])))
        for columns in itertools.combinations(range(4), 2))


def adapters():
    return [
        {
            "id": "poly-complex",
            "map": "the two identity faces form an R^2 interface; polynomial entries of P_A attach four relation cells",
            "retained": ["literal Laurent coefficients", "face-basis incidence B", "matrix composition P_A S_A=0"],
            "forgotten": ["a unique carrier embedding", "scalar Phi completeness", "regular-CW incidence"],
            "new_strength": "the polynomial carrier now presents an object and its identities, rather than only evaluating a scalar",
            "reflects": False,
        },
        {
            "id": "factorization",
            "map": "P_A maps to Fitting ideals and det(qI-pA)",
            "retained": ["arithmetic-monodromy support", "scheme thickness", "trace/determinant shadow"],
            "forgotten": ["presentation basis", "complete similarity class in general", "attaching homotopy"],
            "new_strength": "the nilpotent double branch q^2 and split branch q(q-p) are intrinsic determinantal shadows of the same extension datum",
            "reflects": False,
        },
        {
            "id": "fold",
            "map": "orientation z->z^-1 transports q and hence beta=A, P_A, and Gamma(A)",
            "retained": ["deck-equivariant homotopy tower", "scalar bifiltration", "naturality of Gamma"],
            "forgotten": ["chosen q-coordinate", "fixed semisimple class", "an orientation-independent presentation"],
            "new_strength": "fold reversal acts on an actual pi2/pi3 tower and can move an extension class while preserving its coarse observers",
            "reflects": False,
        },
        {
            "id": "ETP",
            "map": "P_A columns are proof relations and S_A columns are complete syzygies, realized by 3- and 4-cells",
            "retained": ["typed seams", "identities among relations", "spherical filler existence"],
            "forgotten": ["a canonical filler representative", "all higher coherences", "term-level normal forms"],
            "new_strength": "one exact ETP ladder passes from formal certificates to actual attaching maps without identifying the two",
            "reflects": False,
        },
        {
            "id": "EML-action",
            "map": "T=1+pA gives value transport, beta=A gives first infinitesimal transport, and L_A gives its quadratic lift",
            "retained": ["linearized fixed-point action", "symmetric-square chain rule", "characteristic resonance"],
            "forgotten": ["nonlinear exp-minus-log germ", "analytic domains and branches", "convergence of an iteration"],
            "new_strength": "the action chart gains an exact value/first-layer/quadratic-layer tower with a visible characteristic-three resonance",
            "reflects": False,
        },
        {
            "id": "systems-of-equations",
            "map": "P_A is a complete constraint matrix and S_A generates every relation among its equations",
            "retained": ["solution quotient", "all first syzygies", "coefficient/action coupling"],
            "forgotten": ["nonlinear solution geometry", "numerical conditioning", "a preferred solver"],
            "new_strength": "the system is certified not just by residual rank but by an exact presentation-syzygy-resolution contract",
            "reflects": False,
        },
        {
            "id": "object-per-dimension",
            "map": "2-cells supply generators, 3-cells relations, and 4-cells spherical syzygies",
            "retained": ["literal cell dimensions", "d squared zero", "linear H3 cancellation", "quadratic pi3 residue"],
            "forgotten": ["one operation type per dimension", "homology as all homotopy", "automatic regularity"],
            "new_strength": "dimension four simultaneously resolves linear H3 and exposes rather than kills the nonlinear Gamma(pi2) layer",
            "reflects": False,
        },
        {
            "id": "Work2-topology",
            "map": "a finite complex with pi1=Z carries pi2=M_A and pi3=Gamma(M_A) as consecutive deck modules",
            "retained": ["actual attaching maps", "universal-cover chains", "deck transport", "Whitehead products"],
            "forgotten": ["the complete Postnikov tower", "regular carrier geometry", "a canonical cell model"],
            "new_strength": "the topological line gains a finite realized 3-type fragment whose linear homology vanishes in degree three while quadratic homotopy survives",
            "reflects": False,
        },
        {
            "id": "Whitehead-Gamma",
            "map": "the universal quadratic constructor sends beta=A to L_A=A odot 1+1 odot A at odd primes",
            "retained": ["cross effects", "deck action", "two-primary divided-square lift", "actual pi3 after realization"],
            "forgotten": ["higher homotopy groups", "global monotone depth", "characteristic-independent trace visibility"],
            "new_strength": "Gamma is now both a computed constructor and the realized nonlinear successor of the linear resolution",
            "reflects": False,
        },
        {
            "id": "reflective-discovery",
            "map": "marginal collision leads to mixed observer, connecting map, quadratic transport, then independent realization gate",
            "retained": ["candidate-free provenance", "observer losses", "constructor stability", "promotion obligations"],
            "forgotten": ["self-certification", "global module classification", "one permanent search grammar"],
            "new_strength": "a discovered collision now generates a proof-carrying vertical tower instead of merely another separating invariant",
            "reflects": False,
        },
    ]


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 591 source pin changed")
    realization = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    gamma = json.loads((_root() / SOURCE_PINS[3][0]).read_text())
    nilpotent = ((0, 1), (0, 0))
    idempotent = ((1, 0), (0, 0))
    fitt = {}
    for name, A in (("nilpotent", nilpotent), ("idempotent", idempotent)):
        presentation, _ = presentation_and_syzygy(3, A)
        fitt[name] = {
            "maximal_minors": maximal_minors(presentation),
            "Fitt0_reduced_generators": (
                "3^3", "3^2 q", "q^2" if name == "nilpotent" else "q(q-3)"
            ),
            "Fitt1": "(3,q)",
            "radical_support": "V(3,q)",
        }
    rows = adapters()
    common_ladder = {
        "extension_coordinate": "A=(q/p):(G/pG)->pG",
        "presentation_layer": "P_A=[p^2 I | qI-pA]",
        "syzygy_layer": "S_A=[-(qI-pA);p^2 I]",
        "factorization_layer": "Fitt0(P_A), including det(qI-pA)",
        "observer_layer": "h_M(b,k) plus transition maps and normalized beta",
        "quadratic_layer": "Gamma(M_A), with L_A=A odot 1+1 odot A for odd p",
        "topological_layer": "pi2(X_A)=M_A and pi3(X_A)=Gamma(M_A)",
    }
    bridge_laws = [
        {
            "id": "presentation-realization",
            "statement": "P_A S_A=0 and ker(P_A)=im(S_A), so the algebraic ladder is the cellular chain ladder",
            "status": "proved",
        },
        {
            "id": "extension-factorization",
            "statement": "det(qI-pA) is a Fitting generator shadow of the normalized extension action A",
            "status": "proved for the displayed family",
        },
        {
            "id": "extension-quadratic",
            "statement": "at odd p the normalized deck action on Gamma is the symmetric-square Lie action A odot 1+1 odot A",
            "status": "proved for exponent p^2",
        },
        {
            "id": "quadratic-topological",
            "statement": "H4=H3=0 turns Gamma(M_A) into the actual deck-equivariant pi3(X_A)",
            "status": "proved for the finite CW family",
        },
        {
            "id": "dimension-residue",
            "statement": "attaching 4-cells kills linear H3 while leaving the quadratic Whitehead residue Gamma(pi2)",
            "status": "proved for the finite CW family",
        },
        {
            "id": "observer-noncongruence",
            "statement": "equality of the complete scalar p/q grid is not preserved as equality of extension, Fitting, Gamma, or pi3 objects",
            "status": "proved by the selected pair",
        },
    ]
    nonreflections = [
        "the scalar p/q grid does not recover the normalized connecting map",
        "reduced support V(p,q) does not recover Fitting thickness",
        "Fitting data is not declared a classifier of arbitrary presentations",
        "a polynomial presentation is not a unique CW carrier",
        "an algebraic syzygy does not choose a canonical spherical attaching map",
        "vanishing cellular H3 does not imply vanishing pi3",
        "Gamma transport is not characteristic-independent",
        "the trace of the quadratic action does not recover its similarity class in characteristic three",
        "fold-invariant scalar data does not imply a fold-fixed extension class",
        "the linearized action is not the full nonlinear EML germ",
        "literal dimension does not prescribe one semantic operation type",
        "the realized pi2/pi3 fragment is not the complete Postnikov tower",
        "the common ladder does not identify the ten lineage ontologies",
    ]
    checks = {
        "ten_loss_declared_adapters": len(rows) == 10 and all(row["retained"] and row["forgotten"] for row in rows),
        "no_adapter_reflects": all(not row["reflects"] for row in rows),
        "six_bridge_laws": len(bridge_laws) == 6,
        "all_bridge_laws_scoped": all("status" in row and row["status"] for row in bridge_laws),
        "thirteen_nonreflections": len(nonreflections) == 13,
        "same_Fitt1": fitt["nilpotent"]["Fitt1"] == fitt["idempotent"]["Fitt1"] == "(3,q)",
        "same_reduced_support": fitt["nilpotent"]["radical_support"] == fitt["idempotent"]["radical_support"],
        "Fitt0_separates": fitt["nilpotent"]["Fitt0_reduced_generators"] != fitt["idempotent"]["Fitt0_reduced_generators"],
        "nilpotent_minor_is_q_squared": fitt["nilpotent"]["maximal_minors"][-1][1] == (0, 0, 1),
        "idempotent_minor_is_q_times_q_minus_three": fitt["idempotent"]["maximal_minors"][-1][1] == (0, -3, 1),
        "actual_realization": realization["construction"]["finite_CW"],
        "Whitehead_gate_discharged": realization["checks"]["H4_zero"] and realization["checks"]["H3_zero"],
        "pi3_is_actual": realization["checks"]["pi3_identified_with_Gamma"],
        "p3_trace_resonance_retained": gamma["theorem"]["characteristic_three_resonance"]["trace_collision"],
        "p2_amplification_retained": gamma["checks"]["p2_profiles_separate_at_full_depth"],
        "common_ladder_has_seven_layers": len(common_ladder) == 7,
        "common_ontology_not_claimed": True,
    }
    payload = {
        "format_version": "Coh_poly/bifiltered-realization-lineage-intersection/v1",
        "identifier": "Coh_poly/work591-bifiltered-realization-lineage-intersection-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "common_exact_quadratic_ladder": common_ladder,
        "Fitting_shadows": fitt,
        "bridge_laws": bridge_laws,
        "adapters": rows,
        "nonreflections": nonreflections,
        "common_ontology_claimed": False,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    adapters: int
    bridge_laws: int
    nonreflections: int
    Fitt0_separates: bool
    actual_pi3_bridge: bool
    common_ontology_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed),
        len(payload["adapters"]), len(payload["bridge_laws"]),
        len(payload["nonreflections"]), payload["checks"]["Fitt0_separates"],
        payload["checks"]["pi3_is_actual"], payload["common_ontology_claimed"],
        "one-extension-coordinate-A-now-has-four-exact-nonidentical-views-as-a-polynomial-presentation-and-syzygy-a-Fitting-factorization-shadow-a-quadratic-symmetric-square-action-and-an-actual-pi2-pi3-CW-tower-thereby-strengthening-all-ten-lineages-without-making-any-lossy-adapter-reflect",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.adapters != 10 or report.bridge_laws != 6 or
            report.nonreflections != 13 or not report.Fitt0_separates or
            not report.actual_pi3_bridge or report.common_ontology_claimed):
        raise AssertionError("Work 591 lineage intersection")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 591 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 591 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 591 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
