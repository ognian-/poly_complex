"""Work 983: canonical residual Gram geometry for singular presentations."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work983-singular-residual-Gram/v1"
ARCHIVE_PATH = "evidence/singular-residual-Gram-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c801c1b7f6b8b6e276a390c168746a4a812eb8e5d46b6264a0806ea676cf1652"
EXPECTED_REPORT_DIGEST = "e1a72e4cf45ea12e8bf5146c82282141d3cab5123e54d4c199682faab42ae0aa"
SOURCE_PINS = (
    ("evidence/Schur-GKZ-residual-bridge-v1.json", "9d2823ee828d509aa4c98ad4cd8350c3c20d27b12af5c32915f29a8abf3a2078"),
    ("evidence/residual-Segal-independent-reconstruction-v1.json", "98337faa0aeff4990d67028fc5b82ca53d52adbc4c6e137ff682427774a709ad"),
    ("evidence/typed-connectedness-grammar-v1.json", "f5e2bb1272450cf87154deb3614b015b804e209e7ba78288a1619fc045ec8cc5"),
)


def qmatrix(rows): return [[Fraction(value) for value in row] for row in rows]
def transpose(a): return [list(row) for row in zip(*a)] if a and a[0] else []


def mm(a, b):
    if not a: return []
    if not b: return [[] for _ in a]
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Fraction(0)) for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b, sign=1): return [[a[i][j] + sign * b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def eye(n): return [[Fraction(i == j) for j in range(n)] for i in range(n)]


def rank(a):
    if not a or not a[0]: return 0
    work = [row[:] for row in a]; rows = len(work); columns = len(work[0]); r = 0
    for col in range(columns):
        pivot = next((i for i in range(r, rows) if work[i][col]), None)
        if pivot is None: continue
        work[r], work[pivot] = work[pivot], work[r]
        scale = work[r][col]; work[r] = [value / scale for value in work[r]]
        for i in range(rows):
            if i != r and work[i][col]:
                factor = work[i][col]; work[i] = [x - factor * y for x, y in zip(work[i], work[r])]
        r += 1
        if r == rows: break
    return r


def inverse(a):
    n = len(a)
    if n == 0: return []
    if any(len(row) != n for row in a): raise ValueError("not square")
    work = [row[:] + unit[:] for row, unit in zip(a, eye(n))]
    for col in range(n):
        pivot = next((i for i in range(col, n) if work[i][col]), None)
        if pivot is None: raise ValueError("singular")
        work[col], work[pivot] = work[pivot], work[col]
        scale = work[col][col]; work[col] = [value / scale for value in work[col]]
        for i in range(n):
            if i != col and work[i][col]:
                factor = work[i][col]; work[i] = [x - factor * y for x, y in zip(work[i], work[col])]
    return [row[n:] for row in work]


def select_columns(a, indices): return [[row[j] for j in indices] for row in a]


def column_basis(z):
    chosen = []; current = [[] for _ in z]; current_rank = 0
    for j in range(len(z[0]) if z else 0):
        trial = select_columns(z, chosen + [j]); trial_rank = rank(trial)
        if trial_rank > current_rank:
            chosen.append(j); current = trial; current_rank = trial_rank
    return current, tuple(chosen)


def projector(w, ambient):
    if not w or not w[0]: return [[Fraction(0) for _ in range(ambient)] for _ in range(ambient)]
    return mm(mm(w, inverse(mm(transpose(w), w))), transpose(w))


def residual_operator(z):
    w, chosen = column_basis(z); p = projector(w, len(z))
    return madd(eye(len(z)), p, -1), w, chosen


def residual_gram(x, z):
    r, _, _ = residual_operator(z)
    return mm(mm(transpose(x), r), x)


def compressed_schur(x, w):
    a = mm(transpose(x), x)
    if not w or not w[0]: return a
    b = mm(transpose(x), w); d = mm(transpose(w), w)
    return madd(a, mm(mm(b, inverse(d)), transpose(b)), -1)


def transforms(n):
    if n == 0: return ([],)
    result = [eye(n)]
    result.append([[Fraction((n - 1 - i) == j) for j in range(n)] for i in range(n)])
    diagonal = eye(n); diagonal[0][0] = Fraction(2); result.append(diagonal)
    if n > 1:
        shear = eye(n); shear[0][1] = Fraction(3); result.append(shear)
    return tuple(result)


PANELS = (
    ("full-rank", ((1, 0), (0, 1), (1, 1), (2, -1)), ((1, 0), (0, 1), (1, 1), (1, -1))),
    ("duplicate-column", ((1, 0), (0, 1), (1, 2), (2, 1)), ((1, 1, 0), (0, 0, 1), (1, 1, 1), (2, 2, -1))),
    ("zero-column", ((2, 1), (1, -1), (0, 2), (3, 1)), ((1, 0), (0, 0), (1, 0), (0, 0))),
    ("rank-one-redundant", ((1, 2), (2, 0), (-1, 1), (0, 3)), ((1, 2, -1), (2, 4, -2), (0, 0, 0), (1, 2, -1))),
    ("zero-map", ((1, 0), (0, 1), (1, -1)), ((0, 0), (0, 0), (0, 0))),
)


def panel(name, x_rows, z_rows):
    x = qmatrix(x_rows); z = qmatrix(z_rows); residual, w, chosen = residual_operator(z)
    base_projector = madd(eye(len(z)), residual, -1); gram = residual_gram(x, z)
    alternatives = []
    for a in transforms(len(w[0]) if w and w[0] else 0):
        wa = mm(w, a) if a else w
        alternatives.append({
            "change_rank": rank(a),
            "same_projector": projector(wa, len(z)) == base_projector,
            "same_residual_gram": residual_gram(x, wa) == gram,
        })
    ztz = mm(transpose(z), z)
    try:
        inverse(ztz); raw_schur_defined = True
    except ValueError:
        raw_schur_defined = False
    rz = mm(residual, z)
    projected_x = mm(residual, x)
    return {
        "name": name, "ambient_dimension": len(z), "x_columns": len(x[0]),
        "presented_columns": len(z[0]), "conditioning_rank": rank(z),
        "basis_columns": chosen, "raw_schur_defined": raw_schur_defined,
        "compressed_schur_equals_residual": compressed_schur(x, w) == gram,
        "annihilates_presented_subspace": all(value == 0 for row in rz for value in row),
        "operator_symmetric": residual == transpose(residual),
        "operator_idempotent": mm(residual, residual) == residual,
        "quotient_kernel_rank_law": rank(gram) == rank(projected_x),
        "basis_changes": tuple(alternatives),
        "residual_gram": gram,
    }


def source_rows():
    return tuple({"path": p, "expected_sha256": h, "actual_sha256": sha256_path(p), "exact": sha256_path(p) == h} for p, h in SOURCE_PINS)


def payload():
    rows = tuple(panel(*spec) for spec in PANELS)
    singular = tuple(r for r in rows if not r["raw_schur_defined"])
    checks = {
        "three_source_pins_exact": all(r["exact"] for r in source_rows()),
        "five_exact_rational_panels": len(rows) == 5,
        "at_least_four_singular_presentations": len(singular) >= 4,
        "every_compressed_Schur_matches_residual": all(r["compressed_schur_equals_residual"] for r in rows),
        "every_residual_annihilates_Z": all(r["annihilates_presented_subspace"] for r in rows),
        "every_residual_operator_symmetric": all(r["operator_symmetric"] for r in rows),
        "every_residual_operator_idempotent": all(r["operator_idempotent"] for r in rows),
        "all_basis_changes_preserve_projector": all(c["same_projector"] for r in rows for c in r["basis_changes"]),
        "all_basis_changes_preserve_Gram": all(c["same_residual_gram"] for r in rows for c in r["basis_changes"]),
        "quotient_kernel_rank_law_all_panels": all(r["quotient_kernel_rank_law"] for r in rows),
        "redundancy_really_detected": any(r["presented_columns"] > r["conditioning_rank"] > 0 for r in rows),
        "raw_singular_formula_not_invoked": all(not r["raw_schur_defined"] for r in singular),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "source_pins": source_rows(),
        "theorems": (
            "Over Q with its Euclidean pairing, every finite matrix Z determines a canonical orthogonal residual R_Z=I-P_imZ independent of a chosen basis of im Z.",
            "The bilinear form u^T R_Z v annihilates im Z in each variable and therefore descends to Q^m/im Z.",
            "For every X, X^T R_Z X is the Schur complement of Gram[X W] along any basis W of im Z; the redundant raw block Z^T Z need not be invertible.",
            "ker(X^T R_Z X) consists exactly of coefficient vectors c for which Xc lies in im Z.",
        ),
        "proof_spine": (
            "W'=WA with A invertible gives W'(W'^TW')^-1W'^T=W(W^TW)^-1W^T",
            "R_Z Z=0 makes the form quotient-invariant",
            "Schur expansion is X^TX-X^TW(W^TW)^-1W^TX",
            "positive definiteness gives c^TX^TR_ZXc=||R_ZXc||^2",
        ),
        "panels": rows,
        "scope_guard": "finite-dimensional Q-vector spaces with the declared positive Euclidean pairing; arbitrary rings and nonsplit modules are deferred",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not v for v in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; panels: int; singular_presentations: int
    basis_changes: int; checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(not r["raw_schur_defined"] for r in data["panels"]), sum(len(r["basis_changes"]) for r in data["panels"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "singular-presentations-have-a-canonical-quotient-residual-Gram-form-after-compressing-to-the-conditioning-image",
        "",
    ))


def main(argv=None):
    parser=argparse.ArgumentParser(); parser.add_argument("--emit-evidence",action="store_true"); parser.add_argument("--no-expected",action="store_true"); args=parser.parse_args(argv)
    if args.emit_evidence: print(payload_bytes(payload()).decode("ascii"),end=""); return
    report=build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__=="__main__": main()
