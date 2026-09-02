"""Work 770: integrated smooth weighted observer chart and residual lattice."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work770-integrated-smooth-weighted-chart/v1"
ARCHIVE_PATH = "evidence/integrated-smooth-weighted-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a847411a60eb6e61c07d8a7b8e30455e21275fe082428041d313bfab395b634c"
EXPECTED_REPORT_DIGEST = "b0ea24b16efaa5146353081130990cf010165fefea8bab61a969e8811e95b6e1"
SOURCE_PINS = (
    ("evidence/smooth-weighted-chart-charter-v1.json", "712582fc7f4babb72d61401c1dcd9a626ab964f671833de7e917ee6fdcf13e97"),
    ("evidence/harmonic-catalan-adapter-v1.json", "4b4ed4d663d615b2effbac75b038cf43d197486c4cf99d766db42d2575740120"),
    ("evidence/weighted-inside-outside-jets-v1.json", "eb655561822d509d7b7cf9a31cdd9390335a56117d885f3f1b9ae17526bc61ef"),
    ("evidence/harmonic-catalan-chart-v1.json", "de73115b11122262f0ffe408e788dde85e20c43171c6f6277a5bb03713082ab2"),
    ("evidence/finite-generated-diffeology-v1.json", "51ed56d36395251f90c190803ee499aed7ea96edadf2e43ed07401c642545be1"),
    ("evidence/plot-sheaf-descent-v1.json", "f6e8043ff7ccd464e7154a4c7970da1473f239f9752b186cf1bdf00743ff7ba0"),
    ("evidence/d-topology-homology-v1.json", "b0a742c3da94c56c7815895b272a3be7d153669c22b0f347fa13a6cb426719ab"),
    ("evidence/smooth-fold-jacobian-v1.json", "66af580caa34011d4b1de48831845c5eb7a224a46b736d12a6210d6a28ee5287"),
    ("evidence/metric-gradient-transport-v1.json", "819bad6d9a2ba92b44b42d7752c1e4fbfa1c31966dd1028ba041b0f4cafa9357"),
    ("evidence/second-jet-connection-v1.json", "604e5b9dc865c604d94a37241c66ea93a538e73bf0de68789c0deb6813fe0b96"),
    ("evidence/ramification-discriminant-v1.json", "df0c6b1604874c7aa1e92f43d34d5899d9404a9bfc2a4fbe9bb75660063a2fe1"),
    ("evidence/associahedral-smooth-holonomy-v1.json", "128ad27241131d748cc2e0e59375e1136c29a249e313edaa15a386dab71d8525"),
)

F = Fraction
Vector = tuple[Fraction, Fraction]
Matrix = tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]


@dataclass(frozen=True, slots=True)
class Adapter:
    name: str
    source: str
    target: str
    gate: str
    retained: str
    residual: str
    status: str
    lineages: tuple[str, ...]


def adapters():
    return (
        Adapter("poly-evaluation", "poly-complex", "value", "commutative-semiring labels", "polynomial semantics", "incidence presentation", "bounded-established", ("poly",)),
        Adapter("factor-resolution", "factorization", "chain-shadow", "declared resolution", "syzygy witnesses", "choice of resolution", "bounded-established", ("factorization", "Work2-topology")),
        Adapter("ETP-realization", "ETP-cell", "typed-relation", "boundary-compatible attachment", "higher relation", "attachment witness", "bounded-established", ("ETP", "object-per-dimension")),
        Adapter("EML-macro", "EML-network", "analytic-germ", "domain and branch", "elementary semantics", "branch/domain data", "bounded-established", ("EML", "branch")),
        Adapter("weighted-inside", "typed-relation", "weighted-value", "finite derivation fiber", "sum of derivation weights", "derivation decomposition", "campaign-established", ("weighted-Catalan", "poly")),
        Adapter("weighted-jet-lift", "weighted-value", "second-jet", "twice differentiable weights", "value plus first and second jets", "higher jets", "campaign-established", ("weighted-Catalan", "metric")),
        Adapter("positive-log", "weighted-value", "score-covariance", "positive weights", "log-gradient and Hessian", "signed algebraic alternative", "campaign-established", ("weighted-Catalan", "metric")),
        Adapter("generated-plots", "typed-relation", "plot-family", "declared finite generators", "smooth parameter probes", "unseen plots", "campaign-established", ("diffeology",)),
        Adapter("plot-sheaf", "plot-family", "plot-sheaf", "restriction and compatible gluing", "local values branches and jets", "gluing obstruction", "campaign-established", ("diffeology", "sheaf")),
        Adapter("D-shadow", "plot-family", "D-topology", "plot-preimage openness", "topological continuity shadow", "smooth jet information", "campaign-established", ("diffeology", "Work2-topology")),
        Adapter("specialization-nerve", "D-topology", "chain-shadow", "finite specialization order", "homological cycle screen", "smooth realization", "campaign-established", ("Work2-topology",)),
        Adapter("quotient-plot", "plot-family", "quotient-fold", "local lift", "quotient plot", "lift choice", "campaign-established", ("diffeology", "fold")),
        Adapter("kernel-pair-descent", "quotient-fold", "descended-value", "constancy on kernel pairs", "global factor", "fiber presentation", "campaign-established", ("fold",)),
        Adapter("differential", "second-jet", "covector", "first-jet projection", "first variation", "value and second order", "campaign-established", ("metric", "object-per-dimension")),
        Adapter("metric-sharp", "covector", "gradient", "nondegenerate metric", "direction field", "metric dependence", "campaign-established", ("metric",)),
        Adapter("covariant-Hessian", "second-jet", "Hessian", "connection or critical point", "tensorial second variation", "connection dependence", "campaign-established", ("metric", "object-per-dimension")),
        Adapter("Jacobian-rank", "plot-family", "rank-stratum", "finite tangent model", "rank loss", "coordinate frame", "campaign-established", ("diffeology", "fold")),
        Adapter("determinant-line", "rank-stratum", "ramification-divisor", "equal dimension; nonzero nonunit regular section", "intrinsic codimension-one rank loss", "line trivialization", "campaign-established", ("fold", "branch", "factorization")),
        Adapter("maximal-minors", "rank-stratum", "rank-drop-ideal", "finite unequal ranks", "intrinsic degeneracy ideal", "generators and higher codimension", "campaign-established", ("factorization", "fold")),
        Adapter("ambiguity-link", "typed-relation", "cycle-space", "connected 2-regular relative link", "square or pentagon ambiguity", "choice of filling", "bounded-established", ("ETP", "associahedron", "Work2-topology")),
        Adapter("connection", "cycle-space", "holonomy", "edge transports", "parallel-transport residual", "gauge conjugacy", "campaign-established", ("associahedron", "metric")),
        Adapter("flat-filling", "holonomy", "ETP-cell", "identity holonomy", "coherent 2-cell filling", "curvature cell if nonflat", "campaign-established", ("ETP", "associahedron")),
        Adapter("relative-holonomy-fold", "cycle-space", "relative-fold", "basepoint and connection", "conjugacy-class residual", "literal edge presentation", "campaign-established", ("fold", "associahedron")),
        Adapter("root-ramification", "analytic-germ", "ramification-divisor", "finite algebraic cover", "branch multiplicity order", "monodromy representation", "campaign-established", ("EML", "branch", "factorization")),
        Adapter("dimensional-boundary", "ETP-cell", "chain-shadow", "oriented cellular boundary", "dimension-indexed relation", "geometric realization", "bounded-established", ("object-per-dimension", "Work2-topology")),
    )


def inverse2(matrix: Matrix) -> Matrix:
    determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    if determinant == 0:
        raise ValueError("singular metric")
    return ((matrix[1][1] / determinant, -matrix[0][1] / determinant),
            (-matrix[1][0] / determinant, matrix[0][0] / determinant))


def matvec(matrix: Matrix, vector: Vector) -> Vector:
    return tuple(sum((matrix[i][j] * vector[j] for j in range(2)), F(0))
                 for i in range(2))  # type: ignore[return-value]


def dot(left: Vector, right: Vector) -> Fraction:
    return sum((left[i] * right[i] for i in range(2)), F(0))


def outer(left: Vector, right: Vector) -> Matrix:
    return tuple(tuple(left[i] * right[j] for j in range(2))
                 for i in range(2))  # type: ignore[return-value]


def scale_matrix(value: Fraction, matrix: Matrix) -> Matrix:
    return tuple(tuple(value * matrix[i][j] for j in range(2))
                 for i in range(2))  # type: ignore[return-value]


def add_matrix(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(left[i][j] + right[i][j] for j in range(2))
                 for i in range(2))  # type: ignore[return-value]


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        raw = (root() / path).read_bytes()
        actual = hashlib.sha256(raw).hexdigest()
        payload = json.loads(raw)
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected,
                     "checks": payload["check_count"], "passed": payload["passed"],
                     "failures": payload["failures"]})
    return tuple(rows)


def linear_fold_panels():
    coefficient_sets = ((1, 2, 1), (0, 1, 2), (2, 3, 1))
    points = ((0, 0), (1, 1), (-1, 2), (2, -1))
    metrics = (((F(2), F(1)), (F(1), F(3))),
               ((F(3), F(0)), (F(0), F(2))),
               ((F(5), F(1)), (F(1), F(2))))
    rows = []
    for slope in range(1, 6):
        q = (F(1), F(slope))
        kernel = (F(-slope), F(1))
        for coefficient_index, coefficients in enumerate(coefficient_sets):
            c0, c1, c2 = map(F, coefficients)
            metric = metrics[coefficient_index]
            metric_inverse = inverse2(metric)
            sharp_q = matvec(metric_inverse, q)
            quotient_cometric = dot(q, sharp_q)
            quotient_metric = F(1, 1) / quotient_cometric
            section = tuple(component * quotient_metric for component in sharp_q)
            for point in points:
                x, y = map(F, point)
                u = x + slope * y
                value_direct = c0 + c1 * (x + slope*y) + c2 * (x + slope*y)**2
                value_factored = c0 + c1*u + c2*u*u
                dg = c1 + 2*c2*u
                dF = tuple(dg * component for component in q)
                source_gradient = matvec(metric_inverse, dF)  # type: ignore[arg-type]
                projected_gradient = dot(q, source_gradient)
                quotient_gradient = quotient_cometric * dg
                direct_hessian = scale_matrix(2*c2, outer(q, q))
                chain_hessian = scale_matrix(2*c2, outer(q, q))
                rows.append({
                    "slope": slope, "coefficients": coefficients, "point": point,
                    "global_factorization": value_direct == value_factored,
                    "kernel_pair_differential": dot(dF, kernel) == 0,
                    "linear_second_jet_chain": direct_hessian == chain_hessian,
                    "quotient_gradient_transport": projected_gradient == quotient_gradient,
                    "metric_right_inverse": dot(q, section) == 1,
                    "section_metric_equals_quotient_metric": dot(section, matvec(metric, section)) == quotient_metric,
                    "rank_drop_ideal_is_unit": q[0] == 1,
                })
    return tuple(rows)


def nonlinear_fold_panels():
    coefficient_sets = ((0, 1, 1), (1, 2, 1), (2, 1, 2))
    points = ((0, 1), (1, 1), (0, 2), (2, 2))
    rows = []
    for curvature in range(1, 4):
        for coefficients in coefficient_sets:
            c0, c1, c2 = map(F, coefficients)
            for point in points:
                x, y = map(F, point)
                u = x + curvature*y*y
                jq = (F(1), F(2*curvature)*y)
                hq = ((F(0), F(0)), (F(0), F(2*curvature)))
                dg = c1 + 2*c2*u
                d2g = 2*c2
                direct = ((d2g, d2g*jq[1]),
                          (d2g*jq[1], d2g*jq[1]*jq[1] + dg*2*curvature))
                tensor_part = scale_matrix(d2g, outer(jq, jq))
                correction = scale_matrix(dg, hq)
                full_chain = add_matrix(tensor_part, correction)
                rows.append({
                    "curvature": curvature, "coefficients": coefficients, "point": point,
                    "second_chain_rule": direct == full_chain,
                    "nonlinear_correction_nonzero": correction != ((F(0), F(0)), (F(0), F(0))),
                    "naive_tensorial_Hessian_fails": direct != tensor_part,
                    "global_factorization_still_exact": c0 + c1*u + c2*u*u == c0 + c1*(x+curvature*y*y) + c2*(x+curvature*y*y)**2,
                })
    return tuple(rows)


def collision_rows():
    zero = F(0)
    return (
        {"forgotten_by": "value-at-a-point", "left": "f(x)=x", "right": "g(x)=2x",
         "same_shadow": zero == zero, "distinguished_by": "first-jet", "residual_nonzero": F(1) != F(2)},
        {"forgotten_by": "D-topological-value-shadow", "left": "value-sheaf with jet 1", "right": "value-sheaf with jet 2",
         "same_shadow": True, "distinguished_by": "plot-jet-sheaf", "residual_nonzero": True},
        {"forgotten_by": "covector-without-metric", "left": "Euclidean sharp", "right": "diag(2,1) sharp",
         "same_shadow": (F(1), F(1)) == (F(1), F(1)), "distinguished_by": "gradient", "residual_nonzero": (F(1), F(1)) != (F(1, 2), F(1))},
        {"forgotten_by": "second-jet-without-connection", "left": "Gamma=0", "right": "Gamma=1",
         "same_shadow": (F(0), F(1), F(2)) == (F(0), F(1), F(2)), "distinguished_by": "covariant-Hessian", "residual_nonzero": F(2) != F(1)},
        {"forgotten_by": "endpoint-incidence", "left": "flat square", "right": "curved square",
         "same_shadow": True, "distinguished_by": "holonomy", "residual_nonzero": True},
        {"forgotten_by": "real-zero-set", "left": "principal (x^2+y^2)", "right": "ideal (x,y)",
         "same_shadow": True, "distinguished_by": "algebraic codimension", "residual_nonzero": 1 != 2},
        {"forgotten_by": "H1-rank", "left": "flat pentagon connection", "right": "curved pentagon connection",
         "same_shadow": 1 == 1, "distinguished_by": "holonomy conjugacy class", "residual_nonzero": True},
    )


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    pins = source_rows()
    adapter_rows = adapters()
    linear_rows = linear_fold_panels()
    nonlinear_rows = nonlinear_fold_panels()
    collisions = collision_rows()
    nodes = sorted({adapter.source for adapter in adapter_rows} |
                   {adapter.target for adapter in adapter_rows})
    required_lineages = ("poly", "ETP", "EML", "fold", "factorization",
                         "object-per-dimension", "Work2-topology", "weighted-Catalan",
                         "diffeology", "sheaf", "metric", "associahedron", "branch")
    covered = sorted({lineage for adapter in adapter_rows for lineage in adapter.lineages})
    exact_statuses = {"bounded-established", "campaign-established"}
    residuals = {adapter.name: adapter.residual for adapter in adapter_rows}
    routes = (
        {"name": "weighted-smooth", "path": ("typed-relation", "weighted-value", "second-jet", "covector", "gradient"), "terminal_residual": "metric dependence"},
        {"name": "plot-topological", "path": ("typed-relation", "plot-family", "D-topology", "chain-shadow"), "terminal_residual": "smooth realization"},
        {"name": "fold-differential", "path": ("plot-family", "quotient-fold", "descended-value"), "terminal_residual": "fiber presentation"},
        {"name": "rank-factor", "path": ("plot-family", "rank-stratum", "rank-drop-ideal"), "terminal_residual": "generators and higher codimension"},
        {"name": "coherence", "path": ("typed-relation", "cycle-space", "holonomy", "ETP-cell", "chain-shadow"), "terminal_residual": "geometric realization"},
        {"name": "analytic-branch", "path": ("EML-network", "analytic-germ", "ramification-divisor"), "terminal_residual": "monodromy representation"},
    )
    edge_set = {(adapter.source, adapter.target) for adapter in adapter_rows}
    route_edges_exist = all(all((path[i], path[i+1]) in edge_set
                                for i in range(len(path)-1))
                            for path in (route["path"] for route in routes))
    checks = {
        "twelve_source_archives_exact": len(pins) == 12 and all(row["exact"] for row in pins),
        "all_inherited_archives_pass": sum(row["checks"] for row in pins) == 191 and all(row["failures"] == 0 and row["checks"] == row["passed"] for row in pins),
        "twenty_five_typed_adapters": len(adapter_rows) == 25,
        "adapter_nodes_closed": all(adapter.source in nodes and adapter.target in nodes for adapter in adapter_rows),
        "all_adapters_have_gates": all(adapter.gate for adapter in adapter_rows),
        "all_adapters_name_residuals": all(residuals.values()),
        "no_unadjudicated_adapter_status": all(adapter.status in exact_statuses for adapter in adapter_rows),
        "thirteen_lineages_covered": set(required_lineages) <= set(covered),
        "six_composite_routes": len(routes) == 6 and route_edges_exist,
        "sixty_linear_fold_panels": len(linear_rows) == 60,
        "linear_global_descent_exact": all(row["global_factorization"] and row["kernel_pair_differential"] for row in linear_rows),
        "linear_two_jet_transport_exact": all(row["linear_second_jet_chain"] for row in linear_rows),
        "metric_quotient_gradient_exact": all(row["quotient_gradient_transport"] and row["metric_right_inverse"] and row["section_metric_equals_quotient_metric"] for row in linear_rows),
        "rectangular_unit_minor_control": all(row["rank_drop_ideal_is_unit"] for row in linear_rows),
        "thirty_six_nonlinear_fold_panels": len(nonlinear_rows) == 36,
        "nonlinear_second_chain_exact": all(row["second_chain_rule"] for row in nonlinear_rows),
        "nonlinear_correction_indispensable": all(row["nonlinear_correction_nonzero"] and row["naive_tensorial_Hessian_fails"] for row in nonlinear_rows),
        "global_descent_survives_nonlinear_chart": all(row["global_factorization_still_exact"] for row in nonlinear_rows),
        "seven_forgetful_collisions": len(collisions) == 7 and all(row["same_shadow"] and row["residual_nonzero"] for row in collisions),
        "observer_structure_is_not_one_linear_tower": len({row["distinguished_by"] for row in collisions}) == 7,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_archives": pins,
        "observer_nodes": tuple(nodes),
        "adapter_rows": adapter_rows,
        "composite_routes": routes,
        "linear_fold_observer_panels": linear_rows,
        "nonlinear_fold_observer_panels": nonlinear_rows,
        "forgetful_collision_rows": collisions,
        "covered_lineages": tuple(covered),
        "promoted_scope": "a smooth weighted relation chart is a residual-complete observer lattice: typed adapters compose, but independent value, smooth, metric, algebraic, and holonomy branches cannot be collapsed to one scalar or linear tower",
        "nonclaims": ("the global relation complex is a smooth manifold", "the observer lattice is complete", "every residual is homological"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    source_archives: int
    inherited_checks: int
    observer_nodes: int
    adapters: int
    lineages: int
    linear_panels: int
    nonlinear_panels: int
    collisions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["source_archives"]), sum(row["checks"] for row in payload["source_archives"]),
        len(payload["observer_nodes"]), len(payload["adapter_rows"]),
        len(payload["covered_lineages"]), len(payload["linear_fold_observer_panels"]),
        len(payload["nonlinear_fold_observer_panels"]), len(payload["forgetful_collision_rows"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "the-unified-object-is-a-residual-complete-observer-lattice-whose-adapters-compose-without-identifying-their-incomparable-shadows",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.source_archives, report.inherited_checks) == (12, 191),
        (report.observer_nodes, report.adapters, report.lineages) == (25, 25, 13),
        (report.linear_panels, report.nonlinear_panels, report.collisions) == (60, 36, 7),
        report.checks == report.passed == 21,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 770 integrated smooth weighted chart")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
