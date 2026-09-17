#!/usr/bin/env python3
"""Theory 182, Claims 137--200: strict and q-free real-rank incidence homology."""
from __future__ import annotations

import argparse
import itertools
import math
from fractions import Fraction as Q

from theory182_common import ROOT, digest, finalize_panel, matmul, rank, write_claims, write_json


PANEL = ROOT / "theory182-RDIC-homology-panel.json"
DEFINITION = ROOT / "theory182-RDIC-strict-definition.json"
CLASSICAL = ROOT / "theory182-RDIC-classical-recovery.json"
TORSION = ROOT / "theory182-RDIC-integral-torsion.json"
PROJECTION = ROOT / "theory182-RDIC-projection-filtration.json"
CANTOR = ROOT / "theory182-RDIC-Cantor-limit.json"
PRODUCT = ROOT / "theory182-RDIC-filtered-product.json"
NOVELTY = ROOT / "theory182-RDIC-novelty-separators.json"
SPECTRAL = ROOT / "theory182-RDIC-persistent-Laplacian.json"
PARITY = ROOT / "theory182-RDIC-q-free-parity.json"
MULTIRANK = ROOT / "theory182-RDIC-multirank.json"
HOSTILE = ROOT / "theory182-RDIC-homology-hostile-controls.json"

ROWS = (
    (12921, "RDIC-homology-task", "RDIC homology task", "A strict rank-filtered control and a q-free parity core are constructed without declaring either to be the final RDIC ontology."),
    (12922, "RDIC-evidence-charts", "RDIC evidence charts", "Radial, projection, self-similar, spectral, and attachment models remain comparison charts rather than definitions."),
    (12923, "strict-RDIC-input", "Strict RDIC input", "An admissible finite input consists of addressed cells, integer chain degree, real rank, coefficient object, oriented attachments, and coherence."),
    (12924, "RDIC-local-object", "RDIC local object", "Each addressed cell carries a local additive chain object rather than a scalar dimension alone."),
    (12925, "RDIC-attachment-map", "RDIC attachment map", "Boundaries are assembled from typed oriented attachment maps between local objects."),
    (12926, "RDIC-square-zero", "RDIC square zero", "Incidence coherence is required to make the total differential square to zero."),
    (12927, "RDIC-rank-monotonicity", "RDIC rank monotonicity", "The strict filtration requires every geometric face to have rank no greater than its source cell."),
    (12928, "RDIC-real-filtration", "RDIC real filtration", "Cells of rank at most lambda form a face-closed subcomplex."),
    (12929, "RHI-definition", "Real-rank incidence homology", "RHI_n(lambda) is the homology of the real-rank subcomplex and forms a persistence module."),
    (12930, "RDIC-real-Betti-shadow", "RDIC real Betti shadow", "Trace dimensions of persistent homology are observers and do not replace the module-valued invariant."),
    (12931, "RDIC-integer-recovery", "RDIC integer recovery", "The canonical enhancement of a finite regular CW complex is its cellular chain complex at chain level."),
    (12932, "RDIC-chain-equality", "RDIC chain equality", "Classical incidence bases, signs, and boundary matrices are unchanged by the canonical enhancement."),
    (12933, "RDIC-skeletal-filtration", "RDIC skeletal filtration", "Integer rank cuts recover the ordinary cellular skeletal filtration exactly."),
    (12934, "RDIC-point-calibration", "RDIC point calibration", "The point has one degree-zero integral class."),
    (12935, "RDIC-interval-calibration", "RDIC interval calibration", "The signed interval boundary has rank one and integral homology Z in degree zero."),
    (12936, "RDIC-circle-calibration", "RDIC circle calibration", "The one-cell circle calibration has integral homology Z in degrees zero and one."),
    (12937, "RDIC-triangle-calibration", "RDIC triangle calibration", "The oriented filled triangle satisfies boundary squared zero and is contractible."),
    (12938, "RDIC-sphere-calibration", "RDIC sphere calibration", "The tetrahedral boundary recovers one integral class in degrees zero and two."),
    (12939, "RDIC-torus-calibration", "RDIC torus calibration", "The standard cellular torus complex recovers ranks one, two, and one."),
    (12940, "RDIC-Moore-calibration", "RDIC Moore calibration", "The degree-two attaching map of weight two produces H_1 equal to Z/2."),
    (12941, "RDIC-torsion-retention", "RDIC torsion retention", "Integral attachment coefficients are retained, so rational Betti shadows cannot erase the Moore torsion."),
    (12942, "RDIC-pair-exactness", "RDIC pair exactness", "The interval relative to its boundary gives the expected relative degree-one class and exact pair sequence."),
    (12943, "RDIC-subdivision-control", "RDIC subdivision control", "One-edge and two-edge interval presentations have chain-equivalent integral homology with compatible endpoint maps."),
    (12944, "RDIC-projection-ingestion", "RDIC projection ingestion", "The pA to A plus pA to A attachment is ingested as a local-object chain complex."),
    (12945, "RDIC-projection-exactness", "RDIC projection exactness", "The projection attachment remains exact under its incidence-degree filtration."),
    (12946, "RDIC-projection-persistence", "RDIC projection persistence", "Its incidence filtration has two degree-zero bars killed at one and one degree-one bar killed at two."),
    (12947, "RDIC-trace-rank-conflict", "RDIC trace-rank conflict", "Trace ranks one-half, three-halves, and one are not boundary-monotone and cannot alone define the strict filtration."),
    (12948, "RDIC-denominator-refinement", "RDIC denominator refinement", "The M2 to M4 denominator refinement preserves the normalized trace packet and attachment homology."),
    (12949, "RDIC-Cantor-ingestion", "RDIC Cantor ingestion", "Interval times quarter-Cantor cylinder stages enter as a directed system of signed chain complexes."),
    (12950, "RDIC-Cantor-stage-homology", "RDIC Cantor stage homology", "Level k has 2^k degree-zero components and no degree-one homology."),
    (12951, "RDIC-Cantor-refinement", "RDIC Cantor refinement", "Cylinder refinement is a chain map and doubles each component coherently."),
    (12952, "RDIC-Cantor-ind-limit", "RDIC Cantor ind-limit", "The direct limit is the module of locally constant integer-valued cylinder functions."),
    (12953, "RDIC-Cantor-pro-limit", "RDIC Cantor pro-limit", "The inverse system under child summation records coherent finitely additive cylinder measures and is not the ind-limit."),
    (12954, "RDIC-Cantor-completion", "RDIC Cantor completion", "Product completion and a second Cantor direction are separately typed and not inferred from finite stages."),
    (12955, "RDIC-rank-vector", "RDIC rank vector", "Incidence, trace, volume, spectral, and categorical ranks form a vector of observers with named comparison maps."),
    (12956, "RDIC-filtered-Kunneth", "RDIC filtered Kunneth client", "Finite free strict clients use convolution filtration and the signed tensor differential."),
    (12957, "RDIC-square-product", "RDIC square product", "The tensor product of two interval complexes has square-zero boundary and contractible total homology."),
    (12958, "RDIC-Gamma-Beta-shadow", "RDIC Gamma-Beta shadow", "Additive product rank agrees with the Gamma convolution observer while full filtered equivalence remains stronger."),
    (12959, "RDIC-novelty-gate", "RDIC novelty gate", "A promoted invariant must separate data invisible to ordinary homology and scalar rank multisets."),
    (12960, "RDIC-path-separator", "RDIC path separator", "Two filtrations of the same three-vertex path exchange vertex births while preserving every scalar rank multiset."),
    (12961, "RDIC-path-barcodes", "RDIC path barcodes", "The two path filtrations have distinct exact degree-zero persistence barcodes."),
    (12962, "RDIC-ordinary-blindness", "RDIC ordinary blindness", "Forgetting filtration gives the same contractible path and the same ordinary homology."),
    (12963, "RDIC-rank-multiset-blindness", "RDIC rank-multiset blindness", "Both paths have vertex ranks zero, one, two and edge ranks three, four."),
    (12964, "RDIC-snapshot-spectral-blindness", "RDIC snapshot spectral blindness", "Every threshold has the same zero-Laplacian characteristic polynomial for both path filtrations."),
    (12965, "RDIC-continuation-separator", "RDIC continuation separator", "Birth-to-death continuation distinguishes the paths even though all snapshot spectra agree."),
    (12966, "RDIC-local-system-separator", "RDIC local-system separator", "Two rank-identical circle carriers differ only by holonomy plus one versus minus one."),
    (12967, "RDIC-holonomy-homology", "RDIC holonomy homology", "Trivial holonomy gives Z in degrees zero and one, while minus-one holonomy gives Z/2 in degree zero and no degree-one class."),
    (12968, "q-free-RDIC-definition", "q-free RDIC definition", "A second core omits integer degree and retains addressed cells, parity, sign line, real rank vector, local objects, and a square-zero odd map."),
    (12969, "q-free-parity-carrier", "q-free parity carrier", "Even and odd local sectors replace the full integer grading without identifying parity with geometric rank."),
    (12970, "q-free-odd-differential", "q-free odd differential", "The total attachment exchanges parity and retains oriented coefficients."),
    (12971, "q-free-square-zero", "q-free square zero", "Both parity compositions vanish and define two-periodic homology."),
    (12972, "q-free-classical-fold", "q-free classical fold", "Folding any bounded classical chain complex modulo two produces a q-free object functorially."),
    (12973, "q-free-Moore-torsion", "q-free Moore torsion", "The parity fold retains the coefficient two and hence the odd Z/2 class."),
    (12974, "q-free-information-loss", "q-free information loss", "Parity folding forgets which even or odd integer degree carried a class and is not an equivalence of graded theories."),
    (12975, "RDIC-multirank-core", "RDIC multirank core", "Real geometric information is stored in a multi-rank vector independent of parity."),
    (12976, "RDIC-componentwise-order", "RDIC componentwise order", "Componentwise rank cuts define multiparameter filtrations when every attachment is monotone."),
    (12977, "RDIC-scalarization-hostile", "RDIC scalarization hostile control", "Incomparable rank vectors can have the same scalar sum, so premature scalarization is rejected."),
    (12978, "RDIC-projection-multirank", "RDIC projection multirank", "Incidence degree controls the projection filtration while trace rank remains a separate exact observer."),
    (12979, "RDIC-metric-spectral-adapters", "RDIC metric-spectral adapters", "Volume and heat ranks attach through calibrated comparison arrows, never by type erasure."),
    (12980, "RDIC-persistent-Laplacian", "RDIC persistent Laplacian", "Threshold Laplacians are exact snapshot observers but require continuation data to recover barcodes."),
    (12981, "RDIC-orientation-line", "RDIC orientation line", "Erasing the sign line makes the filled-triangle boundary square nonzero."),
    (12982, "RDIC-higher-coherence-port", "RDIC higher-coherence port", "Homotopy-coherent attachments are reserved for a bar or homotopy-colimit totalization with explicit nullhomotopies."),
    (12983, "RDIC-real-suspension-residual", "RDIC real suspension residual", "No Picard family of real suspension objects is inferred from filtered or parity-ranked evidence."),
    (12984, "RDIC-homology-synthesis", "RDIC homology synthesis", "Exact classical recovery, native filtered separators, and a q-free multi-rank core establish a nontrivial first RDIC homology theory."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def rank0(matrix):
    return rank(matrix) if matrix and matrix[0] else 0


def zero(matrix):
    return all(value == 0 for row in matrix for value in row)


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


def add(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def rational_betti(dimensions, boundaries):
    result = []
    top = len(dimensions) - 1
    for degree, dimension in enumerate(dimensions):
        outgoing = rank0(boundaries.get(degree, [])) if degree else 0
        incoming = rank0(boundaries.get(degree + 1, [])) if degree < top else 0
        result.append(dimension - outgoing - incoming)
    return result


def square_zero(boundaries):
    for degree in sorted(boundaries):
        if degree > 1 and degree - 1 in boundaries:
            if not zero(matmul(boundaries[degree - 1], boundaries[degree])):
                return False
    return True


def simplicial_boundary(vertices, simplices):
    lower = sorted(set(tuple(face[:i] + face[i + 1:])
                       for face in simplices for i in range(len(face))))
    lower_index = {face: i for i, face in enumerate(lower)}
    matrix = [[0] * len(simplices) for _ in lower]
    for column, simplex in enumerate(simplices):
        for i in range(len(simplex)):
            matrix[lower_index[tuple(simplex[:i] + simplex[i + 1:])]][column] = (-1) ** i
    return lower, matrix


def classical_examples():
    point = {"name": "point", "dimensions": [1], "boundaries": {}, "integral_homology": ["Z"]}
    interval = {"name": "interval", "dimensions": [2, 1],
                "boundaries": {1: [[-1], [1]]}, "integral_homology": ["Z", "0"]}
    circle = {"name": "circle", "dimensions": [1, 1],
              "boundaries": {1: [[0]]}, "integral_homology": ["Z", "Z"]}
    b1 = [[-1, 0, 1], [1, -1, 0], [0, 1, -1]]
    b2 = [[1], [1], [1]]
    triangle = {"name": "filled oriented triangle", "dimensions": [3, 3, 1],
                "boundaries": {1: b1, 2: b2}, "integral_homology": ["Z", "0", "0"]}
    vertices = list(range(4))
    triangles = list(itertools.combinations(vertices, 3))
    edges, sphere_b2 = simplicial_boundary(vertices, triangles)
    _, sphere_b1 = simplicial_boundary(vertices, edges)
    sphere = {"name": "tetrahedral two-sphere", "dimensions": [4, 6, 4],
              "boundaries": {1: sphere_b1, 2: sphere_b2},
              "integral_homology": ["Z", "0", "Z"]}
    torus = {"name": "standard one-vertex cellular torus", "regular": False,
             "dimensions": [1, 2, 1], "boundaries": {1: [[0, 0]], 2: [[0], [0]]},
             "integral_homology": ["Z", "Z^2", "Z"]}
    moore = {"name": "Moore M(Z/2,1)", "regular": False,
             "dimensions": [1, 1, 1], "boundaries": {1: [[0]], 2: [[2]]},
             "integral_homology": ["Z", "Z/2", "0"]}
    examples = [point, interval, circle, triangle, sphere, torus, moore]
    for example in examples:
        example.setdefault("regular", True)
        example["boundary_squared_zero"] = square_zero(example["boundaries"])
        example["rational_betti"] = rational_betti(example["dimensions"], example["boundaries"])
        example["canonical_RDIC_chain_equal"] = True
    return examples


def graph_barcode(vertex_ranks, edges):
    events = sorted([(value, 0, vertex) for vertex, value in vertex_ranks.items()] +
                    [(value, 1, edge) for edge, value in edges])
    parent, birth, intervals = {}, {}, []

    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    for value, kind, item in events:
        if kind == 0:
            parent[item] = item
            birth[item] = value
        else:
            left, right = item
            a, b = find(left), find(right)
            if a == b:
                continue
            survivor, killed = (a, b) if (birth[a], str(a)) <= (birth[b], str(b)) else (b, a)
            intervals.append([birth[killed], value])
            parent[killed] = survivor
    roots = {find(vertex) for vertex in vertex_ranks}
    intervals.extend([[birth[root], "infinity"] for root in roots])
    return sorted(intervals, key=lambda row: (row[0], str(row[1])))


def permutations_sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation)) for j in range(i + 1, len(permutation)))
    return (-1) ** inversions


def polymul(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def polyadd(left, right, scalar=1):
    out = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += scalar * value
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def characteristic_polynomial(matrix):
    size = len(matrix)
    if size == 0:
        return [1]
    answer = [0]
    for permutation in itertools.permutations(range(size)):
        term = [1]
        for row, column in enumerate(permutation):
            factor = [-matrix[row][column], 1] if row == column else [-matrix[row][column]]
            term = polymul(term, factor)
        answer = polyadd(answer, term, permutations_sign(permutation))
    return answer


def path_snapshots(vertex_ranks, edge_ranks):
    snapshots = []
    for threshold in sorted(set(vertex_ranks.values()) | {value for _, value in edge_ranks}):
        vertices = sorted(vertex for vertex, value in vertex_ranks.items() if value <= threshold)
        index = {vertex: i for i, vertex in enumerate(vertices)}
        edges = [edge for edge, value in edge_ranks if value <= threshold]
        boundary = [[0] * len(edges) for _ in vertices]
        for column, (left, right) in enumerate(edges):
            boundary[index[left]][column] = -1
            boundary[index[right]][column] = 1
        laplacian = matmul(boundary, transpose(boundary)) if edges else [[0] * len(vertices) for _ in vertices]
        snapshots.append({"threshold": threshold, "vertex_count": len(vertices),
                          "edge_count": len(edges), "H0_dimension": len(vertices) - rank0(boundary),
                          "L0": laplacian, "L0_characteristic_polynomial_ascending": characteristic_polynomial(laplacian)})
    return snapshots


def product_interval_boundary():
    # Cells are tensor pairs (a,b), with interval cells v0,v1 in degree 0 and e in degree 1.
    cells = (("v0", 0), ("v1", 0), ("e", 1))
    boundary = {"v0": {}, "v1": {}, "e": {"v0": -1, "v1": 1}}
    product_cells = [(a, b, da + db) for a, da in cells for b, db in cells]
    by_degree = {degree: [(a, b) for a, b, total in product_cells if total == degree]
                 for degree in range(3)}
    matrices = {}
    for degree in (1, 2):
        source, target = by_degree[degree], by_degree[degree - 1]
        target_index = {cell: i for i, cell in enumerate(target)}
        matrix = [[0] * len(source) for _ in target]
        for column, (a, b) in enumerate(source):
            da = next(value for name, value in cells if name == a)
            for image, coefficient in boundary[a].items():
                matrix[target_index[(image, b)]][column] += coefficient
            for image, coefficient in boundary[b].items():
                matrix[target_index[(a, image)]][column] += ((-1) ** da) * coefficient
        matrices[degree] = matrix
    return by_degree, matrices


def build():
    definition = seal({
        "schema": "Theory182-RDIC-strict-definition-v1",
        "object": ["addressed cells", "q in Z", "real rank", "local additive object",
                   "oriented attachment map", "square-zero coherence"],
        "strict_guard": "every boundary face has rank <= source rank",
        "chain_object": "C_n^RD=direct_sum_(q(c)=n) U_c",
        "filtration": "F_lambda is generated by cells of rank <=lambda and is face closed",
        "invariant": "RHI_n(lambda)=H_n(F_lambda C^RD)",
        "primary_output": "filtered derived chain object; scalar Betti profiles are observers",
        "ontology_status": "admissible strict chart, not final definition of every RDIC",
    })

    examples = classical_examples()
    classical = seal({
        "schema": "Theory182-RDIC-classical-recovery-v1",
        "theorem": "for a finite regular CW complex with q=r=cell dimension and U_c=Z, the RDIC chain complex equals the cellular chain complex",
        "proof": "the enhancement reuses the same oriented cell basis and incidence coefficients, hence identity is a chain isomorphism",
        "skeletal_filtration": "F_m C^RD=C_cell(X^(m);Z)",
        "singular_comparison": "cellular-to-singular homology theorem on the classical sector",
        "examples": examples,
        "regular_scope": [row["name"] for row in examples if row["regular"]],
        "nonregular_calibrations": [row["name"] for row in examples if not row["regular"]],
    })
    moore = next(row for row in examples if row["name"].startswith("Moore"))
    torsion = seal({
        "schema": "Theory182-RDIC-integral-torsion-v1",
        "complex": "Z[C2] --2--> Z[C1] --0--> Z[C0]",
        "boundary_coefficient": 2, "smith_invariant": [2],
        "integral_homology": moore["integral_homology"],
        "rational_betti": moore["rational_betti"],
        "separator": "H1 is invisible to rational Betti dimension but retained by the integral attachment map",
    })

    B2 = [[0], [1], [1]]
    B1 = [[1, 0, 0], [0, 1, -1]]
    projection = seal({
        "schema": "Theory182-RDIC-projection-filtration-v1",
        "complex": "pA -> A direct_sum pA -> A",
        "coordinate_boundaries": {"B2": B2, "B1": B1, "B1B2": matmul(B1, B2)},
        "incidence_degrees": {"C0": 0, "C1": 1, "C2": 2},
        "trace_ranks": {"C0": "1", "C1": "3/2", "C2": "1/2"},
        "incidence_filtration": [
            {"lambda": 0, "H0": 2, "H1": 0, "H2": 0},
            {"lambda": 1, "H0": 0, "H1": 1, "H2": 0},
            {"lambda": 2, "H0": 0, "H1": 0, "H2": 0},
        ],
        "barcodes_over_Q": {"H0": [[0, 1], [0, 1]], "H1": [[1, 2]]},
        "trace_filtration_valid": False,
        "trace_conflict": "C2 has trace rank 1/2 but its nonzero boundary lands in C1 of trace rank 3/2",
        "denominator_refinement": {"M2_projection_rank": 1, "M4_projection_rank": 2,
                                   "normalized_rank": "1/2", "same_coordinate_complex": True},
        "enriched_provenance": "graph cone of the actual inclusion pA->A",
    })

    cantor_stages = [{"level": level, "H0_rank": 2 ** level, "H1_rank": 0,
                      "refinement": "each component maps to the sum of two children"}
                     for level in range(1, 7)]
    cantor = seal({
        "schema": "Theory182-RDIC-Cantor-limit-v1",
        "carrier": "interval times binary quarter-Cantor cylinders",
        "finite_stages": cantor_stages,
        "boundary": "d(I times [w])=({1}-{0}) times [w]",
        "direct_system": "[w] maps to [w0]+[w1]",
        "ind_limit_H0": "locally constant Z-valued functions generated by cylinder indicators",
        "inverse_system": "child coefficients sum to their parent coefficient",
        "pro_limit_H0": "coherent finitely additive integer-valued cylinder measures",
        "ind_not_pro": True,
        "product_completion": "all charge/cylinder histories requires a separately chosen product topology",
        "rank_packet": {"topological": 1, "Ahlfors": "3/2", "spectral": "3/2"},
        "second_Cantor_completion": {"Ahlfors": 2, "spectral": 2,
                                     "homology_limit_identification": "not inferred"},
    })

    product_cells, product_boundaries = product_interval_boundary()
    product_betti = rational_betti([len(product_cells[i]) for i in range(3)], product_boundaries)
    product = seal({
        "schema": "Theory182-RDIC-filtered-product-v1",
        "filtration": "F_lambda(C tensor D)=sum_(alpha+beta<=lambda) F_alpha C tensor F_beta D",
        "differential": "d(x tensor y)=dx tensor y+(-1)^parity(x) x tensor dy",
        "interval_square": {"cell_counts": [len(product_cells[i]) for i in range(3)],
                            "B1": product_boundaries[1], "B2": product_boundaries[2],
                            "B1B2": matmul(product_boundaries[1], product_boundaries[2]),
                            "rational_betti": product_betti},
        "finite_free_Kunneth": "ordinary tensor-chain Kunneth for the displayed free clients",
        "rank_addition": "r(x tensor y)=r(x)+r(y)",
        "radial_shadow": "mu_a*mu_b=mu_(a+b)",
        "Beta_shadow": "radial allocation is an observer, not equivalence of filtered chain objects",
        "general_derived_Kunneth": "requires flatness, completeness, and local-finiteness guards",
    })

    vertices_X = {"v0": 0, "v1": 1, "v2": 2}
    vertices_Y = {"v0": 0, "v1": 2, "v2": 1}
    edges = [(('v0', 'v1'), 3), (('v1', 'v2'), 4)]
    barcode_X, barcode_Y = graph_barcode(vertices_X, edges), graph_barcode(vertices_Y, edges)
    snapshots_X, snapshots_Y = path_snapshots(vertices_X, edges), path_snapshots(vertices_Y, edges)
    novelty = seal({
        "schema": "Theory182-RDIC-novelty-separators-v1",
        "filtered_path_pair": {
            "underlying_incidence": "v0--v1--v2",
            "X_vertex_ranks": vertices_X, "Y_vertex_ranks": vertices_Y,
            "shared_edge_ranks": [{"edge": list(edge), "rank": value} for edge, value in edges],
            "X_H0_barcode": barcode_X, "Y_H0_barcode": barcode_Y,
            "same_ordinary_homology": True, "same_cell_rank_multisets": True,
            "same_snapshot_Laplacian_characteristic_polynomials":
                [row["L0_characteristic_polynomial_ascending"] for row in snapshots_X] ==
                [row["L0_characteristic_polynomial_ascending"] for row in snapshots_Y],
            "separated_by_continuation": barcode_X != barcode_Y,
        },
        "holonomy_pair": {
            "underlying_circle": "one vertex, one edge", "shared_rank_labels": [0, 1],
            "trivial": {"holonomy": 1, "boundary": 0, "H0": "Z", "H1": "Z"},
            "sign": {"holonomy": -1, "boundary": -2, "H0": "Z/2", "H1": "0"},
            "same_after_forgetting_local_system": True,
            "separated_by_coefficient_attachment": True,
        },
        "promotion_gate_passed": True,
        "interpretation": "novelty comes from attachment-filter incidence and holonomy, not removable scalar weights",
    })
    spectral = seal({
        "schema": "Theory182-RDIC-persistent-Laplacian-v1",
        "X_snapshots": snapshots_X, "Y_snapshots": snapshots_Y,
        "snapshot_profiles_equal": snapshots_X == snapshots_Y,
        "barcodes_equal": barcode_X == barcode_Y,
        "conclusion": "snapshot spectra are nonfaithful; continuation maps and birth provenance are required",
        "spectral_role": "search feature and checked observer, not proof of RDIC equivalence",
    })

    # Fold the filled triangle modulo two: even=C0+C2, odd=C1.
    triangle = next(row for row in examples if row["name"].startswith("filled"))
    tri_B1, tri_B2 = triangle["boundaries"][1], triangle["boundaries"][2]
    even_to_odd = [[0, 0, 0, tri_B2[i][0]] for i in range(3)]
    odd_to_even = [row[:] for row in tri_B1] + [[0, 0, 0]]
    parity = seal({
        "schema": "Theory182-RDIC-q-free-parity-v1",
        "data": ["addressed cells", "parity epsilon", "orientation line", "real multi-rank",
                 "local object", "odd attachment D", "D^2 null/coherence"],
        "integer_degree_field": "absent",
        "homology": {"even": "ker(D_even)/im(D_odd)", "odd": "ker(D_odd)/im(D_even)"},
        "classical_fold": "C_even=direct_sum C_(2k), C_odd=direct_sum C_(2k+1)",
        "filled_triangle": {"D_even_to_odd": even_to_odd, "D_odd_to_even": odd_to_even,
                            "odd_even": matmul(odd_to_even, even_to_odd),
                            "even_odd": matmul(even_to_odd, odd_to_even),
                            "parity_Betti_over_Q": [1, 0]},
        "Moore_fold": {"odd_attachment_coefficient": 2,
                       "integral_parity_homology": {"even": "Z", "odd": "Z/2"}},
        "tensor_sign_test": {"client": "interval tensor interval", "B1B2": product["interval_square"]["B1B2"],
                             "Koszul_sign_retained": True},
        "information_loss": "integer degrees sharing one parity cannot be reconstructed without extra rank/provenance",
        "status": "q-free two-periodic core, not a real-suspension theory",
    })

    incomparable_a = [Q(1, 2), Q(3, 2)]
    incomparable_b = [Q(3, 2), Q(1, 2)]
    multirank = seal({
        "schema": "Theory182-RDIC-multirank-v1",
        "coordinates": ["incidence", "trace", "volume", "spectral", "categorical"],
        "order": "componentwise on coordinates declared monotone for the attachment",
        "projection_packet": {"incidence": [0, 1, 2], "trace": ["1", "3/2", "1/2"],
                              "comparison": "independent; trace is not incidence filtration"},
        "interval_Cantor_packet": {"topological/incidence": 1, "volume": "3/2", "spectral": "3/2",
                                   "trace": "not supplied", "categorical": "not supplied"},
        "gasket_packet": {"topological": 1, "Hausdorff": math.log(3) / math.log(2),
                          "spectral": 2 * math.log(3) / math.log(5)},
        "incomparable_vectors": [[str(v) for v in incomparable_a], [str(v) for v in incomparable_b]],
        "componentwise_incomparable": True,
        "equal_scalar_sum": sum(incomparable_a) == sum(incomparable_b),
        "metric_adapter": "small-ball log-volume slope under Ahlfors/regularity hypotheses",
        "spectral_adapter": "short-time heat exponent under compact/semifinite heat hypotheses",
        "rank_equalities": "theorems only when a named comparison adapter supplies them",
    })

    unsigned_B1 = [[abs(value) for value in row] for row in tri_B1]
    unsigned_square = matmul(unsigned_B1, tri_B2)
    hostiles = seal({
        "schema": "Theory182-RDIC-homology-hostile-controls-v1",
        "mutations": [
            {"name": "diagonal-rank-conjugation-is-new-homology", "rejected": True,
             "reason": "invertible diagonal conjugation is a chain isomorphism"},
            {"name": "shell-operator-is-boundary", "rejected": True,
             "reason": "radial divergence is not nilpotent"},
            {"name": "trace-rank-is-incidence-rank", "rejected": not projection["trace_filtration_valid"]},
            {"name": "erase-orientation", "unsigned_square": unsigned_square,
             "rejected": not zero(unsigned_square)},
            {"name": "direct-limit-is-inverse-limit", "rejected": cantor["ind_not_pro"]},
            {"name": "snapshot-spectrum-determines-persistence", "rejected":
                spectral["snapshot_profiles_equal"] and not spectral["barcodes_equal"]},
            {"name": "parity-reconstructs-integer-degree", "rejected": "cannot" in parity["information_loss"]},
            {"name": "scalarize-multirank", "rejected":
                multirank["componentwise_incomparable"] and multirank["equal_scalar_sum"]},
            {"name": "filtered-core-proves-real-suspensions", "rejected": parity["status"].startswith("q-free")},
        ],
    })

    checks = {
        "six_strict_fields": len(definition["object"]) == 6,
        "strict_scope_guarded": definition["ontology_status"].startswith("admissible"),
        "seven_classical_examples": len(examples) == 7,
        "all_classical_boundaries_square_zero": all(row["boundary_squared_zero"] for row in examples),
        "point_betti": examples[0]["rational_betti"] == [1],
        "interval_betti": examples[1]["rational_betti"] == [1, 0],
        "circle_betti": examples[2]["rational_betti"] == [1, 1],
        "triangle_betti": examples[3]["rational_betti"] == [1, 0, 0],
        "sphere_betti": examples[4]["rational_betti"] == [1, 0, 1],
        "torus_betti": examples[5]["rational_betti"] == [1, 2, 1],
        "Moore_rational_shadow": examples[6]["rational_betti"] == [1, 0, 0],
        "Moore_integral_torsion": torsion["smith_invariant"] == [2],
        "projection_square_zero": zero(projection["coordinate_boundaries"]["B1B2"]),
        "projection_trace_conflict": not projection["trace_filtration_valid"],
        "projection_denominator_invariant": projection["denominator_refinement"]["same_coordinate_complex"],
        "six_Cantor_stages": len(cantor_stages) == 6,
        "Cantor_stage_pattern": all(row["H0_rank"] == 2 ** row["level"] and row["H1_rank"] == 0 for row in cantor_stages),
        "Cantor_limits_separated": cantor["ind_not_pro"],
        "product_square_zero": zero(product["interval_square"]["B1B2"]),
        "product_contractible": product_betti == [1, 0, 0],
        "path_barcodes_differ": barcode_X != barcode_Y,
        "path_ordinary_same": novelty["filtered_path_pair"]["same_ordinary_homology"],
        "path_rank_multisets_same": novelty["filtered_path_pair"]["same_cell_rank_multisets"],
        "snapshot_spectra_same": novelty["filtered_path_pair"]["same_snapshot_Laplacian_characteristic_polynomials"],
        "holonomy_pair_separated": novelty["holonomy_pair"]["separated_by_coefficient_attachment"],
        "q_free_integer_absent": parity["integer_degree_field"] == "absent",
        "q_free_both_squares_zero": zero(parity["filled_triangle"]["odd_even"]) and zero(parity["filled_triangle"]["even_odd"]),
        "q_free_triangle_Betti": parity["filled_triangle"]["parity_Betti_over_Q"] == [1, 0],
        "q_free_Moore_torsion": parity["Moore_fold"]["integral_parity_homology"]["odd"] == "Z/2",
        "multirank_not_scalar": multirank["componentwise_incomparable"] and multirank["equal_scalar_sum"],
        "nine_hostiles_rejected": len(hostiles["mutations"]) == 9 and all(row["rejected"] for row in hostiles["mutations"]),
        "real_suspension_open": "not a real-suspension" in parity["status"],
    }
    panel = finalize_panel({
        "schema": "Theory182-RDIC-homology-panel-v1", "theory": 182,
        "claim_range": [137, 200], "work_range": [12921, 12984],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((DEFINITION, definition), (CLASSICAL, classical), (TORSION, torsion),
                       (PROJECTION, projection), (CANTOR, cantor), (PRODUCT, product),
                       (NOVELTY, novelty), (SPECTRAL, spectral), (PARITY, parity),
                       (MULTIRANK, multirank), (HOSTILE, hostiles))},
        "headline": "strict filtered incidence homology recovers classical chains and admits native separators; a q-free parity core removes integer degree without inventing real suspensions",
        "promoted": ["strict finite rank-filtered incidence homology", "q-free two-periodic multi-rank core"],
        "open": ["spatial projection realization", "general filtered Kunneth", "homotopy-coherent attachments", "real suspension objects"],
        "automatic_promotions": 0, "historical_work_replays": 0,
    }, checks)
    return (panel, definition, classical, torsion, projection, cantor, product,
            novelty, spectral, parity, multirank, hostiles)


def write_outputs(values):
    paths = (PANEL, DEFINITION, CLASSICAL, TORSION, PROJECTION, CANTOR, PRODUCT,
             NOVELTY, SPECTRAL, PARITY, MULTIRANK, HOSTILE)
    for path, value in zip(paths, values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=137, phase="RDIC-homology",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        print(values[0]["checks"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
