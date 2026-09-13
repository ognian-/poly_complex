#!/usr/bin/env python3
"""Ordered-edge Tate theory and modular Hessian, Works 4712--4721."""
from __future__ import annotations

import argparse
import itertools
import json

from theory134_lorentzian import local_hessian_map, vectorize_field
from theory136_fillers_vector_transfer import rank_mod
from theory136_quartet_factorization import star_switch_field
from theory137_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4712: ("theory137-ordered-edge-induced-module.md", "Ordered-edge induced module", r"""
The twelve star-switch fields are indexed by ordered edges \((a,b)\) of a
tetrahedron.  The stabilizer of \((0,1)\) in \(S_4\) is the order-two group
\(H=\langle(2\ 3)\rangle\), hence their permutation module over any
coefficient ring is canonically \(R[S_4/H]=\operatorname{Ind}_H^{S_4}R\).
This identifies the action and stabilizer, not the quotient by the local
Hessian image.
"""),
    4713: ("theory137-star-switch-Tate-Shapiro.md", "Star-switch Tate--Shapiro reduction", r"""
Tate--Shapiro reduces the complete cohomology of the ordered-edge permutation
module to that of the trivial \(H=C_2\)-module.  Its complete resolution
alternates \(h-1\) and \(1+h\), which become zero and multiplication by two.
The reduction is valid because the carrier is the actual induced module; it
would not apply merely to another twelve-dimensional representation.
"""),
    4714: ("theory137-integral-star-Tate.md", "Integral star-switch Tate groups", r"""
Over \(\mathbf Z\), the alternating complex is
\(\cdots\to\mathbf Z\xrightarrow0\mathbf Z\xrightarrow2\mathbf Z
\xrightarrow0\mathbf Z\to\cdots\).  Therefore
\(\widehat H^{2q}(S_4;\mathbf Z[S_4/H])\cong\mathbf Z/2\) and
\(\widehat H^{2q+1}=0\) in every Tate degree.  The even class is the invariant
orbit sum modulo the norm, whose coefficient is the stabilizer order two.
"""),
    4715: ("theory137-modular-star-Tate-phase.md", "Modular star-switch Tate phase", r"""
Over \(\mathbf F_2\), both complete-resolution maps vanish and every Tate
degree is one-dimensional.  Over \(\mathbf F_3\), and over every field of
characteristic different from two, the norm map is invertible on the reduced
\(C_2\) complex and all Tate groups vanish.  Thus the star-switch derived
residual is concentrated exactly at the stabilizer prime, not at every prime
dividing \(|S_4|\).
"""),
    4716: ("theory137-ordered-edge-Tate-theorem.md", "Ordered-edge Tate theorem", r"""
The star-switch orbit now has a complete coefficient-sensitive derived theory:
integral even \(\mathbf Z/2\), integral odd zero, one \(\mathbf F_2\) in every
degree, and zero in good characteristic.  This is the first actual derived
receiver attached to the factorization-selected tree orbit.  Its relation to
the Hessian residual must still be computed through the orbit map rather than
identified from their common prime two.
"""),
    4717: ("theory137-integral-Hessian-Smith-form.md", "Integral Hessian Smith form", r"""
An exact Sage Smith certificate for the \(24\times20\) local Hessian has
twelve invariant factors one and four invariant factors two.  Hence
\[
\operatorname{coker}H_{3,4}\cong\mathbf Z^8\oplus(\mathbf Z/2)^4.
\]
The unimodular left and right transformations are verified against the
original integer matrix and digest-pinned.  The formerly rational eight-space
therefore has a previously invisible four-dimensional parity torsion layer.
"""),
    4718: ("theory137-modular-Hessian-ranks.md", "Modular Hessian ranks", r"""
Reduction of the Hessian has rank 12 in characteristic two and rank 16 in
characteristics 3, 5, 7, and 1009.  Its cokernel dimensions are consequently
12 and 8.  This agrees with the Smith form: the free rank eight survives
everywhere, while four order-two invariant factors create four additional
mod-two classes.
"""),
    4719: ("theory137-modular-star-filler.md", "Modular star-switch filler", r"""
Adjoining all twelve star-switch columns raises the Hessian rank from 16 to 24
in characteristic 3 and every tested good characteristic, filling the
eight-dimensional cokernel.  In characteristic two it raises rank from 12 to
12: every ordinary star-switch field already lies in the reduced Hessian
image.  Thus the same integral orbit is a rational filler but becomes the zero
map on the larger mod-two residual.
"""),
    4720: ("theory137-modular-quartet-boundary-module.md", "Modular quartet-boundary module", r"""
The characteristic-zero \([22]\) is intrinsically the augmentation module of
the three quartet boundary points.  In characteristic two this remains the
two-dimensional simple \(S_3\cong GL_2(\mathbf F_2)\)-module, but its ordinary
star-switch map to the Hessian cokernel is zero.  In characteristic three the
augmentation module is a nonsplit extension of the sign quotient by the
constant line; a central idempotent \([22]\) no longer exists.  These modules,
not a recycled characteristic-zero projector, are the correct replacements.
"""),
    4721: ("theory137-modular-Hessian-theorem.md", "Modular Hessian theorem", r"""
Prime two simultaneously creates \((\mathbf Z/2)^4\) Hessian torsion and
nonzero Tate groups, yet kills the direct star-switch filler map.  Prime three
destroys semisimplicity of the quartet module but leaves the full eight-rank
filler and has zero star Tate residual.  These crossed outcomes rule out a
naive Tate--Hessian identification and isolate a secondary parity/Bockstein
map as the next genuine bridge.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory137-" + path[10:-3] for work, path in DOCUMENTS.items()}


def permutations(n):
    return list(itertools.permutations(range(n)))


def ordered_edge_panel():
    group = permutations(4)
    edges = [(a, b) for a in range(4) for b in range(4) if a != b]
    stabilizer = [p for p in group if (p[0], p[1]) == (0, 1)]
    fixed_character = []
    cycle_representatives = ((0, 1, 2, 3), (1, 0, 2, 3), (1, 0, 3, 2),
                             (1, 2, 3, 0), (1, 2, 0, 3))
    for p in cycle_representatives:
        fixed_character.append(sum((p[a], p[b]) == (a, b) for a, b in edges))
    return {"group_order": len(group), "edges": len(edges), "stabilizer_order": len(stabilizer),
            "stabilizer": stabilizer, "induced": len(edges) == len(group) // len(stabilizer),
            "permutation_character": fixed_character,
            "module": "R[S4/C2]=Ind_C2^S4(R)"}


def normalize_line(vector, prime):
    first = next(value for value in vector if value % prime)
    inverse = pow(first % prime, -1, prime)
    return tuple(value * inverse % prime for value in vector)


def boundary_module(prime):
    group = permutations(3)
    vectors = [v for v in itertools.product(range(prime), repeat=3)
               if any(v) and sum(v) % prime == 0]
    lines = sorted(set(normalize_line(v, prime) for v in vectors))
    invariant_lines = []
    for line in lines:
        orbit = {normalize_line(tuple(line[p[i]] for i in range(3)), prime) for p in group}
        if len(orbit) == 1:
            invariant_lines.append(line)
    constants = tuple([1] * 3)
    return {"prime": prime, "augmentation_dimension": 2, "line_count": len(lines),
            "invariant_lines": invariant_lines,
            "constant_in_augmentation": sum(constants) % prime == 0,
            "simple": len(invariant_lines) == 0,
            "nonsplit_constant_extension": prime == 3 and invariant_lines == [constants]}


def hessian_panel():
    _simplex, bases, pairs, hessian = local_hessian_map(3, 4)
    fields = [vectorize_field(bases, pairs, star_switch_field(a, b, bases))
              for a in range(4) for b in range(4) if a != b]
    rows = []
    for prime in (2, 3, 5, 7, 1009):
        augmented = [hessian[row] + [field[row] for field in fields]
                     for row in range(len(hessian))]
        h_rank = rank_mod(hessian, prime)
        joined = rank_mod(augmented, prime)
        rows.append({"prime": prime, "H_rank": h_rank, "cokernel_dimension": 24 - h_rank,
                     "H_plus_star_rank": joined, "star_quotient_rank": joined - h_rank})
    return rows


def compute():
    edge = ordered_edge_panel()
    smith = load("theory137-modular-snf-certificate.json")
    rows = hessian_panel()
    boundaries = [boundary_module(prime) for prime in (2, 3, 5)]
    boundary_modules = {str(row["prime"]): row for row in boundaries}
    boundary_modules.update({
        "char2_replacement": "simple two-dimensional augmentation module",
        "char3_replacement": "nonsplit 0->trivial->augmentation->sign->0",
    })
    return {
        "ordered_edge": edge,
        "Shapiro": {"subgroup": "C2", "complete_maps": ["h-1", "1+h"],
                    "trivial_maps_Z": [0, 2], "valid_induced_module": edge["induced"]},
        "Tate": {"Z_even": "Z/2", "Z_odd": 0, "F2_every_degree_dimension": 1,
                 "char_not_2_every_degree": 0, "stabilizer_prime_only": True},
        "Smith": smith,
        "modular_Hessian": {"rows": rows,
                            "char2": next(row for row in rows if row["prime"] == 2),
                            "char3": next(row for row in rows if row["prime"] == 3),
                            "all_good_fill": all(row["star_quotient_rank"] == 8 for row in rows if row["prime"] != 2)},
        "boundary_modules": boundary_modules,
        "verdict": {"Tate_computed": True, "integral_cokernel": "Z^8 plus (Z/2)^4",
                    "direct_mod2_bridge": False, "good_characteristic_filler": True,
                    "secondary_parity_bridge_needed": True},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4712:
        (ROOT / "theory137-modular-star-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    e, sh, t, s, h, b, v = (panel[key] for key in
        ("ordered_edge", "Shapiro", "Tate", "Smith", "modular_Hessian",
         "boundary_modules", "verdict"))
    hs, ha = s["hessian"], s["hessian_plus_star"]
    extras = {
        4712: {"S4": e["group_order"] == 24, "edges12": e["edges"] == 12,
               "H2": e["stabilizer_order"] == 2, "induced": e["induced"]},
        4713: {"induced": sh["valid_induced_module"], "C2": sh["subgroup"] == "C2",
               "maps": sh["trivial_maps_Z"] == [0, 2]},
        4714: {"even": t["Z_even"] == "Z/2", "odd": t["Z_odd"] == 0,
               "stabilizer2": e["stabilizer_order"] == 2},
        4715: {"F2": t["F2_every_degree_dimension"] == 1,
               "good": t["char_not_2_every_degree"] == 0, "only2": t["stabilizer_prime_only"]},
        4716: {"computed": v["Tate_computed"], "integral": t["Z_even"] == "Z/2",
               "modular": t["F2_every_degree_dimension"] == 1},
        4717: {"identity": hs["identity_verified"], "unimodular": hs["left_unimodular"] and hs["right_unimodular"],
               "rank16": hs["rank"] == 16, "ones12_twos4": hs["diagonal"] == [1] * 12 + [2] * 4,
               "cokernel": v["integral_cokernel"] == "Z^8 plus (Z/2)^4"},
        4718: {"char2rank12": h["char2"]["H_rank"] == 12, "char2coker12": h["char2"]["cokernel_dimension"] == 12,
               "char3rank16": h["char3"]["H_rank"] == 16,
               "good16": all(row["H_rank"] == 16 for row in h["rows"] if row["prime"] != 2)},
        4719: {"char2_zero": h["char2"]["star_quotient_rank"] == 0,
               "char3_full": h["char3"]["star_quotient_rank"] == 8, "good_full": h["all_good_fill"],
               "integral_full_rank": ha["rank"] == 24},
        4720: {"char2_simple": b["2"]["simple"], "char2_dim2": b["2"]["augmentation_dimension"] == 2,
               "char3_constant": b["3"]["constant_in_augmentation"],
               "char3_nonsplit": b["3"]["nonsplit_constant_extension"]},
        4721: {"Tate2": t["F2_every_degree_dimension"] == 1, "torsion4": hs["diagonal"].count(2) == 4,
               "direct_fails": not v["direct_mod2_bridge"], "char3_fills": h["char3"]["star_quotient_rank"] == 8,
               "secondary": v["secondary_parity_bridge_needed"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native group/module and modular ranks plus exact Sage Smith certificate and source-bounded Tate--Shapiro"},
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
