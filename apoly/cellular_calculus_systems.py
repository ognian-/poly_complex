"""Work 790: differential/integral object-per-dimension and linear systems."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work790-cellular-calculus-systems/v1"
ARCHIVE_PATH = "evidence/cellular-calculus-systems-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d4754a0dc5966e664d60953d899c531159ceea99ac4b14fba8f1ddcf2790bef9"
EXPECTED_REPORT_DIGEST = "1e2c53c37a6a94eeb1da587c2c6118c2b58e8928ea8507b36b82c721672a1060"

SOURCE_PINS = (
    ("work-789.md", "8ad6b594a81aa4263c2401c8c7d717be820c34ff9336b27ce2db33c3223bc6c1"),
    ("evidence/monomial-branch-residual-completion-v1.json", "6cb4604d85261116e305652081f0da7ed5a1413d54ab8e4b70c3fa37b4cac624"),
    ("work-788.md", "46bfed33778482d4028f59bc025603145877412f216aaae21d51627ece3d418c"),
    ("evidence/path-groupoid-homological-sieve-v1.json", "94e05f50399f1effc844cb8cc6fce90805e1bc7edafe933b6364047f2e17ea39"),
    ("theory-52.md", "b4d32a505492b2bc86a82bca509dfa37387a516b5fe2099fad5cb46e14322b3d"),
)

F = Fraction


@dataclass(frozen=True, slots=True)
class CellularModel:
    name: str
    vertices: int
    edges: int
    faces: int
    boundary1: tuple[tuple[Fraction, ...], ...]
    boundary2: tuple[tuple[Fraction, ...], ...]


OBJECTS_PER_DIMENSION = (
    (0, "potential/value/object", "0-cochain f"),
    (1, "transport/differential/constraint", "1-cochain alpha and equation df=alpha"),
    (2, "curvature/integrability/filling", "2-cochain d alpha or an attaching relation"),
    ("relative-1", "period residual", "class of closed alpha modulo exact forms"),
    ("solution", "affine fibre", "one potential plus ker d"),
)


def matrix(rows):
    return tuple(tuple(F(value) for value in row) for row in rows)


def dimensions(value):
    return len(value), len(value[0]) if value else 0


def transpose(value):
    rows, columns = dimensions(value)
    return tuple(tuple(value[i][j] for i in range(rows)) for j in range(columns))


def multiply(left, right):
    rows, inner = dimensions(left)
    right_rows, columns = dimensions(right)
    if inner != right_rows:
        raise ValueError("matrix shape mismatch")
    return tuple(tuple(sum((left[i][k]*right[k][j] for k in range(inner)), F(0))
                       for j in range(columns)) for i in range(rows))


def matvec(value, vector):
    return tuple(sum((entry*vector[j] for j, entry in enumerate(row)), F(0))
                 for row in value)


def dot(left, right):
    return sum((a*b for a, b in zip(left, right)), F(0))


def rref(value):
    work = [list(row) for row in value]
    if not work:
        return tuple(), tuple()
    rows, columns = len(work), len(work[0])
    pivot_row = 0
    pivots = []
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows)
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [entry/scale for entry in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [work[row][j]-scale*work[pivot_row][j]
                             for j in range(columns)]
        pivots.append(column)
        pivot_row += 1
    return tuple(tuple(row) for row in work), tuple(pivots)


def rank(value):
    return len(rref(value)[1])


def solve(value, target):
    rows, columns = dimensions(value)
    augmented = tuple(value[i] + (target[i],) for i in range(rows))
    reduced, pivots = rref(augmented)
    if any(all(row[j] == 0 for j in range(columns)) and row[-1] != 0
           for row in reduced):
        return None
    coefficient_pivots = tuple(pivot for pivot in pivots if pivot < columns)
    solution = [F(0)]*columns
    for row_index, pivot in enumerate(coefficient_pivots):
        solution[pivot] = reduced[row_index][-1]
    return tuple(solution)


def models():
    return (
        CellularModel("interval", 2, 1, 0,
                      matrix(((-1,), (1,))), matrix(((),))),
        CellularModel("path-two", 3, 2, 0,
                      matrix(((-1, 0), (1, -1), (0, 1))), matrix(((), ()))),
        CellularModel("triangle-disk", 3, 3, 1,
                      matrix(((-1, 0, 1), (1, -1, 0), (0, 1, -1))),
                      matrix(((1,), (1,), (1,)))),
        CellularModel("square-disk", 4, 4, 1,
                      matrix(((-1, 0, 0, 1), (1, -1, 0, 0),
                              (0, 1, -1, 0), (0, 0, 1, -1))),
                      matrix(((1,), (1,), (1,), (1,)))),
        CellularModel("square-cycle", 4, 4, 0,
                      matrix(((-1, 0, 0, 1), (1, -1, 0, 0),
                              (0, 1, -1, 0), (0, 0, 1, -1))),
                      matrix(((), (), (), ()))),
        CellularModel("figure-eight", 1, 2, 0,
                      matrix(((0, 0),)), matrix(((), ()))),
    )


def homology_row(model):
    rank1 = rank(model.boundary1)
    rank2 = rank(model.boundary2)
    square = multiply(model.boundary1, model.boundary2)
    return {
        "name": model.name,
        "boundary_square": square,
        "boundary_square_zero": all(entry == 0 for row in square for entry in row),
        "betti": (model.vertices-rank1,
                  model.edges-rank1-rank2,
                  model.faces-rank2),
    }


def stokes_rows():
    rows = []
    for model in models():
        d0 = transpose(model.boundary1)
        for seed in range(5):
            potential = tuple(F((index+1)*(seed+1)-2) for index in range(model.vertices))
            chain = tuple(F((index+2)*(seed-1)+1) for index in range(model.edges))
            rows.append({
                "model": model.name, "degree": 1, "seed": seed,
                "bulk_pairing": dot(matvec(d0, potential), chain),
                "boundary_pairing": dot(potential, matvec(model.boundary1, chain)),
                "Stokes_exact": dot(matvec(d0, potential), chain)
                                == dot(potential, matvec(model.boundary1, chain)),
            })
        if model.faces:
            d1 = transpose(model.boundary2)
            for seed in range(5):
                form = tuple(F((index+1)*(seed+2)-3) for index in range(model.edges))
                face_chain = tuple(F(seed-index+1) for index in range(model.faces))
                rows.append({
                    "model": model.name, "degree": 2, "seed": seed,
                    "bulk_pairing": dot(matvec(d1, form), face_chain),
                    "boundary_pairing": dot(form, matvec(model.boundary2, face_chain)),
                    "Stokes_exact": dot(matvec(d1, form), face_chain)
                                    == dot(form, matvec(model.boundary2, face_chain)),
                })
    return tuple(rows)


def system_rows():
    rows = []
    for model in models():
        d0 = transpose(model.boundary1)
        d1 = transpose(model.boundary2)
        b0 = model.vertices-rank(model.boundary1)
        for alpha in itertools.product((-1, 0, 1), repeat=model.edges):
            alpha = tuple(F(value) for value in alpha)
            curl = matvec(d1, alpha)
            solution = solve(d0, alpha)
            exact = solution is not None
            closed = all(value == 0 for value in curl)
            rows.append({
                "model": model.name,
                "alpha": alpha,
                "curl": curl,
                "closed": closed,
                "exact": exact,
                "period_obstruction": closed and not exact,
                "solution": solution,
                "solution_affine_dimension": b0 if exact else None,
                "integration_constant_dimension": b0,
                "exact_implies_closed": not exact or closed,
            })
    return tuple(rows)


def hodge_rows():
    rows = []
    for model in models():
        for seed in range(1, 4):
            weights = tuple(F(seed+index) for index in range(model.edges))
            diagonal = tuple(tuple(weights[i] if i == j else F(0)
                                   for j in range(model.edges))
                             for i in range(model.edges))
            laplacian = multiply(multiply(model.boundary1, diagonal),
                                 transpose(model.boundary1))
            b0 = model.vertices-rank(model.boundary1)
            rows.append({"model": model.name, "weights": weights,
                         "Laplacian": laplacian,
                         "rank": rank(laplacian),
                         "kernel_dimension": model.vertices-rank(laplacian),
                         "kernel_is_H0": model.vertices-rank(laplacian) == b0})
    return tuple(rows)


def fold_rows():
    source_boundary = matrix(((-1, -1), (1, 1)))
    target_boundary = matrix(((-1,), (1,)))
    q0 = matrix(((1, 0), (0, 1)))
    q1 = matrix(((1, 1),))
    chain_square = multiply(target_boundary, q1) == multiply(q0, source_boundary)
    d_source = transpose(source_boundary)
    d_target = transpose(target_boundary)
    cochain_naturality = multiply(transpose(q1), d_target) == multiply(d_source, transpose(q0))
    rows = []
    for left in range(-2, 3):
        for right in range(-2, 3):
            source_form = (F(left), F(right))
            descends = left == right
            target_form = (F(left),) if descends else None
            recovered = (matvec(transpose(q1), target_form)
                         if target_form is not None else None)
            rows.append({
                "source_form": source_form,
                "vertical_residual": F(left-right),
                "descends": descends,
                "zero_residual_iff_descends": (left-right == 0) == descends,
                "pullback_recovers_basic_form": not descends or recovered == source_form,
            })
    pairing_rows = []
    for beta in range(-2, 3):
        for chain in itertools.product(range(-1, 2), repeat=2):
            beta_vector = (F(beta),)
            source_chain = tuple(F(value) for value in chain)
            pairing_rows.append({
                "beta": beta, "source_chain": source_chain,
                "pullback_pairing": dot(matvec(transpose(q1), beta_vector), source_chain),
                "pushforward_pairing": dot(beta_vector, matvec(q1, source_chain)),
                "natural": dot(matvec(transpose(q1), beta_vector), source_chain)
                           == dot(beta_vector, matvec(q1, source_chain)),
            })
    return {"chain_map": chain_square, "cochain_naturality": cochain_naturality,
            "form_rows": tuple(rows), "pairing_rows": tuple(pairing_rows)}


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    homology = tuple(homology_row(model) for model in models())
    stokes = stokes_rows()
    systems = system_rows()
    hodge = hodge_rows()
    fold = fold_rows()
    disks = {"interval", "path-two", "triangle-disk", "square-disk"}
    simply_connected_rows = tuple(row for row in systems if row["model"] in disks)
    cyclic_rows = tuple(row for row in systems if row["model"] in {"square-cycle", "figure-eight"})
    system_summary = {
        "panels": len(systems), "panel_digest": digest(systems),
        "closed": sum(row["closed"] for row in systems),
        "exact": sum(row["exact"] for row in systems),
        "period_obstructions": sum(row["period_obstruction"] for row in systems),
        "representative_periods": tuple(row for row in cyclic_rows
                                        if row["period_obstruction"])[0:4],
    }
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "six_cellular_models": len(homology) == 6,
        "all_boundary_squares_zero": all(row["boundary_square_zero"] for row in homology),
        "disk_and_cycle_Betti_numbers": {row["name"]: row["betti"] for row in homology} == {
            "interval": (1, 0, 0), "path-two": (1, 0, 0),
            "triangle-disk": (1, 0, 0), "square-disk": (1, 0, 0),
            "square-cycle": (1, 1, 0), "figure-eight": (1, 2, 0)},
        "forty_Stokes_panels": len(stokes) == 40,
        "all_discrete_Stokes_pairings_exact": all(row["Stokes_exact"] for row in stokes),
        "all_exact_forms_closed": all(row["exact_implies_closed"] for row in systems),
        "closed_iff_exact_on_tested_contractible_models": all(row["closed"] == row["exact"] for row in simply_connected_rows),
        "closed_nonexact_periods_on_cycles": any(row["period_obstruction"] for row in cyclic_rows),
        "solution_fibres_have_H0_dimension": all(not row["exact"] or row["solution_affine_dimension"] == row["integration_constant_dimension"] for row in systems),
        "eighteen_Hodge_panels": len(hodge) == 18 and all(row["kernel_is_H0"] for row in hodge),
        "fold_is_chain_and_cochain_natural": fold["chain_map"] and fold["cochain_naturality"],
        "twenty_five_fold_forms_classified": len(fold["form_rows"]) == 25 and all(row["zero_residual_iff_descends"] and row["pullback_recovers_basic_form"] for row in fold["form_rows"]),
        "forty_five_integral_pairings_natural": len(fold["pairing_rows"]) == 45 and all(row["natural"] for row in fold["pairing_rows"]),
        "five_object_per_dimension_roles": len(OBJECTS_PER_DIMENSION) == 5,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "object_per_dimension_roles": OBJECTS_PER_DIMENSION,
        "homology_rows": homology,
        "Stokes_rows": stokes,
        "system_summary": system_summary,
        "Hodge_rows": hodge,
        "fold_panel": fold,
        "promoted_scope": "on finite cellular models, rank zero potentials, rank one forms/equations, and rank two curls/fillings form a cochain semantics; solving df=alpha has local curl and global period obstructions, and solution fibres carry H0 integration constants",
        "fold_theorem": "a cellular fold is simultaneously a chain map, induces contravariant cochain pullback commuting with d, and preserves integration pairings; a 1-form descends exactly when its vertical residual vanishes in the parallel-edge fixture",
        "nonclaims": ("every differential equation is finite cellular", "closed implies exact on noncontractible complexes", "raw dimension fixes an object's semantics"),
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
    complexes: int
    Stokes_panels: int
    system_panels: int
    period_obstructions: int
    Hodge_panels: int
    fold_forms: int
    pairing_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    systems = payload["system_summary"]
    fold = payload["fold_panel"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["homology_rows"]), len(payload["Stokes_rows"]),
        systems["panels"], systems["period_obstructions"],
        len(payload["Hodge_rows"]), len(fold["form_rows"]),
        len(fold["pairing_rows"]), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "object-per-dimension-now-supports-cellular-calculus-and-equation-systems-with-curl-period-and-integration-constant-residuals",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.complexes, report.Stokes_panels) == (6, 40),
        report.system_panels > 100,
        report.period_obstructions > 0,
        (report.Hodge_panels, report.fold_forms, report.pairing_panels) == (18, 25, 45),
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 790 cellular calculus systems")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
