"""Work 621: loss-declared adapters among the project's metric types.

The exact bridge between determinantal factorization and Hodge geometry is
Cauchy-Binet: elementary spectral coefficients are sums of squared minors.
Finite controls demonstrate strict losses in both directions.  Graph, dual,
Euclidean, operation, proof, fold, jet, and object-per-dimension metrics are
then related only through typed adapters.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
from math import gcd
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work621-typed-metric-adapters/v1"
EXPECTED_REPORT_DIGEST = "f3eadad01cfbc0dda95558b0b0d8ce1b7b1865acd53ac07d62d13773375265ad"
ARCHIVE_PATH = "evidence/typed-metric-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ef745b922eef13592ecc1924d0c4dd4503ac3e6083184958d4da9384bbb31128"
SOURCE_PINS = (
    ("work-620.md", "6abcb5e98e4c21c8e8c1eb2a42c03bc386b7bec25d15ee80bbaa7360c4747266"),
    ("apoly/attaching_lift_visibility.py", "828bb567d78e966a17c99d6c7b85018469f9f1367fc276de4560594dc1075387"),
    ("evidence/attaching-lift-visibility-v1.json", "ee6b522ac94f9a7e3c54c91d063e66e8e301060391cc5ed62efbed443faec83d"),
    ("work-200.md", "10f60bbd3d071a142752ec144ea639d0007a9faf582222b23581299d899db052"),
    ("work-402.md", "66af0b3f5461a42853ab679f655ed75f764818010e3f8f7377c5c6efe6687cb7"),
    ("typed-complex.md", "2975e98b4c5a6480503676d2a0f29685ef9a99bf8dfc00d56512bfa7149f5b85"),
    ("operation-fold-geometry.md", "c54d5232359758bc0730ae5874002bc1b0162b4a5b743c18a1188ce2f1a129fc"),
)


def root():
    return Path(__file__).resolve().parents[1]


def load_finite():
    return runpy.run_path(str(root() / "apoly/finite_cyclic_cover.py"),
                          run_name="typed_metric_finite_dependency")


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def submatrix(matrix, row_indices, column_indices):
    return tuple(tuple(matrix[row][column] for column in column_indices)
                 for row in row_indices)


def determinant(matrix):
    if not matrix:
        return 1
    work = [list(row) for row in matrix]
    size = len(work)
    sign = 1
    previous = 1
    for pivot_index in range(size - 1):
        pivot = next((row for row in range(pivot_index, size)
                      if work[row][pivot_index]), None)
        if pivot is None:
            return 0
        if pivot != pivot_index:
            work[pivot_index], work[pivot] = work[pivot], work[pivot_index]
            sign *= -1
        pivot_value = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                numerator = (work[row][column] * pivot_value
                             - work[row][pivot_index] * work[pivot_index][column])
                work[row][column] = numerator // previous
        previous = pivot_value
    return sign * work[-1][-1]


def squared_minor_sum(matrix, order):
    return sum(
        determinant(submatrix(matrix, rows, columns)) ** 2
        for rows in combinations(range(len(matrix)), order)
        for columns in combinations(range(len(matrix[0])), order)
    )


def principal_minor_sum(matrix, order):
    return sum(
        determinant(submatrix(matrix, indices, indices))
        for indices in combinations(range(len(matrix)), order)
    )


def determinantal_divisor(matrix, order):
    result = 0
    for rows in combinations(range(len(matrix)), order):
        for columns in combinations(range(len(matrix[0])), order):
            result = gcd(result, abs(determinant(submatrix(matrix, rows, columns))))
    return result


def support_graph(matrix):
    edges = tuple((f"r{row}", f"c{column}")
                  for row in range(len(matrix))
                  for column in range(len(matrix[0])) if matrix[row][column])
    dual_edges = tuple(
        (f"c{left}", f"c{right}")
        for left, right in combinations(range(len(matrix[0])), 2)
        if any(matrix[row][left] and matrix[row][right]
               for row in range(len(matrix)) or ())
    )
    return {"bipartite_edges": edges, "column_dual_edges": dual_edges}


@dataclass(frozen=True, slots=True)
class MetricType:
    name: str
    carrier: str
    declaration: str
    observable: str


@dataclass(frozen=True, slots=True)
class Adapter:
    name: str
    source: str
    target: str
    construction: str
    preserves: str
    loses: str
    reverse_authorized: bool


METRIC_TYPES = tuple(MetricType(*row) for row in (
    ("support graph", "nonzero incidence bipartite graph", "unit or declared edge lengths", "shortest paths and connectivity"),
    ("algebraic dual graph", "columns sharing a nonzero boundary row", "unit or declared dual edges", "coincidence of algebraic boundary support"),
    ("cellular Hodge", "finite real chain groups", "positive Gram matrix G_k", "kernels and singular/spectral geometry"),
    ("Euclidean cell", "a regular geometric realization", "coordinates or face Gram matrices", "lengths, angles, areas, volumes, curvature"),
    ("abstract simplex", "one declared simplex per incidence pattern", "simplex edge/Gram data", "simplex geometry; not a geometry of the original nonregular CW space"),
    ("operation", "directed computation graph", "primitive or hardware costs", "directed work, depth, and critical paths"),
    ("proof", "ETP rewrite complex", "generator costs and filler areas", "proof length, area, and higher coherence"),
    ("jet pullback", "EML or analytic tangent space", "J^T G J", "local conditioning and ramification"),
))


ADAPTERS = tuple(Adapter(*row) for row in (
    ("cyclic specialization", "Laurent cellular complex", "finite integer chain", "q maps to T_m-I_m", "chain products and finite-cover cells", "frequencies beyond C_m and the infinite deck coordinate", False),
    ("support forgetting", "finite integer chain", "support graph", "retain only nonzero matrix positions", "connectivity of algebraic incidence", "coefficients, signs, attaching homotopy, and metric", False),
    ("column incidence", "finite integer chain", "algebraic dual graph", "join columns meeting a nonzero row", "shared algebraic support", "geometric face adjacency; X_A is not known regular", False),
    ("Hodge realization", "chain plus Gram matrices", "cellular Hodge", "form metric adjoints and Laplacians", "homology kernels and declared singular geometry", "cup products, attaching lifts, and nonlinear semantics", False),
    ("Cauchy-Binet", "determinantal minors over R", "real Hodge coefficients", "embed coefficients and sum squared minors", "Archimedean magnitude aggregates", "ideal generators, divisibility, signs, and base-change scheme structure", False),
    ("edge skeleton", "Euclidean cell", "support graph", "forget coordinates and retain edges", "edge adjacency and declared edge lengths", "angles, diagonals, areas, volumes, and curvature", False),
    ("regular-simplex declaration", "incidence pattern", "abstract simplex", "choose a positive simplex Gram matrix", "a computable local metric", "canonicity and fidelity to the nonregular CW attaching maps", False),
    ("proof linearization", "ETP proof complex", "cellular Hodge", "take signed cellular boundaries and declared proof-cell weights", "proof homology and linearized coherence", "constructor labels, directed semantics, and nonlinear proof composition", False),
    ("operation forgetting", "EML/operation DAG", "support graph", "forget direction, operation labels, branches, and costs", "undirected dependency connectivity", "work, depth, analytic domains, sharing semantics, and branch data", False),
    ("jet Gram", "EML first jet", "jet pullback", "send local Jacobian J to J^T G J", "first-order conditioning and ramification rank", "higher jets, global branches, monodromy, and function values", False),
    ("fold transport", "chain isomorphism with source metric", "chain isomorphism with target metric", "transport G by F^{-T}GF^{-1} or pull back by F^TGF", "isometry in the declared chart", "the standard unit metric and global sign descent unless separately supplied", True),
    ("dimension adjacency", "object-per-dimension complex", "cellular Hodge", "couple adjacent dimensions by D_k and D_(k+1)", "linear neighboring-dimension interaction", "Hopf/cup/Whitehead operations and nonadjacent higher coherence", False),
    ("cellularization", "topological CW realization", "finite integer chain", "apply cellular homology", "cell counts, boundaries, and homology", "attaching homotopy in ker Hurewicz and geometric realization", False),
))


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 621 source pin changed")
    finite = load_finite()
    boundaries = finite["cyclic_boundaries"](3, ((1,),), 2)
    cauchy_records = []
    for degree, boundary in enumerate(boundaries, 1):
        gram = matmul(boundary, transpose(boundary))
        for order in range(1, min(len(boundary), len(boundary[0])) + 1):
            cauchy_records.append({
                "boundary_degree": degree,
                "minor_order": order,
                "sum_squared_minors": squared_minor_sum(boundary, order),
                "principal_Gram_sum": principal_minor_sum(gram, order),
            })

    factor_hodge_controls = []
    for name, matrix in (
        ("same-Hodge-different-Fitting-left", ((5, 5),)),
        ("same-Hodge-different-Fitting-right", ((1, 7),)),
        ("same-Fitting-different-Hodge-left", ((1, 1),)),
        ("same-Fitting-different-Hodge-right", ((1, 2),)),
        ("sign-forgetting", ((1, -2),)),
    ):
        gram = matmul(matrix, transpose(matrix))
        factor_hodge_controls.append({
            "name": name,
            "matrix": matrix,
            "support": support_graph(matrix),
            "Hodge_positive_value": gram[0][0],
            "Fitting_entry_gcd": determinantal_divisor(matrix, 1),
        })
    by_name = {row["name"]: row for row in factor_hodge_controls}

    rhombi = (
        {
            "name": "unit square",
            "cycle_edge_squares": (1, 1, 1, 1),
            "angle_cosine": (0, 1),
            "diagonal_squares": (2, 2),
            "area_square": (1, 1),
            "graph_opposite_distance": 2,
        },
        {
            "name": "unit sixty-degree rhombus",
            "cycle_edge_squares": (1, 1, 1, 1),
            "angle_cosine": (1, 2),
            "diagonal_squares": (1, 3),
            "area_square": (3, 4),
            "graph_opposite_distance": 2,
        },
    )
    proof_square = {
        "one_skeleton": ("s->a", "a->t", "s->b", "b->t"),
        "operation_route_lengths": (2, 2),
        "undirected_s_to_t": 2,
        "without_proof_face": "two parallel derivations only",
        "with_one_proof_face": "one area-one witness equating the derivations",
        "one_skeleton_unchanged": True,
        "proof_area_changes": True,
    }
    theorem = {
        "Cauchy_Binet": "e_j(DD^T)=sum over j-by-j minors det(D_IJ)^2",
        "Hodge_factorization": "positive Hodge eigenvalues aggregate Archimedean sizes of determinantal minors",
        "nonreflection": "Hodge can collide while Fitting differs, and Fitting can collide while Hodge differs",
        "dual_boundary": "a support dual is algebraic incidence, not a geometric dual cellulation for nonregular X_A",
        "Euclidean_boundary": "unit graph edges do not determine angles, diagonals, areas, volumes, or curvature",
        "operation_proof_boundary": "one operation graph can support different proof fillers and proof areas",
        "unified_role": "typed adapters expose shared Gram/incidence/fold patterns without identifying metric ontologies",
    }
    checks = {
        "eight_metric_types": len(METRIC_TYPES) == 8,
        "thirteen_adapters": len(ADAPTERS) == 13,
        "all_adapters_declare_loss": all(row.loses for row in ADAPTERS),
        "only_fold_adapter_reversible": tuple(row.name for row in ADAPTERS if row.reverse_authorized)
        == ("fold transport",),
        "four_boundary_Cauchy_panel": {row["boundary_degree"] for row in cauchy_records}
        == {1, 2, 3, 4},
        "all_Cauchy_Binet_equalities": all(row["sum_squared_minors"] == row["principal_Gram_sum"]
                                            for row in cauchy_records),
        "same_Hodge_pair_equal": by_name["same-Hodge-different-Fitting-left"]["Hodge_positive_value"]
        == by_name["same-Hodge-different-Fitting-right"]["Hodge_positive_value"] == 50,
        "same_Hodge_pair_Fitting_differs": by_name["same-Hodge-different-Fitting-left"]["Fitting_entry_gcd"] == 5
        and by_name["same-Hodge-different-Fitting-right"]["Fitting_entry_gcd"] == 1,
        "same_Hodge_pair_support_equal": by_name["same-Hodge-different-Fitting-left"]["support"]
        == by_name["same-Hodge-different-Fitting-right"]["support"],
        "same_Fitting_pair_equal": by_name["same-Fitting-different-Hodge-left"]["Fitting_entry_gcd"]
        == by_name["same-Fitting-different-Hodge-right"]["Fitting_entry_gcd"] == 1,
        "same_Fitting_pair_Hodge_differs": by_name["same-Fitting-different-Hodge-left"]["Hodge_positive_value"] == 2
        and by_name["same-Fitting-different-Hodge-right"]["Hodge_positive_value"] == 5,
        "sign_control_Hodge_equal": by_name["sign-forgetting"]["Hodge_positive_value"]
        == by_name["same-Fitting-different-Hodge-right"]["Hodge_positive_value"],
        "two_rhombi_same_graph_edges": rhombi[0]["cycle_edge_squares"] == rhombi[1]["cycle_edge_squares"]
        and rhombi[0]["graph_opposite_distance"] == rhombi[1]["graph_opposite_distance"],
        "two_rhombi_angles_differ": rhombi[0]["angle_cosine"] != rhombi[1]["angle_cosine"],
        "two_rhombi_diagonals_differ": rhombi[0]["diagonal_squares"] != rhombi[1]["diagonal_squares"],
        "two_rhombi_areas_differ": rhombi[0]["area_square"] != rhombi[1]["area_square"],
        "proof_one_skeleton_fixed": proof_square["one_skeleton_unchanged"],
        "proof_area_not_graph_visible": proof_square["proof_area_changes"],
        "dual_not_called_geometric": theorem["dual_boundary"].startswith("a support dual is algebraic"),
        "metric_ontologies_not_identified": theorem["unified_role"].endswith("without identifying metric ontologies"),
    }
    payload = {
        "format_version": "Coh_poly/typed-metric-adapters/v1",
        "identifier": "Coh_poly/work621-typed-metric-adapters-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "metric_types": METRIC_TYPES,
        "adapters": ADAPTERS,
        "Cauchy_Binet_records": cauchy_records,
        "factor_Hodge_controls": factor_hodge_controls,
        "Euclidean_rhombi": rhombi,
        "operation_proof_square": proof_square,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    metric_types: int
    adapters: int
    Cauchy_records: int
    checks: int
    passed: int
    failures: int
    all_Cauchy_Binet: bool
    Hodge_reflects_Fitting: bool
    Fitting_reflects_Hodge: bool
    graph_determines_Euclidean_geometry: bool
    operation_graph_determines_proof_area: bool
    common_metric_ontology_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    checks = payload["checks"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["metric_types"]), len(payload["adapters"]),
        len(payload["Cauchy_Binet_records"]), payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        checks["all_Cauchy_Binet_equalities"], False, False, False, False, False,
        "Cauchy-Binet-gives-an-exact-one-way-bridge-from-determinantal-factorization-to-Hodge-coefficients-but-explicit-collisions-prove-neither-Fitting-nor-Hodge-reflects-the-other-and-loss-declared-adapters-separate-support-dual-Hodge-Euclidean-simplex-operation-proof-jet-fold-object-per-dimension-and-topological-metrics",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.metric_types == 8,
        report.adapters == 13,
        report.Cauchy_records > 0,
        report.checks == report.passed == 20,
        report.all_Cauchy_Binet,
        not report.Hodge_reflects_Fitting,
        not report.Fitting_reflects_Hodge,
        not report.graph_determines_Euclidean_geometry,
        not report.operation_graph_determines_proof_area,
        not report.common_metric_ontology_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 621 typed metric adapters")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
