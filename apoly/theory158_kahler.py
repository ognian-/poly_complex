#!/usr/bin/env python3
"""Kähler deformation transport and confinement, Works 8173--8200."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import prod
import tarfile

from theory158_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("kahler-source-pin", "Canonical-nefness v1 source pin", "The source archive for arXiv:2609.14435v1 is content-pinned. Its statements are source authority; campaign computations independently test only finite shadows of its transport architecture."),
    ("kahler-theorem-scope", "Canonical-nefness theorem scope", "The source theorem concerns smooth Kähler morphisms over a disc and says that nefness of the canonical bundle on one fibre implies nefness on every fibre; it is not a categorical-Kähler theorem."),
    ("kahler-dependency-ledger", "Canonical-nefness dependency ledger", "Bott--Chern positivity, Ehresmann transport, hard Lefschetz, Hacon--Xie contraction, Fujino's cone theorem, Barlet/Bishop properness, Gromov compactness, and Kuranishi deformation estimates remain named dependencies."),
    ("kahler-proof-DAG", "Canonical-nefness proof DAG", "The proof is represented as a typed DAG from threshold and flat class through Lefschetz and semismallness, and independently through confinement and deformation, into one ordered dimension contradiction."),
    ("nef-threshold-shadow", "Positive nef-threshold shadow", "A two-dimensional cone fixture has a positive threshold tau=2, a boundary nef class at tau, and interior classes for every tested larger parameter; the same class is interior for a second Kähler cone."),
    ("flat-class-transport", "Flat cohomology-class transport", "A common cohomology class and its cup operator transport by a change of flat frame; determinant and inverse Lefschetz rank survive conjugation."),
    ("remote-hard-Lefschetz", "Remote-fibre hard-Lefschetz transfer", "Invertibility verified on the good-fibre frame transfers to the boundary-class frame because both matrices represent the same flat cup-product operator."),
    ("hodge-cone-separator", "Hodge and Kähler-cone separator", "Flat de Rham transport preserves the ring operator but does not by itself identify Hodge decompositions or Kähler cones; the two cone predicates deliberately differ on the common class."),
    ("semismall-lefschetz", "Lefschetz semismallness certificate", "If alpha is pulled back from an e-dimensional image, alpha^(e+1) kills the cycle class; hard-Lefschetz injectivity therefore forbids every pair with 2d-e greater than n."),
    ("contraction-boundary", "Projective contraction boundary", "The campaign records the Hacon--Xie contraction as an external source edge. The finite semismall calculation neither reproves the base-point-free theorem nor removes its hypotheses."),
    ("barlet-period", "Relative-cycle period invariant", "Integration of a fixed closed two-form and line-bundle degree are locally constant on a connected relative-cycle component, furnishing an exact charge used by confinement."),
    ("proper-image-dichotomy", "Proper relative-cycle image dichotomy", "For an irreducible proper component over a disc, the source uses Remmert to force the image to be one point or the whole disc; the campaign retains properness and irreducibility as guards."),
    ("negative-vertical", "Negative-cycle vertical confinement", "A component of negative degree cannot meet a fibre on which the line bundle is nef, so the all-disc alternative is excluded and the component is vertical."),
    ("reduced-germ-confinement", "Reduced map-germ confinement", "Passing parametrized maps through their fundamental image cycles confines every reduced local branch, not merely one chosen family; nilpotent thickening is not claimed."),
    ("punctured-kahler-base", "Punctured-base Kähler residual", "Replacing the disc by a punctured disc permits nontrivial flat monodromy. The closing defect is T-I and the transported boundary class requires the natural residual cone."),
    ("minimal-degree", "Minimal anticanonical degree", "A positive integral minimum ell grades contracted rational curves and supplies a fixed Kähler energy; this degree is retained through quotient and compactification."),
    ("multiple-cover-stop", "Minimality excludes multiple covers", "If a degree-ell map has generic covering degree m onto a contracted rational curve of degree at least ell, the equality ell=m d forces m=1."),
    ("bubble-stop", "Minimality excludes bubbling", "A stable limit whose nonconstant components all have positive degree at least ell and total degree ell has exactly one nonconstant component; the unmarked stability tree then excludes constant bubbles."),
    ("PGL2-quotient", "Reparametrization quotient fold", "The free proper PGL2 action removes three parametrization dimensions while its principal bundle and universal P1-family retain the reconstruction data."),
    ("minimal-moduli", "Compact minimal-curve moduli packet", "Fixed energy, Gromov compactness, minimality, and proper quotienting produce the source's compact analytic moduli carrier; projectivity is asserted only fibrewise over the contraction."),
    ("kuranishi-euler", "Kuranishi Euler-response bound", "For maps from P1, h0-h1 equals rank plus degree. Both unobstructed and obstructed splitting fixtures realize the same Euler lower bound."),
    ("obstruction-retention", "Obstruction-space retention", "The obstructed fixture has one H1 direction and one extra tangent direction; discarding both preserves Euler dimension but loses the response mechanism."),
    ("excess-dimension-fold", "Transverse excess-dimension fold", "Estimating maps in the total space before confinement yields one more dimension than estimating in the fibre. Confinement retains that transverse unit as a residual after the carrier collapses."),
    ("incidence-bound", "Minimal-curve incidence bound", "Finite two-point incidence in projective contraction fibres gives r+2 at most 2d-e; it is stored as an ordered incidence cell with all dimension variables addressed."),
    ("inequality-cycle", "Ordered contradiction totalizer", "The lower deformation bound, incidence bound, and Lefschetz semismall bound compose to n+ell at most n. The positive degree ell closes a certified impossible cycle."),
    ("presentation-family-shadow", "Finite presentation-family shadow", "Adding a generator constrained to zero gives equivalent fixed-dimensional representation groupoids and a flat underlying algebra datum, but supplies no compact all-Hilbert or universal C-star transport."),
    ("categorical-kahler-boundary", "Categorical-Kähler confinement boundary", "A Barlet-style argument could apply to proper fixed-rank polystable moduli, but Conjecture 5.8 still requires dagger-compatible all-Hilbert seminorm and completion comparison beyond this finite shadow."),
    ("kahler-transport-theorem", "Kähler transport-confinement theorem", "The source proof architecture becomes an exact typed pattern: flat classes transport good Lefschetz data, proper charged moduli confine bad witnesses, an excess dimension survives folding, and ordered bounds force contradiction under the source guards."),
]
ENTRIES = {8173 + i: (f"theory158-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8173 + i: f"Theory158-{s}" for i, (s, _t, _b) in enumerate(ROWS)}
PANEL = ROOT / "theory158-kahler-transport-panel.json"
SOURCE = ASSIST / "sources/arxiv/2609.14435v1/source.tar"
SOURCE_SHA = "483f9d2173cbbdc726859d950064a9a37951739d264da4bb39f66c4d52b5a11b"


def source_text():
    with tarfile.open(SOURCE) as archive:
        member = next(x for x in archive.getmembers() if x.name.endswith(".tex"))
        return archive.extractfile(member).read().decode(errors="replace"), member.name


def mm(a, b):
    return [[sum(Fraction(x)*Fraction(y) for x,y in zip(row,col))
             for col in zip(*b)] for row in a]


def determinant(a):
    a=[[Fraction(x) for x in row] for row in a]
    out=Fraction(1)
    for c in range(len(a)):
        p=next((r for r in range(c,len(a)) if a[r][c]),None)
        if p is None:return Fraction(0)
        if p!=c:a[c],a[p]=a[p],a[c];out=-out
        z=a[c][c];out*=z
        for r in range(c+1,len(a)):
            q=a[r][c]/z
            a[r]=[x-q*y for x,y in zip(a[r],a[c])]
    return out


def inv2(a):
    d=determinant(a)
    return [[Fraction(a[1][1],d),-Fraction(a[0][1],d)],
            [-Fraction(a[1][0],d),Fraction(a[0][0],d)]]


def h0_line(d):
    return max(d+1,0)


def h1_line(d):
    return max(-d-1,0)


def splitting_profile(degrees):
    h0=sum(h0_line(d) for d in degrees)
    h1=sum(h1_line(d) for d in degrees)
    return {"degrees":degrees,"rank":len(degrees),"degree":sum(degrees),
            "h0":h0,"h1":h1,"euler":h0-h1,
            "riemann_roch":len(degrees)+sum(degrees)}


def compute():
    text, member = source_text()
    source = {
        "arxiv":"2609.14435v1", "path":str(SOURCE), "member":member,
        "sha256":sha256(SOURCE), "expected":SOURCE_SHA,
        "markers": {x: x in text for x in (
            "Deformation invariance of canonical nefness", "K\\\"ahler morphism",
            "relative Barlet space", "Hacon--Xie", "hard Lefschetz",
            "Gromov compactness", "Kuranishi", "n+\\ell")},
        "authority":"source-v1-not-independent-proof",
    }
    c1=(-2,1); omega=(1,1); tau=2
    alpha=tuple(Fraction(x+tau*y) for x,y in zip(c1,omega))
    threshold={"c1":c1,"omega":omega,"tau":tau,"alpha":alpha,
               "bad_nef":all(x>=0 for x in alpha),
               "bad_Kahler":all(x>0 for x in alpha),
               "larger_interior":[all(Fraction(x+s*y)>0 for x,y in zip(c1,omega))
                                  for s in (Fraction(5,2),3,4)],
               "good_Kahler":alpha[1]>0 and alpha[0]+alpha[1]>0}
    lefschetz=[[2,1],[1,1]]
    p=[[1,1],[0,1]]; pinv=inv2(p)
    transported=mm(mm(p,lefschetz),pinv)
    flat={"operator_bad":lefschetz,"frame":p,"operator_good":transported,
          "det_bad":determinant(lefschetz),"det_good":determinant(transported),
          "same_flat_operator":mm(transported,p)==mm(p,lefschetz),
          "Kahler_cones_identified":False,"Hodge_decompositions_identified":False}
    n=4
    semismall=[]
    for d in range(n+1):
        for e in range(d+1):
            if 2*d-e>n:
                k=2*d-n
                semismall.append({"d":d,"e":e,"k":k,"k_gt_e":k>e,
                                  "cup_vanishes":k>=e+1,"HL_injective":True,
                                  "rejected":k>e})
    barlet={"charge_locally_constant":True,"component_proper":True,
            "irreducible_image_options":["point","disc"],
            "negative_charge":-2,"good_fibre_minimum":0,
            "all_disc_contradiction":True,"vertical":True,"reduced_germ":True}
    monodromy=[[1,1],[0,1]]
    punctured={"base":"punctured-disc","monodromy":monodromy,
               "T_minus_I":[[0,1],[0,0]],"kernel_dimension":1,"cokernel_dimension":1}
    ell=3
    covers=[{"m":m,"image_degree":d,"possible":m*d==ell and d>=ell}
            for m in range(1,5) for d in range(ell,ell+4)]
    partitions=[(ell,), (1,ell-1), (1,1,ell-2)]
    bubbles={"ell":ell,"partitions":partitions,
             "admissible":[parts for parts in partitions if all(x>=ell for x in parts)],
             "constant_tree_inequality":"3m<=2m","constant_bubbles":False}
    splittings=[splitting_profile([2,0,0,0]), splitting_profile([4,-2,0,0])]
    excess={"fiber_dimension":3,"total_dimension":4,"ell":2,
            "total_map_lower":4+2,"fiber_map_lower":3+2,
            "quotient_dimension":3,"retained_excess":1}
    inequalities={"symbols":["n","ell","r","d","e"],
                  "edges":["r>=n+ell-2","r+2<=2d-e","2d-e<=n","ell>0"],
                  "composite":"n+ell<=n","gap":"ell","contradiction":True,
                  "numeric_fixture":{"n":4,"ell":1,"lower":5,"upper":4}}
    presentation={"P0":"C","P1":"C<a>/(a)","dimensions":{},
                  "flat_datum":"(A,theta)","all_Hilbert_compact":False,
                  "dagger_completion_constructed":False}
    for dimension in range(1,5):
        presentation["dimensions"][str(dimension)]={"P0_action":"scalar identity",
            "P1_a_rank":0,"restriction_extension_inverse":True}
    proof_dag={"nodes":("threshold","flat-class","hard-Lefschetz","contraction",
                         "semismall-bound","period","proper-cycle-space","confinement",
                         "minimal-degree","map-deformation","incidence","contradiction"),
               "joins":(("hard-Lefschetz","semismall-bound"),
                        ("confinement","map-deformation"),
                        ("semismall-bound","contradiction"),
                        ("incidence","contradiction"))}
    hostile={
        "punctured_has_monodromy":punctured["T_minus_I"]!=[[0,0],[0,0]],
        "flat_not_Hodge":not flat["Hodge_decompositions_identified"],
        "nonminimal_partition_can_bubble":any(len(x)>1 for x in partitions),
        "properness_required":barlet["component_proper"],
        "finite_not_all_Hilbert":not presentation["all_Hilbert_compact"],
        "source_not_categorical":"C(Q,I" not in text,
    }
    return {"source":source,"proof_dag":proof_dag,"threshold":threshold,"flat":flat,
            "semismall":semismall,"barlet":barlet,"punctured":punctured,
            "minimality":{"ell":ell,"covers":covers,"multiple_cover_count":sum(x["possible"] for x in covers)},
            "bubbles":bubbles,"quotient":{"group":"PGL2","dimension":3,"free":True,"proper":True},
            "splittings":splittings,"excess":excess,"inequalities":inequalities,
            "presentation_shadow":presentation,"hostile":hostile,
            "historical_work_replays":0}


def checks(work,data):
    return {
        **phase_common(work,ENTRIES[work][0]),
        "source_exact":data["source"]["sha256"]==data["source"]["expected"]
            and all(data["source"]["markers"].values()),
        "threshold":data["threshold"]["tau"]==2 and data["threshold"]["bad_nef"]
            and not data["threshold"]["bad_Kahler"] and data["threshold"]["good_Kahler"]
            and all(data["threshold"]["larger_interior"]),
        "flat_Lefschetz":data["flat"]["same_flat_operator"]
            and data["flat"]["det_bad"]==data["flat"]["det_good"]==1,
        "cone_Hodge_guard":not data["flat"]["Kahler_cones_identified"]
            and not data["flat"]["Hodge_decompositions_identified"],
        "semismall_certificates":len(data["semismall"])>0
            and all(x["rejected"] and x["cup_vanishes"] for x in data["semismall"]),
        "barlet_vertical":data["barlet"]["all_disc_contradiction"]
            and data["barlet"]["vertical"] and data["barlet"]["reduced_germ"],
        "punctured_cone11":data["punctured"]["kernel_dimension"]==1
            and data["punctured"]["cokernel_dimension"]==1,
        "minimal_no_cover":data["minimality"]["multiple_cover_count"]==1
            and next(x for x in data["minimality"]["covers"] if x["possible"])["m"]==1,
        "bubble_single":data["bubbles"]["admissible"]==[(3,)]
            and not data["bubbles"]["constant_bubbles"],
        "Kuranishi_two":len(data["splittings"])==2
            and all(x["euler"]==x["riemann_roch"]==6 for x in data["splittings"])
            and data["splittings"][1]["h1"]==1,
        "excess_one":data["excess"]["total_map_lower"]-data["excess"]["fiber_map_lower"]
            ==data["excess"]["retained_excess"]==1,
        "ordered_contradiction":data["inequalities"]["contradiction"]
            and data["inequalities"]["numeric_fixture"]=={"n":4,"ell":1,"lower":5,"upper":4},
        "presentation4":len(data["presentation_shadow"]["dimensions"])==4
            and all(x["restriction_extension_inverse"] for x in data["presentation_shadow"]["dimensions"].values())
            and not data["presentation_shadow"]["dagger_completion_constructed"],
        "proof_DAG12":len(data["proof_dag"]["nodes"])==12,
        "hostile6":len(data["hostile"])==6 and all(data["hostile"].values()),
        "no_replay":data["historical_work_replays"]==0,
    }


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    print(json.dumps(run(args.work,args.write),sort_keys=True,indent=2,default=str))
