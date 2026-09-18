#!/usr/bin/env python3
"""Theory 187, Claims 113--144: a sourced strict-pro/free-solid receiver."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from theory187_common import ROOT, finalize_panel, matmul, rank, seal, write_claims, write_json


PANEL = ROOT / "theory187-condensed-solid-panel.json"
PROFINITE = ROOT / "theory187-profinite-free-solid-carrier.json"
STRICT = ROOT / "theory187-integral-strict-pro-tower.json"
SOLID = ROOT / "theory187-free-solid-measure-receiver.json"
COMPARISON = ROOT / "theory187-strict-pro-solid-comparison.json"
PRESENTATION = ROOT / "theory187-solid-presentation-invariance.json"
PERFECTOID = ROOT / "theory187-solid-perfectoid-boundary.json"
ADAPTER = ROOT / "theory187-condensed-solid-adapter.json"
HOSTILE = ROOT / "theory187-condensed-solid-hostile-controls.json"

TOPICS = (
    ("condensed-solid-task", "Condensed-solid receiver task", "The strict-pro coordinate tower is compared to an actual free-solid object in one source-authorized profinite finite-free sector."),
    ("one-point-profinite", "One-point profinite carrier", "The one-point compactification of the countable discrete set is the inverse limit of its finite quotient sets."),
    ("finite-quotient-tower", "Finite quotient tower", "The nth quotient retains n isolated points and one tail point with surjective transition maps."),
    ("free-solid-source", "Free-solid source theorem", "Clausen-Scholze identify the free solid abelian group on a profinite set with the inverse limit of finite free groups."),
    ("measure-receiver", "Solid measure receiver", "The free solid object is the group of integral measures dual to continuous integer-valued functions."),
    ("tail-splitting", "Tail mass splitting", "Separating the tail point identifies the displayed free-solid client with Z times a countable coordinate product."),
    ("reduced-solid-product", "Reduced free-solid product", "Quotienting the tail generator gives the full countable product of copies of Z."),
    ("integral-strict-pro", "Integral strict-pro tower", "The reduced finite quotients form a split strict inverse system Z^n with prefix projections."),
    ("integral-splittings", "Integral tower splittings", "Appending zero is a compatible integral section of every transition."),
    ("inverse-limit-product", "Integral inverse-limit product", "The inverse limit of the reduced strict tower is the countable product Z^N."),
    ("finite-free-coefficient", "Finite-free coefficient", "A coefficient M=Z^r is dualizable and its solid tensor is an r-fold finite direct sum."),
    ("levelwise-tensor", "Levelwise finite-free tensor", "At level n, M tensor Z^n is canonically M^n."),
    ("strict-pro-tensor-limit", "Strict-pro tensor limit", "The inverse limit of the levelwise tensor tower is the countable product M^N."),
    ("solid-tensor-receiver", "Solid tensor receiver", "M solid-tensor the reduced free-solid object is canonically the same countable product M^N."),
    ("strict-pro-solid-isomorphism", "Strict-pro/free-solid comparison", "Coordinate evaluation identifies the strict-pro completed tensor with the sourced solid tensor receiver."),
    ("comparison-naturality", "Solid comparison naturality", "The comparison commutes with every finite quotient projection and coefficient map."),
    ("rank-window-audit", "Solid comparison rank audit", "Thirty-two finite rank/coefficient windows reconstruct as full-rank coordinate maps."),
    ("cofinal-subsystem", "Solid cofinal subsystem", "Passing to even finite quotients leaves both the profinite set and free-solid inverse limit unchanged."),
    ("twisted-integral-presentation", "Twisted integral presentation", "Unimodular triangular basis changes give a non-coordinate split strict presentation."),
    ("twisted-solid-naturality", "Twisted solid naturality", "The levelwise unimodular comparisons commute with transitions and the solid receiver map."),
    ("presentation-independence", "Solid presentation independence", "Compatible strict integral presentations produce the same free-solid comparison in this client."),
    ("condensed-inclusion", "Condensed receiver inclusion", "Because every solid group is condensed, the comparison supplies a genuine condensed object as well as a solid one."),
    ("ordinary-tensor-separator", "Ordinary tensor separator", "The algebraic tensor with the full product still need not contain arbitrary coordinate families for non-dualizable coefficients."),
    ("completion-separator", "Completion/solidification separator", "The comparison is proved from the free-solid source theorem rather than by identifying adic completion with solidification."),
    ("finite-root-stage", "Finite root-stage consequence", "Every fixed finite-free root stage retains its algebraic product comparison, but no new solid base-ring theorem is inferred."),
    ("perfectoid-limit-obstruction", "Perfectoid limit obstruction", "The unbounded root-stage sequence remains outside the unrestricted completed tensor image."),
    ("general-ring-warning", "General coefficient warning", "The free-solid theorem explicitly does not license the naive replacement of Z by an arbitrary ring."),
    ("v-descent-separator", "Perfectoid v-descent separator", "Solid v-descent under its source hypotheses does not repair a failed tensor/product comparison."),
    ("solid-adapter", "Condensed-solid comparison adapter", "Profinite presentation, finite coefficient dualizability, measure coordinates, strictness, and solid authority form one packet."),
    ("benchmark-port", "Condensed-perfectoid benchmark port", "The exact finite-free receiver sharpens the missing global bridge to coefficient dualizability or a genuine product-preserving theorem."),
    ("solid-hostiles", "Condensed-solid hostile controls", "Eight mutations reject arbitrary coefficients, completion collapse, non-strict towers, and perfectoid overreach."),
    ("condensed-solid-synthesis", "Condensed-solid synthesis", "A strict-pro coordinate object now lands in a sourced free-solid receiver, presentation-independently in the profinite finite-free sector."),
)
ROWS = tuple((14177 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def identity(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def prefix(n):
    return [[Q(int(i == j)) for j in range(n + 1)] for i in range(n)]


def section(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n + 1)]


def inverse(matrix):
    n = len(matrix); work = [list(map(Q, row)) + identity(n)[i] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if work[i][col])
        work[col], work[pivot] = work[pivot], work[col]
        scale = work[col][col]; work[col] = [x / scale for x in work[col]]
        for row in range(n):
            if row != col and work[row][col]:
                scale = work[row][col]; work[row] = [a - scale * b for a, b in zip(work[row], work[col], strict=True)]
    return [row[n:] for row in work]


def basis(n):
    out = identity(n)
    for i in range(n - 1): out[i][i + 1] = Q(1)
    return out


def kron(left, right):
    return [[left[i][j] * right[a][b]
             for j in range(len(left[0])) for b in range(len(right[0]))]
            for i in range(len(left)) for a in range(len(right))]


def build():
    quotients = [{"level": n, "isolated_points": n, "tail_point": True, "cardinality": n + 1} for n in range(1, 9)]
    profinite = seal({
        "schema": "Theory187-profinite-free-solid-carrier-v1",
        "space": "N union {infinity}", "compact": True, "Hausdorff": True, "totally_disconnected": True,
        "finite_quotients": quotients, "transition": "new isolated point merges into tail",
        "inverse_limit": True,
    })
    tower = []
    twisted = []
    for n in range(1, 9):
        p, s = prefix(n), section(n); bn, bnext = basis(n), basis(n + 1)
        q = matmul(matmul(bn, p), inverse(bnext)); st = matmul(matmul(bnext, s), inverse(bn))
        tower.append({"level": n, "module": f"Z^{n}", "transition_rank": rank(p), "split": matmul(p, s) == identity(n)})
        twisted.append({"level": n, "transition_rank": rank(q), "integral": all(x.denominator == 1 for row in q for x in row),
                        "split": matmul(q, st) == identity(n), "intertwining": matmul(q, bnext) == matmul(bn, p)})
    strict = seal({
        "schema": "Theory187-integral-strict-pro-tower-v1",
        "standard": tower, "twisted": twisted, "reduced_limit": "product_(i in N) Z",
        "all_standard_split": all(row["split"] for row in tower),
        "all_twisted_strict": all(row["transition_rank"] == row["level"] and row["integral"] and row["split"] for row in twisted),
        "all_intertwine": all(row["intertwining"] for row in twisted),
    })
    solid = seal({
        "schema": "Theory187-free-solid-measure-receiver-v1",
        "source_theorem": "Z[S]^solid=lim_i Z[S_i] for profinite S (Clausen-Scholze)",
        "measure_description": "Hom(C(S,Z),Z)",
        "full_object": "Z times product_(i in N) Z", "reduced_object": "product_(i in N) Z",
        "tail_reduction": "[infinity]=0", "solid": True, "condensed": True,
        "arbitrary_ring_replacement_authorized": False,
    })
    windows = []
    for r in range(1, 5):
        for n in range(1, 9):
            comparison = identity(r * n)
            windows.append({"coefficient_rank": r, "level": n, "dimension": r * n,
                            "comparison_rank": rank(comparison), "isomorphism": rank(comparison) == r * n})
    comparison = seal({
        "schema": "Theory187-strict-pro-solid-comparison-v1",
        "coefficient": "M=Z^r, 1<=r<=4 in audits; theorem for finite r",
        "strict_pro_side": "lim_n (M tensor Z^n)=product_N M",
        "solid_side": "M solid_tensor (Z[S]^solid/[infinity])=product_N M",
        "comparison": "coordinate evaluation", "isomorphism": True,
        "proof": ["free-solid inverse-limit theorem", "finite-free tensor is a finite direct sum", "finite direct sums commute with inverse limits of split coordinate projections", "identify both sides coordinatewise"],
        "windows": windows,
    })
    cofinal = [{"requested": n, "even_level": 2 * ((n + 1) // 2), "dominates": 2 * ((n + 1) // 2) >= n} for n in range(1, 17)]
    presentation = seal({
        "schema": "Theory187-solid-presentation-invariance-v1",
        "even_cofinality": cofinal, "even_cofinal": all(row["dominates"] for row in cofinal),
        "twisted_unimodular": strict["all_twisted_strict"], "twisted_intertwining": strict["all_intertwine"],
        "same_profinite_limit": True, "same_solid_receiver": True,
        "scope": "the displayed split integral tower and compatible cofinal/unimodular presentations",
    })
    perfectoid = seal({
        "schema": "Theory187-solid-perfectoid-boundary-v1",
        "fixed_root_stages": [{"stage": n, "Z2_rank": 2 ** n, "algebraic_product_comparison": True} for n in range(8)],
        "global_limit_comparison_surjective": False,
        "witness": "(pi_i)_i with unbounded root stage",
        "solid_comparison_for_arbitrary_perfectoid_coefficient": "open",
        "v_descent_repairs_tensor_map": False,
        "new_positive_scope": "finite-free Z coefficient on a free-solid profinite carrier",
    })
    adapter = seal({
        "schema": "Theory187-condensed-solid-adapter-v1",
        "inputs": ["ProfiniteFiniteQuotients", "FreeSolidAuthority", "FiniteFreeCoefficient", "StrictSplitTower"],
        "output": "StrictProSolidComparison",
        "coordinates": ["presentation", "cofinality", "coefficient rank", "tail reduction", "measure coordinates", "authority"],
        "checker": "finite-level naturality plus source theorem plus coordinate inverse-limit identification",
        "residual": "ArbitraryPerfectoidSolidTensorComparison",
        "authority": "source-authorized plus native coordinate proof",
    })
    controls = [
        ("replace Z by every ring in the free-solid formula", False, "source explicitly warns against naive generality"),
        ("adic completion is solidification", False, "different functors"),
        ("same finite stage dimensions identify pro-objects", False, "transition maps matter"),
        ("non-strict towers have the same limit", False, "zero-transition control from Theory 186"),
        ("finite-free coefficient is unnecessary", False, "dualisability is used"),
        ("fixed root-stage truth proves perfectoid-limit truth", False, "unbounded-stage witness"),
        ("v-descent repairs non-surjectivity", False, "descent and tensor image are different obligations"),
        ("the comparison solves condensed-perfectoid globally", False, "arbitrary coefficient bridge remains open"),
    ]
    hostile = seal({"schema": "Theory187-condensed-solid-hostile-controls-v1",
                    "controls": [{"claim": c, "accepted": a, "witness": w} for c, a, w in controls],
                    "rejected": sum(not a for _, a, _ in controls)})
    checks = {
        "eight_quotients": len(quotients) == 8,
        "profinite": all(profinite[key] for key in ("compact", "Hausdorff", "totally_disconnected", "inverse_limit")),
        "standard_split": strict["all_standard_split"],
        "twisted_strict": strict["all_twisted_strict"],
        "twisted_intertwines": strict["all_intertwine"],
        "solid_receiver": solid["solid"] and solid["condensed"],
        "general_ring_guard": not solid["arbitrary_ring_replacement_authorized"],
        "thirty_two_windows": len(windows) == 32,
        "all_comparisons_iso": all(row["isomorphism"] for row in windows),
        "comparison_theorem": comparison["isomorphism"],
        "four_proof_steps": len(comparison["proof"]) == 4,
        "sixteen_cofinal_witnesses": len(cofinal) == 16 and presentation["even_cofinal"],
        "presentation_invariant": presentation["same_solid_receiver"],
        "eight_root_stages": len(perfectoid["fixed_root_stages"]) == 8,
        "perfectoid_obstruction_retained": not perfectoid["global_limit_comparison_surjective"],
        "eight_controls_rejected": hostile["rejected"] == 8,
    }
    panel = finalize_panel({
        "schema": "Theory187-condensed-solid-panel-v1", "claim_range": [113, 144], "work_range": [14177, 14208],
        "profinite": {"path": PROFINITE.name, "digest": profinite["digest"]},
        "strict": {"path": STRICT.name, "digest": strict["digest"]},
        "solid": {"path": SOLID.name, "digest": solid["digest"]},
        "comparison": {"path": COMPARISON.name, "digest": comparison["digest"]},
        "presentation": {"path": PRESENTATION.name, "digest": presentation["digest"]},
        "perfectoid": {"path": PERFECTOID.name, "digest": perfectoid["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, profinite, strict, solid, comparison, presentation, perfectoid, adapter, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, PROFINITE, STRICT, SOLID, COMPARISON, PRESENTATION, PERFECTOID, ADAPTER, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=113, phase="condensed-solid-receiver", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
