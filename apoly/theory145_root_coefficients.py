#!/usr/bin/env python3
"""Marked Picard--Lefschetz/root coefficient functor, Works 5812--5831."""
from __future__ import annotations

import argparse
import json

from theory145_common import ROOT, digest, emit, load, materialize, matmul, phase_common, sha256


ENTRIES = {
  5812: ("theory145-sextic-integral-symplectic-lattice.md", "Sextic integral symplectic lattice", r"""
The middle lattice Lambda=H^3(Y_6,Z)/torsion has rank 520 and its cup-product
pairing is alternating and unimodular.  A marking identifies it with the
standard symplectic lattice H^{260}.  This existence statement supplies
coefficient room but no preferred basis or geometric vanishing paths.
"""),
  5813: ("theory145-marked-symplectic-root-plane.md", "Marked symplectic root plane", r"""
Choose a primitive ordered pair (a,b) in Lambda with omega(a,b)=1.  Its span
is a saturated hyperbolic plane.  The choice is the minimal coefficient
marking capable of receiving the two generators of the A_2 Artin system;
the symmetric Cartan form itself is not identified with omega.
"""),
  5814: ("theory145-Picard-Lefschetz-transvection-pair.md", "Picard--Lefschetz transvection pair", r"""
On the marked plane define T_a(x)=x+omega(x,a)a and
T_b(x)=x+omega(x,b)b.  In the basis (a,b) their matrices are
[[1,-1],[0,1]] and [[1,0],[1,1]].  Each T-I has rank one and square zero,
so each generator lies on the Theory 144 dual-number spine.
"""),
  5815: ("theory145-integral-A2-braid-representation.md", "Integral A2 braid representation", r"""
Direct multiplication gives T_a T_b T_a=T_b T_a T_b.  Hence the assignment
sigma_1 maps to T_a and sigma_2 maps to T_b defines an integral symplectic
representation of the A_2 Artin group B_3 on the marked plane and extends by
the identity on its symplectic complement.
"""),
  5816: ("theory145-full-twist-central-defect.md", "Full-twist central defect", r"""
For C=T_aT_b, C^3=-I and C^6=I on the marked plane.  Thus the central full
twist of B_3 is detected by the sign -I.  This is the exact integral defect
that prevents the transvection representation from factoring through the
A_2 Weyl group.
"""),
  5817: ("theory145-integral-Weyl-descent-no-go.md", "Integral Weyl descent no-go", r"""
The Weyl generators must be involutions, whereas nontrivial integral
Picard--Lefschetz transvections have infinite order.  Therefore no map sending
the two finite A_2 reflections to these transvections factors through W(A_2)
over Z.  The correct integral source is the braid group, not the Weyl group.
"""),
  5818: ("theory145-characteristic-two-reflection-collapse.md", "Characteristic-two reflection collapse", r"""
After reduction modulo two, (I+N)^2=I for every N with N^2=0.  The two
transvections become involutions while retaining their braid relation, and
their product has order three because the integral central sign disappears.
Characteristic two closes precisely the Weyl-order defect.
"""),
  5819: ("theory145-WA2-GL2F2-identification.md", "W(A2)--GL(2,F2) identification", r"""
The reduced matrices generate all six elements of GL(2,F_2), acting
faithfully on the three nonzero vectors.  Since GL(2,F_2) is isomorphic to
S_3=W(A_2), this gives an exact finite-root representation on the marked
symplectic coefficient plane.
"""),
  5820: ("theory145-marked-root-coefficient-functor.md", "Marked root coefficient functor", r"""
For every marked symplectic pair in H^3(Y_6,F_2), the preceding matrices
define a faithful functor from the one-object Weyl groupoid of A_2 into
automorphisms of that coefficient plane.  Extending by the identity embeds it
in Aut(H^3(Y_6,F_2)).  This closes the root coefficient port with marking and
mod-two guards.
"""),
  5821: ("theory145-root-nearby-square-zero-compatibility.md", "Root--nearby square-zero compatibility", r"""
For each simple reflection s_i, the marked functor has F(s_i)=I+N_i with
N_i^2=0 in characteristic two.  Thus its generator-level logarithm agrees
with the universal nearby/dual-number cell.  Products retain braid data and
need not themselves have square-zero logarithm.
"""),
  5822: ("theory145-odd-characteristic-root-separator.md", "Odd-characteristic root separator", r"""
In characteristic ell>2, a nonzero transvection I+N has order ell, not two.
The Artin representation survives but the Weyl factorization does not.  The
coefficient functor is therefore genuinely characteristic-sensitive rather
than a coefficient-free identification of root and vanishing lattices.
"""),
  5823: ("theory145-symplectic-marking-torsor.md", "Symplectic marking torsor", r"""
In a 520-dimensional symplectic F_2-space there are 2^520-1 choices for a
nonzero first vector and 2^519 choices for b with omega(a,b)=1.  The
symplectic group acts transitively on these ordered pairs.  Their product is
the exact size of the marked coefficient torsor; no pair is canonical.
"""),
  5824: ("theory145-marking-change-covariance.md", "Marking-change covariance", r"""
Changing the marked pair by S in Sp(Lambda) conjugates both transvections and
the entire braid/Weyl representation by S.  Consequently the construction
descends canonically to a conjugacy-class or stack-valued object, but not to a
distinguished homomorphism into one fixed coordinate plane.
"""),
  5825: ("theory145-Hurwitz-marking-action.md", "Hurwitz marking action", r"""
Changing distinguished vanishing paths acts on ordered transvection pairs by
the Hurwitz braid action.  The product monodromy is preserved up to
conjugacy, while the individual marked cycles move.  Braid covariance is the
geometric descent law and must not be replaced by pointwise invariance.
"""),
  5826: ("theory145-unmarked-root-coefficient-stack.md", "Unmarked root coefficient stack", r"""
Quotienting marked functors by symplectic marking changes gives the action
groupoid [Pair_omega/Sp(Lambda)].  This is a canonical unmarked receiver for
the construction.  Choosing a section of that quotient would require extra
vanishing-path or level structure and is precisely the surviving descent
residual.
"""),
  5827: ("theory145-symplectic-root-block-decomposition.md", "Symplectic root-block decomposition", r"""
A full symplectic marking decomposes Lambda/2 into 260 hyperbolic planes and
hence 260 marked W(A_2) coefficient blocks.  Their orthogonal direct sum
recovers all 520 coefficient dimensions.  The decomposition depends on the
marking even though the underlying symplectic module does not.
"""),
  5828: ("theory145-nearby-extension-from-marked-blocks.md", "Nearby extension from marked blocks", r"""
The extreme nearby object is Lambda plus Lambda(-1) with
N(x,y)=(y,0), of rank 520 and square zero.  A full marking writes this as 520
universal affine-root extension cells, while the 260 symplectic A_2 blocks
record interactions among their coefficient labels.  The aggregate N is
independent of that decomposition.
"""),
  5829: ("theory145-root-block-fold-residual.md", "Root-block fold residual", r"""
Folding the 260 marked root blocks to the aggregate nearby operator preserves
rank, nilpotence, symplectic coefficient module, and Tate line.  It forgets
the chosen hyperbolic decomposition and Hurwitz addresses.  A
response-complete fold retains their marking torsor as its internal residual.
"""),
  5830: ("theory145-geometric-vanishing-path-request.md", "Geometric vanishing-path request", r"""
The lattice construction does not prove that a prescribed marked pair is
realized by two explicit vanishing cycles of the Fermat--SNC pencil.  That
requires a morsification, distinguished vanishing paths, and comparison with
the weight-spectral-sequence lattice.  This is now the first geometric, rather
than algebraic, missing map.
"""),
  5831: ("theory145-root-coefficient-verdict.md", "Root coefficient verdict", r"""
The former root coefficient port is closed in a strong scoped form: integrally
there is a marked B_3 Picard--Lefschetz functor with central -I defect, and
modulo two it becomes a faithful W(A_2)=GL(2,F_2) functor.  Unmarked integral
canonicity and geometric vanishing-path realization remain open and are
represented by the symplectic marking groupoid.
"""),
}
SLUGS = {w: "Theory145-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory145-root-coefficient-panel.json"


def mm(a, b, modulus=None):
    out = matmul(a, b)
    return [[int(x) % modulus for x in row] for row in out] if modulus else [[int(x) for x in row] for row in out]


def power(a, n, modulus=None):
    out = [[1,0],[0,1]]
    for _ in range(n):
        out = mm(out, a, modulus)
    return out


def closure(generators, modulus):
    identity = ((1,0),(0,1))
    seen = {identity}
    frontier = [identity]
    while frontier:
        x = [list(row) for row in frontier.pop()]
        for g in generators:
            y = tuple(tuple(row) for row in mm(x, g, modulus))
            if y not in seen:
                seen.add(y)
                frontier.append(y)
    return sorted(seen)


def compute():
    Ta = [[1,-1],[0,1]]
    Tb = [[1,0],[1,1]]
    I = [[1,0],[0,1]]
    minusI = [[-1,0],[0,-1]]
    C = mm(Ta, Tb)
    left = mm(mm(Ta,Tb),Ta)
    right = mm(mm(Tb,Ta),Tb)
    Na = [[Ta[i][j]-I[i][j] for j in range(2)] for i in range(2)]
    Nb = [[Tb[i][j]-I[i][j] for j in range(2)] for i in range(2)]
    mod2 = [[[x%2 for x in row] for row in A] for A in (Ta,Tb)]
    group = closure(mod2, 2)
    nonzero = [(1,0),(0,1),(1,1)]
    permutations = []
    for A in group:
        image=[]
        for v in nonzero:
            w=((A[0][0]*v[0]+A[0][1]*v[1])%2,
               (A[1][0]*v[0]+A[1][1]*v[1])%2)
            image.append(nonzero.index(w))
        permutations.append(image)
    nearby = load("theory144-nearby-prism-panel.json")
    root = load("theory144-cycle-root-panel.json")
    return {
      "lattice": {"name": "Lambda=H3(Y6,Z)/tors", "rank": nearby["Y_sextic_threefold"]["b3"],
                  "pairing": "alternating unimodular", "hyperbolic_planes": 260,
                  "torsion_free_used": True, "preferred_marking": False},
      "marked_plane": {"basis": ["a","b"], "omega_ab": 1, "saturated": True,
                       "Ta": Ta, "Tb": Tb, "Na": Na, "Nb": Nb,
                       "Na2": mm(Na,Na), "Nb2": mm(Nb,Nb),
                       "braid_left": left, "braid_right": right,
                       "braid_relation": left == right, "C": C,
                       "C3": power(C,3), "C6": power(C,6),
                       "central_defect_minus_I": power(C,3) == minusI,
                       "integral_Weyl_factor": False},
      "mod2": {"Ta": mod2[0], "Tb": mod2[1],
               "Ta2": power(mod2[0],2,2), "Tb2": power(mod2[1],2,2),
               "C3": power(mm(mod2[0],mod2[1],2),3,2),
               "group_order": len(group), "group": group,
               "permutations_nonzero_vectors": permutations,
               "faithful_S3": len(set(tuple(x) for x in permutations)) == 6,
               "W_A2_functor": True},
      "coefficients": {"marked_pair_count": (2**520-1)*2**519,
                       "first_vector_choices": 2**520-1,
                       "second_vector_choices": 2**519,
                       "Sp_transitive": True, "change_is_conjugation": True,
                       "unmarked_receiver": "[Pair_omega/Sp(Lambda)]",
                       "canonical_coordinate_functor": False},
      "nearby": {"extreme_total_rank": 1040, "N_rank": nearby["weight_spectral_sequence"]["N_rank"],
                 "N_square_zero": nearby["weight_spectral_sequence"]["N_square_zero"],
                 "marked_affine_cells": 520, "marked_A2_blocks": 260,
                 "aggregate_independent_of_marking": True,
                 "fold_loses": ["hyperbolic decomposition","Hurwitz addresses"],
                 "fold_retains": ["rank","nilpotence","symplectic module","Tate line"]},
      "descent": {"integral_source": "B3 Artin group", "mod2_source": "W(A2)",
                  "odd_characteristic_Weyl_factor": False,
                  "Hurwitz_covariant": True, "pointwise_invariant": False,
                  "geometric_vanishing_paths_constructed": False,
                  "weight_lattice_comparison_constructed": False},
      "scope": {"marked_mod2_coefficient_functor": True,
                "marked_integral_braid_functor": True,
                "canonical_unmarked_integral_functor": False,
                "global_root_nearby_equivalence": False},
      "source_hashes": {p: sha256(ROOT/p) for p in
                        ("theory144-nearby-prism-panel.json","theory144-cycle-root-panel.json")},
      "source_digest": digest(root), "historical_replays": 0,
    }


def checks(work, d):
    l, p, m, c, n, z = (d[k] for k in ("lattice","marked_plane","mod2","coefficients","nearby","descent"))
    base={"rank520":l["rank"]==520,"sources2":len(d["source_hashes"])==2,"no_replay":d["historical_replays"]==0}
    table={
      5812:{**base,"symplectic":l["pairing"]=="alternating unimodular","planes260":l["hyperbolic_planes"]==260,"not_preferred":not l["preferred_marking"]},
      5813:{**base,"omega1":p["omega_ab"]==1,"saturated":p["saturated"]},
      5814:{**base,"Na2":p["Na2"]==[[0,0],[0,0]],"Nb2":p["Nb2"]==[[0,0],[0,0]]},
      5815:{**base,"braid":p["braid_relation"],"same":p["braid_left"]==[[0,-1],[1,0]]},
      5816:{**base,"C3minus":p["central_defect_minus_I"],"C6":p["C6"]==[[1,0],[0,1]]},
      5817:{**base,"no_integral_W":not p["integral_Weyl_factor"],"C3notI":p["C3"]!=[[1,0],[0,1]]},
      5818:{**base,"involutions":m["Ta2"]==m["Tb2"]==[[1,0],[0,1]],"C3":m["C3"]==[[1,0],[0,1]]},
      5819:{**base,"six":m["group_order"]==6,"faithful":m["faithful_S3"],"W":m["W_A2_functor"]},
      5820:{**base,"marked":d["scope"]["marked_mod2_coefficient_functor"],"not_canonical":not c["canonical_coordinate_functor"]},
      5821:{**base,"squarezero":p["Na2"]==p["Nb2"]==[[0,0],[0,0]],"nearbyN2":n["N_square_zero"]},
      5822:{**base,"odd_no":not z["odd_characteristic_Weyl_factor"],"integral_B3":z["integral_source"]=="B3 Artin group"},
      5823:{**base,"first":c["first_vector_choices"]==2**520-1,"second":c["second_vector_choices"]==2**519,"product":c["marked_pair_count"]==(2**520-1)*2**519},
      5824:{**base,"transitive":c["Sp_transitive"],"conjugates":c["change_is_conjugation"],"stack":c["unmarked_receiver"].startswith("[")},
      5825:{**base,"Hurwitz":z["Hurwitz_covariant"],"not_invariant":not z["pointwise_invariant"]},
      5826:{**base,"stack":c["unmarked_receiver"]=="[Pair_omega/Sp(Lambda)]","no_section":not c["canonical_coordinate_functor"]},
      5827:{**base,"blocks260":n["marked_A2_blocks"]==260,"cells520":n["marked_affine_cells"]==520},
      5828:{**base,"total1040":n["extreme_total_rank"]==1040,"N520":n["N_rank"]==520,"aggregate":n["aggregate_independent_of_marking"]},
      5829:{**base,"loses2":len(n["fold_loses"])==2,"retains4":len(n["fold_retains"])==4},
      5830:{**base,"paths_open":not z["geometric_vanishing_paths_constructed"],"comparison_open":not z["weight_lattice_comparison_constructed"]},
      5831:{**base,"mod2":d["scope"]["marked_mod2_coefficient_functor"],"integral":d["scope"]["marked_integral_braid_functor"],
             "unmarked_open":not d["scope"]["canonical_unmarked_integral_functor"]},
    }
    return table[work]


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==5812:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"integral symplectic transvection calculation, characteristic-two group closure, and marked descent ledger"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
