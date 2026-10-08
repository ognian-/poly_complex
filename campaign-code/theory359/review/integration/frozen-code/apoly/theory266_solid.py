"""Exact finite witnesses for the all-index Theory266 solid proof.

The matrix checker uses integer/rational POLYNOMIALS, not numerical jets.
Finite nilpotence and denominator pilots supplement the manuscript proofs;
they do not evaluate a solid category or recognize arbitrary infinite arrays.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "7f8af1f48d5d5d54c1e6497b3935e9834229eb29"
SOURCE = ROOT.parent / "poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex"
SOURCE_SHA256 = "ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c"


def natural(value, name, bound=64, positive=False):
    if type(value) is not int or not (1 if positive else 0) <= value <= bound:
        raise ValueError(f"{name}: exact integer in allowed range required")
    return value


@dataclass(eq=True)
class PolyMatrix:
    """Sparse polynomial matrix; key=(row,column,t degree), exact coefficients."""
    rows: int
    cols: int
    data: dict

    def __post_init__(self):
        natural(self.rows, "rows", 256)
        natural(self.cols, "columns", 256)
        clean = {}
        for key, coefficient in self.data.items():
            if not isinstance(key, tuple) or len(key) != 3:
                raise ValueError("polynomial matrix key must be a triple")
            r, c, d = key
            natural(r, "row", 255)
            natural(c, "column", 255)
            natural(d, "degree", 256)
            if r >= self.rows or c >= self.cols:
                raise ValueError("matrix coordinate outside shape")
            if type(coefficient) not in (int, Fraction):
                raise ValueError("exact rational coefficient required")
            if coefficient:
                clean[key] = Fraction(coefficient)
        self.data = clean

    def __add__(self, other):
        if (self.rows, self.cols) != (other.rows, other.cols):
            raise ValueError("sum shape mismatch")
        data = dict(self.data)
        for key, value in other.data.items():
            data[key] = data.get(key, 0) + value
        return PolyMatrix(self.rows, self.cols, data)

    def __neg__(self):
        return PolyMatrix(self.rows, self.cols, {k: -v for k, v in self.data.items()})

    def __sub__(self, other):
        return self + -other

    def __matmul__(self, other):
        if self.cols != other.rows:
            raise ValueError("composition shape mismatch")
        indexed = {}
        for (r, c, d), value in other.data.items():
            indexed.setdefault(r, []).append((c, d, value))
        data = {}
        for (r, inner, d), value in self.data.items():
            for c, e, coefficient in indexed.get(inner, []):
                key = r, c, d + e
                data[key] = data.get(key, 0) + value * coefficient
        return PolyMatrix(self.rows, other.cols, data)

    def shift(self, degree):
        natural(degree, "degree shift", 128)
        return PolyMatrix(self.rows, self.cols,
                          {(r, c, d + degree): v for (r, c, d), v in self.data.items()})

    def scale(self, coefficient):
        if type(coefficient) not in (int, Fraction):
            raise ValueError("exact rational coefficient required")
        return PolyMatrix(self.rows, self.cols, {k: v * coefficient for k, v in self.data.items()})

    def truncate(self, precision):
        natural(precision, "precision", positive=True)
        return PolyMatrix(self.rows, self.cols,
                          {k: v for k, v in self.data.items() if k[2] < precision})

    def entry(self, row, col):
        return {d: v for (r, c, d), v in self.data.items() if (r, c) == (row, col)}


def zero(rows, cols):
    return PolyMatrix(rows, cols, {})


def identity(rank):
    return PolyMatrix(rank, rank, {(i, i, 0): 1 for i in range(rank)})


def projection(target, source):
    natural(target, "target rank", 32, positive=True)
    natural(source, "source rank", 32, positive=True)
    if target > source:
        raise ValueError("projection cannot increase rank")
    return PolyMatrix(target, source, {(i, i, 0): 1 for i in range(target)})


def blocks(a, b, c, d):
    if not (a.rows == b.rows and c.rows == d.rows and
            a.cols == c.cols and b.cols == d.cols):
        raise ValueError("block shape mismatch")
    data = {}
    for matrix, dr, dc in ((a, 0, 0), (b, 0, a.cols),
                           (c, a.rows, 0), (d, a.rows, a.cols)):
        data.update({(r + dr, col + dc, deg): value
                     for (r, col, deg), value in matrix.data.items()})
    return PolyMatrix(a.rows + c.rows, a.cols + b.cols, data)


def stage(m):
    natural(m, "stage", 16, positive=True)
    eye, nil = identity(m), zero(m, m)
    shear = blocks(eye, eye.shift(1).scale(m), nil, eye)
    shear_inverse = blocks(eye, eye.shift(1).scale(-m), nil, eye)
    inclusion = PolyMatrix(2 * m, m, {(i, i, 0): 1 for i in range(m)})
    projection_minus = PolyMatrix(m, 2 * m, {(i, i, 0): 1 for i in range(m)})
    return {"m": m, "D": blocks(eye.shift(m), eye.shift(1).scale(m), nil, eye),
            "Q": eye.shift(m), "Iminus": inclusion, "Izero": inclusion,
            "Pminus": projection_minus, "Pzero": projection_minus @ shear_inverse,
            "K": blocks(nil, nil, nil, eye), "U": shear, "Uinv": shear_inverse}


def bond(m):
    natural(m, "bond index", 15, positive=True)
    target, source = stage(m), stage(m + 1)
    r, nil = projection(m, m + 1), zero(m, m + 1)
    fminus = blocks(r.shift(1), r, r.shift(m + 1), r)
    fzero_unsheared = blocks(r, r.shift(m), r, r)
    t = blocks(nil, r, r, nil) @ source["Uinv"]
    return {"minus": fminus, "zero": target["U"] @ fzero_unsheared @ source["Uinv"],
            "gminus": r.shift(1), "gzero": r, "T": t,
            "Gminus": blocks(r.shift(1), nil, nil, r),
            "Gzero": target["U"] @ blocks(r, nil, nil, r) @ source["Uinv"]}


def compose(left, right):
    return {"minus": left["minus"] @ right["minus"],
            "zero": left["zero"] @ right["zero"]}


def transferred(target, morphism, source):
    return {"minus": target["Pminus"] @ morphism["minus"] @ source["Iminus"],
            "zero": target["Pzero"] @ morphism["zero"] @ source["Izero"]}


def alpha(target, left, middle, right, source):
    return target["Pminus"] @ left["minus"] @ middle["K"] @ right["zero"] @ source["Izero"]


def require_equal(actual, expected, label):
    if actual != expected:
        raise ValueError(f"exact polynomial identity failed: {label}")


def stage_check(m):
    a = stage(m)
    eye, bigeye = identity(m), identity(2 * m)
    require_equal(a["U"] @ a["Uinv"], bigeye, "shear inverse")
    for degree in ("minus", "zero"):
        require_equal(a["P" + degree] @ a["I" + degree], eye, "PI")
    require_equal(a["D"] @ a["Iminus"], a["Izero"] @ a["Q"], "DI=IQ")
    require_equal(a["Pzero"] @ a["D"], a["Q"] @ a["Pminus"], "PD=QP")
    require_equal(a["K"] @ a["D"], bigeye - a["Iminus"] @ a["Pminus"], "Kd=1-IP minus")
    require_equal(a["D"] @ a["K"], bigeye - a["Izero"] @ a["Pzero"], "dK=1-IP zero")
    require_equal(a["K"] @ a["Izero"], zero(2 * m, m), "KI")
    require_equal(a["Pminus"] @ a["K"], zero(m, 2 * m), "PK")
    return a


def tower_check(m):
    a, b, c, d = (stage_check(m + i) for i in range(4))
    f, g, h = (bond(m + i) for i in range(3))
    require_equal(a["D"] @ f["minus"], f["zero"] @ b["D"], "chain bond")
    require_equal(f["minus"] - f["Gminus"], f["T"] @ b["D"], "supplied homotopy minus")
    require_equal(f["zero"] - f["Gzero"], a["D"] @ f["T"], "supplied homotopy zero")
    phi = transferred(a, f, b)
    require_equal(phi["minus"], f["gminus"], "transferred bond minus")
    require_equal(phi["zero"], f["gzero"], "transferred bond zero")
    j, v = f["T"] @ b["Izero"], a["Pminus"] @ f["T"]
    require_equal(f["minus"] @ b["Iminus"] - a["Iminus"] @ phi["minus"],
                  j @ b["Q"], "inclusion naturality minus")
    require_equal(f["zero"] @ b["Izero"] - a["Izero"] @ phi["zero"],
                  a["D"] @ j, "inclusion naturality zero")
    require_equal(a["Pminus"] @ f["minus"] - phi["minus"] @ b["Pminus"],
                  v @ b["D"], "projection naturality minus")
    require_equal(a["Pzero"] @ f["zero"] - phi["zero"] @ b["Pzero"],
                  a["Q"] @ v, "projection naturality zero")
    if not j.data or not v.data:
        raise ValueError("naturality homotopies unexpectedly zero")
    fg, gh = compose(f, g), compose(g, h)
    phi_g, phi_h = transferred(b, g, c), transferred(c, h, d)
    phi_fg = transferred(a, fg, c)
    a_fg = alpha(a, f, b, g, c)
    r2 = projection(m, m + 2)
    require_equal(a_fg, r2, "nonzero binary filler")
    defect_minus = phi_fg["minus"] - phi["minus"] @ phi_g["minus"]
    defect_zero = phi_fg["zero"] - phi["zero"] @ phi_g["zero"]
    require_equal(defect_minus, a_fg @ c["Q"], "binary boundary minus")
    require_equal(defect_zero, a["Q"] @ a_fg, "binary boundary zero")
    require_equal(defect_minus, r2.shift(m + 2), "nonzero binary defect minus")
    require_equal(defect_zero, r2.shift(m), "nonzero binary defect zero")
    triple_defect = (alpha(a, fg, c, h, d) + a_fg @ phi_h["zero"]
                    - alpha(a, f, b, gh, d)
                    - phi["minus"] @ alpha(b, g, c, h, d))
    require_equal(triple_defect, zero(m, m + 3), "triple alpha pasting")
    require_equal(compose(fg, h)["minus"], compose(f, gh)["minus"], "strict associativity minus")
    require_equal(compose(fg, h)["zero"], compose(f, gh)["zero"], "strict associativity zero")
    matrices = [a["D"], f["minus"], f["zero"], j, v, a_fg]
    if any(value.denominator != 1 for matrix in matrices for value in matrix.data.values()):
        raise ValueError("integral model acquired denominators")
    return {"stage": m, "core_rank_each_degree": m,
            "torsion_exponent": m, "all_untruncated_polynomial_identities": True,
            "integral_coefficients": True, "naturality_homotopies_nonzero": True,
            "alpha_00": {str(k): str(v) for k, v in a_fg.entry(0, 0).items()},
            "binary_defect_minus_00": {str(k): str(v) for k, v in defect_minus.entry(0, 0).items()},
            "binary_defect_zero_00": {str(k): str(v) for k, v in defect_zero.entry(0, 0).items()},
            "triple_pasting_exact": True}


def nilpotent_inverse_check(precision, rows=3):
    """Check (1-t shift) sum_(k<a)(t shift)^k = 1 mod t^a.

    The all-index nilpotence proof in the manuscript does not use rows.
    This finite window is only a rational/integer implementation pilot.
    """
    natural(precision, "precision", positive=True)
    natural(rows, "row count", 128, positive=True)
    shift = PolyMatrix(rows, rows, {(i, i + 1, 1): 1 for i in range(rows - 1)})
    inv, power = zero(rows, rows), identity(rows)
    for _ in range(precision):
        inv = inv + power
        power = (power @ shift).truncate(precision)
    require_equal(power, zero(rows, rows), "nilpotent power")
    require_equal(((identity(rows) - shift) @ inv).truncate(precision), identity(rows), "nilpotent right inverse")
    require_equal((inv @ (identity(rows) - shift)).truncate(precision), identity(rows), "nilpotent left inverse")
    return {"t_precision": precision, "finite_window_rows": rows,
            "inverse_terms": precision, "checked": True,
            "all_index_proof_from_finite_window": False}


@dataclass(frozen=True)
class DenominatorArray:
    """Typed all-index family p^(-(c + r*(a-1) + s*j)), a>=1, j>=0."""
    p: int = 2
    c: int = 0
    r: int = 0
    s: int = 0

    def __post_init__(self):
        if type(self.p) is not int or self.p not in (2, 3, 5, 7):
            raise ValueError("supported exact prime required")
        for name in ("c", "r", "s"):
            natural(getattr(self, name), name, 16)

    def coefficient(self, row, degree):
        natural(row, "row", 1024, positive=True)
        natural(degree, "degree", 1024)
        return Fraction(1, self.p ** (self.c + self.r * (row - 1) + self.s * degree))

    def finite_stage_bound(self, m):
        natural(m, "stage", 64, positive=True)
        return self.c + (self.r + self.s) * (m - 1)

    def membership(self):
        return {"X_global_bound": self.r == self.s == 0,
                "Y_bound_per_degree": self.r == 0, "Z_unrestricted": True}

    def global_falsifier(self, claimed_bound):
        natural(claimed_bound, "claimed bound", 64)
        if self.c > claimed_bound:
            return 1, 0
        if self.r:
            return claimed_bound + 2, 0
        if self.s:
            return 1, claimed_bound + 1
        return None


def quotient_tower_check(max_stage=8):
    """Literal compatible finite coordinates, never a test for global bounds."""
    natural(max_stage, "max stage", 32, positive=True)
    families = {"bounded": DenominatorArray(c=2),
                "degree_growth": DenominatorArray(s=1),
                "row_growth": DenominatorArray(r=1),
                "mixed": DenominatorArray(r=1, s=1)}
    out = {}
    for name, family in families.items():
        for m in range(1, max_stage + 1):
            bound = family.finite_stage_bound(m)
            rectangle = [[family.coefficient(a, j) for j in range(m)]
                         for a in range(1, m + 1)]
            if any((family.p ** bound * x).denominator != 1 for row in rectangle for x in row):
                raise ValueError("finite-stage denominator bound failed")
            next_rectangle = [[family.coefficient(a, j) for j in range(m + 1)]
                              for a in range(1, m + 2)]
            if rectangle != [row[:m] for row in next_rectangle[:m]]:
                raise ValueError("quotient tower compatibility failed")
        falsifiers = []
        for claimed_bound in (0, 1, 4, 16, 64):
            point = family.global_falsifier(claimed_bound)
            if point is not None and (family.p ** claimed_bound * family.coefficient(*point)).denominator == 1:
                raise ValueError("claimed denominator falsifier is false")
            falsifiers.append({"bound": claimed_bound, "coordinate": point})
        out[name] = {"parameters": family.__dict__, "membership": family.membership(),
                     "compatible_finite_stages_checked": max_stage,
                     "all_finite_stages_have_a_bound": True,
                     "global_falsifiers": falsifiers}
    return out


def build():
    if sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_SHA256:
        raise ValueError("pinned source changed; explicit source audit required")
    paths = ("theory266-solid.md", "apoly/theory266_solid.py", "apoly/test_theory266_solid.py",
             "theory265-solid.md", "theory265-solid.json")
    return {"schema": "Theory266-nonstationary-integral-solid-v1",
            "baseline_commit": BASELINE,
            "pins": {path: sha256((ROOT / path).read_bytes()).hexdigest() for path in paths},
            "source": {"path": str(SOURCE), "sha256": SOURCE_SHA256,
                       "whole_file_read": True, "read_only": True},
            "proved_with_source_scoped_foundations": {
                "uniformly_bounded_finite_free_tower_solid_limit_compact": True,
                "integral_E_compact": True,
                "E_mod_t_a_object_equivalence": "iota(B/t^a)",
                "E_tensor_E_object_equivalence": "E",
                "growing_tower": "H_m=[B^m --t^m--> B^m]; bond=(t*projection,projection)",
                "distinct_stage_rank_and_annihilator": True,
                "completed_F_tower_actual_solid_limit": "R=product_solid E=P tensor E",
                "R_compact": True,
                "degree_minus_one_derived_limit_zero": "finite nilpotent inverse at each t^a; limits commute",
                "global_sections": "product_a Z[[t]][0]",
                "localization_limit_image": "one denominator clears every row and t degree",
                "localization_limit_not_equivalence": True,
                "localization_L_not_compact_over_B": True},
            "polynomial_pilots": [tower_check(m) for m in range(1, 9)],
            "nilpotent_pilots": [nilpotent_inverse_check(a, rows=a + 2) for a in (1, 2, 3, 8, 16)],
            "exact_rational_pilots": quotient_tower_check(),
            "authority": "receiver-local all-index proofs importing pinned solid foundations; supplemental exact pilots",
            "guards": ["one static finite-type B", "uniform cochain amplitude",
                       "strict integral polynomial stage and bonding maps",
                       "compact coefficient and uniformly bounded-above factors for tensor/limit exchange",
                       "completion filtration distinct from diagonal tower filtration"],
            "native_solid_category_evaluator": False,
            "finite_prefix_proves_infinite_comparison": False,
            "E_tensor_arbitrary_module_is_ordinary_t_completion": False,
            "arbitrary_nonstationary_algebraization": False,
            "full_higher_coherent_enhancement": False,
            "discrete_completion_solid_object_identified": False,
            "lean_verified": False, "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))
