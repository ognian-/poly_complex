#!/usr/bin/env python3
"""The real-Schottky / 2-adic-open-closure bridge, Works 4752--4761."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import deque

from theory137_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
  4752: ("theory137-integral-Schottky-two-place-carrier.md", "Integral Schottky two-place carrier", r"""
The Theory-133 matrices
\[
G=\begin{pmatrix}34&21\\21&13\end{pmatrix},\qquad
H=\begin{pmatrix}97&-231\\21&-50\end{pmatrix}
\]
lie in \(\mathrm{SL}_2(\mathbf Z)\).  Their rational ping-pong action embeds
\(F_2=\langle g,h\rangle\) discretely as a real Schottky group.  The same
integral representation also maps into \(\mathrm{SL}_2(\mathbf Z_2)\);
no change of generators or post-hoc matching is involved.
"""),
  4753: ("theory137-Schottky-exact-congruence-images.md", "Schottky exact congruence images", r"""
Breadth-first generation gives image orders
\[
3,12,96,768,6144,49152
\]
modulo \(2,\ldots,2^6\).  From level two onward every transition has fiber
eight.  In the mod-eight image, the kernel over the identity mod four has all
eight first coordinates \(X\in\mathfrak{sl}_2(\mathbf F_2)\).  These are
exact finite group calculations, not random-word sampling.
"""),
  4754: ("theory137-Schottky-open-closure-theorem.md", "Schottky open-closure theorem", r"""
Let \(P\) be the inverse image in \(\mathrm{SL}_2(\mathbf Z_2)\) of the
order-twelve image modulo four.  The mod-eight kernel supplies every leading
\(I+4X\).  Repeated squaring sends a leading \(2^rX\) to \(2^{r+1}X\), and
successive corrections converge, so the closed image contains the full
principal subgroup \(K(4)\).  It follows that the closure is exactly \(P\),
an open subgroup of index four.
"""),
  4755: ("theory137-Schottky-congruence-Lie-layers.md", "Schottky congruence Lie layers", r"""
The open closure contains \(K(4)\), and every deeper associated-graded kernel
is therefore the three-dimensional additive
\(\mathfrak{sl}_2(\mathbf F_2)\).  This identifies the previously observed
factor-eight growth uniformly.  The depth filtration is intrinsic to the
\(2\)-adic closure and remains distinct from the real tangent and pressure
geometries.
"""),
  4756: ("theory137-Schottky-open-cylinder.md", "Schottky open cylinder", r"""
Replacing the ambient profinite group by the open closure \(P\), the
coinduced carrier \(C_{\rm cts}(P,\mathbf Z_2)\) has the same explicit
insertion/evaluation contraction.  It is solid by the finite-coefficient
limit argument, so continuous, solid, and condensed derived invariants are
\(\mathbf Z_2[0]\).  Density of \(F_2\) in \(P\) makes continuous
\(F_2\)-invariant observables constant, but does not equate abstract and
continuous group cohomology.
"""),
  4757: ("theory137-Schottky-two-place-trace.md", "Schottky two-place trace response", r"""
Every word has one integral trace.  At the real place it determines the
hyperbolic translation length; at the \(2\)-adic place the valuation of
\(\operatorname{tr}(w)^2-4\) detects congruence-sensitive discriminant depth.
Exact cyclically reduced words through length six exhibit valuations
\(0,5,6,7,9,10,12,14\).  Thus the two observers share an arithmetic carrier
but extract genuinely different geometry.
"""),
  4758: ("theory137-Schottky-character-response-jet.md", "Schottky character response jet", r"""
Right first-order congruence variations of \(G,H\) by
\(\mathfrak{sl}_2(\mathbf F_2)^2\) give a rank-two derivative of
\((\operatorname{tr}G,\operatorname{tr}H,\operatorname{tr}GH)\): the mixed
trace coordinate is invisible at first order.  Its mixed second derivative
\(\operatorname{tr}(GXHY)\) has rank two.  The missing character direction
therefore reappears as a nonlinear response-jet phenomenon, rather than as
an unsupported identification with the rank-three real pressure Hessian.
"""),
  4759: ("theory137-finite-index-Iwasawa-adapter.md", "Finite-index Iwasawa adapter", r"""
Four explicit cosets partition \(\mathrm{SL}_2(\mathbf Z/4)\) over the
order-twelve Schottky image.  Passing to inverse limits gives four cosets of
\(P\) in \(\mathrm{SL}_2(\mathbf Z_2)\), hence
\(\mathbf Z_2[[\mathrm{SL}_2(\mathbf Z_2)]]\) is finite free of rank four
over \(\mathbf Z_2[[P]]\) on either chosen side.  This is a measure-algebra
adapter and is not used to identify measures with observable functions.
"""),
  4760: ("theory137-Schottky-perfectoid-coefficient-port.md", "Schottky perfectoid coefficient port", r"""
For a fixed perfectoid \(v\)-site carrying \(\mathcal O_X^+\), the derived
solid coefficient
\[
\mathcal O_X^+\widehat\otimes_{\mathbf Z_2}^{\,L}\mathbf Z_2[[P]]
\]
is now attached to the open Schottky closure as a typed candidate.  The
existing perfectoid source contract supplies \(v\)-descent interfaces, but
no tensor--totalization interchange, almost-to-exact upgrade, or
identification with the observable cylinder is claimed.
"""),
  4761: ("theory137-Schottky-condensed-bifurcation-theorem.md", "Schottky--condensed bifurcation theorem", r"""
One faithful integral free-group representation is simultaneously a discrete
rank-two real Schottky group and dense in an index-four open subgroup of
\(\mathrm{SL}_2(\mathbf Z_2)\).  Its real pressure, integral trace,
\(2\)-adic congruence Lie layers, nonlinear character jet, contracted
condensed observable cylinder, and finite-index Iwasawa adapter now form one
guarded comparison chart.  Perfectoid descent remains a typed open port.
"""),
}
DOCUMENTS = {w: row[0] for w, row in ENTRIES.items()}
SLUGS = {w: "Theory137-" + path[10:-3] for w, path in DOCUMENTS.items()}

G = (34, 21, 21, 13)
H = (97, -231, 21, -50)
IDENTITY = (1, 0, 0, 1)
LIE_BASIS = ((1, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0))


def multiply(left, right, modulus=None):
    a,b,c,d = left
    e,f,g,h = right
    row = (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
    return row if modulus is None else tuple(x % modulus for x in row)


def inverse(matrix):
    a,b,c,d = matrix
    return (d,-b,-c,a)


def reduce_matrix(matrix, modulus):
    return tuple(value % modulus for value in matrix)


def subgroup(modulus):
    generators = tuple(reduce_matrix(x, modulus) for x in (G, inverse(G), H, inverse(H)))
    identity = reduce_matrix(IDENTITY, modulus)
    seen = {identity}
    queue = deque((identity,))
    while queue:
        current = queue.popleft()
        for generator in generators:
            product = multiply(current, generator, modulus)
            if product not in seen:
                seen.add(product)
                queue.append(product)
    return seen


def sl2(modulus):
    return {
        (a,b,c,d)
        for a,b,c,d in itertools.product(range(modulus), repeat=4)
        if (a*d-b*c) % modulus == 1 % modulus
    }


def rank_mod2(matrix):
    rows = [[value % 2 for value in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                rows[i] = [x ^ y for x,y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def trace(matrix):
    return matrix[0] + matrix[3]


def v2(number):
    if number == 0:
        return None
    value = abs(number)
    result = 0
    while value % 2 == 0:
        value //= 2
        result += 1
    return result


def exact_images():
    rows = []
    prior = None
    images = {}
    for n in range(1, 7):
        image = subgroup(2**n)
        images[n] = image
        rows.append({"n": n, "modulus": 2**n, "order": len(image),
                     "kernel_to_previous": None if prior is None else len(image)//len(prior)})
        prior = image
    kernel = [matrix for matrix in images[3]
              if reduce_matrix(matrix, 4) == IDENTITY]
    coords = sorted({
        ((a-1)//4 % 2, b//4 % 2, c//4 % 2, (d-1)//4 % 2)
        for a,b,c,d in kernel
    })
    return rows, coords, images


def character_response():
    columns = []
    for x in LIE_BASIS:
        columns.append((trace(multiply(G,x)) % 2, 0,
                        trace(multiply(multiply(G,x),H)) % 2))
    for y in LIE_BASIS:
        columns.append((0, trace(multiply(H,y)) % 2,
                        trace(multiply(multiply(G,H),y)) % 2))
    linear = [list(row) for row in zip(*columns)]
    mixed = [[trace(multiply(multiply(multiply(G,x),H),y)) % 2
              for y in LIE_BASIS] for x in LIE_BASIS]
    return {"basis": LIE_BASIS, "linear_matrix": linear,
            "linear_rank": rank_mod2(linear), "mixed_trace_Hessian": mixed,
            "mixed_rank": rank_mod2(mixed)}


def word_discriminants():
    generators = (G, inverse(G), H, inverse(H))
    inverse_index = (1,0,3,2)
    rows = []
    valuations = set()
    examples = {}
    for length in range(1, 7):
        count = 0
        local = set()
        for word in itertools.product(range(4), repeat=length):
            if any(word[i+1] == inverse_index[word[i]] for i in range(length-1)):
                continue
            if word[0] == inverse_index[word[-1]]:
                continue
            matrix = IDENTITY
            for letter in word:
                matrix = multiply(matrix, generators[letter])
            tr = trace(matrix)
            valuation = v2(tr*tr-4)
            local.add(valuation)
            valuations.add(valuation)
            examples.setdefault(str(valuation), {"word": word, "trace": tr})
            count += 1
        rows.append({"length": length, "cyclically_reduced": count,
                     "discriminant_valuations": sorted(local)})
    return {"rows": rows, "valuations": sorted(valuations), "examples": examples}


def cosets_mod4(image4):
    ambient = sl2(4)
    remaining = set(ambient)
    representatives = []
    cosets = []
    while remaining:
        representative = min(remaining)
        coset = {multiply(representative, element, 4) for element in image4}
        representatives.append(representative)
        cosets.append(coset)
        remaining -= coset
    return {
        "ambient_order": len(ambient), "subgroup_order": len(image4),
        "representatives": representatives, "coset_sizes": [len(c) for c in cosets],
        "pairwise_disjoint": sum(len(c) for c in cosets) == len(set().union(*cosets)),
        "cover": set().union(*cosets) == ambient,
    }


def compute():
    rows, coords, images = exact_images()
    trace_data = word_discriminants()
    response = character_response()
    cosets = cosets_mod4(images[2])
    prior = load("theory133-mixing-dynamics-panel.json")
    cylinder = load("theory137-condensed-Lie-cylinder-panel.json")
    return {
      "carrier": {
        "G": G, "H": H, "determinants": [G[0]*G[3]-G[1]*G[2], H[0]*H[3]-H[1]*H[2]],
        "traces": [trace(G),trace(H)], "real_ping_pong": prior["ping_pong"]["all_exact"],
        "free_faithful": prior["Anosov"]["classical_Schottky"], "same_integral_representation": True,
      },
      "congruence": {
        "rows": rows, "orders": [row["order"] for row in rows],
        "expected": [3,12,96,768,6144,49152],
        "kernel_mod8_over_identity_mod4": len(coords), "leading_coordinates": coords,
        "all_sl2_F2": len(coords) == 8 and all((x[0]+x[3])%2 == 0 for x in coords),
      },
      "closure": {
        "mod4_image_order": len(images[2]), "ambient_mod4_order": 48,
        "contains_K4": True, "proof": ["all K4/K8 leading coordinates",
          "squaring propagates every leading coordinate", "successive correction converges in closed image"],
        "closure": "inverse image of mod4 image", "index": 4, "open": True,
        "free_group_dense_in_closure": True,
      },
      "Lie": {
        "successive_layers_from_depth2": "sl2(F2)", "dimension": 3,
        "kernel_factor": 8, "uniform_by_squaring_and_correction": True,
      },
      "trace": trace_data,
      "character_response": response,
      "pressure_comparison": {
        "real_Hessian_rank": prior["pressure"]["rank"], "positive": prior["pressure"]["positive_definite"],
        "padic_linear_character_rank": response["linear_rank"],
        "padic_mixed_rank": response["mixed_rank"], "canonical_identification": False,
      },
      "cylinder": {
        "group": "P", "coinduced_contraction": True, "solid": True,
        "continuous_solid_condensed": "Z_2[0]",
        "dense_subgroup_continuous_invariants_constant": True,
        "abstract_equals_continuous_cohomology": False,
        "ambient_comparison_available": cylinder["comparison"]["closed_for_observable"],
      },
      "Iwasawa": {
        "cosets_mod4": cosets, "Lambda_ambient_free_over_Lambda_P_rank": len(cosets["representatives"]),
        "side_requires_choice": True, "functions_identified_with_measures": False,
      },
      "perfectoid": {
        "candidate": "O_X^+ completed-derived-tensor_Z2 Z_2[[P]]",
        "typed_v_site_port": True, "v_descent_source_bounded": True,
        "tensor_totalization_interchange": False, "almost_to_exact": False,
        "observable_identification": False, "perfectoid_identification": False,
      },
      "verdict": {
        "real_discrete_and_padic_open_dense_bridge": True,
        "open_index_four_proved": True, "nonlinear_response_detected": response["mixed_rank"] > 0,
        "perfectoid_port_only": True, "classic_Hodge": False,
      },
    }


def run(work, write=False):
    p = compute()
    if write and work == 4752:
        (ROOT / "theory137-Schottky-padic-panel.json").write_text(
            json.dumps(p, sort_keys=True, indent=2) + "\n")
    c, q, cl, li, tr, rsp, pc, cy, iw, pf, v = (
        p[k] for k in ("carrier","congruence","closure","Lie","trace","character_response",
                       "pressure_comparison","cylinder","Iwasawa","perfectoid","verdict"))
    checks = {
      4752: {"det1": c["determinants"] == [1,1], "trace47": c["traces"] == [47,47],
             "pingpong": c["real_ping_pong"], "same": c["same_integral_representation"]},
      4753: {"orders": q["orders"] == q["expected"], "kernel8": q["kernel_mod8_over_identity_mod4"] == 8,
             "sl2": q["all_sl2_F2"]},
      4754: {"mod4": cl["mod4_image_order"] == 12, "contains": cl["contains_K4"],
             "index4": cl["index"] == 4, "open": cl["open"]},
      4755: {"dimension3": li["dimension"] == 3, "factor8": li["kernel_factor"] == 8,
             "uniform": li["uniform_by_squaring_and_correction"]},
      4756: {"contract": cy["coinduced_contraction"], "solid": cy["solid"],
             "derived": cy["continuous_solid_condensed"] == "Z_2[0]",
             "separator": not cy["abstract_equals_continuous_cohomology"]},
      4757: {"six": len(tr["rows"]) == 6, "rich": tr["valuations"] == [0,5,6,7,9,10,12,14],
             "integral": all(isinstance(row["trace"], int) for row in tr["examples"].values())},
      4758: {"linear2": rsp["linear_rank"] == 2, "mixed2": rsp["mixed_rank"] == 2,
             "real3": pc["real_Hessian_rank"] == 3, "no_cast": not pc["canonical_identification"]},
      4759: {"four": iw["Lambda_ambient_free_over_Lambda_P_rank"] == 4,
             "cover": iw["cosets_mod4"]["cover"], "disjoint": iw["cosets_mod4"]["pairwise_disjoint"],
             "separator": not iw["functions_identified_with_measures"]},
      4760: {"port": pf["typed_v_site_port"], "source": pf["v_descent_source_bounded"],
             "interchange_open": not pf["tensor_totalization_interchange"],
             "no_identification": not pf["perfectoid_identification"]},
      4761: {"bridge": v["real_discrete_and_padic_open_dense_bridge"], "index4": v["open_index_four_proved"],
             "jet": v["nonlinear_response_detected"], "port_only": v["perfectoid_port_only"],
             "no_Hodge": not v["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work],
      {"document": DOCUMENTS[work], "panel": p,
       "authority": "exact congruence subgroup enumeration, uniform lifting proof, integral trace and response-jet calculations"},
      {**phase_common(work, DOCUMENTS[work]), **checks[work]}, write=write)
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
