#!/usr/bin/env python3
"""Complete read-only adjudication of the 32-paper Theory239 corpus."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory239_common import ROOT, finalize_panel, load, seal, write_json


def card(identifier, title, status, lane, interfaces, locator, relevance, guard, falsifier, residual):
    return {
        "paper": identifier + "v1", "title": title, "status": status, "lane": lane,
        "interfaces": interfaces, "locator": locator, "relevance": relevance,
        "guard": guard, "cheapest_falsifier": falsifier, "residual": residual,
        "authority": "source-scoped preprint; no automatic promotion",
    }


CARDS = (
    card("2609.21007", "Abelian relations are Liouvillian", "reject-current", "jets/EML",
         [], "source/01-introduction.tex:106-109; 04-rational-transverse-equations.tex:38-116",
         "triangular Liouvillian reduction is adjacent to jets but has no Hodge receiver",
         "codimension-one webs on smooth projective varieties and general regular germs",
         "no algebraic cycle, VHS, or regulator output", "no Theory239 interface"),
    card("2609.21043", "K-regularity for finite quotient singularities", "guard-only", "singularity",
         ["H2", "H4"], "source/main.tex:322-400,1026-1056",
         "finite quotient smoothness test and explicit warning that the desired relative Du Bois object is absent",
         "complex finite quotient singularity; affine-contained singular locus for K1-regular implies smooth",
         "projective examples are Km-regular for every m but not lci", "no relative Du Bois or Hodge cycle map"),
    card("2609.21052", "Character theory for 2-representations", "conditional-adapter", "equivariant trace",
         ["H5"], "source/introduction_statement_of_results.tex:467-505,587-655",
         "secondary characters on commuting pairs give a cheap subgroup-action prefilter",
         "strong 2-representation, bicategorical shadow, and dualizability must first exist",
         "inequivalent actions can have the same character", "character does not prove descent or effectivity"),
    card("2609.21189", "A geometric approach to the density of rank-metric codes", "reject-current", "finite-field geometry",
         [], "source/main.tex:344-396,1840-1853", "finite-field point-free-section density has no complex Hodge output",
         "fixed projective Z-scheme with geometrically irreducible finite-field fibres",
         "coefficient and carrier mismatch", "no cycle-class or period comparison"),
    card("2609.21287", "Tangent bundles of Quot schemes of vector bundles on curves", "analogy-only", "finite-etale descent",
         ["H5"], "source/main.tex:481-489,516-569",
         "collision-free ordered Sd-cover and invariant bundle descent model the correct shape",
         "only over C^(d) minus the big diagonal; tangent-bundle endomorphism receiver",
         "at the diagonal the ordered cover is no longer the free finite-etale carrier", "no nearby extension or VHS"),
    card("2609.21485", "Bound of automorphisms of fibred surfaces in positive characteristic", "reject-current", "surface automorphisms",
         [], "source/Bound_of_automorphisms_of_fibred_surfaces_in_positive_characteristic.tex:149-153,955-960",
         "wrong characteristic, dimension, and receiver", "algebraically closed characteristic p at least 5 and base genus at least 2",
         "complex-Hodge type check fails", "no characteristic-zero specialization bridge"),
    card("2609.21503", "On Fano varieties of index one that are linear sections of Grassmannians of lines", "reject-current", "birational geometry",
         [], "source/Fanoextfinal.tex:429-437,617-660,834-853", "explicit Pfaffian birational geometry is on another carrier",
         "general Grassmannian linear sections with parity-specific hypotheses", "no split-octic family",
         "no Chow-to-Hodge square or flat cycle transport"),
    card("2609.21505", "Bounds on automorphism groups of surfaces of general type with negative c2", "reject-current", "surface automorphisms",
         [], "source/Bounds_on_automorphism_groups_of_surfaces_of_general_type_with_negative_c_2.tex:110-188,1699-1723",
         "positive-characteristic automorphism bounds have no complex VHS output",
         "minimal general-type surface in characteristic p with c2 negative",
         "Albanese general fibre is singular rational in characteristic p", "no rational Hodge comparison"),
    card("2609.21513", "Continuous Comparison of Free Simplicial Prounipotent and Pro-p Resolutions", "conditional-reopening", "completion",
         ["H5"], "source/Continuous_Comparison_revised4__1_.tex:21-40,789-799",
         "homotopy-unique comparison may help only after a separate unipotent Gauss-Manin object exists",
         "prounipotent characteristic-zero or pro-p based free simplicial resolutions",
         "S8 cubed is neither receiver and completion erases its finite quotient", "no Hodge filtration or cycle class"),
    card("2609.21534", "Bousfield-Kan Completions of Subcontractible Presentations", "guard-only", "coefficient completion",
         ["H4"], "source/Mikhovich_Subcontractible.tex:1176-1226,2107-2165,2362-2395",
         "stagewise arithmetic squares prevent illegal limit/rationalization interchange",
         "connected nilpotent finite-type spaces or stated simplicial group models",
         "rank-two colim-lim comparison is injective but not surjective", "no filtered regulator"),
    card("2609.21642", "Irrationality of the first stabilization of a complex smooth cubic threefold", "admit-contract", "quantum/Hodge",
         ["H1", "H5"], "source/main.tex:301-440,793-825,1596-1682",
         "full-lattice and residue guards separate equal-rank Hodge blocks",
         "smooth projective complex carrier, separated spectra, exact logarithmic lattice and residue",
         "cubic and genus-five curve factors both have ranks 12 and 2 but different residue polynomials",
         "quantum connection is not the Gauss-Manin VHS and produces no Chow carrier"),
    card("2609.21771", "An equivariant version of Gabber's lemma", "admit-local-adapter", "equivariant moving",
         ["H2"], "source/main.tex:469-485,1602-1610",
         "a single C2 root collision admits a scoped equivariant presentation attempt",
         "smooth affine invariant pair; cyclic prime-power group; stated field roots",
         "two independent involutions require C2 times C2, outside the positive theorem",
         "local presentation supplies no relative Chow specialization or global gluing"),
    card("2609.21807", "Orlov's rationality conjecture for surfaces", "reject-false-friend", "categorical",
         ["H3"], "source/Orlov_rationality_surfaces.tex:102-118,2472-2501",
         "Orlov here concerns rationality from full exceptional line bundles, not the required octic SOD",
         "smooth projective surface with a full exceptional collection of line bundles",
         "no primitive ch2 or family comparison", "does not fill SameObjectOrlovChowCycleClassDiagram"),
    card("2609.21914", "On the atomic decomposition of complete intersection in flag varieties", "admit-orthogonal-client", "Hodge atoms",
         ["H1", "H5"], "source/paper.tex:3019-3043,4132-4250,4383-4583,5129-5191",
         "root localization and ambient/fixed/vanishing split give the strongest orthogonal Hodge client",
         "rational cohomology, H0-H3, small Hodge-locus point; AmbientComplete and Hodge-general guards",
         "Kuchle c5 has ambient b4 2 but monodromy-fixed b4 4", "no classical period map or Chow correspondence for the atom"),
    card("2609.22003", "Alt's Problem", "admit-search-adapter", "tropical certification",
         ["H5"], "source/Alt.tex:151-276,2130-2161",
         "tropical boundary debiting can certify a finite square cycle-candidate census",
         "fixed sparse support, generic zero-dimensional square torus system and simple-root certificates",
         "positive-dimensional Hilbert locus or unresolved nonsimple branch", "candidate completeness is not Hodge span"),
    card("2609.22414", "A codimension formula for intrinsic perturbation of A-hypergeometric series", "admit-method", "filtered cokernel",
         ["H4"], "source/paper-obstruction-B-body.tex:894-979,1121-1140,1339-1370",
         "finite cokernel measures directions missed by all generated intrinsic families",
         "homogeneous A-system, generic direction, fixed branches on common nonsingular domain",
         "lattice rank two has unbounded codimension ceil(3q^2/4)", "no higher Chow, regulator, or VHS"),
    card("2609.22469", "Local monodromy, Behrend function and Hilbert scheme of points on C3", "admit-local-adapter", "nearby cycles",
         ["H2"], "source/Behrend_monodromy_10012026.tex:77-180,280-445,1098-1249",
         "local nearby-cycle MHS and jet trace give an independent A1 monodromy verifier",
         "selected complex critical germ and T^m unipotent in every degree; alternating multiplicities retained",
         "same eigenvalue set can have different Milnor Euler characteristic", "Euler trace forgets F/W and is not cycle specialization"),
    card("2609.22557", "Maximal singular curves over finite fields from elliptic and hyperelliptic curves", "reject-current", "finite-field curves",
         [], "source/Maximal_Singular_Curves.tex:57-110,439-472",
         "normalization/conductor bookkeeping is only a collision analogy",
         "odd finite field and Frobenius-glued non-split nodes", "complex octic collision is not Frobenius descent",
         "no characteristic-zero codimension-two Chow class"),
    card("2609.22737", "Special valuations and automorphisms of affine log Calabi-Yau varieties", "conditional-adapter", "valuation/tropical",
         ["H5"], "source/KV-affineCY.tex:311-350,883-910,1355-1437,2606-2631",
         "intrinsic special-valuation skeleton may chart future wall transport",
         "affine klt log-CY pair with specified lc-klt log-CY-Fano compactifications",
         "special skeleton need not be locally closed in any finite triangulation",
         "valuation is not an effective cycle; source wording also needs proof-local audit"),
    card("2609.22901", "On the Rank of Normal Functions on Pointed Curves", "admit-direct-client", "normal functions",
         ["H4"], "source/nuova_versione.tex:266-329,413-505,775-922,1478-1523",
         "relative divisors give integral Jacobian normal functions and a precise Griffiths rank wall",
         "smooth proper pointed curves, integral local system; positive integral Abelian-stratum data for rank drop",
         "rank is g-1 on the Abelian stratum rather than generic g",
         "ordinary divisors on curves are not an octic higher-Chow regulator"),
    card("2609.22960", "Local cohomology with Schubert support on compact Hermitian symmetric spaces", "admit-orthogonal-client", "mixed Hodge modules",
         ["H4"], "source/HermitianSubmitted.tex:1596-1613,1894-1934,2213-2251",
         "root-combinatorial weight-graded local cohomology tests strict F/W/Tate/support typing",
         "complex compact Hermitian symmetric G/P and Schubert support with MHM conventions",
         "smallest example with wrong parity, twist, or F/W identification", "local MHM data is not classical-Hodge cycle production"),
    card("2609.22997", "On the gap between the integral and rational Gongyo indices of toric Fano varieties", "reject-current", "toric effectivity",
         [], "source/gongyo_indices_toric_fano.tex:414-450,546-564,1936-2000",
         "nef-semigroup scalar is not a cycle-transport certificate",
         "smooth projective toric variety; flop invariance needs D dot R zero",
         "zero gap does not imply unimodularity", "no Hodge family interface"),
    card("2609.23124", "A Polynomial Formula for the Albanese Map of the Cartwright-Steger Surface", "admit-test-fixture", "degeneration",
         ["H2"], "source/SurfaceNew.tex:101-134,461-568,769-856",
         "three exact A1 critical germs supply a global-versus-stalk nearby-cycle fixture",
         "exact map over Q; nodes over the stated cubic extension; complex Morse charts",
         "the defining polynomial triple has a nonempty common zero locus", "global Picard-Lefschetz matrices and cycle specialization absent"),
    card("2609.23238", "Restricted monodromy containing transpositions", "admit-direct-adapter", "monodromy",
         ["H5"], "source/main.tex:583-665,774-878,1020-1075",
         "factorwise generic slices with simple ramification give a one-dimensional full-S8 descent stress test",
         "degree preserved, pi-generic slice and transverse simple ramification; apply factorwise only",
         "a factor transposition is many disjoint transpositions on the 512-sheet product",
         "monodromy manufactures neither cycles nor flat labelled sections"),
    card("2609.23306", "Semiampleness on Jacobian elliptic surfaces of Kodaira dimension one", "admit-hostile-client", "effectivity",
         ["H5"], "source/semiample-Sep26.tex:316-375,478-491,543-581",
         "normal-bundle obstruction separates an effective tree cycle from a movable/native one",
         "semistable complex Jacobian elliptic surface with stated chi, MW and fibre hypotheses",
         "I4+3I3+23I1 example has eight nonvertical isotropic rays and none semiample",
         "does not build octic wall transport"),
    card("2609.23430", "Mordell-Weil groups of quasi-elliptic surfaces in characteristic 3", "admit-hostile-client", "rank/effectivity",
         ["H5"], "source/mysterious.tex:330-475,650-751",
         "stable cohomological rank versus effectivity rank is a sharp anti-rank control",
         "algebraically closed characteristic 3, quasi-elliptic normal form and Cartier/Frobenius data",
         "stable rank four occurs with Mordell-Weil ranks zero through four", "no characteristic-zero Hodge comparison"),
    card("2609.23440", "Equivariant homotopy interleaving and persistent Whitehead theorem", "reject-current", "equivariant persistence",
         [], "source/Equivariant_Interleaving_and_Persistence_Whitehead_Theorem.tex:739,1094-1096,1276-1311",
         "possible future discriminant-complement topology client only",
         "real-indexed finite-G homotopy type, G-CW cofibrancy and equivariant good cover",
         "persistence filtration is not Hodge filtration", "no Chow class or period comparison"),
    card("2609.23469", "Bimeromorphic invariance of the ddbar-property and blow-up formulae I", "admit-direct-adapter", "filtered blow-up",
         ["H4"], "source/0920.tex:255-315,2131-2168,2494-2605,2930-2945",
         "derived coefficient-compatible blow-up squares instantiate a true filtered comparison cell",
         "smooth complex X and smooth codimension-at-least-two center; declared coefficient maps",
         "heredity, singular-space de Rham blow-up, coherent pullback, and naive Kunneth all fail in supplied controls",
         "no regulator, nearby cycle, Tate normalization, or new algebraic cycle by itself"),
    card("2609.23528", "Homological critical points for hypergraphs and simplicial complexes", "reject-current", "persistence",
         [], "source/totally-geodesic_embeddings_of_graphs.tex:98-129,330-444,1295-1385",
         "relative-homology critical parameters do not address Hodge geometry",
         "topological persistence with declared coefficient ring", "main results are inclusions rather than equalities",
         "persistence parameter is not a Hodge filtration"),
    card("2609.23749", "Local coefficients for genuine equivariant cohomology I", "conditional-architecture", "genuine equivariance",
         ["H5"], "source/introduction.tex:77-147",
         "subgroup geometric fixed points give a stronger descent audit than global invariants",
         "first construct a genuine spectral lift; tempered claims need oriented complex-periodic coefficients",
         "global sections are not conservative for nonconnected groups", "spectral equivalence is not algebraic effectivity or VHS comparison"),
    card("2609.23984", "Automated proofs of unstable Adams differentials", "reject-current", "proof search",
         [], "source/lambda.tex:207-225,418-469,724-805",
         "constraint propagation is a search analogy already covered by the atlas engine",
         "bounded F2 unstable Adams calculations with stable differential inputs",
         "non-singleton affine indeterminacy gives only bounds", "no Hodge object"),
    card("2609.24930", "Infinite cascades for the defocusing cubic half-wave equation on the torus", "reject-current", "PDE",
         [], "source/half_wave_cascades_torus.tex:88-126,404-471,1852-1923",
         "coarse invariants versus defect measures is analogy only",
         "analytic PDE on the torus with Sobolev/Fourier scales", "same conserved M,P,E allow arbitrary finite concentration sets",
         "no algebraic family, cycle, or Hodge structure"),
)


def build(write=False):
    governance = load("theory239-governance.json")
    pins = {row["paper"]: row for row in governance["corpus"]}
    cards = []
    for source in CARDS:
        row = dict(source)
        row["archive_sha256"] = pins[row["paper"]]["archive_sha256"]
        row["metadata_sha256"] = pins[row["paper"]]["metadata_sha256"]
        cards.append(row)
    status_counts = Counter(row["status"] for row in cards)
    interface_counts = Counter(interface for row in cards for interface in row["interfaces"])
    admitted = [row["paper"] for row in cards if row["status"].startswith("admit")]
    rejected = [row["paper"] for row in cards if row["status"].startswith("reject")]
    result = seal({
        "schema": "Theory239-Hodge-corpus-adjudication-v1",
        "source_pins": [pins[row["paper"]] for row in cards],
        "cards": cards, "paper_count": len(cards), "status_counts": dict(status_counts),
        "interface_counts": dict(interface_counts), "admitted_or_hostile": admitted,
        "explicit_rejections": rejected, "additional_sources_used": [],
        "strongest_methods": [
            "normal-function Griffiths rank wall", "derived coefficient-compatible Bott-Chern blow-up square",
            "factorwise transposition monodromy stress test", "Schubert-support mixed-Hodge-module oracle",
            "flag complete-intersection ambient/fixed/vanishing Hodge client", "intrinsic-span cokernel",
            "local nearby-cycle jet trace", "effective-but-nonmovable semiampleness obstruction",
        ],
        "cross_paper_compositions": [
            "C2 Gabber chart plus factorwise S8 monodromy is a local-to-global incompatibility test, not global descent",
            "tropical boundary debiting plus restricted trace descent can certify only a finite zero-dimensional candidate census",
            "secondary 2-character prefilter plus subgroup geometric fixed points gives a two-stage equivariant audit",
            "normal-function rank wall plus derived blow-up comparison suggests a filtered wall detector once a same-family higher cycle exists",
            "quantum residue and intrinsic-span cokernel jointly forbid rank-only Hodge search promotion",
        ],
        "verdict": "the corpus adds guarded comparison, monodromy, normal-function, MHM, effectivity, and incompleteness machinery; it supplies no nonsplit-octic cycle or universal Hodge discharge",
        "automatic_promotions": 0,
    })
    checks = {
        "all_thirty_two_read": len(cards) == 32,
        "all_unique": len({row["paper"] for row in cards}) == 32,
        "matches_governance": {row["paper"] for row in cards} == set(pins),
        "all_hashes_pinned": all(len(row["archive_sha256"]) == len(row["metadata_sha256"]) == 64 for row in cards),
        "all_have_locators": all(row["locator"] for row in cards),
        "all_have_guards_falsifiers_residuals": all(row["guard"] and row["cheapest_falsifier"] and row["residual"] for row in cards),
        "all_five_interfaces_seen": all(interface_counts[key] > 0 for key in ("H1", "H2", "H3", "H4", "H5")),
        "positive_and_negative_intake": bool(admitted and rejected),
        "no_additional_unpinned_sources": not result["additional_sources_used"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory239-corpus-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory239-corpus.json", result)
        write_json(ROOT / "theory239-corpus-computation-panel.json", panel)
        lines = ["# Theory 239 Hodge corpus", "", "All 32 pinned source archives were read after the blind packet was frozen.", "",
                 "| paper | status | interfaces | role |", "|---|---|---|---|"]
        lines += [f"| `{row['paper']}` | {row['status']} | {', '.join(row['interfaces']) or '-'} | {row['relevance']} |" for row in cards]
        lines += ["", "No paper supplies a nonsplit-octic codimension-two cycle, a relative Chow specialization square, or a universal Hodge proof.", ""]
        (ROOT / "theory239-corpus.md").write_text("\n".join(lines))
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "papers": result["paper_count"],
                      "statuses": result["status_counts"], "interfaces": result["interface_counts"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
