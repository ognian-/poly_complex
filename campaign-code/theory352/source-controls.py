#!/usr/bin/env python3
"""Theory352 advisory source controls; emits a receipt without changing evidence.

The shuffle checker uses integral ordered affine product simplices, not the
normalized rational chains of the cited paper.  Its bounded checks do not
construct any receiver's nonlinear singular maps or native polygraphic cells.
DLMF payloads below preserve fetched tool-rendered original equations. They are
not raw .tex archives (those fetches failed), and are not a determinant theorem.
"""
from __future__ import annotations

import hashlib
import itertools
import json
from collections import Counter
from fractions import Fraction
from math import comb

# Official equation payloads as returned by the web tool on 2026-10-07.
# Domain/branch prose is paraphrased in the packet; no equation is promoted here.
DLMF_FETCHED_PAYLOADS = json.loads(r'''[
  {
    "url": "https://dlmf.nist.gov/8.19",
    "retrieved_date": "2026-10-07",
    "tool_rendered_line": 52,
    "payload": "L52: 8.19.1  |  | $${E}_{p}\\left(z\\right)={z}^{p-1}\\mathrm{\\Gamma }(1-p,z).$$  |"
  },
  {
    "url": "https://dlmf.nist.gov/8.19",
    "retrieved_date": "2026-10-07",
    "tool_rendered_line": 70,
    "payload": "L70: 8.19.2  |  | $${E}_{p}\\left(z\\right)={z}^{p-1}{\\int }_{z}^{\\mathrm{\\infty }}\\frac{{\\mathrm{e}}^{-t}}{{t}^{p}}dt.$$  |"
  },
  {
    "url": "https://dlmf.nist.gov/8.19",
    "retrieved_date": "2026-10-07",
    "tool_rendered_line": 95,
    "payload": "L95: $|\\mathrm{ph}z|<\\frac{1}{2}\\pi $,"
  },
  {
    "url": "https://dlmf.nist.gov/8.19",
    "retrieved_date": "2026-10-07",
    "tool_rendered_line": 111,
    "payload": "L111: 8.19.4  |  | ${E}_{p}\\left(z\\right)$  | $={\\displaystyle \\frac{{z}^{p-1}{\\mathrm{e}}^{-z}}{\\mathrm{\\Gamma }\\left(p\\right)}}{\\displaystyle {\\int }_{0}^{\\mathrm{\\infty }}}{\\displaystyle \\frac{{t}^{p-1}{\\mathrm{e}}^{-zt}}{1+t}}dt,$  |"
  },
  {
    "url": "https://dlmf.nist.gov/8.19",
    "retrieved_date": "2026-10-07",
    "tool_rendered_line": 112,
    "payload": "L112: $|\\mathrm{ph}z|<\\frac{1}{2}\\pi $, $\\mathrm{\\Re }p>0$."
  },
  {
    "url": "https://dlmf.nist.gov/8.19",
    "retrieved_date": "2026-10-07",
    "tool_rendered_line": 349,
    "payload": "L349: 8.19.13  |  | ${\\displaystyle \\frac{d}{dz}}{E}_{p}\\left(z\\right)$  | $=-{E}_{p-1}\\left(z\\right),$  |"
  },
  {
    "url": "https://dlmf.nist.gov/8.19",
    "retrieved_date": "2026-10-07",
    "tool_rendered_line": 363,
    "payload": "L363: 8.19.14  |  | ${\\displaystyle \\frac{d}{dz}}({\\mathrm{e}}^{z}{E}_{p}\\left(z\\right))$  | $={\\mathrm{e}}^{z}{E}_{p}\\left(z\\right)\\left(1+{\\displaystyle \\frac{p-1}{z}}\\right)-{\\displaystyle \\frac{1}{z}}.$  |"
  },
  {
    "url": "https://dlmf.nist.gov/8.19",
    "retrieved_date": "2026-10-07",
    "tool_rendered_line": 461,
    "payload": "L461: 8.19.18  |  | $${E}_{p}\\left(z{\\mathrm{e}}^{2m\\pi \\mathrm{i}}\\right)=\\frac{2\\pi \\mathrm{i}{\\mathrm{e}}^{mp\\pi \\mathrm{i}}}{\\mathrm{\\Gamma }\\left(p\\right)}\\frac{\\mathrm{sin}\\left(mp\\pi \\right)}{\\mathrm{sin}\\left(p\\pi \\right)}{z}^{p-1}+{E}_{p}\\left(z\\right),$$  |"
  },
  {
    "url": "https://dlmf.nist.gov/8.19",
    "retrieved_date": "2026-10-07",
    "tool_rendered_line": 462,
    "payload": "L462: $m\\in \\mathbb{Z}$, $z\\ne 0$."
  }
]''')
DLMF_RETRIEVAL = {
    "url": "https://dlmf.nist.gov/8.19",
    "retrieved_date": "2026-10-07",
    "payload_kind": "exact selected web-tool-rendered original equation rows",
    "not_raw_TeX_archive": True,
    "failed_raw_TeX_fetch": "urllib HTTP403; web .tex errors/unsupported content-type",
    "branch": "principal cut; integration path excludes zero and avoids negative real axis",
    "determinant_identity_is_independent_receiver_derivation": True,
}

def payload_pins():
    return [
        {**row, "sha256": hashlib.sha256(row["payload"].encode()).hexdigest()}
        for row in DLMF_FETCHED_PAYLOADS
    ]


def _clean(chain):
    return {simplex: int(coefficient) for simplex, coefficient in chain.items()
            if coefficient}


def _add(target, chain, coefficient=1):
    for simplex, value in chain.items():
        target[simplex] += coefficient * value


def shuffle(x_vertices, y_vertices, signed=True):
    """Triangulate one oriented Delta^p x Delta^q over Z by ordered paths."""
    p, q = len(x_vertices) - 1, len(y_vertices) - 1
    result = Counter()
    for x_positions in itertools.combinations(range(p + q), p):
        x_positions = set(x_positions)
        i = j = inversions = 0
        vertices = [(x_vertices[0], y_vertices[0])]
        for k in range(p + q):
            if k in x_positions:
                inversions += j
                i += 1
            else:
                j += 1
            vertices.append((x_vertices[i], y_vertices[j]))
        result[tuple(vertices)] += (-1) ** inversions if signed else 1
    return _clean(result)


def boundary(chain):
    result = Counter()
    for simplex, coefficient in chain.items():
        if len(simplex) == 1:  # ordinary unaugmented singular chains
            continue
        for i in range(len(simplex)):
            result[simplex[:i] + simplex[i + 1:]] += coefficient * (-1) ** i
    return _clean(result)


def tensor_boundary(x_vertices, y_vertices):
    p, q = len(x_vertices) - 1, len(y_vertices) - 1
    result = Counter()
    if p:
        for i in range(p + 1):
            _add(result, shuffle(x_vertices[:i] + x_vertices[i + 1:], y_vertices),
                 (-1) ** i)
    if q:
        for j in range(q + 1):
            _add(result, shuffle(x_vertices, y_vertices[:j] + y_vertices[j + 1:]),
                 (-1) ** (p + j))
    return _clean(result)


def difference(left, right):
    result = Counter(left)
    _add(result, right, -1)
    return _clean(result)


def product_transport_algebra():
    """Exact free symbolic boundary algebra, conditional on actual H,J inputs."""
    degree = {"H": 3, "J": 3, "S": 2, "T": 2, "P": 2, "Q": 2}
    # Keys: left factor, right factor, exponent of m, exponent of n.
    # dH=P-mS; dJ=Q-nT. The other four named factors are closed.
    factor_boundary = {"H": [("P", 0, 0, 1), ("S", 1, 0, -1)],
                       "J": [("Q", 0, 0, 1), ("T", 0, 1, -1)]}

    def d(chain):
        out = Counter()
        for (left, right, m, n), coefficient in chain.items():
            for target, dm, dn, sign in factor_boundary.get(left, []):
                out[(target, right, m + dm, n + dn)] += coefficient * sign
            for target, dm, dn, sign in factor_boundary.get(right, []):
                out[(left, target, m + dm, n + dn)] += coefficient * sign * (-1) ** degree[left]
        return _clean(out)

    first = {("H", "Q", 0, 0): 1, ("S", "J", 1, 0): 1}
    alternate = {("P", "J", 0, 0): 1, ("H", "T", 0, 1): 1}
    expected = {("P", "Q", 0, 0): 1, ("S", "T", 1, 1): -1}
    six_chain = {("H", "J", 0, 0): 1}
    assert d(first) == expected == d(alternate)
    assert d(six_chain) == difference(alternate, first)
    return {
        "authority": "exact symbolic boundary algebra with conditional actual producers",
        "inputs": "dH=P-mS; dJ=Q-nT; S,T,P,Q closed of degree2; H,J degree3",
        "five_chain": "H x Q + m S x J",
        "five_chain_boundary": "P x Q - mn S x T",
        "alternate_five_chain": "P x J + n H x T",
        "six_chain_comparison": "d(H x J) = alternate - five_chain",
        "shuffle_six_chain_terms_per_simplex_pair": 20,
        "native_producers_not_supplied_here": True,
        "missing_ruling_triple_five_filler_discharged": False,
    }


def shuffle_controls():
    cases = []
    for p, q in itertools.product(range(5), repeat=2):
        x_vertices, y_vertices = tuple(range(p + 1)), tuple(range(q + 1))
        chain = shuffle(x_vertices, y_vertices)
        defect = difference(boundary(chain), tensor_boundary(x_vertices, y_vertices))
        assert len(chain) == comb(p + q, p)
        assert not defect, (p, q, defect)
        cases.append({"p": p, "q": q, "simplices": len(chain), "boundary_defect": 0})
    bad = shuffle((0, 1, 2, 3), (0, 1, 2), signed=False)
    bad_defect = difference(boundary(bad), tensor_boundary((0, 1, 2, 3), (0, 1, 2)))
    assert bad_defect
    return {
        "authority": "computational exact ordered-affine-simplex controls",
        "coefficient": "Z",
        "cases": cases,
        "essential_five_chain_cases": [row for row in cases if (row["p"], row["q"]) in [(3, 2), (2, 3)]],
        "wrong_unsigned_3_2": {
            "boundary_defect_support": len(bad_defect),
            "boundary_defect_l1": sum(abs(value) for value in bad_defect.values()),
        },
        "native_nonlinear_map_or_polygraph_producer": False,
    }


def gamma_controls():
    # Coefficients are Gaussian rationals, represented by (real, imaginary).
    # Monomials record powers of x,c. This uses only exact Fraction arithmetic.
    def add(left, right):
        out = dict(left)
        for monomial, (real, imag) in right.items():
            old_real, old_imag = out.get(monomial, (Fraction(0), Fraction(0)))
            out[monomial] = (old_real + real, old_imag + imag)
        return {k: v for k, v in out.items() if v != (0, 0)}

    def multiply(left, right):
        out = {}
        for (x0, c0), (r0, i0) in left.items():
            for (x1, c1), (r1, i1) in right.items():
                out = add(out, {(x0 + x1, c0 + c1):
                                (r0 * r1 - i0 * i1, r0 * i1 + i0 * r1)})
        return out

    minus = {(1, 0): (Fraction(1), Fraction(0)),
             (0, 1): (Fraction(0), Fraction(-1))}
    plus = {(1, 0): (Fraction(1), Fraction(0)),
            (0, 1): (Fraction(0), Fraction(1))}
    denominator = multiply(minus, plus)
    assert denominator == {(2, 0): (1, 0), (0, 2): (1, 0)}
    # Numerator of [1/(x-ic)-1/(x+ic)]/(2i).
    numerator = multiply(add(plus, multiply({(0, 0): (-1, 0)}, minus)),
                         {(0, 0): (Fraction(0), Fraction(-1, 2))})
    assert numerator == {(0, 1): (1, 0)}
    # Integration-by-parts ODE integrand, after the known derivative is expanded
    # and common denominator (x+z)^2 divided by exp(-x): -(x+z)-1+(x+z)+1.
    stieltjes_ode_coefficients = tuple(sum(row) for row in
                                      [(-1, 1), (-1, 1), (-1, 1)])
    assert stieltjes_ode_coefficients == (0, 0, 0)
    square_root_coefficient = Fraction(3, 4) / 2
    assert square_root_coefficient == Fraction(3, 8)
    # Re[(cos(c)+i sin(c))(-2 pi i)] = 2 pi sin(c).
    real_cos_coefficient, real_sin_coefficient = 0, -1 * -2
    assert (real_cos_coefficient, real_sin_coefficient) == (0, 2)
    monodromy = []
    for m in [-1, 1, 2]:
        # l'Hopital: sin(mp*pi)/sin(p*pi) -> m*(-1)^m/(-1).
        # exp(mp*pi*i)->(-1)^m, Gamma(1)=1, and z^0=1.
        parity = -1 if m % 2 else 1
        multiplier = 2 * parity * Fraction(m * parity, -1)
        assert multiplier == -2 * m
        monodromy.append({"winding": m,
                          "E1_sheet_change_coefficient_of_pi_i": str(multiplier)})
    # Scaling gives D'(c) = integral exp(-c*y)/(1+y^2) dy.
    # Dominated convergence and arctan endpoints are a reader proof, not a test.
    return {
        "authority": "exact algebra companions; analytic proof and root adjudication required",
        "partial_fraction_residual": 0,
        "Stieltjes_ODE_integrand_coefficient_residual": stieltjes_ode_coefficients,
        "dc_da_coefficient": str(square_root_coefficient),
        "one_sheet_change": "2*pi*sin(c)",
        "DLMF_E18_p1_limit_checks": monodromy,
        "endpoint_scaled_integral_reader_proof": "arctan(infinity)-arctan(0)=pi/2",
        "endpoint_reader_lead": "D(c)/c -> pi/2, so F(a)-F(0) ~ pi*sqrt(3)*sqrt(a)/4; F'(a) diverges at a=0",
        "analytic_or_operator_formula_promoted": False,
        "numerical_agreement_used": False,
    }


def eta_rejection():
    # Old falsifier is retained as an inherited receipt, not replayed for trust.
    return {
        "source": "2610.06136",
        "status": "inherited rejected printed identity",
        "kernel_multiplier_at_s2": str(Fraction(3, 4)),
        "eta_multiplier_at_s2": str(Fraction(1, 2)),
        "upper_Gamma_determinant_producer": False,
        "new_proof_read_in_campaign352": False,
    }


def controls():
    return {
        "schema": "Theory352SourceControls-v1",
        "automatic_promotions": 0,
        "DLMF_retrieval": DLMF_RETRIEVAL,
        "DLMF_payload_pins": payload_pins(),
        "shuffle": shuffle_controls(),
        "product_transport_algebra": product_transport_algebra(),
        "Gamma": gamma_controls(),
        "inherited_eta_rejection": eta_rejection(),
    }


if __name__ == "__main__":
    print(json.dumps(controls(), indent=2, sort_keys=True))
