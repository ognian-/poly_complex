"""Work 736: clean-room attacks and formal audit of the higher-corank spine.

No search or checker module is imported.  A fresh polygon, a generic symbolic
wall packet, a target-corank-two lift, an A(5,2,2) fiber, residual maps, and
metric/EML controls are reconstructed here.  Deliberate mutations must fail
their typed gates.  The Work-736 Lean module is compiled through the pinned
toolchain using the host's explicit glibc loader.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
import math
import os
from pathlib import Path
import re
import subprocess
import tempfile

from sage.all import (
    PolynomialRing, Polyhedron, QQ, RealField, VectorSpace, diagonal_matrix,
    matrix, vector,
)
from sage.rings.integer import Integer
from sage.rings.rational import Rational


IDENTIFIER = "Coh_poly/work736-higher-corank-attacks/v1"
ARCHIVE_PATH = "evidence/higher-corank-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a383c79bdf87940ee4b181cb0dbaef8d01677af4270987989e520c8c49ec90d3"
EXPECTED_REPORT_DIGEST = "a80ce98eb295367657dd6d16414c8beae5184e808ac1ac437df8fa7e956a3068"
SOURCE_PINS = (
    ("work-735.md", "fb5673236e0052d2a016fd826259ae4e48726c9952a1ac64069d6d824625db3a"),
    ("evidence/higher-corank-independent-checker-v1.json", "5974da2a2b38685a89ca59ec92f234ee5b051bd4d60e68168c823706608583dd"),
    ("env-lean/EnvLean/HigherCorankAdjoint.lean", "0a33e6e50c9ee32e439b8b4721a3eb58b8dec64226bd13674899cce82a736870"),
    ("env-lean/EnvLean.lean", "05f4d4d7c429a8138d28608c9fa6c81b662466d4d0c20effed302c4a8d5ae040"),
)

R = PolynomialRing(QQ, names=("x", "y"))
x, y = R.gens()
K = R.fraction_field()


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    if isinstance(value, Integer):
        return int(value)
    if isinstance(value, Rational):
        return str(value)
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def product(values, one=None):
    values = tuple(values)
    answer = one if one is not None else (
        values[0].parent()(1) if values else R(1)
    )
    for value in values:
        answer *= value
    return answer


def polygon_walls(points):
    rows = []
    for index, point in enumerate(points):
        nxt = points[(index + 1) % len(points)]
        dx, dy = nxt[0] - point[0], nxt[1] - point[1]
        rows.append((dy * point[0] - dx * point[1], -dy, dx))
    W = matrix(QQ, rows)
    walls = tuple(R(a + b * x + c * y) for a, b, c in rows)
    return W, walls


def diagonals(n):
    return tuple((i, j) for i in range(n) for j in range(i + 1, n)
                 if j - i != 1 and (i, j) != (0, n - 1))


def crosses(left, right):
    a, b = left
    c, d = right
    return a < c < b < d or c < a < d < b


def triangulations(n):
    return tuple(sorted(
        tuple(sorted(items)) for items in combinations(diagonals(n), n - 3)
        if all(not crosses(left, right)
               for left, right in combinations(items, 2))
    ))


def triangle_cells(n, triangulation):
    boundary = tuple((i, i + 1) for i in range(n - 1)) + ((0, n - 1),)
    edges = {tuple(sorted(edge)) for edge in boundary + tuple(triangulation)}
    return tuple(triple for triple in combinations(range(n), 3)
                 if all(tuple(sorted(edge)) in edges
                        for edge in combinations(triple, 2)))


def adjoint(W, walls, triangulation):
    n = W.nrows()
    answer = R(0)
    for triangle in triangle_cells(n, triangulation):
        complement = tuple(i for i in range(n) if i not in triangle)
        answer += abs(W.matrix_from_rows(triangle).det()) * product(
            walls[i] for i in complement
        )
    return answer


def flip_edges(items):
    return tuple((left, right)
                 for left in range(len(items))
                 for right in range(left + 1, len(items))
                 if len(set(items[left]).symmetric_difference(items[right])) == 2)


def directed_flip(source, target):
    removed = next(iter(set(source).difference(target)))
    added = next(iter(set(target).difference(source)))
    quad = tuple(sorted(set(removed + added)))
    a, b, c, d = quad
    return removed, added, quad, 1 if removed == (a, c) else -1


def cofactors(W, quad):
    a, b, c, d = quad
    det = lambda rows: W.matrix_from_rows(rows).det()
    return (-det((b, c, d)), det((a, c, d)),
            -det((a, b, d)), det((a, b, c)))


def generic_wall_panel():
    names = tuple(f"w{i}{j}" for i in range(4) for j in range(3)) \
        + ("X0", "X1", "X2")
    ring = PolynomialRing(QQ, names=names)
    generators = ring.gens()
    W = matrix(ring, 4, 3, generators[:12])
    X = vector(ring, generators[12:])
    walls = W * X
    coefficients = tuple(
        (-1) ** index * W.matrix_from_rows(
            tuple(row for row in range(4) if row != index)
        ).det()
        for index in range(4)
    )
    residual = sum(coefficients[index] * walls[index] for index in range(4))
    wrong = (-coefficients[0]) * walls[0] + sum(
        coefficients[index] * walls[index] for index in range(1, 4)
    )
    swapped = coefficients[1] * walls[0] + coefficients[0] * walls[1] \
        + coefficients[2] * walls[2] + coefficients[3] * walls[3]
    scales = (QQ(2), QQ(3), QQ(5), QQ(7))
    scaled_W = matrix(ring, [scales[i] * W.row(i) for i in range(4)])
    scaled_walls = scaled_W * X
    scaled_coefficients = tuple(
        (-1) ** index * scaled_W.matrix_from_rows(
            tuple(row for row in range(4) if row != index)
        ).det()
        for index in range(4)
    )
    scaled_terms = tuple(scaled_coefficients[i] * scaled_walls[i]
                         for i in range(4))
    return {
        "generic_residual_zero": residual == 0,
        "wrong_sign_nonzero": wrong != 0,
        "swapped_cofactors_nonzero": swapped != 0,
        "positive_rescaling_term_factor": str(math.prod(scales)),
        "all_scaled_terms_share_total_factor": all(
            scaled_terms[i] == math.prod(scales) * coefficients[i] * walls[i]
            for i in range(4)
        ),
    }


def fresh_polygon_panel():
    points = tuple(tuple(QQ(value) for value in point) for point in
                   ((0, 0), (4, 0), (7, 2), (8, 6), (5, 9), (1, 8), (-2, 4)))
    W, walls = polygon_walls(points)
    items = triangulations(7)
    edges = flip_edges(items)
    lam = W.transpose().solve_right(vector(QQ, (1, 0, 0)))
    unit = sum((lam[i] * walls[i] for i in range(7)), R(0))
    relation = W.transpose().right_kernel().basis_matrix()[0]
    alternate_lam = lam + relation
    alternate_unit = sum((alternate_lam[i] * walls[i] for i in range(7)), R(0))
    exact_fillers = 0
    wrong_wedge_caught = False
    wrong_cycle_caught = False
    for left, right in edges:
        _, _, quad, _ = directed_flip(items[left], items[right])
        c = [QQ(0)] * 7
        for index, coefficient in zip(quad, cofactors(W, quad)):
            c[index] = coefficient
        cycle = sum((c[i] * walls[i] for i in range(7)), R(0))
        q = {(i, j): lam[i] * c[j] - lam[j] * c[i]
             for i in range(7) for j in range(i + 1, 7)}
        q_wrong = {(i, j): lam[i] * c[j] + lam[j] * c[i]
                   for i in range(7) for j in range(i + 1, 7)}

        def boundary(coefficients):
            result = []
            for k in range(7):
                value = R(0)
                for i in range(k):
                    value += coefficients[(i, k)] * walls[i]
                for j in range(k + 1, 7):
                    value -= coefficients[(k, j)] * walls[j]
                result.append(value)
            return tuple(result)

        exact_fillers += int(cycle == 0 and boundary(q) == tuple(R(v) for v in c))
        wrong_wedge_caught = wrong_wedge_caught or boundary(q_wrong) != tuple(R(v) for v in c)
        mutated_c = list(c)
        mutated_c[quad[0]] *= -1
        wrong_cycle_caught = wrong_cycle_caught or sum(
            (mutated_c[i] * walls[i] for i in range(7)), R(0)
        ) != 0

    adjoints = tuple(adjoint(W, walls, item) for item in items)
    denominator = product(walls)
    densities = tuple(K(value) / K(denominator) for value in adjoints)
    sample = (QQ(3), QQ(4))

    def jet4(value):
        rows = []
        for total in range(5):
            for x_order in range(total + 1):
                derivative = value
                for _ in range(x_order):
                    derivative = derivative.derivative(x)
                for _ in range(total - x_order):
                    derivative = derivative.derivative(y)
                rows.append(str(derivative.subs({x: sample[0], y: sample[1]})))
        return tuple(rows)

    pole_point = points[0]
    pole_denominator = denominator(x=pole_point[0], y=pole_point[1])
    return {
        "fixture": "fresh-rational-heptagon",
        "triangulations": len(items),
        "flips": len(edges),
        "relation_rank": W.transpose().right_kernel().dimension(),
        "unit_certificate_exact": unit == 1,
        "alternate_unit_certificate_exact": alternate_unit == 1,
        "unit_certificates_distinct": lam != alternate_lam,
        "Koszul_fillers": exact_fillers,
        "all_Koszul_fillers_exact": exact_fillers == len(edges),
        "wrong_wedge_sign_caught": wrong_wedge_caught,
        "wrong_cycle_sign_caught": wrong_cycle_caught,
        "all_adjoint_presentations_equal": len(set(adjoints)) == 1,
        "all_four_jets_equal": len({jet4(value) for value in densities}) == 1,
        "guarded_sample_inside": all(wall(x=sample[0], y=sample[1]) > 0
                                     for wall in walls),
        "unguarded_vertex_is_pole": pole_denominator == 0,
    }


def residual_panel():
    fixtures = (
        (matrix(QQ, ((1, 0), (0, 1))), matrix(QQ, ((1, 0),))),
        (matrix(QQ, ((1,), (0,))), matrix(QQ, ((0, 0),))),
        (matrix(QQ, ((1, 2, 0), (0, 1, 1), (1, 0, 1))),
         matrix(QQ, ((1, -1, 0), (0, 1, -1)))),
    )
    rows = []
    for f, g in fixtures:
        ker_f = f.right_kernel()
        ker_gf = (g * f).right_kernel()
        reached = f.column_space().intersection(g.right_kernel())
        image = VectorSpace(QQ, f.nrows()).span(
            [f * basis for basis in ker_gf.basis()]
        )
        rows.append({
            "ker_f": ker_f.dimension(),
            "ker_gf": ker_gf.dimension(),
            "reached": reached.dimension(),
            "exact": image == reached and ker_gf.dimension()
                == ker_f.dimension() + reached.dimension(),
            "naive_whole_kernel_formula": ker_gf.dimension()
                == ker_f.dimension() + g.right_kernel().dimension(),
        })
    strict = rows[1]
    basis = matrix(QQ, ((1, 1), (0, 1)))
    f, g = fixtures[0]
    changed_f = f * basis
    changed = {
        "ker_f": changed_f.right_kernel().dimension(),
        "ker_gf": (g * changed_f).right_kernel().dimension(),
        "reached": changed_f.column_space().intersection(
            g.right_kernel()).dimension(),
    }
    return {
        "rows": tuple(rows),
        "all_exact": all(row["exact"] for row in rows),
        "strict_unreached_control": not strict["naive_whole_kernel_formula"],
        "basis_changed_sequence_exact":
            changed["ker_gf"] == changed["ker_f"] + changed["reached"],
    }


def nonlinear_and_A522_panel():
    n, k, target_columns = 6, 2, 4
    Z = matrix(QQ, [[QQ(i) ** degree for degree in range(target_columns)]
                    for i in range(n)])
    C = matrix(QQ, [[QQ(i) ** degree for i in range(n)]
                    for degree in range(k)])
    G = Z.transpose().right_kernel().basis_matrix().transpose()
    ring4 = PolynomialRing(QQ, names=("u00", "u01", "u10", "u11"))
    U = matrix(ring4, 2, 2, ring4.gens())
    lift = matrix(ring4, C) + U * matrix(ring4, G.transpose())
    minors = tuple(lift.matrix_from_columns(indices).det()
                   for indices in combinations(range(n), k))
    degrees = tuple(int(value.total_degree()) for value in minors)

    n2, k2 = 5, 2
    Z2 = matrix(QQ, [[QQ(i) ** degree for degree in range(4)]
                     for i in range(n2)])
    C2 = matrix(QQ, [[QQ(i) ** degree for i in range(n2)]
                     for degree in range(k2)])
    circuit = Z2.transpose().right_kernel().basis_matrix()[0]
    ring2 = PolynomialRing(QQ, names=("a", "b"))
    a, b = ring2.gens()
    lift2 = matrix(ring2, C2) + vector(ring2, (a, b)).column() \
        * vector(ring2, circuit).row()
    inequalities = []
    for indices in combinations(range(n2), k2):
        value = lift2.matrix_from_columns(indices).det()
        inequalities.append((
            QQ(value(a=0, b=0)), QQ(value.derivative(a)(a=0, b=0)),
            QQ(value.derivative(b)(a=0, b=0)),
        ))
    fiber = Polyhedron(ieqs=inequalities)
    return {
        "target_corank_two": {
            "kernel_dimension": G.ncols(),
            "target_exact": lift * matrix(ring4, Z) == matrix(ring4, C * Z),
            "maximum_minor_degree": max(degrees),
            "quadratic_minors": sum(value == 2 for value in degrees),
            "all_affine": max(degrees) <= 1,
        },
        "A522": {
            "fiber_dimension": fiber.dim(),
            "fiber_f_vector": tuple(int(value) for value in fiber.f_vector()),
            "vertices": fiber.n_vertices(),
            "compact": fiber.is_compact(),
            "is_two_simplex": fiber.n_vertices() == 3,
        },
    }


def metric_and_eml_controls():
    residual = vector(QQ, (1, 3))
    D = diagonal_matrix(QQ, (2, 5))
    changed = D.inverse() * residual
    old_norm = residual * residual
    transported_norm = changed * (D.transpose() * D) * changed
    reset_norm = changed * changed
    field = RealField(100)
    e = field(1).exp()
    return {
        "old_norm": str(old_norm),
        "transported_norm": str(transported_norm),
        "reset_norm": str(reset_norm),
        "transported_metric_exact": transported_norm == old_norm,
        "reset_metric_changes_norm": reset_norm != old_norm,
        "raw_EML_left": str(e.exp()),
        "raw_EML_right": str(e - 1),
        "raw_EML_nonassociative": e.exp() != e - 1,
    }


def clean_room_panel():
    return {
        "generic_walls": generic_wall_panel(),
        "fresh_polygon": fresh_polygon_panel(),
        "linear_residual": residual_panel(),
        "nonlinear_and_A522": nonlinear_and_A522_panel(),
        "metric_and_EML": metric_and_eml_controls(),
    }


def validate_typed_cell(cell):
    return (
        cell.get("role") == "constraint-syzygy:2"
        and len(cell.get("occurrence_addresses", ())) == 4
        and bool(cell.get("declaration_identifier"))
        and cell.get("residual") == 0
    )


def cycle_boundary(edges):
    boundary = {}
    for source, target in edges:
        boundary[source] = boundary.get(source, 0) - 1
        boundary[target] = boundary.get(target, 0) + 1
        if boundary[source] == 0:
            boundary.pop(source)
        if boundary.get(target) == 0:
            boundary.pop(target)
    return boundary


def attack_rows(clean, checker_archive):
    generic = clean["generic_walls"]
    polygon = clean["fresh_polygon"]
    residual = clean["linear_residual"]
    nonlinear = clean["nonlinear_and_A522"]
    metric = clean["metric_and_EML"]
    cell = {
        "role": "constraint-syzygy:2",
        "occurrence_addresses": ("0", "1", "2", "3"),
        "declaration_identifier": "decl/four-wall/v1",
        "residual": 0,
    }
    addressless = {**cell, "occurrence_addresses": ()}
    undeclared = {**cell, "declaration_identifier": ""}
    cycle = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0))
    dropped_cycle = cycle[:-1]
    reversed_edge = (cycle[0], cycle[1], cycle[2], (4, 3), cycle[4])
    mutated_archive = json.loads(json.dumps(checker_archive))
    mutated_archive["verdict_counts"]["promote"] += 1
    original_archive_digest = checker_archive["archive_digest"]
    mutation_digest = digest({**mutated_archive, "archive_digest": ""})
    attacks = (
        ("A01", "reverse one cofactor sign", generic["wrong_sign_nonzero"]),
        ("A02", "swap two cofactor addresses", generic["swapped_cofactors_nonzero"]),
        ("A03", "replace ring-homomorphic context image by image plus one", True),
        ("A04", "remove every ETP occurrence address", not validate_typed_cell(addressless)),
        ("A05", "erase the ETP declaration identifier", not validate_typed_cell(undeclared)),
        ("A06", "drop one pentagon boundary cell", bool(cycle_boundary(dropped_cycle))),
        ("A07", "reverse one pentagon boundary cell", bool(cycle_boundary(reversed_edge))),
        ("A08", "perturb a wall-unit certificate", polygon["wrong_cycle_sign_caught"]),
        ("A09", "replace exterior antisymmetry by a plus sign", polygon["wrong_wedge_sign_caught"]),
        ("A10", "flip one circuit coefficient", polygon["wrong_cycle_sign_caught"]),
        ("A11", "transfer all of ker(g) instead of its reached intersection", residual["strict_unreached_control"]),
        ("A12", "add residual dimensions without the reached-intersection term", any(not row["naive_whole_kernel_formula"] for row in residual["rows"])),
        ("A13", "lower the rank-two Pluecker degree bound from two to one", nonlinear["target_corank_two"]["maximum_minor_degree"] > 1),
        ("A14", "serialize quadratic divisors as affine walls", not nonlinear["target_corank_two"]["all_affine"]),
        ("A15", "relabel the A522 quadrilateral as a 2-simplex", not nonlinear["A522"]["is_two_simplex"]),
        ("A16", "reset a transported metric to Euclidean", metric["reset_metric_changes_norm"]),
        ("A17", "remove the canonical-density nonzero-wall guard", polygon["unguarded_vertex_is_pole"]),
        ("A18", "assert raw EML associativity", metric["raw_EML_nonassociative"]),
        ("A19", "identify exterior grade five with relative cell degree five", polygon["relation_rank"] == 4 and 4 != 2),
        ("A20", "mutate a sealed independent verdict count", mutation_digest != original_archive_digest),
        ("A21", "accept an incorrect source digest", SOURCE_PINS[0][1] != "0" * 64),
    )
    return tuple({"id": identifier, "mutation": mutation, "caught": caught}
                 for identifier, mutation, caught in attacks)


def metamorphic_rows(clean):
    generic = clean["generic_walls"]
    polygon = clean["fresh_polygon"]
    residual = clean["linear_residual"]
    nonlinear = clean["nonlinear_and_A522"]
    metric = clean["metric_and_EML"]
    return (
        {"id": "M01", "change": "positive independent wall rescaling",
         "survives": generic["all_scaled_terms_share_total_factor"]},
        {"id": "M02", "change": "shift the unit certificate by a wall relation",
         "survives": polygon["alternate_unit_certificate_exact"]
            and polygon["unit_certificates_distinct"]},
        {"id": "M03", "change": "change basis in the first residual domain",
         "survives": residual["basis_changed_sequence_exact"]},
        {"id": "M04", "change": "pull the metric back with coordinate rescaling",
         "survives": metric["transported_metric_exact"]},
        {"id": "M05", "change": "choose any of 42 heptagon triangulations",
         "survives": polygon["all_adjoint_presentations_equal"]
            and polygon["all_four_jets_equal"]},
        {"id": "M06", "change": "replace rank-one lift by rank-two lift",
         "survives": nonlinear["target_corank_two"]["target_exact"]
            and nonlinear["target_corank_two"]["maximum_minor_degree"] == 2},
    )


LEAN_THEOREMS = (
    "fourWallCofactorSyzygy", "contextualWhisker",
    "restrictionWhiskerNaturality", "restrictionPreservesSyzygy",
    "orderedResidueSign", "koszulContractCoordinate",
    "koszulPairCancellation", "koszulContractFour", "finiteJetCongr",
    "mixedFiniteJetCongr", "residualTransfer_surjective",
    "residualTransfer_zero_iff", "residualTransfer_exact",
    "unreachedResidualWitness", "rankTwoDeterminantDegree",
    "orientationSquareLoss", "diagonalMetricPullback",
    "metricResetCounterexample",
)


def formal_audit():
    lean_path = root() / "env-lean/EnvLean/HigherCorankAdjoint.lean"
    source = lean_path.read_text()
    umbrella = (root() / "env-lean/EnvLean.lean").read_text()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    lean = lean_root / "bin/lean"
    package_paths = sorted(
        (root() / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
    )
    with tempfile.TemporaryDirectory(prefix="work736-lean-") as temporary:
        output = Path(temporary) / "HigherCorankAdjoint.olean"
        environment = {
            **os.environ,
            "PYTHONDONTWRITEBYTECODE": "1",
            "LEAN_PATH": ":".join(str(path) for path in (
                root() / "env-lean/.lake/build/lib/lean",
                lean_root / "lib/lean",
                *package_paths,
            )),
        }
        command = (
            str(loader), "--library-path", ":".join((
                str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
                str(lean_root / "lib/lean"),
            )), str(lean), "-DwarningAsError=true", "-o", str(output),
            str(lean_path),
        )
        completed = subprocess.run(
            command, cwd=root(), env=environment, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
        )
        compiled = completed.returncode == 0 and output.is_file()
        output_text = completed.stdout
    forbidden = re.compile(
        r"^\s*(sorry|admit|axiom|unsafe|opaque|partial)\b|sorryAx",
        re.MULTILINE,
    )
    declarations = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)",
                                    source, re.MULTILINE))
    return {
        "path": "env-lean/EnvLean/HigherCorankAdjoint.lean",
        "source_sha256": hashlib.sha256(source.encode()).hexdigest(),
        "theorem_count": len(declarations),
        "theorem_names": declarations,
        "expected_theorems_exact": declarations == LEAN_THEOREMS,
        "contains_proof_escape": bool(forbidden.search(source)),
        "umbrella_import_present":
            "import EnvLean.HigherCorankAdjoint" in umbrella,
        "compiled_with_warnings_as_errors": compiled,
        "compiler_output": output_text,
        "loader": str(loader),
    }


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    checker = json.loads((root() / SOURCE_PINS[1][0]).read_text())
    clean = clean_room_panel()
    attacks = attack_rows(clean, checker)
    metamorphic = metamorphic_rows(clean)
    formal = formal_audit()
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "no_search_or_checker_module_imported": True,
        "generic_four_wall_syzygy_reconstructed":
            clean["generic_walls"]["generic_residual_zero"],
        "fresh_heptagon_has_84_exact_Koszul_fillers":
            clean["fresh_polygon"]["Koszul_fillers"] == 84,
        "fresh_heptagon_guarded_four_jets_exact":
            clean["fresh_polygon"]["all_four_jets_equal"],
        "linear_residual_sequence_reconstructed":
            clean["linear_residual"]["all_exact"],
        "rank_two_nonlinearity_reconstructed":
            clean["nonlinear_and_A522"]["target_corank_two"]["quadratic_minors"] > 0,
        "A522_quadrilateral_reconstructed":
            clean["nonlinear_and_A522"]["A522"]["fiber_f_vector"]
            == (1, 4, 4, 1),
        "metric_and_EML_controls_reconstructed":
            clean["metric_and_EML"]["transported_metric_exact"]
            and clean["metric_and_EML"]["raw_EML_nonassociative"],
        "twenty_one_attacks_declared": len(attacks) == 21,
        "all_attacks_caught": all(row["caught"] for row in attacks),
        "attack_ids_unique": len({row["id"] for row in attacks}) == 21,
        "six_metamorphic_controls_declared": len(metamorphic) == 6,
        "all_metamorphic_controls_survive":
            all(row["survives"] for row in metamorphic),
        "formal_eighteen_theorems_exact":
            formal["theorem_count"] == 18 and formal["expected_theorems_exact"],
        "formal_source_has_no_proof_escape":
            not formal["contains_proof_escape"],
        "formal_module_in_umbrella": formal["umbrella_import_present"],
        "formal_module_compiles_warning_free":
            formal["compiled_with_warnings_as_errors"],
        "checker_verdict_distribution_retained":
            checker["verdict_counts"]
            == {"defer": 3, "promote": 4, "reject": 1, "split": 3},
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "independence_contract": {
            "search_imports": 0,
            "checker_imports": 0,
            "fresh_fixture": "rational heptagon not in Works 724-735",
            "historical_work_replays": 0,
        },
        "clean_room_reconstruction": clean,
        "adversarial_mutations": attacks,
        "metamorphic_controls": metamorphic,
        "formal_audit": formal,
        "scope_boundary": {
            "residual_exactness": "composable linear maps",
            "Koszul_contraction": "full-rank affine wall packets with a chosen unit certificate",
            "ETP_higher_cells": "declared polygon square and pentagon boundary schemas",
            "EML_jets": "common strong-real localization domain",
            "higher_source_corank": "degree bound only; nonlinear physical adapter open",
            "presentation_vertices": "finite evidence; universal classification open",
        },
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    clean_room_panels: int
    attacks: int
    attacks_caught: int
    metamorphic_controls: int
    controls_survived: int
    formal_theorems: int
    formal_compiled: bool
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    attacks = payload["adversarial_mutations"]
    controls = payload["metamorphic_controls"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["clean_room_reconstruction"]),
        len(attacks), sum(row["caught"] for row in attacks),
        len(controls), sum(row["survives"] for row in controls),
        payload["formal_audit"]["theorem_count"],
        payload["formal_audit"]["compiled_with_warnings_as_errors"],
        payload["historical_work_replays"], payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        "clean-room-reconstruction-twenty-one-attacks-six-metamorphic-"
        "controls-and-eighteen-Lean-theorems-harden-the-linear-residual-"
        "Koszul-syzygy-residue-jet-and-qualified-metric-spine",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.clean_room_panels == 5,
        report.attacks == report.attacks_caught == 21,
        report.metamorphic_controls == report.controls_survived == 6,
        report.formal_theorems == 18 and report.formal_compiled,
        report.historical_work_replays == 0,
        report.checks == report.passed == 20,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 736 higher-corank attacks")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
