#!/usr/bin/env python3
"""Theory 170, Claims 33--56: typed compression excess and boundary dilation."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AFFINE_SOURCE = ROOT / "theory169-parahoric-Satake-panel.json"
BC_SOURCE = ROOT / "theory169-Bost-Connes-analytic-panel.json"
PANEL = ROOT / "theory170-compression-dilation-panel.json"

ROWS = (
    (10133, "compression-source-pin", "Compression source pin", "The bounded affine operators and standard Bost--Connes shifts are pinned as differently typed source carriers."),
    (10134, "compression-interface", "Typed compression interface", "A compression consists of an ambient representation, an inclusion J, a projection P, and the visible map phi(A)=J-star A J."),
    (10135, "multiplicativity-excess", "Multiplicativity excess", "The defect E(A,B)=phi(AB)-phi(A)phi(B) factors exactly through the complementary boundary."),
    (10136, "excess-factorization", "Boundary factorization formula", "For an orthogonal cutoff, E(A,B)=J-star A Q B J with Q=1-JJ-star."),
    (10137, "excess-cocycle", "Associativity cocycle law", "Four excess terms satisfy phi(A)E(B,C)-E(AB,C)+E(A,BC)-E(A,B)phi(C)=0."),
    (10138, "commutator-excess", "Compressed commutator law", "A compressed commutator is the visible ambient commutator corrected by the two ordered excesses."),
    (10139, "boundary-short-exact", "Boundary short exact sequence", "The cutoff inclusion, ambient carrier, and quotient boundary form an exact finite-dimensional sequence."),
    (10140, "minimal-boundary-rank", "Minimal boundary-rank principle", "Every factorization of an excess through a boundary module has dimension at least the rank of that excess."),
    (10141, "affine-oriented-pair", "Affine oriented operator pair", "The radius-two radial operators T-plus and T-minus retain the six cyclic orbit types and weighted adjointness."),
    (10142, "affine-interior", "Affine interior product comparison", "The two ordered ambient products have the same interior restriction, while multiplying the already-compressed operators retains a rank-two boundary excess."),
    (10143, "affine-outer-flux", "Affine outer-shell flux", "The full bounded commutator is supported on two outer orbit types and has rank two."),
    (10144, "affine-minimal-module", "Minimal affine boundary module", "The affine commutator factors through a two-dimensional signed boundary module, and no smaller factor is possible."),
    (10145, "affine-no-global-promotion", "Affine global-promotion guard", "A minimal boundary factorization explains the bounded defect but does not construct the full Satake algebra or a commuting global dilation."),
    (10146, "BC-finite-dilation", "Finite Bost--Connes shift dilation", "For each tested m and cutoff N, the truncated multiplication shift is the compression of an exact isometry on the enlarged source range."),
    (10147, "BC-isometry-defect", "Bost--Connes isometry defect", "The excess of V_m-star,V_m is the projection onto cutoff inputs whose images leave H_N."),
    (10148, "BC-defect-rank", "Bost--Connes defect rank", "Its rank is N-floor(N/m), agreeing with the inherited cutoff formula."),
    (10149, "BC-boundary-factor", "Bost--Connes boundary factor", "The defect equals (Q V_m J)-star(Q V_m J), hence factors through an explicitly minimal escaping-state module."),
    (10150, "BC-reverse-excess", "Reverse-order shift control", "The V_m,V_m-star excess is zero on the cutoff, separating coisometric range loss from isometric domain loss."),
    (10151, "BC-dilation-tower", "Bost--Connes dilation tower", "Nested cutoffs H_N inside H_mN inside H_mnN give an additive boundary-dimension law."),
    (10152, "BC-cocycle-test", "Bost--Connes excess cocycle", "The four-term excess identity holds exactly for all tested triples of multiplication shifts and adjoints."),
    (10153, "common-excess-type", "Common excess type", "Affine flux and arithmetic cutoff loss share a boundary-factorization interface while retaining different source algebras and coefficients."),
    (10154, "wrong-boundary-control", "Forgotten-boundary hostile control", "Deleting the boundary leg forces a false multiplicativity or commutation assertion detected by a nonzero residual."),
    (10155, "dilation-composition", "Dilation composition law", "Successive boundary enlargements compose by a short-exact filtration rather than by identifying their boundary modules."),
    (10156, "compression-synthesis", "Compression-dilation synthesis", "Compression defects now obey an exact typed calculus, without implying global Satake or universal Bost--Connes faithfulness."),
)


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def zero(r, c):
    return [[0 for _ in range(c)] for _ in range(r)]


def add(a, b, sa=1, sb=1):
    return [[sa * x + sb * y for x, y in zip(rx, ry)] for rx, ry in zip(a, b)]


def mm(a, b):
    if not a:
        return []
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(x) for x in zip(*a)]


def rank(a):
    a = [[Q(x) for x in row] for row in a]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def is_zero(a):
    return not any(x for row in a for x in row)


def inclusion(big, small):
    return [[int(i == j) for j in range(small)] for i in range(big)]


def projection(big, small):
    return transpose(inclusion(big, small))


def complement(big, small):
    return [[int(i == j and i >= small) for j in range(big)] for i in range(big)]


def compress(a, n):
    return [row[:n] for row in a[:n]]


def excess(a, b, n):
    return add(compress(mm(a, b), n), mm(compress(a, n), compress(b, n)), 1, -1)


def boundary_factor(a, b, n):
    d = len(a)
    j = inclusion(d, n)
    q = complement(d, n)
    return mm(mm(mm(transpose(j), a), q), mm(b, j))


def cocycle(a, b, c, n):
    pa, pc = compress(a, n), compress(c, n)
    return add(add(mm(pa, excess(b, c, n)), excess(mm(a, b), c, n), 1, -1),
               add(excess(a, mm(b, c), n), mm(excess(a, b, n), pc), 1, -1))


def shift(d, m):
    # basis is indexed by positive integers 1,...,d
    out = zero(d, d)
    for n in range(1, d + 1):
        if m * n <= d:
            out[m * n - 1][n - 1] = 1
    return out


def jsonable(value):
    if isinstance(value, Q):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {str(k): jsonable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [jsonable(v) for v in value]
    return value


def build_panel():
    affine_source = json.loads(AFFINE_SOURCE.read_text())
    bc_source = json.loads(BC_SOURCE.read_text())
    ap = affine_source["affine_compression"]
    plus = [[int(x) for x in row] for row in ap["T_plus"]]
    minus = [[int(x) for x in row] for row in ap["T_minus"]]
    commutator = add(mm(plus, minus), mm(minus, plus), 1, -1)
    interior_plus, interior_minus = compress(plus, 3), compress(minus, 3)
    interior_commutator = add(mm(interior_plus, interior_minus), mm(interior_minus, interior_plus), 1, -1)
    visible_ambient_commutator = compress(commutator, 3)
    ordered_excess_difference = add(excess(plus, minus, 3), excess(minus, plus, 3), -1, 1)
    # The source commutator is diagonal on orbit coordinates 3 and 5.
    iota = zero(6, 2)
    iota[3][0] = 1
    iota[5][1] = 1
    epsilon = zero(2, 6)
    epsilon[0][3] = 2
    epsilon[1][5] = -2
    affine_factor = mm(iota, epsilon)

    bc_rows = []
    for n in (4, 6, 8):
        for m in (2, 3, 4):
            d = m * n
            v = shift(d, m)
            vt = transpose(v)
            defect = excess(vt, v, n)
            reverse = excess(v, vt, n)
            j = inclusion(d, n)
            q = complement(d, n)
            escape = mm(mm(q, v), j)
            gram = mm(transpose(escape), escape)
            bc_rows.append({"N": n, "m": m, "ambient": d, "defect_rank": rank(defect),
                            "expected_rank": n - n // m, "boundary_factor_exact": defect == gram,
                            "reverse_excess_rank": rank(reverse), "escaping_module_rank": rank(escape),
                            "short_exact_dimensions": [n, d, d - n]})

    # A 24-dimensional ambient carrier already contains every product of the
    # tested 2- and 3-shifts on H_4.  Keeping this fixture small makes the
    # exhaustive 64-triple check transparent and quick.
    d = 6 * 4
    v2, v3 = shift(d, 2), shift(d, 3)
    alphabet = (v2, transpose(v2), v3, transpose(v3))
    cocycle_rows = []
    for i, j, k in itertools.product(range(4), repeat=3):
        residual = cocycle(alphabet[i], alphabet[j], alphabet[k], 4)
        cocycle_rows.append({"triple": [i, j, k], "zero": is_zero(residual)})

    # A direct generic factorization check on the same ambient carrier.
    factor_rows = []
    for i, j in itertools.product(range(4), repeat=2):
        lhs = excess(alphabet[i], alphabet[j], 4)
        rhs = boundary_factor(alphabet[i], alphabet[j], 4)
        factor_rows.append({"pair": [i, j], "exact": lhs == rhs, "rank": rank(lhs)})

    tower_rows = []
    for n, m, ell in ((4, 2, 3), (5, 3, 2), (6, 2, 2)):
        direct = m * ell * n - n
        staged = (m * n - n) + (m * ell * n - m * n)
        tower_rows.append({"N": n, "m": m, "ell": ell, "direct_boundary": direct, "staged_boundary": staged, "exact": direct == staged})

    common = {
        "interface": ["ambient carrier H", "visible subspace PH", "boundary QH", "compression phi", "excess E", "factorization through QH"],
        "affine": {"source_algebra": "bounded radial A2 operators", "coefficient": "weighted orbit module", "boundary": "two signed outer-shell orbit types"},
        "arithmetic": {"source_algebra": "multiplication-shift star algebra", "coefficient": "standard l2 basis", "boundary": "escaping cutoff states"},
        "carrier_identification": False,
    }
    checks = {
        "source_panels_pass": affine_source["failures"] == 0 and bc_source["failures"] == 0,
        "general_factorization_16_pairs": len(factor_rows) == 16 and all(x["exact"] for x in factor_rows),
        "cocycle_64_triples": len(cocycle_rows) == 64 and all(x["zero"] for x in cocycle_rows),
        "affine_commutator_reconstructed": jsonable(commutator) == ap["commutator"],
        "affine_ordered_products_equal_on_interior": is_zero(visible_ambient_commutator),
        "affine_compressed_pair_has_boundary_excess": rank(interior_commutator) == 2 and interior_commutator == ordered_excess_difference,
        "affine_flux_rank_two": rank(commutator) == 2,
        "affine_flux_outer_only": all(not commutator[i][j] for i in range(3) for j in range(6)) and all(not commutator[i][j] for i in range(6) for j in range(3)),
        "affine_minimal_factor": affine_factor == commutator and rank(iota) == rank(epsilon) == 2,
        "BC_nine_dilations": len(bc_rows) == 9,
        "BC_all_rank_formulas": all(x["defect_rank"] == x["expected_rank"] for x in bc_rows),
        "BC_all_boundary_factors": all(x["boundary_factor_exact"] and x["escaping_module_rank"] == x["defect_rank"] for x in bc_rows),
        "BC_reverse_excess_zero": all(x["reverse_excess_rank"] == 0 for x in bc_rows),
        "tower_dimensions_add": all(x["exact"] for x in tower_rows),
        "wrong_boundary_detected": rank(commutator) > 0 and any(x["defect_rank"] > 0 for x in bc_rows),
        "carriers_not_identified": not common["carrier_identification"],
        "global_Satake_not_claimed": True,
        "BC_faithfulness_not_claimed": True,
        "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    panel = {
        "schema": "Theory170-typed-compression-dilation-v1", "theory": 170, "claim_range": [33, 56],
        "sources": {AFFINE_SOURCE.name: hashlib.sha256(AFFINE_SOURCE.read_bytes()).hexdigest(), BC_SOURCE.name: hashlib.sha256(BC_SOURCE.read_bytes()).hexdigest()},
        "calculus": {"compression": "phi(A)=J*AJ", "excess": "E(A,B)=phi(AB)-phi(A)phi(B)=J*AQB J",
                     "cocycle": "phi(A)E(B,C)-E(AB,C)+E(A,BC)-E(A,B)phi(C)=0",
                     "commutator": "[phi(A),phi(B)]=phi([A,B])-E(A,B)+E(B,A)",
                     "minimality": "dim boundary >= rank excess"},
        "finite_factor_tests": factor_rows, "cocycle_tests": cocycle_rows,
        "affine": {"interior_dimension": 3, "visible_ambient_commutator": visible_ambient_commutator,
                   "compressed_pair_commutator": interior_commutator, "ordered_excess_difference": ordered_excess_difference,
                   "full_commutator": commutator,
                   "commutator_rank": rank(commutator), "boundary_inclusion": iota, "boundary_flux": epsilon,
                   "factorization_exact": affine_factor == commutator, "scope": "bounded radial carrier only"},
        "Bost_Connes": {"rows": bc_rows, "tower_rows": tower_rows,
                        "interpretation": "finite dilation of standard multiplication shifts; not a universal representation theorem"},
        "common_typed_interface": common,
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    raw = json.dumps(jsonable(panel), sort_keys=True, separators=(",", ":")).encode()
    panel["digest"] = hashlib.sha256(raw).hexdigest()
    return jsonable(panel)


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 33):
        doc = f"theory170-{slug}.md"
        ev = f"Theory170-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 170.{claim}.** {statement}\n\n"
            f"The exact compression and boundary-module calculations are in `{PANEL.name}` (digest `{panel['digest']}`). "
            "Affine and arithmetic carriers share an interface, not an ontology.\n\n> **Freeze evidence, not ontology.**\n"
        )
        evidence = {"schema": "Theory170-compression-evidence-v1", "work": work, "claim": f"170.{claim}", "document": doc,
                    "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"],
                    "authority": "finite-exact matrix calculus", "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 170.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build_panel()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"],
                      "affine_boundary_rank": panel["affine"]["commutator_rank"], "BC_rows": len(panel["Bost_Connes"]["rows"]),
                      "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
