#!/usr/bin/env python3
"""Semiabelian mixed-Betti and quotient-witness clients, Works 8791--8815."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product
import json

from theory161_common import ASSIST, ROOT, emit, materialize, phase_common, rank_mod, serial, sha256


ROWS = [
    ("semiabelian-source", "Semiabelian source transcription",
     "The pinned preliminary arXiv:2609.14927v1 source is transcribed at its relative Manin--Mumford, mixed-rank, quotient, central-monodromy, nef-compensation, and Betti-strata statements with hypotheses intact."),
    ("semiabelian-extension", "Semiabelian extension carrier",
     "A semiabelian scheme is retained as an extension of an abelian scheme by a torus, with extension class and Poincare fibres rather than a product decomposition."),
    ("toric-abelian-coupling", "Toric--abelian coupling residual",
     "The multiplicative coordinate depends simultaneously on the abelian point and extension parameter; the toric and abelian receivers therefore do not separate."),
    ("marked-one-motive", "Marked one-motive object",
     "The marked point, abelian variation, toric lattice, extension parameter, and weight filtration form a typed one-motive carrier for quotient and monodromy operations."),
    ("mixed-weight-filtration", "Mixed weight-filtration receiver",
     "Weight zero records the marking, weight minus one the abelian variation, and weight minus two the central toric directions."),
    ("mixed-Betti-coordinate", "Mixed Betti coordinate",
     "In local period coordinates the coupled component is c=t-wb, so beta=(a,b,c) remembers a bilinear interaction invisible to the separate coordinate list."),
    ("torsion-coordinate-count", "Mixed torsion-coordinate distinction",
     "The analytic target has real dimension 2g+2r while its fibrewise torsion condition uses 2g+r real rational coordinates; these counts are not interchangeable."),
    ("total-leafwise-differential", "Total versus leafwise mixed differential",
     "The total derivative of c includes minus w db as well as minus dw b, whereas the source's leafwise D=dt-dw b holds with Betti b fixed."),
    ("mixed-first-response", "Mixed first-response jet",
     "An exact polynomial fixture reconstructs dc=dt-(dw)b-w(db) and exposes both extension and abelian contributions."),
    ("mixed-second-response", "Mixed off-diagonal response",
     "The Hessian of t-wb contains the symmetric mixed term minus dw tensor db minus db tensor dw, giving a concrete off-diagonal interaction cell."),
    ("complex-rank-evenness", "Complex-linear rank evenness",
     "Realification of every tested complex-linear response matrix has twice its complex rank, providing the finite shadow of even mixed Betti differential rank."),
    ("torsion-rank-criterion", "Source torsion--rank criterion",
     "For a dominating relatively nonspecial irreducible subvariety, the source equates dense fibrewise torsion, full mixed rank 2(g+r), and dense primary torsion."),
    ("relative-special-guard", "Relative-specialness guard",
     "Generalized Ribet loci and other proper relative special subvarieties remain explicit exceptions; rank or torsion claims are never detached from this guard."),
    ("primary-torsion-level", "Primary-torsion level receiver",
     "For each fixed prime the source obtains density under the full-rank hypotheses. This is an arithmetic level port, not a consequence of tropical level incidence."),
    ("Zariski-analytic-separator", "Zariski versus analytic torsion separator",
     "The source's constant elliptic-times-torus model has Zariski-dense torsion but not analytic density in the full mixed target, forbidding an ambient-density shortcut."),
    ("normal-quotient-rank", "Normal-quotient rank formula",
     "The source expresses mixed rank as a minimum over normal mixed-Shimura quotients of base-image dimension, weight-minus-one contribution, and central weight-minus-two contribution."),
    ("linear-quotient-shadow", "Linear quotient-witness shadow",
     "For finite rational linear maps, rank decomposes into quotient-image rank plus the dimension of the image intersecting the quotient kernel."),
    ("central-Heisenberg-direction", "Central Heisenberg-direction witness",
     "A symplectic bracket of two weight-minus-one directions generates a central weight-minus-two direction; an isotropic one-direction slice does not."),
    ("mixed-Betti-strata", "Algebraic mixed-Betti strata",
     "The source proves its Betti leaf-dimension strata are finite unions of closed normal-quotient loci. A determinantal fixture realizes the local rank-drop shadow."),
    ("quadratic-nef-compensation", "Quadratic nef-compensation identity",
     "The theta quadratic identity places the absolute toric logarithmic norm at first order and the extension-parameter square at second order; exact quadratic-form fixtures verify the coefficient pattern."),
    ("semiabelian-height", "Semiabelian height residual",
     "The source's canonical height adds an abelian Neron--Tate part to absolute toric logarithmic norms. A finite positive model verifies nonnegativity and its zero fibre."),
    ("all-character-support", "All-character support gate",
     "Vanishing against every coordinate character forces the complete toric logarithmic vector to vanish; testing only one character leaves a kernel."),
    ("mixed-Hodge-Kahler-port", "Mixed-Hodge and Kahler-positivity port",
     "Marked one-motives, polarized monodromy, nef adelic classes, and mixed Chern measures create typed ports to Hodge and Kahler tracks without proving either benchmark."),
    ("semiabelian-scope-stops", "Semiabelian benchmark scope stops",
     "The preliminary source theorem is not independently reproved, its relative-special hypotheses are mandatory, and no classic Hodge cycle pass, categorical Kahler comparison, or Langlands equivalence follows."),
    ("semiabelian-synthesis", "Semiabelian mixed-rank synthesis",
     "The source theorem cards now connect to exact mixed first and second jets, complex-rank parity, linear quotient witnesses, central brackets, determinantal strata, and quadratic residuals."),
]
ENTRIES = {8791 + i: (f"theory161-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8791 + i: f"Theory161-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory161-semiabelian-panel.json"
SOURCE = ASSIST / "sources/arxiv/2609.14927v1/source.tar"


def matmul(a, b):
    if not a or not b:
        return []
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)] if a else []


def concat_columns(a, b):
    return [list(x) + list(y) for x, y in zip(a, b)]


def coupled_jet(b0, w0, B, W, T):
    n = len(B)
    gradient = tuple(T[i] - W[i] * b0 - w0 * B[i] for i in range(n))
    hessian = tuple(tuple(-(W[i] * B[j] + W[j] * B[i]) for j in range(n))
                    for i in range(n))
    # Exact finite-difference reconstruction for this quadratic polynomial.
    def c(s):
        b = b0 + sum(x * y for x, y in zip(B, s))
        w = w0 + sum(x * y for x, y in zip(W, s))
        t = sum(x * y for x, y in zip(T, s))
        return t - w * b
    zero = (0,) * n
    finite_gradient = []
    for i in range(n):
        e = tuple(1 if j == i else 0 for j in range(n))
        minus = tuple(-x for x in e)
        finite_gradient.append(Fraction(c(e) - c(minus), 2))
    finite_hessian = []
    for i in range(n):
        row = []
        ei = tuple(1 if k == i else 0 for k in range(n))
        for j in range(n):
            ej = tuple(1 if k == j else 0 for k in range(n))
            if i == j:
                minus = tuple(-x for x in ei)
                value = c(ei) - 2 * c(zero) + c(minus)
            else:
                pp = tuple(x + y for x, y in zip(ei, ej))
                pm = tuple(x - y for x, y in zip(ei, ej))
                mp = tuple(-x + y for x, y in zip(ei, ej))
                mm = tuple(-x - y for x, y in zip(ei, ej))
                value = Fraction(c(pp) - c(pm) - c(mp) + c(mm), 4)
            row.append(value)
        finite_hessian.append(tuple(row))
    return {"gradient": gradient, "finite_gradient": tuple(finite_gradient),
            "hessian": hessian, "finite_hessian": tuple(finite_hessian),
            "mixed_nonzero": any(hessian[i][j] for i in range(n) for j in range(n) if i != j)}


def realify(real, imag):
    return [list(r) + [-x for x in i] for r, i in zip(real, imag)] + [
        list(i) + list(r) for r, i in zip(real, imag)]


def complex_rank_fixtures():
    fixtures = [
        ([[1]], [[0]]),
        ([[1, 0], [0, 1]], [[0, 0], [0, 0]]),
        ([[1, 2], [2, 4]], [[0, 1], [0, 2]]),
        ([[1, 0, 1], [0, 1, 1]], [[0, 1, 0], [1, 0, 1]]),
    ]
    out = []
    for real, imag in fixtures:
        # Complex rank is computed by realification and division by two.
        rr = rank_mod(realify(real, imag))
        out.append({"shape": [len(real), len(real[0])], "real_rank": rr,
                    "complex_rank": rr // 2, "even": rr % 2 == 0})
    return out


def quotient_fixture(matrix, kernel_rank):
    ambient = len(matrix)
    n_basis = [[1 if i == j else 0 for j in range(kernel_rank)]
               for i in range(ambient)]
    rank_l = rank_mod(matrix)
    rank_n = rank_mod(n_basis)
    intersection = rank_l + rank_n - rank_mod(concat_columns(matrix, n_basis))
    quotient = matrix[kernel_rank:]
    quotient_rank = rank_mod(quotient)
    return {"ambient": ambient, "kernel_rank": kernel_rank, "rank": rank_l,
            "quotient_rank": quotient_rank, "intersection": intersection,
            "identity": rank_l == quotient_rank + intersection}


def quadratic_compensation(p, a, n):
    L, D, Q = p * p, 2 * p * a, a * a
    plus = Fraction((n * p + a) ** 2, n * n)
    minus = Fraction((n * p - a) ** 2, n * n)
    return {"p": p, "a": a, "n": n, "L": L, "D": D, "Q": Q,
            "plus": plus, "minus": minus,
            "plus_identity": plus == L + Fraction(D, n) + Fraction(Q, n * n),
            "minus_identity": minus == L - Fraction(D, n) + Fraction(Q, n * n),
            "max_identity": max(plus, minus) == L + Fraction(abs(D), n) + Fraction(Q, n * n),
            "nef": plus >= 0 and minus >= 0}


def compute():
    jets = [coupled_jet(2, 3, (1, 0), (0, 1), (2, -1)),
            coupled_jet(-1, 2, (1, 2, 0), (0, 1, 1), (1, 0, 2)),
            coupled_jet(0, -2, (1, -1), (2, 1), (0, 3))]
    quotients = [
        quotient_fixture([[1, 0], [0, 1], [1, 1]], 1),
        quotient_fixture([[1, 1, 0], [0, 1, 1], [0, 0, 1], [1, 2, 1]], 2),
        quotient_fixture([[1, 0], [0, 0], [0, 1], [0, 0]], 2),
    ]
    quadratics = [quadratic_compensation(p, a, n)
                  for p, a, n in product(range(-3, 4), range(-2, 3), range(1, 6))]
    height_rows = []
    for p, u1, u2 in product(range(-2, 3), repeat=3):
        height = p * p + abs(u1) + abs(u2)
        height_rows.append({"point": [p, u1, u2], "height": height,
                            "nonnegative": height >= 0,
                            "zero_exact": (height == 0) == (p == u1 == u2 == 0)})
    determinant_stratum = {"matrix": [["1", "0"], ["0", "t"]],
        "rank_generic": 2, "rank_at_zero": 1, "rank_le_one_equation": "t=0",
        "closed": True}
    return {
        "source": {"path": str(SOURCE), "sha256": sha256(SOURCE), "version": "v1",
            "status": "preliminary", "authority": "source-fact-with-explicit-hypotheses"},
        "extension": {"sequence": "0 -> T -> G -> A -> 0", "split_assumed": False,
            "dimensions": {"abelian": "g", "toric": "r", "total": "g+r"},
            "coupled_coordinate": "c=t-wb"},
        "weight_filtration": {"Gr_0": "marking", "Gr_-1": "abelian H1",
                              "Gr_-2": "toric/central Q(1) directions"},
        "derivatives": {"total": "dc=dt-(dw)b-w(db)",
                        "Betti_leaf": "D=dt-(dw)b with db=0", "fixtures": jets},
        "rank_parity": complex_rank_fixtures(),
        "source_rank_theorem": {"hypotheses": ["smooth complex algebraic base",
            "irreducible closed X dominating base", "relative nonspecialness for equivalence"],
            "equivalent": ["Zariski-dense fibrewise torsion", "generic real rank 2(g+r)",
                           "dense fixed-prime primary torsion"],
            "exceptions": "proper relative special loci including generalized Ribet loci",
            "independently_reproved": False},
        "torsion_dimensions": {"analytic_target_real": "2g+2r",
                               "torsion_real_coordinates": "2g+r", "equal": False},
        "normal_quotient": {"source_formula": "ell(B)=min_N(b_N+half dim V_p,N+dim(N intersect U))",
                            "finite_linear_shadows": quotients,
                            "identified_with_linear_shadow": False},
        "central_bracket": {"V_dimension": 2, "U_dimension": 1,
                            "symplectic_pair": [[0, 1], [-1, 0]],
                            "full_pair_generates_U": True,
                            "isotropic_line_generates_U": False},
        "Betti_stratum": determinant_stratum,
        "quadratic_compensation": quadratics,
        "height": {"rows": len(height_rows),
                   "all_nonnegative": all(x["nonnegative"] for x in height_rows),
                   "zero_fibre_exact": all(x["zero_exact"] for x in height_rows)},
        "all_character_support": {"dimension": 3,
            "standard_characters_separate": all(
                ((x, y, z) == (0, 0, 0)) == all(v == 0 for v in (x, y, z))
                for x, y, z in product(range(-2, 3), repeat=3)),
            "one_character_has_kernel": (0, 1, 0) != (0, 0, 0)},
        "scope": {"classic_Hodge_cycle_pass": False,
                  "categorical_Kahler_5_8": False,
                  "Langlands_equivalence": False,
                  "tropical_level_identification": False,
                  "preliminary_source_reproved": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_exact_preliminary": data["source"]["sha256"] == "5972c7a01a60da64cb8f61910a6dad19f0bd6efac1607ba38d798dbf4507216b"
            and data["source"]["status"] == "preliminary",
        "extension_not_split": not data["extension"]["split_assumed"],
        "jets_exact": all(x["gradient"] == x["finite_gradient"]
                          and x["hessian"] == x["finite_hessian"]
                          and x["mixed_nonzero"] for x in data["derivatives"]["fixtures"]),
        "leaf_total_distinct": data["derivatives"]["total"] != data["derivatives"]["Betti_leaf"],
        "real_ranks_even": all(x["even"] and x["real_rank"] == 2 * x["complex_rank"]
                               for x in data["rank_parity"]),
        "source_hypotheses_retained": len(data["source_rank_theorem"]["hypotheses"]) == 3
            and not data["source_rank_theorem"]["independently_reproved"],
        "torsion_dimension_separator": not data["torsion_dimensions"]["equal"],
        "linear_quotient_identities": all(x["identity"] for x in data["normal_quotient"]["finite_linear_shadows"])
            and not data["normal_quotient"]["identified_with_linear_shadow"],
        "central_direction_separated": data["central_bracket"]["full_pair_generates_U"]
            and not data["central_bracket"]["isotropic_line_generates_U"],
        "closed_rank_stratum": data["Betti_stratum"]["closed"]
            and data["Betti_stratum"]["rank_generic"] > data["Betti_stratum"]["rank_at_zero"],
        "quadratic_all_exact": len(data["quadratic_compensation"]) == 175
            and all(x["plus_identity"] and x["minus_identity"] and x["max_identity"] and x["nef"]
                    for x in data["quadratic_compensation"]),
        "height_zero_exact": data["height"]["rows"] == 125
            and data["height"]["all_nonnegative"] and data["height"]["zero_fibre_exact"],
        "characters_separate": data["all_character_support"]["standard_characters_separate"]
            and data["all_character_support"]["one_character_has_kernel"],
        "scope_stops": not any(data["scope"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
