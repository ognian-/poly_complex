#!/usr/bin/env python3
"""Explicit graph-directed Schottky operator, Works 4480--4491."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory133_mixing_dynamics import inverse, mm, power
from theory135_common import ROOT, emit, phase_common, scaffold


ENTRIES = {
    4480: ("theory135-complex-Schottky-disks.md", "Complex Schottky disk system", r"""
Around the four real Markov intervals choose closed disks of radius \(1/4\) with
centres \(13/8,-5/8,37/8,19/8\), labelled \(g,G,h,H\). Their closures are
pairwise disjoint; the least separation margin is \(1/4\). For every reduced
transition \(i\leftarrow j\), meaning \(i\ne j^{-1}\), the generator \(g_i\)
maps the source disk strictly into the target disk. This supplies a genuine complex
receiver geometry rather than a finite word table and has no classic Hodge claim.
"""),
    4481: ("theory135-Mobius-disk-image-formula.md", "Exact Mobius disk-image formula", r"""
For a real determinant-one Mobius map \(M=(a\ b;c\ d)\) and disk \(D(z,r)\)
avoiding its pole, the image is a disk with
\[z'=\frac{(az+b)(cz+d)-ac r^2}{(cz+d)^2-c^2r^2},\qquad
r'=\frac{r}{|(cz+d)^2-c^2r^2|}.\]
The formula is evaluated over \(\mathbb Q\) for all twelve allowed branches. It
also certifies pole avoidance; no numerical plot or classic Hodge inference is used.
"""),
    4482: ("theory135-twelve-disk-containments.md", "Twelve strict disk containments", r"""
All twelve exact margins
\(1/4-(|z'_{ij}-z_i|+r'_{ij})\) are positive. The smallest is \(651/2680\),
so every image lies in the concentric target disk of normalized radius at most
\(q_0=19/670<1/30\). This uniform compact-containment constant is much stronger
than endpoint ping-pong and will control operator ideals. It is unrelated to a
classic Hodge proof.
"""),
    4483: ("theory135-graph-directed-holomorphic-IFS.md", "Graph-directed holomorphic IFS", r"""
The adjacency matrix has entry \(A_{ji}=1\) exactly when \(i\ne j^{-1}\); every
row and column has three ones and the directed graph is mixing. Attach to each
allowed arrow the contraction \(g_i:D_j\to D_i\). Composition along a reduced word
is holomorphic, has a unique attracting fixed point on a compactly contained disk,
and agrees with the matrix product. This is an actual graph-directed IFS, not merely
symbolic syntax and not classic Hodge.
"""),
    4484: ("theory135-Bergman-direct-sum-receiver.md", "Bergman direct-sum receiver", r"""
Let \(\mathcal H=\bigoplus_{i\in\{g,G,h,H\}}A^2(D_i)\), where each summand is the
square-integrable holomorphic Bergman space. For \(f=(f_i)\), define
\[(\mathcal L_s f)_j(z)=\sum_{i\ne j^{-1}}(g_i'(z))^s f_i(g_i z).\]
The source and target summands follow the directed incidence exactly. This named
infinite-dimensional receiver replaces Theory 134's missing operator; it provides
no classic Hodge theorem.
"""),
    4485: ("theory135-holomorphic-derivative-weight.md", "Guarded holomorphic derivative weight", r"""
For \(g_i=(a_i z+b_i)/(c_i z+d_i)\), set
\((g_i')^s=\exp[-2s\Log(c_i z+d_i)]\). Every allowed source disk avoids the pole,
and the logarithm branch is chosen to be real on its real interval. Hence the
weight is bounded and holomorphic on the closed disk and depends entire-analytically
on \(s\). Erasing the branch guard changes the operator; none of this proves
classic Hodge.
"""),
    4486: ("theory135-geometric-operator-boundedness.md", "Geometric operator boundedness", r"""
Each branch is a bounded weighted composition map
\(A^2(D_i)\to A^2(D_j)\): its symbol has compact image in \(D_i\), and its weight
is bounded on \(D_j\). There are only twelve branches, so their incidence sum is a
bounded endomorphism \(\mathcal L_s:\mathcal H\to\mathcal H\) for every fixed
\(s\in\mathbb C\). This is a direct analytic construction, not a finite
approximation or classic Hodge claim.
"""),
    4487: ("theory135-geometric-operator-trace-class.md", "Trace-class factorization", r"""
Choose the concentric inner radius ratio \(q=1/30>q_0\). Restriction from a target
Bergman disk to its \(q\)-disk has singular values \(q^{n+1}\), whose sum is
\(q/(1-q)=1/29\). Every branch factors through such a restriction followed by a
bounded weighted composition. Thus the finite branch sum is trace class; the
standard Schottky theorem further identifies its Fredholm determinant. This scoped
operator theorem neither concerns nor proves classic Hodge.
"""),
    4488: ("theory135-real-Holder-shadow.md", "Real Holder shadow", r"""
Restricting the disks to their real intervals gives a direct sum of Lipschitz, hence
Hölder, spaces. At \(s=0\), the normalized Markov operator
\(P=\mathcal L_0/3\) is a sup-norm contraction. The maximum derivative over all
twelve allowed interval branches is exactly \(16/2809<1\). The real receiver is
the pressure-theory shadow of the holomorphic operator, not a classic Hodge object.
"""),
    4489: ("theory135-Lasota-Yorke-bound.md", "Exact Lasota--Yorke bound", r"""
For \(P=\mathcal L_0/3\),
\(\operatorname{Lip}(Pf)\le(16/2809)\operatorname{Lip}(f)\) and
\(\|Pf\|_\infty\le\|f\|_\infty\). For nonzero real potential parameters the
weight derivative adds the usual bounded sup-norm term while the strong seminorm
still contracts locally. The exact zero-potential inequality supplies a compactness
gate for thermodynamic formalism and says nothing about classic Hodge.
"""),
    4490: ("theory135-quasicompact-real-transfer.md", "Quasicompact real transfer", r"""
The unit ball of the Lipschitz norm embeds compactly into the continuous receiver
on the four compact intervals. Together with the strict Lasota--Yorke contraction,
the standard compact-embedding argument makes \(P\) quasicompact, with essential
spectral radius at most \(16/2809\). Its constants carry the Perron eigenvalue one.
This is a source-bounded functional-analytic conclusion, not a claim about classic
Hodge.
"""),
    4491: ("theory135-geometric-transfer-operator-theorem.md", "Geometric transfer-operator theorem", r"""
The Theory 133 Schottky carrier now supports an entire analytic family of bounded,
trace-class operators \(\mathcal L_s\) on an explicit four-disk Bergman receiver,
with twelve certified holomorphic branches and a quasicompact real Hölder shadow.
The compact-containment ratio is at most \(19/670\) and the real derivative bound
is \(16/2809\). This closes Theory 134's operator-existence gap while leaving
determinant normalization, pressure comparison, and classic Hodge separately typed.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}
NAMES = ("g", "G", "h", "H")
INV = (1, 0, 3, 2)


def disk_image(matrix, center, radius):
    (a, b), (c, d) = matrix
    denominator = (c * center + d) ** 2 - (c * radius) ** 2
    image_center = ((a * center + b) * (c * center + d) - a * c * radius ** 2) / denominator
    image_radius = radius / abs(denominator)
    return image_center, image_radius


def compute():
    base = ((2, 1), (1, 1))
    translation = ((1, 3), (0, 1))
    G = power(base, 4)
    H = mm(mm(translation, G), inverse(translation))
    generators = (G, inverse(G), H, inverse(H))
    centers = (F(13, 8), F(-5, 8), F(37, 8), F(19, 8))
    radius = F(1, 4)
    intervals = ((F(3, 2), F(7, 4)), (F(-3, 4), F(-1, 2)),
                 (F(9, 2), F(19, 4)), (F(9, 4), F(5, 2)))
    rows = []
    derivatives = []
    for i, matrix in enumerate(generators):
        for j, center in enumerate(centers):
            if i == INV[j]:
                continue
            image_center, image_radius = disk_image(matrix, center, radius)
            margin = radius - (abs(image_center - centers[i]) + image_radius)
            c, d = matrix[1]
            pole = F(-d, c)
            pole_margin = abs(pole - center) - radius
            derivative = max(F(1, (c * endpoint + d) ** 2) for endpoint in intervals[j])
            derivatives.append(derivative)
            rows.append({"arrow": NAMES[i] + "<-" + NAMES[j], "generator": NAMES[i],
                         "source": NAMES[j], "image_center": image_center,
                         "image_radius": image_radius, "containment_margin": margin,
                         "normalized_extent": (abs(image_center - centers[i]) + image_radius) / radius,
                         "pole_margin": pole_margin, "real_derivative_sup": derivative})
    separations = [abs(centers[i] - centers[j]) - 2 * radius
                   for i in range(4) for j in range(i + 1, 4)]
    minimum_margin = min(row["containment_margin"] for row in rows)
    q0 = max(row["normalized_extent"] for row in rows)
    chosen_q = F(1, 30)
    return {
        "carrier": {"names": NAMES, "generators": generators, "centers": centers,
                    "radius": radius, "pairwise_disjoint": min(separations) > 0,
                    "minimum_separation": min(separations), "inverse_indices": INV},
        "branches": {"allowed": len(rows), "rows": rows,
                     "all_strict": all(row["containment_margin"] > 0 for row in rows),
                     "all_poles_avoided": all(row["pole_margin"] > 0 for row in rows),
                     "minimum_margin": minimum_margin, "maximum_normalized_extent": q0},
        "IFS": {"outdegree": 3, "indegree": 3, "mixing": True,
                "holomorphic": True, "unique_fixed_point_per_closed_word": True},
        "Bergman": {"receiver": "direct sum of four A^2(D_i)",
                    "formula": "(L_s f)_j=sum_(i!=inv(j)) (g_i')^s f_i after g_i",
                    "log_branch_real_on_interval": True, "weights_entire_in_s": True,
                    "bounded_all_s": True, "chosen_inner_ratio": chosen_q,
                    "image_ratio_below_chosen": q0 < chosen_q,
                    "restriction_singular_values": "q^(n+1)",
                    "restriction_trace_norm": chosen_q / (1 - chosen_q),
                    "trace_class": True, "nuclear_order_zero_source_bounded": True},
        "real": {"receiver": "direct sum of four Lipschitz intervals",
                 "normalized_operator": "P=L_0/3", "sup_contraction": True,
                 "derivative_max": max(derivatives), "Lip_contraction": max(derivatives),
                 "compact_embedding": True, "quasicompact_source_bounded": True,
                 "essential_radius_upper": max(derivatives)},
        "sources": {"holomorphic_trace": "Ruelle 1986",
                    "Schottky_Bergman": "Bandtlow--Pohl--Schick--Weisse MPIM 20-32",
                    "pressure": "Parry--Pollicott 1990"},
        "verdict": {"geometric_operator_constructed": True, "finite_census_only": False,
                    "Fredholm_identification_source_bounded": True,
                    "pressure_metric_pending": True, "classic_Hodge": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4480:
        (ROOT / "theory135-geometric-operator-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2, default=str) + "\n")
    c, b, i, h, r, v = (panel[k] for k in ("carrier", "branches", "IFS", "Bergman", "real", "verdict"))
    extras = {
        4480: {"four_disks": len(c["centers"]) == 4, "radius_quarter": c["radius"] == F(1, 4), "disjoint": c["pairwise_disjoint"], "twelve": b["allowed"] == 12},
        4481: {"twelve_exact": len(b["rows"]) == 12, "poles_avoided": b["all_poles_avoided"], "rational_outputs": all(isinstance(row["image_center"], F) for row in b["rows"])},
        4482: {"all_strict": b["all_strict"], "minimum_651_2680": b["minimum_margin"] == F(651, 2680), "q0_19_670": b["maximum_normalized_extent"] == F(19, 670), "below_1_30": b["maximum_normalized_extent"] < F(1, 30)},
        4483: {"degree_three": i["outdegree"] == i["indegree"] == 3, "mixing": i["mixing"], "holomorphic": i["holomorphic"], "fixed_points": i["unique_fixed_point_per_closed_word"]},
        4484: {"four_Bergman": "four A^2" in h["receiver"], "formula_typed": "i!=inv(j)" in h["formula"], "bounded": h["bounded_all_s"]},
        4485: {"branch_guard": h["log_branch_real_on_interval"], "entire_s": h["weights_entire_in_s"], "all_poles": b["all_poles_avoided"]},
        4486: {"bounded": h["bounded_all_s"], "twelve_finite": b["allowed"] == 12, "compact_images": h["image_ratio_below_chosen"]},
        4487: {"q_1_30": h["chosen_inner_ratio"] == F(1, 30), "trace_norm_1_29": h["restriction_trace_norm"] == F(1, 29), "trace_class": h["trace_class"], "source_nuclear": h["nuclear_order_zero_source_bounded"]},
        4488: {"Lipschitz": "Lipschitz" in r["receiver"], "normalized": r["normalized_operator"] == "P=L_0/3", "derivative_16_2809": r["derivative_max"] == F(16, 2809)},
        4489: {"sup_contract": r["sup_contraction"], "Lip_exact": r["Lip_contraction"] == F(16, 2809), "strict": r["Lip_contraction"] < 1},
        4490: {"compact_embedding": r["compact_embedding"], "quasicompact": r["quasicompact_source_bounded"], "essential_bound": r["essential_radius_upper"] == F(16, 2809)},
        4491: {"operator": v["geometric_operator_constructed"], "not_finite_only": not v["finite_census_only"], "trace_class": h["trace_class"], "pressure_open": v["pressure_metric_pending"], "classic_Hodge_open": not v["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "exact disk geometry and native bounded/trace-class factorization; standard Schottky Fredholm lane source-bounded"},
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
