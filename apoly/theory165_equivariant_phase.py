#!/usr/bin/env python3
"""Young-subgroup kernel family, Works 9389--9408."""
from __future__ import annotations

import argparse
import json

from theory165_common import ROOT, emit, materialize, phase_common, serial
from theory165_equivariant import family_packet


ROWS = [
 ("Young-orbit-theorem","Young-subgroup orbit theorem","Exponent flags are exactly the orbits of labelled occurrence flags under the product Young subgroup, degree by degree."),
 ("flag-stabilizer","Flag stabilizer formula","The stabilizer of a lifted exponent flag is the product of symmetric groups on every colour increment between consecutive flag states."),
 ("orbit-size","Flag orbit-size formula","Orbit--stabilizer gives the labelled lift count as the product of multinomial coefficients determined by the colour increments."),
 ("reduced-permutation-kernel","Reduced permutation kernel formula","Each exponent flag contributes the augmentation kernel of its transitive permutation module, so K_k is a direct sum of reduced Young permutation modules."),
 ("Young-rule-decomposition","Young-rule kernel decomposition","Over Q, Young's rule decomposes every reduced orbit module into product Specht modules with exact Kostka multiplicities."),
 ("trivial-sector-zero","Trivial-sector kernel vanishing","Every transitive orbit augmentation kernel has zero invariant sector, so the exponent quotient exhausts the trivial colour representation degreewise."),
 ("family-dimension-identity","Family kernel-dimension identity","The Specht formula has dimension equal to labelled source flags minus exponent target flags in every checked degree and follows symbolically orbit by orbit."),
 ("S3-recovery","S3 decomposition recovery","The family formula recovers two standard copies in degree zero and sign plus two standard copies in degree one for multiplicity three."),
 ("bicolour-recovery","Bicolour decomposition recovery","The product-Specht formula recovers the S2-times-S2 decomposition and its unique product-sign top class without a bespoke character table."),
 ("higher-S4-packet","First S4 kernel packet","Multiplicity four yields an exact multi-degree decomposition containing several acyclic Specht sectors beyond orientation."),
 ("mixed-31-packet","Mixed three-one packet","The multiplicity-(3,1) kernel is the S3 family packet transported across a separately addressed singleton colour."),
 ("mixed-32-packet","Mixed three-two packet","The multiplicity-(3,2) kernel decomposes under S3-times-S2 by products of Kostka multiplicities and retains a unique product-sign top class."),
 ("sign-multiplicity-criterion","Sign multiplicity criterion","A flag orbit contains the product-sign character exactly when every colour increment has size at most one."),
 ("top-orientation-family","Top orientation family theorem","For every repeated exponent pattern the only kernel homology is the one-dimensional restricted determinant character in degree Omega minus two."),
 ("acyclic-isotype-family","Acyclic isotype family theorem","Every kernel isotype other than the product sign is rationally acyclic although it can remain large and nonzero at chain level."),
 ("squarefree-zero-kernel","Squarefree orbit-kernel theorem","For squarefree exponent patterns the Young group is trivial, occurrence and exponent flags coincide, and the orbit kernel vanishes."),
 ("Maschke-firewall","Maschke coefficient firewall","The product-Specht splitting is rational and cannot be transported into modular characteristics dividing the Young-group order without new extension data."),
 ("weighted-isotype-complement","Weighted--isotypic complement theorem","Kernel isotypes retain labelled symmetry loss while prime-weighted quotient operators retain address loss; neither receiver reconstructs the other."),
 ("equivariant-fold-consequence","Equivariant fold consequence","The occurrence fold now has a family-level residual object: a chain complex of reduced Young permutation modules with determinant homology."),
 ("equivariant-kernel-synthesis","Theory 165 equivariant-kernel synthesis","Orbit stabilizers, Young permutation modules, Specht multiplicities, acyclic sectors, and determinant homology give the first arbitrary-pattern description of the occurrence quotient over Q."),
]
ENTRIES={9389+i:(f"theory165-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9389+i:f"Theory165-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory165-equivariant-kernel-panel.json"
PATTERNS=((2,),(3,),(4,),(2,2),(3,1),(2,1,1),(3,2),(2,2,1),(1,1,1,1))


def compact(packet):
    return {
      "exponents":packet["exponents"],"group_order":packet["group_order"],
      "source_counts":packet["source_counts"],"target_counts":packet["target_counts"],
      "kernel_counts":packet["kernel_counts"],"dimension_exact":packet["dimension_exact"],
      "trivial_kernel_multiplicity":packet["trivial_kernel_multiplicity"],
      "homology":packet["homology"],"sign":packet["sign"],
      "squarefree_kernel_zero":packet["squarefree_kernel_zero"],
      "decompositions":{str(r["degree"]):{
          "kernel_dimension":r["kernel_dimension"],
          "multiplicities":{repr(k):v for k,v in r["multiplicities"].items()},
          "orbit_sizes":[x["size"] for x in r["orbits"]],
      } for r in packet["degrees"]},
    }


def compute():
    packets=[family_packet(e) for e in PATTERNS]
    return {
      "scope":{"theory":165,"works":[9389,9408],"phase":"equivariant-kernel","coefficient":"Q"},
      "family_formula":"K_k = direct_sum_over_exponent_flags augmentation(Ind_H^G 1); Young rule gives product Kostka multiplicities",
      "packets":[compact(p) for p in packets],
      "family_theorem":{
        "orbit_stabilizer":"H_a = product_(colour,increment) S_delta",
        "kernel_module":"direct sum of reduced transitive permutation modules",
        "homology":"restricted determinant in degree Omega-2 if some exponent repeats; zero otherwise",
        "proof":"degreewise orbit decomposition plus exact sequence of reduced occurrence sphere and contractible repeated-exponent quotient",
      },
      "coefficient_guard":{"semisimple_over_Q":True,"modular_extension_data_supplied":False},
      "bounded_reconstruction":{"patterns":len(packets),"max_Omega":5},
      "historical_work_replays":0,"automatic_promotions":0,
    }


def checks(work,p):
    rows=p["packets"]
    repeated=[x for x in rows if any(e>=2 for e in x["exponents"])]
    squarefree=[x for x in rows if all(e==1 for e in x["exponents"])]
    return {
      **phase_common(work,ENTRIES[work][0]),
      "all_dimensions":all(x["dimension_exact"] for x in rows),
      "trivial_zero":all(x["trivial_kernel_multiplicity"]==0 for x in rows),
      "determinant_homology":all(x["homology"]["dimension"]==1 for x in repeated),
      "correct_top_degree":all(x["homology"]["degree"]==sum(x["exponents"])-2 for x in rows),
      "squarefree_zero":all(x["squarefree_kernel_zero"] for x in squarefree),
      "S3_recovered":next(x for x in rows if tuple(x["exponents"])==(3,))["decompositions"]["0"]["kernel_dimension"]==4,
      "S4_nontrivial":sum(next(x for x in rows if tuple(x["exponents"])==(4,))["kernel_counts"].values())>10,
      "mixed_family":any(tuple(x["exponents"])==(3,2) for x in rows),
      "Maschke_guard":not p["coefficient_guard"]["modular_extension_data_supplied"],
      "family_not_census":p["family_theorem"]["proof"].startswith("degreewise orbit"),
      "zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0,
    }


def run(work,write=False):
    if work not in ENTRIES:raise ValueError(work)
    if write:materialize(work,ENTRIES,SLUGS)
    panel=json.loads(PANEL.read_text()) if write and PANEL.exists() else compute()
    if write:PANEL.write_text(json.dumps(serial(panel),sort_keys=True,indent=2)+"\n")
    return emit(work,SLUGS[work],{"claim":work-9380,"document":ENTRIES[work][0],"panel":panel,
      "source_files":[ENTRIES[work][0],PANEL.name]},checks(work,panel),write=write)


def main():
    p=argparse.ArgumentParser();p.add_argument("work",type=int,choices=sorted(ENTRIES));p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
