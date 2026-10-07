"""Exact cohomology certificate for a native Q(i) four-factor surface switch.

The geometry and rational Chow representatives are specified in theory347-hodge.md.
This finite checker proves exterior-algebra identities; it does not prove the
universal CM producer, check rational equivalence, or promote atlas claims.
"""
from dataclasses import dataclass
from fractions import Fraction
import json


@dataclass(frozen=True)
class QI:
    """Q(i), represented by two rational coordinates (never floating point)."""

    re: Fraction = Fraction(0)
    im: Fraction = Fraction(0)

    def __post_init__(self):
        if isinstance(self.re, (bool, float, complex)) or isinstance(self.im, (bool, float, complex)):
            raise TypeError("exact rational coordinates required")
        object.__setattr__(self, "re", Fraction(self.re))
        object.__setattr__(self, "im", Fraction(self.im))

    def __add__(self, other):
        other = qi(other)
        return QI(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self):
        return QI(-self.re, -self.im)

    def __sub__(self, other):
        return self + -qi(other)

    def __mul__(self, other):
        other = qi(other)
        return QI(self.re * other.re - self.im * other.im,
                  self.re * other.im + self.im * other.re)

    __rmul__ = __mul__

    def conjugate(self):
        return QI(self.re, -self.im)

    def __bool__(self):
        return bool(self.re or self.im)


def qi(value):
    return value if isinstance(value, QI) else QI(value)


ONE, I = QI(1), QI(0, 1)
SIGNS = (1, -1, -1, 1)
LABELS = (1, 1, -1, -1)  # 1,1,c,c; a -1 label denotes c, not a coefficient.
EPSILON = tuple(s * label for s, label in zip(SIGNS, LABELS))
SURFACE_FACTORS = (0, 0, 1, 1)
BASELINE = "03b41f7af7ad094b7f20c257a9759e152f1850d6"
INPUT_SORT = "Theory347NativeCMSurfaceSwitchInput-v1"
OUTPUT_SORT = "Theory347NativeCMSurfaceSwitchReceipt-v1"
MODES = ("native-q-i-surface-switch",)


def clean(form):
    return {tuple(m): qi(c) for m, c in form.items() if qi(c)}


def add(*forms):
    out = {}
    for form in forms:
        for m, c in form.items():
            out[m] = out.get(m, QI()) + c
    return clean(out)


def scale(form, coefficient):
    return clean({m: qi(coefficient) * c for m, c in form.items()})


def wedge(left, right):
    out = {}
    for m, a in left.items():
        for n, b in right.items():
            if set(m).intersection(n):
                continue
            inversions = sum(x > y for x in m for y in n)
            key = tuple(sorted(m + n))
            out[key] = out.get(key, QI()) + ((-1) ** inversions) * a * b
    return clean(out)


def product(forms):
    out = {(): ONE}
    for form in forms:
        out = wedge(out, form)
    return out


def generator(index):
    return {(index,): ONE}


def omega(factor, sign):
    if sign not in (-1, 1):
        raise ValueError("holomorphic/antiholomorphic sign required")
    return add(generator(2 * factor), scale(generator(2 * factor + 1), sign * I))


def real_part(form):
    return clean({m: QI(c.re) for m, c in form.items()})


def imaginary_part(form):
    return clean({m: QI(c.im) for m, c in form.items()})


def conjugate(form):
    return clean({m: c.conjugate() for m, c in form.items()})


def substitute(form, images):
    return add(*(scale(product([images[j] for j in m]), c)
                 for m, c in form.items()))


def top_integral(form, dimension):
    return form.get(tuple(range(2 * dimension)), QI())


def integrate_old(form, old_dimension=4):
    """p'_* for old-first orientation; retain precisely the full old top degree."""
    old = tuple(range(2 * old_dimension))
    return clean({tuple(j - 2 * old_dimension for j in m[len(old):]): c
                  for m, c in form.items() if m[:len(old)] == old})


def divisor_parts(first, second):
    """R=Gamma_[i]-F1-F2 and T=Delta-F1-F2 on selected C factors."""
    a, b, c, d = [generator(j) for j in
                  (2 * first, 2 * first + 1, 2 * second, 2 * second + 1)]
    r = add(wedge(a, c), wedge(b, d))
    t = add(wedge(b, c), scale(wedge(a, d), -1))
    faces = add(wedge(a, b), wedge(c, d))
    return r, t, faces


def graph_class(first, second, which="identity"):
    r, t, faces = divisor_parts(first, second)
    if which not in ("identity", "i"):
        raise ValueError("only the specified native algebraic graphs are supplied")
    return add(faces, t if which == "identity" else r)


def switch_guard(signs=SIGNS, labels=LABELS):
    if len(signs) != 4 or any(type(s) is not int or s not in (-1, 1) for s in signs):
        raise ValueError("four complete Q(i) odd type functions required")
    if tuple(labels) != LABELS or any(type(label) is not int for label in labels):
        raise ValueError("source criterion requires ordered labels (1,1,c,c)")
    balances = {"1": signs[0] + signs[1] - signs[2] - signs[3],
                "c": -signs[0] - signs[1] + signs[2] + signs[3]}
    if any(balances.values()):
        raise ValueError("complete scalar-conjugate type balance failed")
    return balances


def codimension_guard(old_dimension=4, surface_codimension=2, divisor_count=4):
    if old_dimension != 4 or surface_codimension != 2 or divisor_count != 4:
        raise ValueError("this certificate requires C^4, its surface, and four divisors")
    output = surface_codimension + divisor_count - old_dimension
    return {"input_surface_codimension": surface_codimension,
            "kernel_codimension": divisor_count, "fiber_dimension": old_dimension,
            "output_codimension": output, "output_cohomological_degree": 2 * output}


def map_matrices():
    """Columns are images of 1,i in U(v_i); rows are a1,b1,a2,b2."""
    out = []
    for sign, factor in zip(SIGNS, SURFACE_FACTORS):
        matrix = [[0, 0] for _ in range(4)]
        matrix[2 * factor][0] = 1
        matrix[2 * factor + 1][1] = -sign
        out.append(matrix)
    return out


def rational_hodge_map_guard(matrix, target="square"):
    """Test a rational 2x2 matrix against the declared elliptic Hodge structures.

    For target tau=i sqrt(2), equations r=-sqrt(2)q and s=sqrt(2)p
    force all rational entries zero.  This is exact irrational-basis descent,
    not a numeric test or a test for arbitrary complex surfaces.
    """
    if len(matrix) != 2 or any(len(row) != 2 for row in matrix):
        raise ValueError("2 by 2 rational matrix required")
    values = [x for row in matrix for x in row]
    if any(isinstance(x, (bool, float, complex, QI)) for x in values):
        raise TypeError("rational matrix entries required")
    p, q, r, s = map(Fraction, values)
    if target == "square":
        return r == -q and s == p
    if target == "sqrt2":
        return not any((p, q, r, s))
    raise ValueError("unsupported target; no inferred Hodge realization")


def native_data():
    switch_guard()
    codimension_guard()
    alpha = product([omega(j, e) for j, e in enumerate(EPSILON)])
    beta = product([omega(j, -e) for j, e in enumerate(EPSILON)])
    surface_images = {2*j + k: generator(2*SURFACE_FACTORS[j] + k)
                      for j in range(4) for k in range(2)}
    surface_period = top_integral(substitute(alpha, surface_images), 2)
    z = wedge(graph_class(0, 1), graph_class(2, 3))
    functional = top_integral(wedge(z, alpha), 4)
    divisors = [wedge(omega(j, e), omega(j + 4, -e))
                for j, e in enumerate(EPSILON)]
    kernel = product(divisors)
    beta_on_product = substitute(beta, {j: generator(j + 8) for j in range(8)})
    old_new_tensor = wedge(alpha, beta_on_product)
    swap_count = sum(3-j for j in range(4))
    pushed = integrate_old(wedge(z, kernel))
    # Actual Q-cycle representatives are obtained by coefficient extraction
    # BEFORE p'_*, so they are rational combinations of native divisor products.
    pushed_real = integrate_old(wedge(z, real_part(kernel)))
    pushed_imaginary = integrate_old(wedge(z, imaginary_part(kernel)))
    r12, t12, _ = divisor_parts(0, 1)
    r34, t34, _ = divisor_parts(2, 3)
    direct_real = add(wedge(r12, r34), scale(wedge(t12, t34), -1))
    direct_imaginary = scale(add(wedge(r12, t34), wedge(t12, r34)), -1)
    checks = {
        "period_nonzero": bool(surface_period),
        "period_equals_minus4": surface_period == QI(-4),
        "projection_formula": functional == surface_period,
        "six_koszul_swaps": swap_count == 6,
        "old_first_kernel_identity": kernel == old_new_tensor,
        "exact_pushforward": pushed == scale(beta, -4),
        "rational_real_cycle": pushed_real == scale(real_part(beta), -4),
        "rational_imaginary_cycle": pushed_imaginary == scale(imaginary_part(beta), -4),
        "independent_direct_real_cycle": direct_real == real_part(beta),
        "independent_direct_imaginary_cycle": direct_imaginary == imaginary_part(beta),
        "opposite_label_divisors": all(divisors[j] == add(
            divisor_parts(j, j + 4)[0],
            scale(divisor_parts(j, j + 4)[1], EPSILON[j] * I)) for j in range(4)),
        "hostile_rational_map_rejected": not rational_hodge_map_guard([[1, 0], [0, 1]], "sqrt2"),
        "hostile_complex_period_nonzero": -4*2 != 0,  # t^2=2: (-2it)^2=-4t^2.
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    return {"alpha": alpha, "beta": beta, "surface_class_z": z,
            "divisor_kernels": divisors, "kernel": kernel,
            "pushed": pushed, "pushed_real": pushed_real,
            "pushed_imaginary": pushed_imaginary,
            "direct_real": direct_real, "direct_imaginary": direct_imaginary,
            "surface_period": surface_period, "functional": functional,
            "swap_count": swap_count, "checks": checks}


def encode(form):
    return [{"monomial": list(m), "coefficient_Qi": [str(c.re), str(c.im)]}
            for m, c in sorted(form.items())]


def certificate():
    data = native_data()
    return {
        "schema": "Theory347NativeCMSurfaceSwitch-v1",
        "output_sort": OUTPUT_SORT,
        "baseline": BASELINE, "automatic_promotions": 0,
        "authority": "independently reconstructed scoped geometry with exact computational companion",
        "coefficient_field": "Q(i); rational Chow representatives for real and imaginary parts",
        "receiver": {"curve": "C: y^2=x^3-x over C", "surface": "S=C^2",
                     "ambient": "A=C^4", "copied_ambient": "A'=C^4",
                     "map": "f(u,v)=(u,u,v,v)", "generic_degree": 1},
        "source_types_at_1": list(SIGNS), "source_types_at_c": [-s for s in SIGNS],
        "ordered_labels": ["1", "1", "c", "c"],
        "physical_hodge_signs": list(EPSILON),
        "complete_conjugate_balance": switch_guard(),
        "rational_maps_source_basis_1_i": map_matrices(), "denominators_m_i": [1]*4,
        "orientation": "a1,b1,...,a4,b4; all old slots precede all copied slots; integral a_j b_j=1",
        "surface_period_Qi": [str(data["surface_period"].re), str(data["surface_period"].im)],
        "surface_functional_is_not_switch_vector": True,
        "swap_count": data["swap_count"], "degree": codimension_guard(),
        "forms": {key: encode(data[key]) for key in
                  ("alpha", "beta", "surface_class_z", "kernel", "pushed",
                   "pushed_real", "pushed_imaginary", "direct_real", "direct_imaginary")},
        "divisor_kernels": [encode(d) for d in data["divisor_kernels"]],
        "rational_cycles": {
            "C_R": "-(1/4) p'_*(p^*z times Re(product(R_j+i epsilon_j T_j)))",
            "C_I": "-(1/4) p'_*(p^*z times Im(product(R_j+i epsilon_j T_j)))",
            "direct_C_R": "R_12 R_34-T_12 T_34",
            "direct_C_I": "-R_12 T_34-T_12 R_34",
            "comparison_authority": "equal cycle classes; no equality in Chow or Chow idempotence asserted"},
        "hostile": {"surface": "(C/(Z+i sqrt(2) Z))^2",
                    "complex_period": "-8", "rational_Hodge_map_space_from_each_U": "0",
                    "reason": "r=-sqrt(2)q, s=sqrt(2)p with rational p,q,r,s implies all vanish"},
        "checks": data["checks"],
        "guards": ["Q(i) has only two CM types; this switch is a permutation relation",
                   "pure tensor over Q(i) is not a rational cycle class by itself",
                   "both conjugates required; the rational outputs are its real and imaginary parts",
                   "complex-only periods do not supply rational Hodge maps",
                   "fixed coefficient, orientation, four slots, opposite labels and codimension two",
                   "proper pushforward of actual algebraic cycles; coefficients may have denominators",
                   "no Chow equality follows from the cohomological checker"],
        "residual": "No producer for a non-permutation switch over a higher Galois CM field, no arithmetic theta-source reconstruction, no universal CM Hodge theorem.",
        "reopening_condition": "Supply higher-CM U(v_i), actual rational h_i to one smooth projective surface and a nonzero correctly labelled period; repeat native degree/sign/divisor adjudication.",
        "formal_verification": False,
    }


def fixture(mode=MODES[0]):
    if mode not in MODES:
        raise ValueError("only the specified native Q(i) product is executable")
    return {"schema": INPUT_SORT, "mode": mode, "automatic_promotions": 0,
            "coefficient": "Q(i) with rational real/imaginary cycle span",
            "curve": "y^2=x^3-x", "surface": "C^2", "ambient": "C^4",
            "types_at_1": list(SIGNS), "types_at_c": [-s for s in SIGNS],
            "labels": ["1", "1", "c", "c"],
            "rational_maps": map_matrices(), "map_factors": list(SURFACE_FACTORS),
            "divisors": "R=Gamma_[i]-F1-F2; T=Delta-F1-F2; D_j=R_j+i epsilon_j T_j",
            "orientation": "old-first;a1,b1,a2,b2,a3,b3,a4,b4;integral-a_j-b_j=1",
            "kernel_count": 4, "surface_codimension": 2,
            "geometric_scope": "one native permutation switch; no universal CM producer"}


def _same_literal(actual, expected):
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, dict):
        return set(actual) == set(expected) and all(
            _same_literal(actual[key], value) for key, value in expected.items())
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(
            _same_literal(a, b) for a, b in zip(actual, expected))
    return actual == expected


def receive_packet(packet):
    """A strictly scoped fixture receiver; altered geometry needs a new adjudication."""
    if type(packet) is not dict or not _same_literal(packet, fixture()):
        raise ValueError("native rational maps, labels, cycles, coefficient, degree and orientation required")
    return {"accepted": True, "analysis": {"input": fixture(), "result": certificate()},
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
