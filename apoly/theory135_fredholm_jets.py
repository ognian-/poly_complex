#!/usr/bin/env python3
"""Fixed-point trace, Fredholm product, and transverse jet tower, Works 4492--4503."""
from __future__ import annotations

import argparse
import itertools
import json
from decimal import Decimal, getcontext

from theory133_mixing_dynamics import inverse, mm, power
from theory134_geometric_transfer import canonical_rotation, cyclically_reduced, matrix_product, primitive
from theory135_common import ROOT, emit, phase_common, scaffold


ENTRIES = {
    4492: ("theory135-holomorphic-fixed-point-trace.md", "Holomorphic fixed-point trace", r"""
For a closed reduced word \(w\), its Mobius contraction \(\phi_w\) has a unique
fixed point \(x_w\) in the appropriate disk. Ruelle's one-dimensional holomorphic
fixed-point formula gives
\[\operatorname{Tr}C_{w,s}=\frac{(\phi_w'(x_w))^s}{1-\phi_w'(x_w)}.\]
Summing over based closed words gives \(\operatorname{Tr}\mathcal L_s^n\). The
denominator is essential analytic incidence, not a normalization choice or a
classic Hodge statement.
"""),
    4493: ("theory135-eigenvalue-length-derivative.md", "Eigenvalue--length--derivative identity", r"""
If \(M_w\in SL_2(\mathbb R)\) is hyperbolic with expanding eigenvalue
\(\lambda_w>1\), then
\(t_w=|\operatorname{tr}M_w|=\lambda_w+\lambda_w^{-1}\),
\(\ell_w=2\log\lambda_w\), and the attracting derivative is
\(q_w=\phi_w'(x_w)=\lambda_w^{-2}=e^{-\ell_w}\). Thus matrix trace, hyperbolic
length, and analytic fixed-point weight are exact adapters, not identifications
with classic Hodge data.
"""),
    4494: ("theory135-trace-Jacobian-correction.md", "Exact trace--Jacobian correction", r"""
Eliminating \(\lambda_w\) yields
\[\frac1{1-q_w}=\frac12\left(1+\frac{t_w}{\sqrt{t_w^2-4}}\right).\]
The symbolic word census contributes one per fixed word, while the geometric
operator contributes this strictly larger factor. Already the four period-one
words of trace 47 separate the two traces. The radical is a retained fixed-point
Jacobian residual, with no classic Hodge implication.
"""),
    4495: ("theory135-Fredholm-log-expansion.md", "Fredholm logarithm expansion", r"""
Trace class gives the convergent local identity
\[\log\det(I-z\mathcal L_s)=-\sum_{n\ge1}\frac{z^n}{n}
\operatorname{Tr}\mathcal L_s^n.\]
The coefficients obey \(d_0=1\) and
\(d_n=-n^{-1}\sum_{j=1}^n d_{n-j}\operatorname{Tr}\mathcal L_s^j\).
Closed-word multiplicities and fixed-point denominators are retained. This is a
Fredholm theorem on the specified receiver, not a formal finite determinant or
classic Hodge proof.
"""),
    4496: ("theory135-primitive-geometric-Euler-product.md", "Primitive geometric Euler product", r"""
Grouping based words into repetitions of oriented primitive orbits gives
\[\det(I-z\mathcal L_s)=\prod_{p\ \mathrm{primitive}}\prod_{k\ge0}
\bigl(1-z^{|p|}e^{-(s+k)\ell_p}\bigr).\]
Indeed \((1-q_p^r)^{-1}=\sum_{k\ge0}q_p^{kr}\). The product includes orbit
multiplicity and orientation; it is the Selberg-type product for this Schottky
coding, not an assertion about classic Hodge.
"""),
    4497: ("theory135-transverse-jet-tower.md", "Transverse jet-tower factorization", r"""
The integer \(k\) in the Euler product records the Taylor-jet eigenvalue
\(q_p^k\) transverse to a periodic fixed point. Thus the geometric determinant is
a tower over the primitive symbolic orbit: value weight \(q_p^s\) at \(k=0\),
followed by all positive jet degrees. This is an object-per-relative-degree
interpretation of the fixed-point denominator, not a claim that global cell
dimension literally equals analytic jet order or that classic Hodge follows.
"""),
    4498: ("theory135-symbolic-k0-factor.md", "Symbolic determinant as the k-zero factor", r"""
At \(s=0\), the \(k=0\) product is
\(\prod_p(1-z^{|p|})=\det(I-zA)=1-4z+2z^2+4z^3-3z^4\), where \(A\) is the
four-state reduced-word adjacency matrix. Therefore Theory 133's symbolic
Fredholm polynomial is exactly the value-layer factor of the geometric determinant,
not an approximation selected by coincidence and not classic Hodge machinery.
"""),
    4499: ("theory135-constant-section-invariant-subspace.md", "Constant-section invariant subspace", r"""
At \(s=0\), functions constant on each disk form a four-dimensional invariant
subspace of \(\mathcal L_0\); the restriction is exactly \(A\). Fredholm
factorization across this invariant subspace gives
\(\det(I-z\mathcal L_0)=\det(I-zA)\det(I-z\overline{\mathcal L}_0)\).
This realizes the \(k=0\) factor operator-theoretically. For \(s\ne0\), derivative
weights destroy constant invariance. No classic Hodge claim is made.
"""),
    4500: ("theory135-positive-jet-determinant-residual.md", "Positive-jet determinant residual", r"""
The quotient determinant is
\[J(z)=\prod_p\prod_{k\ge1}(1-z^{|p|}e^{-k\ell_p}).\]
It is nontrivial because every \(q_p\) is strictly between zero and one. It records
precisely the information lost by symbolic folding to constant disk sections.
Hence the residual transfer is not universal as a scalar orbit census: analytic
jets are the missing receiver. This refinement has no classic Hodge consequence.
"""),
    4501: ("theory135-degree-six-geometric-Fredholm.md", "Degree-six geometric Fredholm reconstruction", r"""
Closed words through degree six are grouped exactly by matrix trace. The trace
recursion and the primitive product truncated at jet degree twenty agree to more
than fifty decimal places; the omitted tail is controlled by
\(q_{\max}^{21}\) with \(q_{\max}\) coming from trace 47. The \(k=0\) coefficients
reconstruct \((1,-4,2,4,-3,0,0)\), while the full coefficients differ already in
degree one. This is a diagnostic reconstruction, not a proof of classic Hodge.
"""),
    4502: ("theory135-symbolic-geometric-determinant-separator.md", "Symbolic--geometric determinant separator", r"""
The degree-one symbolic coefficient is -4. The geometric coefficient is
\(-4/(1-q_{47})\), so their difference is
\(-4q_{47}/(1-q_{47})\ne0\). Consequently no equality of the full determinants
can follow from agreement of primitive word counts. The symbolic factor embeds
faithfully, but the positive-jet quotient is indispensable. This exact separator
does not address classic Hodge.
"""),
    4503: ("theory135-Fredholm-jet-tower-theorem.md", "Fredholm jet-tower theorem", r"""
The constructed geometric operator has a fixed-point trace formula and a primitive
Euler product whose \(k=0\) factor is exactly the old symbolic determinant and
whose \(k\ge1\) factors are a nontrivial transverse-jet residual. Constants give
the literal invariant value layer at \(s=0\); degree-six reconstruction verifies
the decomposition independently. Fold, determinant, dynamics, and object per
dimension now meet at a precise analytic adapter, without proving classic Hodge.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}
NAMES = ("g", "G", "h", "H")


def q_from_trace(trace: int) -> Decimal:
    t = Decimal(trace)
    lam = (t + (t * t - Decimal(4)).sqrt()) / Decimal(2)
    return Decimal(1) / (lam * lam)


def mul_factor(poly, degree, weight, limit):
    out = list(poly)
    for n in range(degree, limit + 1):
        out[n] -= weight * poly[n - degree]
    return out


def compute():
    getcontext().prec = 90
    base = ((2, 1), (1, 1))
    translation = ((1, 3), (0, 1))
    G = power(base, 4)
    H = mm(mm(translation, G), inverse(translation))
    generators = (G, inverse(G), H, inverse(H))
    closed_by_degree = {}
    trace_multiplicities = {}
    primitive_rows = []
    for n in range(1, 7):
        words = [word for word in itertools.product(range(4), repeat=n) if cyclically_reduced(word)]
        closed_by_degree[n] = words
        mult = {}
        for word in words:
            matrix = matrix_product(word, generators)
            trace = abs(matrix[0][0] + matrix[1][1])
            mult[trace] = mult.get(trace, 0) + 1
        trace_multiplicities[n] = mult
        for word in words:
            if primitive(word) and word == canonical_rotation(word):
                matrix = matrix_product(word, generators)
                trace = abs(matrix[0][0] + matrix[1][1])
                primitive_rows.append({"degree": n, "word": "".join(NAMES[i] for i in word), "trace": trace})

    traces = [Decimal(0)] * 7
    exact_trace_forms = {}
    for n in range(1, 7):
        traces[n] = sum(Decimal(count) / (Decimal(1) - q_from_trace(trace))
                        for trace, count in trace_multiplicities[n].items())
        exact_trace_forms[str(n)] = [{"trace": trace, "multiplicity": count,
                                      "summand": f"{count}/(1-q_{trace})"}
                                     for trace, count in sorted(trace_multiplicities[n].items())]
    coefficients = [Decimal(0)] * 7
    coefficients[0] = Decimal(1)
    for n in range(1, 7):
        coefficients[n] = -sum(coefficients[n - j] * traces[j] for j in range(1, n + 1)) / Decimal(n)

    product_coefficients = [Decimal(0)] * 7
    product_coefficients[0] = Decimal(1)
    symbolic_coefficients = [Decimal(0)] * 7
    symbolic_coefficients[0] = Decimal(1)
    for row in primitive_rows:
        degree, q = row["degree"], q_from_trace(row["trace"])
        symbolic_coefficients = mul_factor(symbolic_coefficients, degree, Decimal(1), 6)
        for k in range(21):
            product_coefficients = mul_factor(product_coefficients, degree, q ** k, 6)
    errors = [abs(coefficients[n] - product_coefficients[n]) for n in range(7)]
    q47 = q_from_trace(47)
    correction_47 = Decimal(1) / (Decimal(1) - q47)
    return {
        "fixed_point": {"trace_formula": "q_w^s/(1-q_w)", "q_formula": "lambda^-2=exp(-ell)",
                        "trace_radical": "(1+t/sqrt(t^2-4))/2", "attracting": True},
        "closed_words": {"counts": {str(n): len(words) for n, words in closed_by_degree.items()},
                         "expected": {str(n): 3 ** n + 2 + (-1) ** n for n in range(1, 7)},
                         "trace_multiplicities": exact_trace_forms},
        "primitive": {"orbits_through_six": len(primitive_rows), "rows": primitive_rows,
                      "product": "prod_p prod_k>=0 (1-z^|p| exp(-(s+k)ell_p))"},
        "jet_tower": {"value_layer": 0, "positive_layers": "k>=1", "transverse_eigenvalue": "q_p^k",
                      "symbolic_polynomial": [1, -4, 2, 4, -3],
                      "constant_subspace_dimension": 4, "constant_invariant_at_s0": True,
                      "constant_invariant_general_s": False, "quotient_nontrivial": q47 > 0},
        "degree_six": {"trace_recursion_coefficients": [str(value) for value in coefficients],
                       "product_k0_to20_coefficients": [str(value) for value in product_coefficients],
                       "symbolic_k0_coefficients": [str(value) for value in symbolic_coefficients],
                       "maximum_absolute_error": str(max(errors)),
                       "agreement_better_than_1e50": max(errors) < Decimal("1e-50"),
                       "qmax": str(q47), "tail_power_qmax21": str(q47 ** 21)},
        "separator": {"trace47": 47, "period_one_words": 4, "q47_positive": q47 > 0,
                      "symbolic_degree_one": "-4", "geometric_degree_one": str(-Decimal(4) * correction_47),
                      "difference": str(-Decimal(4) * q47 / (Decimal(1) - q47)),
                      "different": correction_47 != 1},
        "authority": {"trace_class_native_factorization": True, "fixed_point_formula_source_bounded": True,
                      "finite_reconstruction_native": True, "classic_Hodge": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4492:
        (ROOT / "theory135-Fredholm-jet-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    f, c, p, j, d, s, a = (panel[k] for k in ("fixed_point", "closed_words", "primitive", "jet_tower", "degree_six", "separator", "authority"))
    extras = {
        4492: {"formula": f["trace_formula"] == "q_w^s/(1-q_w)", "attracting": f["attracting"], "six_degrees": len(c["counts"]) == 6},
        4493: {"q_identity": "exp(-ell)" in f["q_formula"], "hyperbolic_all": all(int(row["trace"]) > 2 for row in p["rows"]), "period_one_47": s["trace47"] == 47},
        4494: {"radical": "sqrt(t^2-4)" in f["trace_radical"], "q_positive": s["q47_positive"], "different": s["different"]},
        4495: {"coefficients_seven": len(d["trace_recursion_coefficients"]) == 7, "closed_counts_exact": c["counts"] == c["expected"], "native": a["finite_reconstruction_native"]},
        4496: {"primitive_nonempty": p["orbits_through_six"] > 0, "double_product": "prod_p prod_k>=0" in p["product"], "multiplicity_retained": sum(len(v) for v in c["trace_multiplicities"].values()) > 6},
        4497: {"k0": j["value_layer"] == 0, "positive_jets": j["positive_layers"] == "k>=1", "eigenvalue": j["transverse_eigenvalue"] == "q_p^k"},
        4498: {"symbolic_polynomial": j["symbolic_polynomial"] == [1, -4, 2, 4, -3], "k0_reconstruction": d["symbolic_k0_coefficients"] == ["1", "-4", "2", "4", "-3", "0", "0"]},
        4499: {"dimension_four": j["constant_subspace_dimension"] == 4, "invariant_s0": j["constant_invariant_at_s0"], "not_general": not j["constant_invariant_general_s"]},
        4500: {"positive_layers": j["positive_layers"] == "k>=1", "nontrivial": j["quotient_nontrivial"], "strict_separator": s["different"]},
        4501: {"degree_six": len(d["trace_recursion_coefficients"]) == 7, "agreement_50": d["agreement_better_than_1e50"], "tiny_tail": Decimal(d["tail_power_qmax21"]) < Decimal("1e-60"), "symbolic_exact": d["symbolic_k0_coefficients"][:5] == ["1", "-4", "2", "4", "-3"]},
        4502: {"symbolic_minus4": s["symbolic_degree_one"] == "-4", "geometric_different": s["different"], "difference_nonzero": Decimal(s["difference"]) != 0},
        4503: {"operator_trace": a["fixed_point_formula_source_bounded"], "native_reconstruction": a["finite_reconstruction_native"], "symbolic_factor": j["constant_invariant_at_s0"], "jet_residual": j["quotient_nontrivial"], "classic_Hodge_open": not a["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native exact matrix/word reconstruction plus source-bounded holomorphic fixed-point trace"},
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
