"""Exact nonminimal Hom contraction and arity-three obstruction transport.

All coefficients are rational.  The executable uses normalized, augmented
shifted cochains: |sx|=|x|-1, D=-d, b2(sx,sy)=(-1)^|x| s(xy).
General proofs and the all-arity authority boundary are in theory313-hom.md.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cached_property, lru_cache
from itertools import product
import json

from theory312_rank_laws import (
    FiniteDGA, add, basis, heisenberg_contraction, linear, parity,
    rational_vector, rref_rank, scale, zero,
)


def sparse_add(out, key, value):
    if value:
        out[key] = out.get(key, Q(0)) + value
        if not out[key]:
            del out[key]


@dataclass(frozen=True)
class ComplexSDR:
    """A split finite cochain complex onto a zero-differential retract.

    Matrices are tuples of columns; k has degree -1 and Dk+kD=1-ip.
    """
    degrees: tuple
    differential: tuple
    h_degrees: tuple
    inclusion: tuple
    projection: tuple
    homotopy: tuple

    @property
    def dim(self): return len(self.degrees)

    @property
    def hdim(self): return len(self.h_degrees)

    def d(self, x): return linear(self.differential, x)
    def i(self, x): return linear(self.inclusion, x)
    def p(self, x): return linear(self.projection, x)
    def k(self, x): return linear(self.homotopy, x)
    @cached_property
    def e_columns(self): return tuple(self.i(col) for col in self.projection)

    def e(self, x): return linear(self.e_columns, x)

    def validate(self):
        if (type(self.degrees) is not tuple or not self.degrees or
                type(self.h_degrees) is not tuple or not self.h_degrees or
                any(type(d) is not int for d in self.degrees + self.h_degrees)):
            raise ValueError("nonempty exact integer gradings required")
        for columns, src, dst, shift in (
            (self.differential, self.degrees, self.degrees, 1),
            (self.inclusion, self.h_degrees, self.degrees, 0),
            (self.projection, self.degrees, self.h_degrees, 0),
            (self.homotopy, self.degrees, self.degrees, -1),
        ):
            if type(columns) is not tuple or len(columns) != len(src):
                raise ValueError("linear map shape")
            for j, column in enumerate(columns):
                rational_vector(column, len(dst))
                if any(q and dst[o] != src[j] + shift for o, q in enumerate(column)):
                    raise ValueError("linear map grading")
        for j in range(self.dim):
            x = basis(self.dim, j)
            if self.d(self.d(x)) != zero(self.dim):
                raise ValueError("D squared")
            if self.p(self.d(x)) != zero(self.hdim):
                raise ValueError("projection chain map")
            if add(self.d(self.k(x)), self.k(self.d(x))) != add(x, scale(-1, self.e(x))):
                raise ValueError("contraction identity")
            if self.k(self.k(x)) != zero(self.dim) or self.p(self.k(x)) != zero(self.hdim):
                raise ValueError("normalized homotopy")
        for j in range(self.hdim):
            x = basis(self.hdim, j)
            if self.p(self.i(x)) != x or self.d(self.i(x)) != zero(self.dim):
                raise ValueError("retraction or inclusion chain map")
            if self.k(self.i(x)) != zero(self.dim):
                raise ValueError("k i")
        return True

    def tensor_d(self, word):
        """Koszul differential on a tensor basis word."""
        result, prefix = {}, 0
        for j, a in enumerate(word):
            for b, q in enumerate(self.differential[a]):
                sparse_add(result, word[:j] + (b,) + word[j+1:], parity(prefix) * q)
            prefix += self.degrees[a]
        return result

    def tensor_e(self, word):
        return tensor_columns(self.e_columns, word)

    def tensor_k(self, word):
        """Sum e^tensor j tensor k tensor 1, INCLUDING degree -1 signs."""
        result, prefix_terms, prefix_degree = {}, {(): Q(1)}, 0
        for j, a in enumerate(word):
            for pre, c in prefix_terms.items():
                for b, q in enumerate(self.homotopy[a]):
                    sparse_add(result, pre + (b,) + word[j+1:], c * q * parity(prefix_degree))
            next_prefix = {}
            for pre, c in prefix_terms.items():
                for b, q in enumerate(self.e_columns[a]):
                    sparse_add(next_prefix, pre + (b,), c * q)
            prefix_terms = next_prefix
            prefix_degree += self.degrees[a]
        return result


def tensor_columns(columns, word):
    result = {(): Q(1)}
    for a in word:
        nxt = {}
        for pre, c in result.items():
            for b, q in enumerate(columns[a]):
                sparse_add(nxt, pre + (b,), c * q)
        result = nxt
    return result


def apply_word_map(fn, vector):
    result = {}
    for word, c in vector.items():
        for out, q in fn(word).items():
            sparse_add(result, out, c * q)
    return result


@dataclass(frozen=True)
class HomMap:
    arity: int
    degree: int
    # Sparse coordinates ((input word), output basis index) -> rational.
    entries: dict

    def scaled(self, coefficient):
        return HomMap(self.arity, self.degree,
                      {key: coefficient*q for key, q in self.entries.items() if coefficient*q})

    def plus(self, other):
        if (self.arity, self.degree) != (other.arity, other.degree):
            raise ValueError("Hom sum arity/degree mismatch")
        result = dict(self.entries)
        for key, q in other.entries.items(): sparse_add(result, key, q)
        return HomMap(self.arity, self.degree, result)

    def value(self, word, dim):
        return tuple(self.entries.get((tuple(word), j), Q(0)) for j in range(dim))


@dataclass(frozen=True)
class HomContraction:
    source: ComplexSDR
    target: ComplexSDR

    def __post_init__(self):
        self.source.validate()
        self.target.validate()

    def validate(self, f):
        if (type(f.arity) is not int or f.arity < 1 or
                type(f.degree) is not int or type(f.entries) is not dict):
            raise ValueError("Hom arity/degree/data shape")
        for (word, out), q in f.entries.items():
            if (type(word) is not tuple or len(word) != f.arity or
                any(type(j) is not int or not 0 <= j < self.source.dim for j in word) or
                type(out) is not int or not 0 <= out < self.target.dim or
                type(q) not in (int, Q)):
                raise ValueError("exact rational Hom coordinates")
            if q and self.target.degrees[out] != sum(self.source.degrees[j] for j in word) + f.degree:
                raise ValueError("Hom degree guard")
        return True

    def delta(self, f):
        self.validate(f)
        result = {}
        for (word, out), c in f.entries.items():
            for dest, q in enumerate(self.target.differential[out]):
                sparse_add(result, (word, dest), c*q)
            # Precompose with D_tensor by enumerating differential preimages.
            for j, b in enumerate(word):
                sign = -parity(f.degree + sum(self.source.degrees[a] for a in word[:j]))
                for a, col in enumerate(self.source.differential):
                    sparse_add(result, (word[:j] + (a,) + word[j+1:], out), sign*c*col[b])
        return HomMap(f.arity, f.degree+1, result)

    def project(self, f):
        """P(f)=p_W f i_V^tensor n, in cohomology coordinates."""
        self.validate(f)
        result = {}
        # Transposed inclusion expands each input coordinate function.
        i_transpose = tuple(tuple(col[j] for col in self.source.inclusion) for j in range(self.source.dim))
        for (word, out), c in f.entries.items():
            for hw, a in tensor_columns(i_transpose, word).items():
                for ho, b in enumerate(self.target.projection[out]):
                    sparse_add(result, (hw, ho), c*a*b)
        return HomMap(f.arity, f.degree, result)

    def include(self, f):
        result = {}
        p_transpose = tuple(tuple(col[j] for col in self.source.projection) for j in range(self.source.hdim))
        for (word, out), c in f.entries.items():
            if (len(word) != f.arity or any(type(j) is not int or not 0 <= j < self.source.hdim for j in word)
                    or type(out) is not int or not 0 <= out < self.target.hdim or type(c) not in (int, Q)):
                raise ValueError("cohomology Hom coordinates")
            if self.target.h_degrees[out] != sum(self.source.h_degrees[j] for j in word)+f.degree:
                raise ValueError("cohomology Hom degree guard")
            for sw, a in tensor_columns(p_transpose, word).items():
                for so, b in enumerate(self.target.inclusion[out]):
                    sparse_add(result, (sw, so), c*a*b)
        included = HomMap(f.arity, f.degree, result)
        self.validate(included)
        return included

    def k(self, f):
        """K(f)=k_W f+(-1)^|f| e_W f K_(V^tensor n)."""
        self.validate(f)
        result = {}
        for (word, out), c in f.entries.items():
            for dest, q in enumerate(self.target.homotopy[out]):
                sparse_add(result, (word, dest), c*q)
        # Exact finite transpose construction; no basis samples are inferred.
        by_word = {}
        for (word, out), c in f.entries.items():
            by_word.setdefault(word, []).append((out, c))
        for word in product(range(self.source.dim), repeat=f.arity):
            for intermediate, a in self.source.tensor_k(word).items():
                for out, c in by_word.get(intermediate, ()):
                    for dest, b in enumerate(self.target.e_columns[out]):
                        sparse_add(result, (word, dest), parity(f.degree)*a*b*c)
        return HomMap(f.arity, f.degree-1, result)

    def repair(self, residual):
        if self.delta(residual).entries:
            raise ValueError("residual is not delta-closed")
        obstruction = self.project(residual)
        primitive = self.k(residual)
        if self.delta(primitive).plus(self.include(obstruction)) != residual:
            raise AssertionError("contraction repair identity")
        return {"solvable": not obstruction.entries, "obstruction": obstruction, "primitive": primitive}


@lru_cache(maxsize=1)
def native_pair():
    """Two strict 14-dimensional DGAs with active acyclic multiplication.

    Both have du=v, ub=v. Only T has a*a=v. All pair-products not specified
    are zero, except units. S is additionally equipped with nonformal bn in
    native_receipt; the returned tables themselves are genuine strict DGAs.
    """
    c, masks = heisenberg_contraction()
    c.validate()
    m, n = len(masks), len(masks)+2
    a, b = masks.index(1), masks.index(2)
    u, v = m, m+1
    table = [[zero(n) for _ in range(n)] for _ in range(n)]
    for j, k in product(range(m), repeat=2):
        table[j][k] = c.product(basis(m, j), basis(m, k)) + zero(2)
    for j in (u, v): table[0][j] = table[j][0] = basis(n, j)
    table[u][b] = basis(n, v)
    ds = tuple(basis(n, v) if j == u else zero(n) for j in range(n))
    source = FiniteDGA(c.target_degrees+(1, 2), ds, tuple(map(tuple, table)), basis(n, 0))
    target_table = [list(row) for row in table]
    target_table[a][a] = basis(n, v)
    target = FiniteDGA(source.degrees, ds, tuple(map(tuple, target_table)), basis(n, 0))
    source.validate(); target.validate()
    # Work in the augmentation ideal; all higher components extend by zero
    # on unit inputs and f1 extends by f1(1)=1.
    rdim, hdim = n-1, m-1
    hs = tuple(scale(-1, basis(rdim, u-1)) if j == v-1 else zero(rdim) for j in range(rdim))
    sdr = ComplexSDR(tuple(d-1 for d in source.degrees[1:]),
        tuple(tuple(-q for q in col[1:]) for col in ds[1:]),
        tuple(d-1 for d in c.target_degrees[1:]),
        tuple(basis(rdim, j) for j in range(hdim)),
        tuple(basis(hdim, j) if j < hdim else zero(hdim) for j in range(rdim)), hs)
    sdr.validate()

    def binary(dga):
        entries = {}
        for j, k in product(range(rdim), repeat=2):
            for out, q in enumerate(dga.multiplication[j+1][k+1][1:]):
                sparse_add(entries, ((j, k), out), parity(dga.degrees[j+1])*q)
        return HomMap(2, 1, entries)

    higher = {}
    for args in product(range(hdim), repeat=3):
        for out, q in enumerate(c.transfer(tuple(j+1 for j in args))[1:]):
            sparse_add(higher, (args, out), q)
    labels = tuple("".join(s for bit, s in ((1,"a"),(2,"b"),(4,"c"),(8,"t")) if mask & bit)
                   for mask in masks[1:])+("u", "v")
    return {"source": source, "target": target, "sdr": sdr,
            "bs": binary(source), "bt": binary(target), "b3": HomMap(3, 1, higher),
            "labels": labels, "a": a-1, "b": b-1, "u": u-1, "v": v-1}


def arity_three_lower(g, bs, bt, sdr):
    """L_q(g)=g B2S-(-1)^q b2T(1 tensor g+g tensor 1).

    Uses the full tensor signs for every homogeneous degree q. In particular
    L_0 is lower-component dependence of R3, and delta L_-1=L_0 delta.
    """
    if g.arity != 2 or bs.arity != 2 or bt.arity != 2:
        raise ValueError("binary inputs required")
    result = {}
    for ((left, right), out), c in g.entries.items():
        for ((x, y), mid), q in bs.entries.items():
            if mid == left:
                sparse_add(result, ((x,y,right),out), c*q)
            if mid == right:
                sparse_add(result, ((left,x,y),out), c*q*parity(sdr.degrees[left]))
        for ((x, y), dest), q in bt.entries.items():
            if y == out:
                sparse_add(result, ((x,left,right),dest), -parity(g.degree*(1+sdr.degrees[x]))*c*q)
            if x == out:
                sparse_add(result, ((left,right,y),dest), -parity(g.degree)*c*q)
    return HomMap(3, g.degree+1, result)


def hom_parameter_count(degrees, target_degrees, arity, degree):
    return sum(sum(out == sum(degrees[j] for j in word)+degree for out in target_degrees)
               for word in product(range(len(degrees)), repeat=arity))


def hom_basis(hc, arity, degree):
    for word in product(range(hc.source.dim), repeat=arity):
        for out, target_degree in enumerate(hc.target.degrees):
            if target_degree == sum(hc.source.degrees[j] for j in word)+degree:
                yield HomMap(arity, degree, {(word,out): Q(1)})


def differential_rank(hc, arity, degree):
    """Exact sparse column elimination, over all homogeneous Hom coordinates."""
    pivots = {}
    for coordinate in hom_basis(hc,arity,degree):
        column = dict(hc.delta(coordinate).entries)
        while column:
            pivot = min(column)
            coefficient = column[pivot]
            if pivot not in pivots:
                pivots[pivot] = {key: q/coefficient for key,q in column.items()}
                break
            for key,q in pivots[pivot].items(): sparse_add(column,key,-coefficient*q)
    return len(pivots)


def named_value(f, word, data):
    return {label: str(q) for label, q in zip(data["labels"], f.value(word, data["sdr"].dim)) if q}


def native_receipt():
    data = native_pair()
    sdr = data["sdr"]
    hc = HomContraction(sdr, sdr)
    a, b, u, v = (data[key] for key in ("a", "b", "u", "v"))
    aa, aab, bba = (a,a), (a,a,b), (b,b,a)
    r2 = data["bs"].plus(data["bt"].scaled(-1))
    stage2 = hc.repair(r2)
    f2 = stage2["primitive"]
    assert stage2["solvable"] and named_value(f2, aa, data) == {"u": "-1"}
    exact_r3 = arity_three_lower(f2, data["bs"], data["bt"], sdr)
    stage3 = hc.repair(exact_r3)
    assert stage3["solvable"] and exact_r3.entries
    assert named_value(exact_r3, aab, data) == {"v": "-1"}
    r3 = exact_r3.plus(data["b3"])
    obstruction = hc.repair(r3)
    assert not obstruction["solvable"]
    assert named_value(r3, aab, data) == {"ac": "1", "v": "-1"}
    assert named_value(r3, bba, data) == {"bc": "-1"}
    # A genuine boundary gauge changes lower components on noncycle inputs.
    lam = HomMap(2, -1, {((v,a),a): Q(1)})
    gauge = hc.delta(lam)
    assert named_value(gauge, (u,a), data) == {"a": "-1"}
    changed = arity_three_lower(f2.plus(gauge), data["bs"], data["bt"], sdr)
    transport = arity_three_lower(lam, data["bs"], data["bt"], sdr)
    assert changed.plus(exact_r3.scaled(-1)) == hc.delta(transport)
    assert changed != exact_r3 and hc.project(changed) == hc.project(exact_r3)
    assert hc.delta(stage3["primitive"].plus(transport)) == changed
    # Enumerate all relevant cohomology f2 coordinates, not a selected gauge.
    h1 = [j for j, d in enumerate(sdr.h_degrees) if d == 0]
    columns = []
    for slot in ((a,b),(a,a),(b,a),(b,b)):
        for out in h1:
            theta = HomMap(2, 0, {(slot,out): Q(1)})
            variation = arity_three_lower(hc.include(theta), data["bs"], data["bt"], sdr)
            projected = hc.include(hc.project(variation))
            columns.append(projected.value(aab,sdr.dim)+projected.value(bba,sdr.dim))
    detector_positions = (data["labels"].index("ac"), sdr.dim+data["labels"].index("bc"))
    residual = r3.value(aab,sdr.dim)+r3.value(bba,sdr.dim)
    assert all(all(col[j] == 0 for j in detector_positions) for col in columns)
    assert tuple(residual[j] for j in detector_positions) == (1,-1)
    assert rref_rank(columns) == 4
    full_theta_columns = []
    for word in product(range(sdr.hdim), repeat=2):
        for out, degree in enumerate(sdr.h_degrees):
            if degree != sum(sdr.h_degrees[j] for j in word):
                continue
            theta = HomMap(2,0,{(word,out):Q(1)})
            variation = arity_three_lower(hc.include(theta),data["bs"],data["bt"],sdr)
            projected = hc.include(hc.project(variation))
            column = projected.value(aab,sdr.dim)+projected.value(bba,sdr.dim)
            full_theta_columns.append(column)
            if word not in ((a,b),(a,a),(b,a),(b,b)):
                assert not any(column)
    assert len(full_theta_columns) == 255 and rref_rank(full_theta_columns) == 4
    # Exercise nonzero tensor differential and odd-prefix Koszul sign.
    odd = data["labels"].index("ac")
    tensor_cases = 0
    for n in (1,2,3):
        for word in product(range(sdr.dim), repeat=n):
            lhs = apply_word_map(sdr.tensor_d, sdr.tensor_k(word))
            for key, q in apply_word_map(sdr.tensor_k, sdr.tensor_d(word)).items(): sparse_add(lhs,key,q)
            rhs = {word: Q(1)}
            for key, q in sdr.tensor_e(word).items(): sparse_add(rhs,key,-q)
            assert lhs == rhs
            tensor_cases += 1
    assert sdr.tensor_d((odd,u)) == {(odd,v): Q(1)}
    # Two representatives of the same obstruction differ by a genuine delta
    # boundary, and primitive transport works even on noncycle input words.
    f3_boundary = HomMap(3, 0, {((a,a,b),u): Q(2)})
    altered = r3.plus(hc.delta(f3_boundary))
    assert hc.project(altered) == hc.project(r3)
    assert hc.repair(altered)["primitive"] == obstruction["primitive"].plus(f3_boundary)
    boundary_rank = differential_rank(hc,2,-1)
    next_rank = differential_rank(hc,2,0)
    raw_f2 = hom_parameter_count(sdr.degrees,sdr.degrees,2,0)
    cohom_f2 = hom_parameter_count(sdr.h_degrees,sdr.h_degrees,2,0)
    assert raw_f2-next_rank == cohom_f2+boundary_rank
    return {
        "schema": "Theory313NonminimalHom-v1", "coefficient_field": "Q",
        "full_complex_dimension": 14, "reduced_shifted_dimension": sdr.dim,
        "cohomology_dimension": sdr.hdim+1, "nonzero_b1": "b1(u)=-v",
        "source_extra_product": "u*b=v", "target_extra_product": "a*a=v and u*b=v",
        "native_realization": "explicit finite augmented DGA tables, not a CE-to-ordered strict map",
        "f1": "identity on the entire nonminimal complex",
        "r2_aa": named_value(r2,aa,data), "mandatory_f2_aa": named_value(f2,aa,data),
        "strict_source_exact_r3_aab": named_value(exact_r3,aab,data),
        "strict_source_repair_f3_aab": named_value(stage3["primitive"],aab,data),
        "strict_source_full_R3_nonzero_coordinates": len(exact_r3.entries),
        "strict_source_full_arity_three_solved": stage3["solvable"],
        "nonformal_r3_aab": named_value(r3,aab,data), "nonformal_r3_bba": named_value(r3,bba,data),
        "full_relevant_cohomological_f2_parameters": len(columns),
        "all_cohomological_f2_basis_maps_checked_on_detecting_pair": len(full_theta_columns),
        "all_cohomological_f2_parameters": cohom_f2,
        "all_raw_f2_parameters": raw_f2,
        "all_boundary_f2_directions_rank": boundary_rank,
        "arity_two_equation_linear_rank": next_rank,
        "complete_affine_f2_solution_dimension": raw_f2-next_rank,
        "all_raw_boundary_gauge_parameters_degree_minus_one": hom_parameter_count(sdr.degrees,sdr.degrees,2,-1),
        "lower_solution_space": "f2=K R2 + I(theta) + delta(lambda); all theta and all lambda, with nonunique lambda",
        "full_relevant_ambiguity_columns": [[str(q) for q in col] for col in columns],
        "pair_ambiguity_rank": rref_rank(columns), "detected_residual": [1,-1],
        "detector_positions": list(detector_positions), "labels": list(data["labels"]),
        "nonformal_zero_in_full_affine_obstruction_set": False,
        "boundary_gauge_lambda": "lambda(v,a)=a", "boundary_gauge_delta_lambda": "delta lambda(u,a)=-a",
        "changed_gauge_changes_actual_R3": changed != exact_r3,
        "gauge_transport_identity": "R3(f2+delta lambda)-R3(f2)=delta L_-1(lambda)",
        "boundary_shift_projected_obstruction_unchanged": True,
        "tensor_contraction_basis_cases_arities_1_to_3": tensor_cases,
        "odd_prefix_tensor_d": "D(ac tensor u)=+ac tensor v",
        "all_arity_authority": "written conditional Hom-SDR lemma and inherited source transfer, not extrapolation from tests",
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(native_receipt(), indent=2, sort_keys=True))
